"""SportyBet multiple-bet bonus: break-even model (auditor's second review, point 4). Paper research only; nothing is placed.

Bonus (read from SportyBet's own betslip, logged out, nothing placed, 25 Nov 2026; mixed-league 1X2/O-U legs, each leg 1.20+):
  legs   2    3    4     5     6     7     8     9     10    11    12
  bonus  1%   3%   4.8%  7.2%  9.6%  12%   15%   18%   19.8% 21%   22.2%   (of the winnings; SportyBet says it is "dynamic")
Ticket value per 1 staked:  EV = Π(q_i × o_i) × (1 + B_n) − 1     (q = true chance of leg i, o = SportyBet price, n legs, all o ≥ 1.20)
Break-even: the legs together may be at most (1 + B_n) times worse than fair: average leg value ≥ (1 + B_n)^(−1/n).
Margins measured on our markets (two-sided SportyBet prices, audit/prices.jsonl): 3.7%–8.3% per leg.

The pre-registered rule and predictions are in BONUS_PREREG.md. Each run, for each day:
  legs  = frozen ledger markets with a SportyBet flag price ≥ 1.20 and status chosen / candidate / other_market_chosen,
          one per game (highest our-number), kick-off order, at most 12
  ticket = all of them if there are 4 or more (else no ticket that day)
  EV is computed three ways: q = our 🟢 number (optimistic) · q = SportyBet's own no-margin chance (its view) ·
          q = the sharp closing chance from football-data when published (audit/sharp_close.csv; the referee)
Output: audit/bonus_log.csv (re-built each run) and audit/BONUS.md.
Usage: python3 audit/bonus.py
"""
import csv, math, os, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chain as CH, ledger as LG, clv as CV, calibrate as CB
BONUS = {2: .010, 3: .030, 4: .048, 5: .072, 6: .096, 7: .120, 8: .150, 9: .180, 10: .198, 11: .210, 12: .222}
LEG_STATUS = {'chosen', 'candidate', 'other_market_chosen'}


def break_even_table():
    return [(n, b, (1 + b) ** (-1 / n)) for n, b in BONUS.items()]


def main():
    E = {e['hash']: e for e in LG.read()}
    F = {p['entry']: p for p in CH.read(CV.PRICES) if p['phase'] == 'flag' and p['odds']}
    R = {r['entry']: r['outcome'] for r in CH.read(CB.RESULTS)}
    sharp = {}
    sp = os.path.join(ROOT, 'audit', 'sharp_close.csv')
    if os.path.exists(sp):
        for r in csv.DictReader(open(sp)):
            sharp[(r['day'], r['match'], r['kind'])] = float(r['sharp_fair'])
    days = {}
    for h, f in F.items():
        e = E.get(h)
        if not e or e['status'] not in LEG_STATUS or f['odds'] < 1.20:
            continue
        days.setdefault(e['day'], []).append((e, f))
    rows = []
    for day, legs in sorted(days.items()):
        best = {}
        for e, f in legs:                                             # one leg per game: the highest our-number
            k = (e['home'], e['away'])
            if k not in best or min(e['bot'], e['model']) > min(best[k][0]['bot'], best[k][0]['model']):
                best[k] = (e, f)
        legs = sorted(best.values(), key=lambda x: x[0]['ko'])[:12]
        if len(legs) < 4:
            continue
        n = len(legs); B = BONUS[n]; odds = math.prod(f['odds'] for _, f in legs)
        q_ours = math.prod(min(e['bot'], e['model']) for e, _ in legs)
        q_sb = math.prod((1 / f['odds']) / (1 / f['odds'] + 1 / f['other']) if f['other'] else 1 / f['odds'] for _, f in legs)
        sk = [sharp.get((e['day'], f"{e['home']} v {e['away']}", e['kind'])) for e, _ in legs]
        q_sharp = math.prod(sk) if all(x is not None for x in sk) else None
        res = [R.get(e['hash']) for e, _ in legs]
        landed = None if None in res else all(r == 'W' for r in res)
        ev = lambda q: q * odds * (1 + B) - 1
        rows.append(dict(day=day, legs=n, odds=round(odds, 2), bonus=B, ev_ours=round(ev(q_ours), 4), ev_sportybet=round(ev(q_sb), 4),
                         ev_sharp='' if q_sharp is None else round(ev(q_sharp), 4), landed='' if landed is None else ('W' if landed else 'L'),
                         paper_return='' if landed is None else round((odds * (1 + B) - 1) if landed else -1.0, 4)))
    path = os.path.join(ROOT, 'audit', 'bonus_log.csv')
    cols = ['day', 'legs', 'odds', 'bonus', 'ev_ours', 'ev_sportybet', 'ev_sharp', 'landed', 'paper_return']
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, cols, lineterminator='\n'); w.writeheader(); w.writerows(rows)
    L = ['# SportyBet multiple-bet bonus: break-even model', '', f'_Updated {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC. Rules: BONUS_PREREG.md._', '',
         '## Break-even per leg', '', '| Legs | Bonus | Each leg may be at most this far below fair |', '|---|---|---|']
    L += [f'| {n} | {b:.1%} | {1 - v:.2%} |' for n, b, v in break_even_table()]
    L += ['', 'SportyBet\'s margin on our markets is 3.7%–8.3% per leg (measured), i.e. 2–5 times what the bonus gives back. '
          'The bonus only helps legs whose TRUE chance is higher than SportyBet\'s own number.', '', '## Paper bonus tickets', '']
    if rows:
        L += ['| Day | Legs | Odds | Bonus | EV (our numbers) | EV (SportyBet\'s view) | EV (sharp close) | Result |', '|---|---|---|---|---|---|---|---|']
        for r in rows:
            sh = '–' if r['ev_sharp'] == '' else f"{r['ev_sharp']:+.1%}"
            L.append(f"| {r['day']} | {r['legs']} | {r['odds']} | {r['bonus']:.1%} | {r['ev_ours']:+.1%} | {r['ev_sportybet']:+.1%} | {sh} | {r['landed'] or 'pending'} |")
    else:
        L.append('- no day yet with 4+ qualifying legs (SportyBet price 1.20+)')
    open(os.path.join(ROOT, 'audit', 'BONUS.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
