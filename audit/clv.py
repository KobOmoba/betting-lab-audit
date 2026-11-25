"""Closing-line value from SportyBet's own prices (auditor step 2). READ-ONLY public pages via Playwright (audit/sb_fetch.js):
no login, no account, no bets. (1xBet's pages sit behind a Cloudflare bot check, so its prices are not read.)

  flag   : right after the ledger freeze, read SportyBet's price for every frozen market we track
  close  : stay on and read the same prices again ~20 minutes before each kick-off (the closing line)
  report : CLV = flag price / closing price - 1 (same bookmaker, same market, no model in between)
           positive = the price shortened after we flagged it = the market moved our way.

Snapshots go to audit/prices.jsonl (append-only, hash-chained like the ledger).
Usage: python3 audit/clv.py flag <day> | close [--until-utc HH:MM] | report
"""
import json, os, re, subprocess, sys, time
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chain as CH, ledger as LG
PRICES = os.path.join(ROOT, 'audit', 'prices.jsonl')
FIELDS = ('seq', 'taken_utc', 'phase', 'entry', 'day', 'ko', 'home', 'away', 'kind', 'sb_id', 'sb_home', 'sb_away', 'odds', 'other', 'prev')
TRACK = {'chosen', 'other_market_chosen', 'candidate', 'dropped_key_player', 'price_below_fair'}
NEAR = 0.80                       # shadow entries tracked when both bot and model are at least this (near-misses)
CLOSE_BEFORE = timedelta(minutes=20)


def now():
    return datetime.now(timezone.utc)


def node(*a, timeout=3600):
    r = subprocess.run(['node', os.path.join(ROOT, 'audit', 'sb_fetch.js'), *a], capture_output=True, text=True, timeout=timeout)
    try:
        return json.loads(r.stdout or 'null')
    except Exception:
        return None


def sim(a, b):
    import settle_mood as S
    return S.sim(a, b)


def tracked(day=None):
    """Ledger entries worth a price: every chosen/passing market plus near-misses (the shadow comparison)."""
    return [e for e in LG.read() if (day is None or e['day'] == day)
            and (e['status'] in TRACK or min(e['bot'], e['model']) >= NEAR)]


def games_info(day):
    p = os.path.join(ROOT, 'audit', f'games_{day}.json')
    return json.load(open(p)) if os.path.exists(p) else {}


def parse(txt, kind, sbh, sba, hfav):
    """SportyBet price of our market from the match page text, plus the other side (for the margin). (odds, other) or (None, None)."""
    num = r'([\d.]+)'
    if kind in ('hwin', 'awin'):
        m = re.search(rf'\n 1X2 \nHome\n{num}\nDraw\n{num}\nAway\n{num}', txt)
        return ((float(m.group(1)), None) if kind == 'hwin' else (float(m.group(3)), None)) if m else (None, None)
    if kind in ('o15', 'o25'):
        ln = '1.5' if kind == 'o15' else '2.5'
        m = re.search(rf'\n Over/Under \nOver {re.escape(ln)}\n{num}\nUnder {re.escape(ln)}\n{num}', txt)
        return (float(m.group(1)), float(m.group(2))) if m else (None, None)
    if kind in ('hsc', 'asc'):
        team = sbh if kind == 'hsc' else sba
        m = re.search(rf'\n {re.escape(team)} Over/Under \nOver 0\.5\n{num}\nUnder 0\.5\n{num}', txt)
        return (float(m.group(1)), float(m.group(2))) if m else (None, None)
    if kind == 'hcp':                                  # underdog +3 = European handicap; a 3-goal defeat is the handicap "draw"
        line, side = ('3:0', 'Home') if not hfav else ('0:3', 'Away')
        m = re.search(rf'\n Handicap {line} \nHome \({line}\)\n{num}\nDraw \({line}\)\n{num}\nAway \({line}\)\n{num}', txt)
        return ((float(m.group(1)) if side == 'Home' else float(m.group(3))), None) if m else (None, None)
    if kind == 'dc':
        m = re.search(rf'Double Chance & Over/Under 1\.5 \nHome/Draw\nHome/Away\nDraw/Away\nUnder 1\.5\n{num}\n{num}\n{num}\nOver 1\.5\n{num}\n{num}\n{num}', txt)
        return ((float(m.group(4)) if hfav else float(m.group(6))), None) if m else (None, None)
    return None, None


