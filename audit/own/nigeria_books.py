"""Best price across 8 Nigerian bookmakers (audit decision F, step 1: SHOW and LOG only; selection still uses SportyBet).
Source: SureBetAfrica's public Nigeria comparison pages via sba_fetch.js (Bet9ja, BetKing, MSport, MelBet, Mozzart, NairaBet,
1xBet, SportyBet). Coverage: top European leagues (and NPFL when listed); match markets only (no team-goals markets);
refreshed by the site periodically, not live. Paper research only.
annotate(day, legs): adds z['best'] = (bookmaker, price) when another Nigerian bookmaker pays more than SportyBet for the leg's
market, and logs every comparison to paper/books_compare.csv.
"""
import csv, json, os, subprocess
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
TABLES = ['1X2', 'OU2.5', 'GG', 'DC', 'OU0.5', 'OU1.5', 'OU3.5', 'OU4.5']
# council bot name -> (table, column)
MAP = {'Home win': ('1X2', 0), 'Away win': ('1X2', 2), 'Home or Draw': ('DC', 0), 'Draw or Away': ('DC', 2),
       'Over 1.5': ('OU1.5', 0), 'Over 2.5': ('OU2.5', 0), 'Under 3.5': ('OU3.5', 1), 'GG': ('GG', 0)}


def node(*a):
    r = subprocess.run(['node', os.path.join(HERE, 'sba_fetch.js'), *a], capture_output=True, text=True, timeout=1800)
    try:
        return json.loads(r.stdout or 'null')
    except Exception:
        return None


def _match(lst, home, away, day):
    import settle_mood as S
    best, sc = None, 0
    for x in lst:
        if abs((datetime.fromisoformat(x['date']) - datetime.fromisoformat(day)).days) > 1:
            continue
        h, _, a = x['slug'].partition('-vs-')
        s = min(S.sim(home, h.replace('-', ' ')), S.sim(away, a.replace('-', ' ')))
        if s > sc:
            best, sc = x, s
    return best if sc >= .6 else None


def annotate(day, legs):
    legs = [z for z in legs if z['win']['name'] in MAP]
    if not legs:
        return 0
    lst = node('list') or []
    want = {}
    for z in legs:
        m = _match(lst, z['home'], z['away'], day)
        if m:
            want.setdefault(m['url'], []).append(z)
    pages = node('pages', *want) if want else {}
    rows, n = [], 0
    for url, zs in want.items():
        tables = dict(zip(TABLES, (pages or {}).get(url, [])))
        for z in zs:
            t, col = MAP[z['win']['name']]
            offers = [(r['book'], r['odds'][col]) for r in tables.get(t, []) if len(r['odds']) > col]
            if not offers:
                continue
            book, price = max(offers, key=lambda x: x[1])
            sb = z['win'].get('price')
            if sb and price > sb + 1e-9:
                z['best'] = (book, price); n += 1
            rows.append([day, f"{z['home']} v {z['away']}", z['win']['name'], sb or '', book, price, len(offers),
                         datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M')])
    p = os.path.join(HERE, 'paper', 'books_compare.csv'); first = not os.path.exists(p)
    with open(p, 'a', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        if first:
            w.writerow(['date', 'match', 'market', 'sportybet', 'best_book', 'best_price', 'books', 'read_utc'])
        w.writerows(rows)
    return n
