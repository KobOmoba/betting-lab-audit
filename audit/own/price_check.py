"""SportyBet price checker (curiosity loop item 0, 23 Nov). READ-ONLY public pages via sb_fetch.js (no login/account/bets).
For each 🟢 pick still to kick off: find the game on SportyBet, read the real price of OUR market, compare with our fair price.
✅ = SportyBet pays fair or better · ❌ = below fair (skip) · ⛔ = market not offered · ? = game not found on SportyBet's list.
Logs every check to paper/price_checks.csv (the real-price record Bayo asked for: independent proof, Q4).
Usage: python3 price_check.py 2026-11-23 [--send]"""
import csv, json, os, re, subprocess, sys
from datetime import datetime, timedelta, timezone
import settle_mood as S
HERE = os.path.dirname(os.path.abspath(__file__))


def node(*a):
    r = subprocess.run(['node', os.path.join(HERE, 'sb_fetch.js'), *a], capture_output=True, text=True, timeout=1800)
    try:
        return json.loads(r.stdout or 'null')
    except Exception:
        return None


def picks(day):
    p = os.path.join(HERE, 'reports', f'{day}-green.md')
    t = open(p).read() if os.path.exists(p) else ''
    out = []
    for hhmm, match, play, fair in re.findall(r'(\d\d:\d\d) (.+?) \[.*?\]\n\s+🟢 PLAY: (.+?)\n\s+bot .*?fair price ([\d.]+)', t):
        out.append(dict(ng=hhmm, match=match.strip(), play=play, fair=float(fair)))
    return out


def block(txt, title):
    i = txt.find(f'\n {title} \n')
    return txt[i:i + 400] if i >= 0 else ''


def price(txt, play, home, away, sbh=None, sba=None):
    """Read SportyBet's price for our pick from the match page text."""
    m = re.match(r"(.+?) doesn't lose by 3\+ · SportyBet market: Handicap, line (\d:\d), pick (Home|Away)", play)
    if m:
        b = block(txt, f'Handicap {m.group(2)}'); x = re.search(rf'{m.group(3)} \({m.group(2)}\)\n([\d.]+)', b)
        return float(x.group(1)) if x else None
    m = re.match(r'(.+?) (Over 0\.5|Under 2\.5)', play)
    if m and 'SportyBet market: ' in play and not play.startswith('Over'):
        team = play.split('SportyBet market: ')[1].replace(' Over/Under', '').strip()
        is_home = S.sim(team, home) >= S.sim(team, away)
        side = (sbh if is_home else sba) or (home if is_home else away)    # SportyBet's own spelling of the team
        line = m.group(2)
        for title in re.findall(r' ([^\n]+?) Over/Under \n', txt):
            if title == side or (not (sbh and sba) and S.sim(title, side) >= .8 and not title.startswith(('1st', '2nd'))):
                for blk in re.findall(rf'(?:^|\n) {re.escape(title)} Over/Under \n(.*?)(?=\n [A-Z0-9])', txt, re.S):
                    x = re.search(rf'{line}\n([\d.]+)', blk)
                    if x:
                        return float(x.group(1))
        return None
    m = re.match(r'Over (1\.5|2\.5) · SportyBet market: Over/Under \(match\)', play)
    if m:
        for blk in re.findall(r'(?:^|\n) Over/Under \n(.*?)(?=\n [A-Z0-9])', txt, re.S):
            x = re.search(rf'Over {m.group(1)}\n([\d.]+)', blk)
            if x:
                return float(x.group(1))
        return None
    m = re.match(r'.+? win or draw AND Over 1\.5 .* pick (Home/Draw|Draw/Away) Over 1\.5', play)
    if m:
        b = block(txt, 'Double Chance & Over/Under 1.5'); x = re.search(r'Over 1\.5\n([\d.]+)\n([\d.]+)\n([\d.]+)', b)
        return float(x.group(1 if m.group(1) == 'Home/Draw' else 3)) if x else None
    m = re.match(r'(.+?) to WIN', play)
    if m:
        b = block(txt, '1X2'); x = re.search(r'Home\n([\d.]+)\nDraw\n([\d.]+)\nAway\n([\d.]+)', b)
        return (float(x.group(1)) if S.sim(m.group(1), home) >= S.sim(m.group(1), away) else float(x.group(3))) if x else None
    return None


def main(day, send=False):
    now = datetime.now(timezone.utc); P = [p for p in picks(day)]
    todo = []
    for p in P:
        ko = datetime.fromisoformat(f'{day}T{p["ng"]}:00+01:00')
        if ko - timedelta(hours=0) > now:
            todo.append(p)
    games = node('list') or []
    for p in todo:
        h, a = p['match'].split(' v ', 1)
        best = max(games, key=lambda g: S.sim(g['home'], h) + S.sim(g['away'], a), default=None)
        ok_ = best and S.sim(best['home'], h) >= .6 and S.sim(best['away'], a) >= .6
        p['sid'] = best['id'] if ok_ else ''; p['sbh'], p['sba'] = (best['home'], best['away']) if ok_ else (None, None)
        p['h'], p['a'] = h, a
    pages = node('pages', *[p['sid'] for p in todo if p['sid']]) or {}
    rows = []
    for p in todo:
        if not p['sid']:
            v, pr = '?', ''
        else:
            pr = price(pages.get(p['sid'], ''), p['play'], p['h'], p['a'], p['sbh'], p['sba'])
            v = '⛔' if pr is None else ('✅' if pr >= p['fair'] else '❌')
        rows.append(dict(date=day, ng_time=p['ng'], match=p['match'], pick=p['play'].split(' · ')[0], fair=p['fair'], sportybet=pr or '', verdict=v,
                         checked_utc=now.strftime('%Y-%m-%d %H:%M')))
    path = os.path.join(HERE, 'paper', 'price_checks.csv'); new = not os.path.exists(path)
    with open(path, 'a', newline='') as f:
        w = csv.DictWriter(f, list(rows[0].keys()) if rows else ['date'], lineterminator='\n')
        if new and rows:
            w.writeheader()
        w.writerows(rows)
    c = {k: sum(r['verdict'] == k for r in rows) for k in '✅❌⛔?'}
    lines = [f"💰 SPORTYBET PRICE CHECK {day} · {len(rows)} 🟢 still to play · ✅ {c['✅']} at/above fair · ❌ {c['❌']} below fair · ⛔ {c['⛔']} not offered · ? {c['?']} not found"]
    for r in rows:
        if r['verdict'] in '✅❌⛔':
            lines.append(f"{r['verdict']} {r['ng_time']} {r['match']}: {r['pick']} · SportyBet {r['sportybet'] or '-'} v fair {r['fair']:.2f}")
    txt = '\n'.join(lines); print(txt)
    if send and rows:
        subprocess.run(['python3', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'own_send.py'), txt[:3900]], capture_output=True, cwd='.')


if __name__ == '__main__':
    main(sys.argv[1], '--send' in sys.argv)