def snapshot(phase, entries, info):
    """Read SportyBet pages for these ledger entries and append one price record per entry."""
    if not entries:
        return 0
    games = node('list') or []
    pairs = {}
    for e in entries:
        k = (e['home'], e['away'])
        if k in pairs:
            continue
        best = max(games, key=lambda g: sim(g['home'], e['home']) + sim(g['away'], e['away']), default=None)
        ok = best and sim(best['home'], e['home']) >= .6 and sim(best['away'], e['away']) >= .6
        pairs[k] = best if ok else None
    ids = sorted({g['id'] for g in pairs.values() if g})
    pages = node('pages', *ids) if ids else {}
    pages = pages or {}
    t = now().isoformat(timespec='seconds'); recs = []
    for e in entries:
        g = pairs.get((e['home'], e['away']))
        hfav = info.get(f"{e['home']}|{e['away']}", {}).get('hfav', True)
        odds, other = parse(pages.get(g['id'], ''), e['kind'], g['home'], g['away'], hfav) if g else (None, None)
        recs.append(dict(taken_utc=t, phase=phase, entry=e['hash'], day=e['day'], ko=e['ko'], home=e['home'], away=e['away'], kind=e['kind'],
                         sb_id=g['id'] if g else '', sb_home=g['home'] if g else '', sb_away=g['away'] if g else '', odds=odds, other=other))
    return CH.append(PRICES, FIELDS, recs)


def flag(day):
    t = now()
    have = {p['entry'] for p in CH.read(PRICES) if p['phase'] == 'flag'}
    todo = [e for e in tracked(day) if e['hash'] not in have and datetime.fromisoformat(e['ko']) > t + CLOSE_BEFORE]
    n = snapshot('flag', todo, games_info(day))
    print(f'flag: {n} prices read for {len({(e["home"], e["away"]) for e in todo})} games')


def close(until_utc=None):
    """Stay on and read closing prices ~20 min before each kick-off. Stops at until_utc (HH:MM, today UTC) or after the last game."""
    stop = None
    if until_utc:
        hh, mm = map(int, until_utc.split(':')); stop = now().replace(hour=hh, minute=mm, second=0, microsecond=0)
    while True:
        P = CH.read(PRICES)
        flagged = {p['entry'] for p in P if p['phase'] == 'flag' and p['sb_id'] and p['odds']}
        closed = {p['entry'] for p in P if p['phase'] == 'close'}
        ents = {e['hash']: e for e in LG.read()}
        wait = [ents[h] for h in flagged - closed if h in ents and datetime.fromisoformat(ents[h]['ko']) > now() + timedelta(minutes=5)]
        if stop:
            wait = [e for e in wait if datetime.fromisoformat(e['ko']) - CLOSE_BEFORE <= stop]
        if not wait:
            print('DONE: no flagged game left to close in this window'); return
        nxt = min(datetime.fromisoformat(e['ko']) for e in wait)
        due = nxt - CLOSE_BEFORE
        if due > now():
            if stop and due > stop:
                print('DONE: window over'); return
            time.sleep(min((due - now()).total_seconds(), 1800)); continue
        batch = [e for e in wait if datetime.fromisoformat(e['ko']) <= nxt + timedelta(minutes=15)]
        n = snapshot('close', batch, games_info(batch[0]['day']))
        CH.witness(['audit/prices.jsonl'], f"audit: closing prices {now():%Y-%m-%d %H:%M} UTC")   # GitHub time before kick-off
        print(f'close: {n} prices read at {now():%H:%M} UTC for kick-offs from {nxt:%H:%M}', flush=True)


