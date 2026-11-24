"""Calibration (auditor step 3): when we say 85%, do 85% win? Per market, for the model, the bot and the 🟢 number (the lower of the two).

Two independent samples, never mixed:
  A) LIVE SENT PICKS: every 🟢 the original bot sent (reports/*-green*.md show "bot X% · model Y%" before kick-off),
     joined with its settled result in paper/mood_picks.csv. Copied from the original at the snapshot date.
  B) FROZEN LEDGER: every market in audit/ledger.jsonl (chosen AND shadow), settled here from FotMob final scores.
     Results go to audit/results.jsonl (append-only, hash-chained); the ledger itself is never touched.

Statistics: hit rate with a Wilson 95% interval; Brier score (lower is better; always-say-the-average is the baseline);
reliability bands (predicted v actual); a day-block bootstrap for the overall rate (games on the same day are not
independent: same weather, same news, same bookmaker mood).

Usage: python3 audit/calibrate.py settle | report
"""
import glob, json, math, os, random, re, sys
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chain as CH, ledger as LG
RESULTS = os.path.join(ROOT, 'audit', 'results.jsonl')
FIELDS = ('seq', 'settled_utc', 'entry', 'day', 'home', 'away', 'kind', 'fotmob_id', 'fm_home', 'fm_away', 'score', 'outcome', 'prev')
BANDS = [(0, .5), (.5, .6), (.6, .7), (.7, .8), (.8, .85), (.85, .9), (.9, .95), (.95, 1.0001)]
KIND_NAME = {'hwin': 'home win', 'awin': 'away win', 'o15': 'match Over 1.5', 'o25': 'match Over 2.5', 'hsc': 'home team to score',
             'asc': 'away team to score', 'hcp': 'underdog handicap +3', 'dc': 'favourite win-or-draw & Over 1.5'}


def outcome(kind, h, a, hfav=True):
    fav, dog = (h, a) if hfav else (a, h)
    return {'hwin': h > a, 'awin': a > h, 'o15': h + a >= 2, 'o25': h + a >= 3, 'hsc': h >= 1, 'asc': a >= 1,
            'hcp': fav - dog <= 2, 'dc': fav >= dog and h + a >= 2}[kind]


# ---------------------------------------------------------------- settle the frozen ledger
def settle():
    import settle_mood as S
    done = {r['entry'] for r in CH.read(RESULTS)}
    cut = datetime.now(timezone.utc) - timedelta(hours=2, minutes=30)
    todo = [e for e in LG.read() if e['hash'] not in done and datetime.fromisoformat(e['ko']) < cut]
    games, recs, miss = {}, [], 0
    for e in todo:
        k = (e['day'], e['home'], e['away'])
        if k not in games:
            try:
                m = S.find_match(e['day'], e['home'], e['away'])
                games[k] = (m, S.details(m['id'])) if m else (None, None)
            except Exception:
                games[k] = (None, None)
        m, res = games[k]
        if not (m and res):
            miss += 1; continue                                   # not found or not finished yet: try again next run
        h, a, _ = res
        info = LG_games(e['day']).get(f"{e['home']}|{e['away']}", {})
        won = outcome(e['kind'], h, a, info.get('hfav', True))
        recs.append(dict(settled_utc=datetime.now(timezone.utc).isoformat(timespec='seconds'), entry=e['hash'], day=e['day'], home=e['home'],
                         away=e['away'], kind=e['kind'], fotmob_id=str(m['id']), fm_home=m['home']['name'], fm_away=m['away']['name'],
                         score=f'{h}-{a}', outcome='W' if won else 'L'))
    n = CH.append(RESULTS, FIELDS, recs)
    print(f'settled {n} markets on {len({(r["day"], r["home"], r["away"]) for r in recs})} games · {miss} waiting (not found / not finished)')


def LG_games(day):
    p = os.path.join(ROOT, 'audit', f'games_{day}.json')
    return json.load(open(p)) if os.path.exists(p) else {}


# ---------------------------------------------------------------- samples
def live_sample():
    """Sent 🟢 picks with the bot % and model % printed on the list, joined with results in paper/mood_picks.csv."""
    import csv
    res = {}
    for r in csv.DictReader(open(os.path.join(ROOT, 'paper', 'mood_picks.csv'))):
        if r['colour'] == 'green' and r['result'] in ('W', 'L'):
            res[(r['date'], r['match'])] = r
    out, seen = [], set()
    for p in sorted(glob.glob(os.path.join(ROOT, 'reports', '*-green*.md'))):
        day = os.path.basename(p)[:10]
        t = open(p, encoding='utf-8').read()
        for match, play, b, m in re.findall(r'\d\d:\d\d (.+?) \[.*?\]\n\s+🟢 PLAY: (.+?)\n\s+bot (\d+)% · model (\d+)%', t):
            k = (day, match.strip())
            if k in seen or k not in res:
                continue
            seen.add(k); r = res[k]
            out.append(dict(day=day, match=k[1], kind=kind_of(r['market'], play), bot=int(b) / 100, model=int(m) / 100,
                            won=r['result'] == 'W', status='chosen'))
    return out


def kind_of(market, play):
    s = (market + ' ' + play).lower()
    if 'handicap' in s or '+3' in s: return 'hcp'
    if 'win or draw' in s or 'dc ' in s: return 'dc'
    if 'over 2.5' in s and 'score' not in s: return 'o25'
    if 'over 1.5' in s or 'at least 2 goals' in s: return 'o15'
    if 'to score' in s or 'over 0.5' in s: return 'team'
    if 'win' in s: return 'win'
    return 'other'


