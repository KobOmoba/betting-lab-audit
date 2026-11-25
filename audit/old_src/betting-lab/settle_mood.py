"""Settle every mood-check pick (green, amber, red) in paper/mood_picks.csv from FotMob results.
Paper money only. Usage: python3 settle_mood.py            (settles all unsettled rows)
                         python3 settle_mood.py --all      (re-settles every row)
Adds/updates columns: result (W/L/void/?), score, corners (home-away)."""
import csv, json, os, re, sys, unicodedata, urllib.request
from datetime import date, timedelta
from difflib import SequenceMatcher

HERE = os.path.dirname(os.path.abspath(__file__))
PICKS = os.path.join(HERE, 'paper', 'mood_picks.csv')
API = 'https://www.fotmob.com/api/data/'
DROP = {'fc', 'cf', 'sc', 'ac', 'afc', 'fk', 'sk', 'if', 'bk', 'rj', 'cd', 'rc', 'de', 'club', 'city', 'united',
        'utd', 'the', 'sporting', 'real', 'rb', 'sv', 'tsg', 'bc', 'vfl', 'ss', 'as', 'lp', 'l.p.', '1907', 'prague', 'praha'}
ALIAS = {'wolves': 'wolverhampton', 'man city': 'manchester city', 'man utd': 'manchester united',
         'spurs': 'tottenham', 'psv': 'psv eindhoven', 'inter': 'internazionale',
         'czech republic': 'czechia', 'bosnia & herzegovina': 'bosnia and herzegovina', 'republic of ireland': 'ireland'}
_cache = {}


def get(path):
    if path not in _cache:
        req = urllib.request.Request(API + path, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=30) as r:
            _cache[path] = json.load(r)
    return _cache[path]


def norm(s):
    s = ALIAS.get(s.strip().lower(), s)
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    toks = [t for t in re.split(r'[^a-z0-9]+', s) if t and t not in DROP]
    return ' '.join(toks) or s


def sim(a, b):
    a, b = norm(a), norm(b)
    if a and b and (a in b or b in a):
        return 1.0
    return SequenceMatcher(None, a, b).ratio()


def find_match(d, home, away):
    best, score = None, 0
    for off in (0, -1, 1):
        day = (date.fromisoformat(d) + timedelta(days=off)).strftime('%Y%m%d')
        try:
            data = get(f'matches?date={day}')
        except Exception:
            continue
        for lg in data.get('leagues', []):
            for m in lg.get('matches', []):
                s = min(sim(home, m['home']['name']), sim(away, m['away']['name']))
                if s > score:
                    best, score = m, s
    return best if score >= 0.6 else None


def details(mid):
    d = get(f'matchDetails?matchId={mid}')
    st = d['header']['status']
    if not st.get('finished'):
        return None
    h, a = (int(x) for x in st['scoreStr'].replace(' ', '').split('-'))
    corners = None
    try:
        for g in d['content']['stats']['Periods']['All']['stats']:
            for s in g['stats']:
                if s.get('key') == 'corners':
                    corners = tuple(int(x) for x in s['stats'])
    except Exception:
        pass
    return h, a, corners