def witnessed(rel='audit/prices.jsonl'):
    """Closing-price record hash -> True if the GitHub commit that first holds its line is dated before kick-off (git blame)."""
    import subprocess
    try:
        out = subprocess.run(['git', 'blame', '--line-porcelain', rel], cwd=ROOT, capture_output=True, text=True).stdout
    except Exception:
        return {}
    res, t = {}, None
    for l in out.splitlines():
        if l.startswith('committer-time '):
            t = int(l.split()[1])
        elif l.startswith('\t') and t is not None:
            try:
                r = json.loads(l[1:])
            except Exception:
                continue
            if r.get('phase', 'close') == 'close' and r.get('ko'):
                res[r['hash']] = t <= datetime.fromisoformat(r['ko']).timestamp()
    return res


def report():
    import statistics as st, random
    P = CH.read(PRICES); ents = {e['hash']: e for e in LG.read()}
    fl = {p['entry']: p for p in P if p['phase'] == 'flag' and p['odds']}
    cl = {p['entry']: p for p in P if p['phase'] == 'close' and p['odds']}
    seen = witnessed()
    rows, late = [], []
    for h, f in fl.items():
        if h in cl and h in ents:
            e = ents[h]; c = cl[h]
            (rows if seen.get(c['hash'], False) else late).append(dict(e=e, flag=f['odds'], close=c['odds'], clv=f['odds'] / c['odds'] - 1))
    def ci(xs):
        if len(xs) < 2:
            return ''
        random.seed(7); bs = sorted(st.mean(random.choices(xs, k=len(xs))) for _ in range(2000))
        return f' (95% range {bs[50]:+.1%} to {bs[1949]:+.1%})'
    def line(name, rs):
        if not rs:
            return f'- **{name}:** no pairs yet'
        xs = [r['clv'] for r in rs]; beat = sum(x > 0 for x in xs); same = sum(x == 0 for x in xs)
        return f'- **{name}:** {len(xs)} markets · average CLV {st.mean(xs):+.2%}{ci(xs)} · price shortened {beat} · unchanged {same} · drifted {len(xs) - beat - same}'
    chosen = [r for r in rows if r['e']['status'] == 'chosen']
    passed = [r for r in rows if r['e']['status'] in TRACK]
    shadow = [r for r in rows if r['e']['status'] not in TRACK]
    by_kind = {}
    for r in chosen:
        by_kind.setdefault(r['e']['kind'], []).append(r)
    out = ['# CLV report (SportyBet flag price v SportyBet price ~20 min before kick-off)', '',
           f'_Updated {now():%Y-%m-%d %H:%M} UTC. CLV = flag price ÷ closing price − 1. Positive = the price shortened after we flagged it._', '',
           line('🟢 chosen picks', chosen), line('all markets that passed the bar', passed), line('shadow (near-misses, failed the bar)', shadow), '',
           '_Only closing prices that GitHub holds from BEFORE kick-off count above (outside witness). Closing prices saved to GitHub after '
           'kick-off (e.g. the 24 Nov usage-limit day) are read on our own clock only and kept apart:_',
           line('closing price saved after kick-off (own clock only, excluded above)', late), '',
           '## Chosen picks by market'] + [line(k, v) for k, v in sorted(by_kind.items())] + ['',
           '## Every chosen pair', '| Day | Match | Market | Flag | Close | CLV |', '|---|---|---|---|---|---|'] + \
          [f"| {r['e']['day']} | {r['e']['home']} v {r['e']['away']} | {r['e']['pick']} | {r['flag']:.2f} | {r['close']:.2f} | {r['clv']:+.1%} |" for r in chosen] + \
          ['', '_Honest limits: SportyBet only (1xBet blocks automated reading). Small samples mean nothing; the auditor wants hundreds of legs._']
    open(os.path.join(ROOT, 'audit', 'CLV.md'), 'w').write('\n'.join(out) + '\n')
    print('\n'.join(out[:8]))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'flag':
        flag(sys.argv[2])
    elif cmd == 'close':
        close(sys.argv[sys.argv.index('--until-utc') + 1] if '--until-utc' in sys.argv else None)
    elif cmd == 'report':
        report()
    elif cmd == 'verify':
        ok, msg = CH.verify(PRICES, FIELDS); print(('OK ' if ok else 'BROKEN ') + msg); sys.exit(0 if ok else 1)
    else:
        print(__doc__)