def ledger_sample():
    R = {r['entry']: r for r in CH.read(RESULTS)}
    out = []
    for e in LG.read():
        r = R.get(e['hash'])
        if r:
            k = e['kind']
            out.append(dict(day=e['day'], match=f"{e['home']} v {e['away']}", kind={'hsc': 'team', 'asc': 'team', 'hwin': 'win', 'awin': 'win'}.get(k, k),
                            bot=e['bot'], model=e['model'], won=r['outcome'] == 'W', status=e['status']))
    return out


# ---------------------------------------------------------------- statistics
def wilson(w, n, z=1.96):
    if not n:
        return (0, 0)
    p = w / n; d = 1 + z * z / n; c = p + z * z / (2 * n); s = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - s) / d, (c + s) / d)


def brier(rows, key):
    return sum((r[key] - r['won']) ** 2 for r in rows) / len(rows) if rows else float('nan')


def day_bootstrap(rows, reps=2000):
    days = {}
    for r in rows:
        days.setdefault(r['day'], []).append(r['won'])
    ks = list(days)
    if len(ks) < 3:
        return None
    random.seed(11); xs = []
    for _ in range(reps):
        pick = [days[random.choice(ks)] for _ in ks]
        w = sum(sum(d) for d in pick); n = sum(len(d) for d in pick); xs.append(w / n)
    xs.sort(); return xs[int(.025 * reps)], xs[int(.975 * reps)]


def pct(x):
    return f'{x:.0%}'


def summary_line(rows, key):
    n = len(rows); w = sum(r['won'] for r in rows); lo, hi = wilson(w, n)
    avg = sum(r[key] for r in rows) / n
    base = w / n; bb = sum((base - r['won']) ** 2 for r in rows) / n
    bs = day_bootstrap(rows)
    return (f'{n} picks · said {pct(avg)} · won {pct(w / n)} (Wilson 95% {pct(lo)}–{pct(hi)}'
            + (f'; day-block {pct(bs[0])}–{pct(bs[1])}' if bs else '') + f') · gap {w / n - avg:+.1%} · '
            f'Brier {brier(rows, key):.3f} v {bb:.3f} baseline')


def band_table(rows, key):
    out = ['| Said | Picks | Avg said | Won | Wilson 95% | Gap |', '|---|---|---|---|---|---|']
    for lo, hi in BANDS:
        b = [r for r in rows if lo <= r[key] < hi]
        if not b:
            continue
        w = sum(r['won'] for r in b); a = sum(r[key] for r in b) / len(b); l, u = wilson(w, len(b))
        out.append(f'| {pct(lo)}–{pct(min(hi, 1))} | {len(b)} | {pct(a)} | {pct(w / len(b))} | {pct(l)}–{pct(u)} | {w / len(b) - a:+.0%} |')
    return out


def report():
    for r_ in (live := live_sample()) + (led := ledger_sample()):
        r_['green'] = min(r_['bot'], r_['model'])
    L = ['# Calibration report (auditor step 3)', '',
         f'_Updated {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC. "Calibrated" = picks we rate at X% win about X% of the time. '
         'Brier: lower is better; "baseline" = always saying the overall hit rate._', '',
         '## A) Live 🟢 picks the original bot sent (bot % and model % printed before kick-off)', '']
    if live:
        for key, name in (('green', '🟢 number (lower of bot and model)'), ('model', 'model'), ('bot', 'bot')):
            L.append(f'- **{name}:** ' + summary_line(live, key))
        L += ['', '**By market (🟢 number):**']
        for k in sorted({r['kind'] for r in live}):
            rs = [r for r in live if r['kind'] == k]
            L.append(f'- {k}: ' + summary_line(rs, 'green'))
        L += ['', '**Bands (🟢 number):**', ''] + band_table(live, 'green') + ['', '**Bands (model alone):**', ''] + band_table(live, 'model')
    else:
        L.append('- none found')
    L += ['', '## B) Frozen ledger (every judged market, chosen and shadow, settled from FotMob)', '']
    if led:
        L.append(f'- **all frozen markets, model:** ' + summary_line(led, 'model'))
        L.append(f'- **all frozen markets, bot:** ' + summary_line(led, 'bot'))
        ch = [r for r in led if r['status'] == 'chosen']; sh = [r for r in led if r['status'] not in LG_TRACK]
        if ch:
            L.append('- **chosen 🟢:** ' + summary_line(ch, 'green'))
        near = [r for r in sh if r['green'] >= .80]
        if near:
            L.append('- **near-misses (both 80%+, failed a rule):** ' + summary_line(near, 'green'))
        L += ['', '**Bands (model, all frozen markets):**', ''] + band_table(led, 'model')
    else:
        L.append('- nothing settled yet (first results after the next run)')
    L += ['', '## Honest limits', '- Sample A is the original bot\'s own record (sent before kick-off, but kept by the same system). '
          'Sample B is frozen and hash-chained, so it is the cleaner test, but it only started on 24 Nov.',
          '- Scores come from FotMob. Step 5 (walk-forward) gives the large out-of-sample test.']
    open(os.path.join(ROOT, 'audit', 'CALIBRATION.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[:14]))


LG_TRACK = {'chosen', 'other_market_chosen', 'candidate', 'dropped_key_player', 'price_below_fair'}

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'settle':
        settle()
    elif cmd == 'report':
        report()
    elif cmd == 'verify':
        ok, msg = CH.verify(RESULTS, FIELDS); print(('OK ' if ok else 'BROKEN ') + msg); sys.exit(0 if ok else 1)
    else:
        print(__doc__)
