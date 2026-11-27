"""Research (Bayo, 13 Nov 2026): 'use what the odds already account for, accumulate it and compound it.'
Legs: clubs that were OFTEN big favourites in earlier seasons (walk-forward), playing as big favourite (v small),
average odds 1.20-1.60 (each leg qualifies for SportyBet's multi-bet bonus). Tickets of N legs per match day,
SportyBet bonus added, stake = % of bankroll, compounded from NGN 10,000 (2015/16 onward). Paper research only.
Bonus schedule: ONLY 2 points are verified from Bayo's slips (3 legs = 2%, 12 legs ~= 8.9%); other sizes are a straight line
between them (an ESTIMATE until Bayo screenshots the table). Usage: python3 acca_compound.py"""
import numpy as np, pandas as pd

def bonus(n):
    return 0.0 if n < 3 else 0.02 + (0.089 - 0.02) * (n - 3) / 9

T = pd.read_pickle('/tmp/team_long.pkl')
T = T[T.odds.notna()]
legs = []
for S in sorted(T.season.unique()):
    if S < 2015:
        continue
    past = T[(T.season < S) & (T.season >= S - 4)]
    share = past.groupby('team').cls.apply(lambda c: (c == 'v small').mean())
    clubs = set(share[share >= 0.4].index)                      # 'often favourite' clubs, judged on the 4 previous seasons
    cur = T[(T.season == S) & T.team.isin(clubs) & (T.cls == 'v small') & T.odds.between(1.20, 1.60)]
    legs.append(cur)
L = pd.concat(legs).sort_values(['date', 'p_win'], ascending=[True, False])
L['won'] = (L.gf > L.ga)
print(f'legs {len(L):,}: won {L.won.mean():.1%} v priced {L.p_win.mean():.1%}, avg odds {L.odds.mean():.2f}, single ROI {L.r_win.mean():+.2%}')
for half, h in (('2015-20', L.season < 2020), ('2020-26', L.season >= 2020)):
    print(f'   {half}: {h.sum():,} legs, single ROI {L.r_win[h].mean():+.2%}')

def simulate(N, pct, use_bonus=True, start=10000.0):
    bank, peak, mdd, tix, wins, rois = start, start, 0, 0, 0, []
    for d, g in L.groupby('date'):
        g = g.head((len(g) // N) * N)
        if not len(g):
            continue
        k = len(g) // N
        stake = min(bank * pct, bank / k)
        for i in range(k):
            t = g.iloc[i * N:(i + 1) * N]
            odds = t.odds.prod() * (1 + (bonus(N) if use_bonus else 0))
            win = t.won.all()
            r = odds - 1 if win else -1.0
            bank += stake * r; tix += 1; wins += win; rois.append(r)
        peak = max(peak, bank); mdd = max(mdd, 1 - bank / peak)
    return bank, tix, wins, np.mean(rois) if rois else 0, mdd

print('\nN legs | tickets | ticket hit | ROI no bonus | ROI with bonus | NGN 10,000 at 1% / 2% / 5% per ticket (with bonus) | worst drop at 2%')
for N in (1, 2, 3, 4, 5, 6, 8, 10, 12):
    _, t, w, r0, _ = simulate(N, 0.01, use_bonus=False)
    res = [simulate(N, p) for p in (0.01, 0.02, 0.05)]
    print(f'{N:6d} | {t:7d} | {w / t:9.1%} | {r0:+11.1%} | {res[0][3]:+13.1%} | ' + ' / '.join(f'{b[0]:,.0f}' for b in res) + f' | {res[1][4]:.0%}')
