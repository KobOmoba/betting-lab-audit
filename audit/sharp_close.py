"""Second closing-price referee for the live CLV test (auditor's second review, point 6). Paper research only.

SportyBet alone can move its line for its own reasons (liability), so every frozen market that has a SportyBet flag price
is also checked against the MULTI-BOOKMAKER closing price published by football-data a few days after the game
(Pinnacle close where present, else the market-average close; main European leagues only):
  sharp_fair = the closing market's no-margin chance of our pick (step 7 conversion)
  beat_close = SportyBet flag price × sharp_fair − 1   (positive = SportyBet paid more than the sharp close says the pick is worth)
Results go to audit/sharp_close.csv (one row per market, re-built each run); summary in audit/CLV.md is unchanged.
Usage: python3 audit/sharp_close.py
"""
import csv, json, os, sys
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chain as CH, ledger as LG, clv as CV, market as MK, settle_mood as S


def main():
    flags = {p['entry']: p for p in CH.read(CV.PRICES) if p['phase'] == 'flag' and p['odds']}
    if not flags:
        print('no SportyBet flag prices yet'); return
    E = {e['hash']: e for e in LG.read()}
    c = MK.closing(); c = c[c.date >= pd.Timestamp('2026-11-01')]
    if not len(c):
        print('no closing prices for this period in football-data yet'); return
    c = c.join(MK.market_probs(c))
    out = []
    for h, f in flags.items():
        e = E.get(h)
        if not e:
            continue
        day = pd.Timestamp(e['ko'][:10])
        cand = c[(c.date >= day - pd.Timedelta(days=1)) & (c.date <= day + pd.Timedelta(days=1))]
        best, sc = None, 0
        for r in cand.itertuples():
            s = min(S.sim(e['home'], r.home), S.sim(e['away'], r.away))
            if s > sc:
                best, sc = r, s
        if best is None or sc < .6:
            continue
        hfav = best.ch <= best.ca
        q = {'hwin': best.mk_h, 'awin': best.mk_a, 'o25': best.mk_o25, 'o15': best.mk_o15, 'hsc': best.mk_hsc, 'asc': best.mk_asc,
             'hcp': 1 - (best.mk_hm3 if hfav else best.mk_am3), 'dc': best.mk_h1x if hfav else best.mk_a1x}.get(e['kind'])
        if q is None:
            continue
        out.append(dict(day=e['day'], match=f"{e['home']} v {e['away']}", kind=e['kind'], status=e['status'],
                        ours=round(min(e['bot'], e['model']), 4), sportybet=f['odds'], sharp_fair=round(float(q), 4),
                        sharp_src=best.src, beat_close=round(f['odds'] * float(q) - 1, 4)))
    path = os.path.join(ROOT, 'audit', 'sharp_close.csv')
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, ['day', 'match', 'kind', 'status', 'ours', 'sportybet', 'sharp_fair', 'sharp_src', 'beat_close'], lineterminator='\n')
        w.writeheader(); w.writerows(out)
    if out:
        b = [r['beat_close'] for r in out]
        print(f'{len(out)} markets matched to a closing price · SportyBet flag price v sharp close: average {np.mean(b):+.1%}, '
              f'beat the close on {sum(x > 0 for x in b)} of {len(b)}')
    else:
        print('flag prices found, but football-data has not published these games yet')


if __name__ == '__main__':
    main()
