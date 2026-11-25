"""Backup Nigerian price source + capturability log (auditor's fourth review, points 1, 3, 4). Paper research only.

For every chosen council leg (🟢 and 💎) whose market Sporelo shows, read ALL Nigerian bookmakers' prices from Sporelo's public
pages (audit/sporelo_fetch.js: read-only, no login, no account, no bets), twice:
  flag  : right after the council freeze (before kick-off)
  close : ~20 min before kick-off (called from council_audit.close) -> was the best price still there? (stale / error lines)
Rows go to audit/sporelo_prices.jsonl (hash-chained; pushed to GitHub at once). It runs in parallel with the SureBetAfrica log
(audit/books_compare.csv), so the line-shop test (LINESHOP_PREREG.md) survives if that site disappears.
What paper cannot log: stake limits and account restrictions (they need real accounts) -> see LINESHOP_PREREG_ADDENDUM.md.
Usage: python3 audit/sporelo.py flag 2026-11-26 | report
"""
import json, os, subprocess, sys
from datetime import datetime, timezone
from difflib import SequenceMatcher

AUD = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AUD)
import chain as CH
LEDGER = os.path.join(AUD, 'council_ledger.jsonl'); OUT = os.path.join(AUD, 'sporelo_prices.jsonl')
F = ('seq', 'read_utc', 'phase', 'entry', 'day', 'ko', 'match', 'market', 'sportybet_frozen', 'market_chance', 'offers', 'best_book', 'best',
     'second_book', 'second', 'sporelo_url', 'prev')
MAP = {'Over 1.5': ('O/U 1.5', 0), 'Under 1.5': ('O/U 1.5', 1), 'Over 2.5': ('O/U 2.5', 0), 'Under 2.5': ('O/U 2.5', 1),
       'Over 3.5': ('O/U 3.5', 0), 'Under 3.5': ('O/U 3.5', 1), 'GG': ('BTTS', 0), 'NG': ('BTTS', 1),
       'Home or Draw': ('DC', 0), 'Home or Away': ('DC', 1), 'Draw or Away': ('DC', 2), 'Home': ('1X2', 0), 'Draw': ('1X2', 1), 'Away': ('1X2', 2)}


def node(*a):
    try:
        r = subprocess.run(['node', os.path.join(AUD, 'sporelo_fetch.js'), *a], capture_output=True, text=True, timeout=1800)
        return json.loads(r.stdout or 'null')
    except Exception:
        return None


def sim(a, b):
    a, b = a.lower(), b.lower()
    return 1.0 if a in b or b in a else SequenceMatcher(None, a, b).ratio()


def read(legs, phase):
    """legs: council ledger entries. Appends one row per leg (offers may be empty if Sporelo has no such game/market)."""
    legs = [e for e in legs if e['market'] in MAP]
    if not legs:
        return 0
    lst = node('list') or []
    url = {}
    for e in legs:
        best = max(lst, key=lambda g: sim(g['home'], e['home']) + sim(g['away'], e['away']), default=None)
        if best and sim(best['home'], e['home']) >= .6 and sim(best['away'], e['away']) >= .6:
            url[e['hash']] = best['url']
    pages = node('pages', *sorted(set(url.values()))) if url else {}
    pages = pages or {}
    t = datetime.now(timezone.utc).isoformat(timespec='seconds'); recs = []
    for e in legs:
        tab, col = MAP[e['market']]; u = url.get(e['hash'], '')
        offers = sorted(((r['book'], r['odds'][col]) for r in (pages.get(u, {}) or {}).get(tab, []) or [] if len(r['odds']) > col),
                        key=lambda x: -x[1])
        recs.append(dict(read_utc=t, phase=phase, entry=e['hash'], day=e['day'], ko=e['ko'], match=f"{e['home']} v {e['away']}",
                         market=e['market'], sportybet_frozen=e['sportybet'], market_chance=e['market_chance'], offers=offers,
                         best_book=offers[0][0] if offers else '', best=offers[0][1] if offers else None,
                         second_book=offers[1][0] if len(offers) > 1 else '', second=offers[1][1] if len(offers) > 1 else None,
                         sporelo_url=u))
    n = CH.append(OUT, F, recs)
    CH.witness(['audit/sporelo_prices.jsonl'], f'audit: Sporelo {phase} prices {t[:16]} UTC')
    return n


def flag(day):
    done = {r['entry'] for r in CH.read(OUT) if r['phase'] == 'flag'}
    now = datetime.now(timezone.utc)
    legs = [e for e in CH.read(LEDGER) if e['day'] == day and e['status'] != 'bid' and e['hash'] not in done
            and datetime.fromisoformat(e['ko']) > now]
    print(f'sporelo flag: {read(legs, "flag")} legs read')


def report():
    R = CH.read(OUT); fl = {r['entry']: r for r in R if r['phase'] == 'flag' and r['offers']}
    cl = {r['entry']: r for r in R if r['phase'] == 'close' and r['offers']}
    L = [f'- **Sporelo backup:** {len(fl)} chosen legs priced before kick-off, {len(cl)} re-read ~20 min before kick-off']
    edge = [r['best'] * r['market_chance'] - 1 for r in fl.values() if r['market_chance']]
    if edge:
        L.append(f'- best Nigerian price v market fair: {sum(x >= .02 for x in edge)} of {len(edge)} legs at fair + 2% or better')
    both = [(fl[h], cl[h]) for h in fl if h in cl]
    if both:
        held = sum(dict(c['offers']).get(f['best_book'], 0) >= f['best'] - 1e-9 for f, c in both)
        L.append(f'- best price still on offer at the same bookmaker ~20 min before kick-off: {held} of {len(both)}')
    return L


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'flag':
        flag(sys.argv[2])
    elif cmd == 'report':
        print('\n'.join(report()))
    elif cmd == 'verify':
        ok, msg = CH.verify(OUT, F); print(('OK ' if ok else 'BROKEN ') + msg); sys.exit(0 if ok else 1)
    else:
        print(__doc__)
