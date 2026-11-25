import sys, numpy as np, pandas as pd
sys.path.insert(0, 'audit'); sys.path.insert(0, '.')
from analysis_witness import power
from witnesses import wilson
import walkforward as WF
U = pd.read_csv('audit/work/ucl.csv').dropna()
U = U[(U[['odd_1', 'odd_x', 'odd_2']] > 1).all(1)]
m = WF.load(); m = m[m.hg.notna() & (m[['odd_s' if False else 'odds_h', 'odds_d', 'odds_a']] > 1).all(1) & (m.date >= '2016-07-01')]
L = pd.DataFrame(dict(comp='domestic leagues', home=m.home, away=m.away, hg=m.hg, ag=m.ag, odd_1=m.odds_h, odd_x=m.odds_d, odd_2=m.odds_a))
A = pd.concat([U.drop(columns='season'), L])
s = (1 / A[['odd_1', 'odd_x', 'odd_2']]).sum(1); A = A[(s > 1) & (s < 1.2)]
P = power(A[['odd_1', 'odd_x', 'odd_2']].values)
fav_home = P[:, 0] >= P[:, 2]
A['q'] = np.where(fav_home, P[:, 0], P[:, 2]); A['price'] = np.where(fav_home, A.odd_1, A.odd_2)
A['won'] = np.where(fav_home, A.hg > A.ag, A.ag > A.hg)
print('| Competition | Favourite band | Games | Market said | Won | Wilson 95% | Return at market average price |')
print('|---|---|---|---|---|---|---|')
for comp in ('champions-league', 'europa-league', 'domestic leagues'):
    for lo, hi in ((.5, .6), (.6, .7), (.7, .8), (.8, 1.01)):
        x = A[(A.comp == comp) & (A.q >= lo) & (A.q < hi)]
        if len(x) < 20: continue
        w = int(x.won.sum()); a, b = wilson(w, len(x))
        print(f'| {comp} | {lo:.0%}–{min(hi,1):.0%} | {len(x):,} | {x.q.mean():.1%} | {w/len(x):.1%} | {a:.0%}–{b:.0%} | {(x.won*x.price-1).mean():+.1%} |')
    x = A[(A.comp == comp) & (A.q >= .6)]
    print(f'| {comp} | **all 60%+** | {len(x):,} | {x.q.mean():.1%} | {x.won.mean():.1%} | | {(x.won*x.price-1).mean():+.1%} |')
for comp in ('champions-league', 'europa-league', 'domestic leagues'):
    x = A[A.comp == comp]; print(comp, 'average bookmaker margin', f"{((1/x[['odd_1','odd_x','odd_2']]).sum(1)-1).mean():.2%}")