def judge(market, home, away, h, a, c):
    m = market.lower()
    num = re.search(r'(\d+\.5)', m)
    line = float(num.group(1)) if num else None
    if 'corner' in m:
        if c is None:
            return '?'
        if m.startswith('match corners'):
            tot = c[0] + c[1]
        else:
            team = market.split(' corners')[0]
            tot = c[0] if sim(team, home) >= sim(team, away) else c[1]
        return ('W' if tot > line else 'L') if 'over' in m else ('W' if tot < line else 'L')
    oc = re.match(r'council (home|away) or (over 2\.5|under 2\.5|gg)$', m)
    if oc:
        side_win = h > a if oc.group(1) == 'home' else a > h
        other = {'over 2.5': h + a >= 3, 'under 2.5': h + a <= 2, 'gg': h > 0 and a > 0}[oc.group(2)]
        return 'W' if side_win or other else 'L'
    hc = re.match(r'handicap (.+) \+3$', market, re.I)
    if hc:
        team = hc.group(1); mine, other = (h, a) if sim(team, home) >= sim(team, away) else (a, h)
        return 'W' if other - mine < 3 else 'L'
    dco = re.match(r'dc (1x|x2) & over 1\.5$', m)
    if dco:
        ok = (h >= a) if dco.group(1) == '1x' else (a >= h)
        return 'W' if ok and h + a >= 2 else 'L'
    if m.startswith('double chance'):
        dc = m.split()[-1]
        out = '1' if h > a else '2' if a > h else 'x'
        return 'W' if out in dc else 'L'
    if m.startswith('1x2'):
        side = m.split()[-1]
        out = 'home' if h > a else 'away' if a > h else 'draw'
        return 'W' if side == out else 'L'
    if m.startswith('btts'):
        both = h > 0 and a > 0
        return 'W' if both == ('yes' in m) else 'L'
    if m.startswith('over') or m.startswith('under'):
        tot = h + a
        return ('W' if tot > line else 'L') if m.startswith('over') else ('W' if tot < line else 'L')
    tg = re.match(r'(.+?) (over|under) (\d+\.5)$', market, re.I)
    if tg and 'corner' not in m:
        team = tg.group(1)
        goals = h if sim(team, home) >= sim(team, away) else a
        ln = float(tg.group(3))
        return ('W' if goals > ln else 'L') if tg.group(2).lower() == 'over' else ('W' if goals < ln else 'L')
    t = re.match(r'(.+?) (not )?to score', market, re.I)
    if t:
        team, neg = t.group(1), bool(t.group(2))
        goals = h if sim(team, home) >= sim(team, away) else a
        return 'W' if (goals == 0) == neg else 'L'
    return 'void'


def settle_players(redo):
    """Settle Bayo's friends' slips: slips/<date>-players.csv (market, pick columns)."""
    import glob
    for p in sorted(glob.glob(os.path.join(HERE, 'slips', '*-players.csv'))):
        rows = list(csv.DictReader(open(p)))
        if not rows:
            continue
        cols = list(rows[0].keys())
        for r in rows:
            if r.get('result') in ('W', 'L') and not redo:
                continue
            home, away = r['match'].split(' v ', 1)
            mk = {'total goals': r['pick'], 'btts': 'BTTS ' + r['pick'], '1x2': '1X2 ' + r['pick']}.get(r['market'].lower(), r['market'] + ' ' + r['pick'])
            m = find_match(r['date'], home, away)
            res = details(m['id']) if m else None
            if not res:
                continue
            h, a, c = res
            r['score'] = f'{h}-{a}'
            r['result'] = judge(mk, home, away, h, a, c)
        with open(p, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=cols, lineterminator='\n')
            w.writeheader()
            w.writerows(rows)


def main():
    redo = '--all' in sys.argv
    settle_players(redo)
    rows = list(csv.DictReader(open(PICKS)))
    cols = list(rows[0].keys())
    for k in ('result', 'score', 'corners', 'ko'):
        if k not in cols:
            cols.append(k)
    done = 0
    for r in rows:
        for k in ('result', 'score', 'corners', 'ko'):
            r.setdefault(k, '')
            r[k] = r[k] or ''
        if r['result'] in ('W', 'L', 'void') and not redo:
            continue
        if ' v ' not in r['match']:
            continue
        home, away = r['match'].split(' v ', 1)
        m = find_match(r['date'], home, away)
        if not m:
            continue
        res = details(m['id'])
        if not res:
            continue
        h, a, c = res
        r['score'] = f'{h}-{a}'
        r['ko'] = (m.get('status') or {}).get('utcTime', '')[11:16]
        r['corners'] = f'{c[0]}-{c[1]}' if c else ''
        r['result'] = judge(r['market'], home, away, h, a, c)
        done += 1
    with open(PICKS, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    print(f'settled {done} picks')


if __name__ == '__main__':
    main()
