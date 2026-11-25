"""Head-to-head (Bayo 25 Nov: "These statistics are very important especially Derby team or teams that share either local or National or
international rivalry"). Does the record of previous meetings add anything once form and the market's price are known? League games, walk-forward-free
(simple features known before kick-off). Usage: python3 audit/h2h_test.py -> audit/H2H.md"""
import os, sys
from collections import defaultdict, deque
import numpy as np, pandas as pd
AUD = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AUD)
import walkforward as WF
from analysis_witness import power, features
from witnesses import logreg, wilson, pct

m = WF.load(); m = m[m.hg.notna() & (m[['odds_h', 'odds_d', 'odds_a']] > 1).all(1)].sort_values(['date', 'time'])
s = (1 / m[['odds_h', 'odds_d', 'odds_a']]).sum(1); m = m[(s > 1) & (s < 1.2)]
H = defaultdict(lambda: deque(maxlen=6)); rows = []
for r in m.itertuples():
    k = frozenset((r.home, r.away)); d = H[k]
    if len(d) >= 3:
        hp = [3 if (w == r.home) else 1 if w is None else 0 for w, _ in d]          # home team's points in past meetings (any venue)
        rows.append((r.Index, len(d), np.mean(hp), np.mean([w is None for w, _ in d]), np.mean([g for _, g in d])))
    d.append((r.home if r.hg > r.ag else r.away if r.ag > r.hg else None, r.hg + r.ag))
X = pd.DataFrame(rows, columns=['i', 'n', 'h2h_pts', 'h2h_draw', 'h2h_goals']).set_index('i')
D = m.join(X, how='inner').join(features(m), how='inner'); D = D[D.date >= '2017-07-01']
P = power(D[['odds_h', 'odds_d', 'odds_a']].values); D['mk_h'], D['mk_d'], D['mk_a'] = P[:, 0], P[:, 1], P[:, 2]
lg = lambda p: np.log(np.clip(p, 1e-4, 1 - 1e-4) / (1 - np.clip(p, 1e-4, 1 - 1e-4)))
L = ['# Head-to-head: does the record of past meetings add anything?', '',
     f'_{len(D):,} league games (Jul 2017 – {D.date.max():%b %Y}) where the two teams had met 3+ times before (last 6 meetings, any venue). '
     'Market = average closing 1X2 with the margin removed (power)._', '',
     '| Outcome | Weight of head-to-head next to market + form | Likelihood-ratio (3.8+ = real at 95%) |', '|---|---|---|']
for name, y, mk, h in (('Home win', D.hg > D.ag, 'mk_h', 'h2h_pts'), ('Draw', D.hg == D.ag, 'mk_d', 'h2h_draw'), ('Away win', D.ag > D.hg, 'mk_a', 'h2h_pts')):
    yy = y.values.astype(float)
    base = np.column_stack([lg(D[mk]), D.ppg_d, D.form6_d]); full = np.column_stack([base, D[h]])
    _, _, l0 = logreg(base, yy); w, se, l1 = logreg(full, yy)
    L.append(f'| {name} | {w[-1]:+.3f} (± {se[-1]:.3f}) | {2 * (l1 - l0):.1f} |')
L += ['', '## Same market price, split by head-to-head', '', '| Market says home win | H2H: home side dominant (2+ pts/game) | H2H: even | H2H: home side poor (<1 pt/game) |', '|---|---|---|---|']
for lo, hi in ((.3, .45), (.45, .6), (.6, .75)):
    x = D[(D.mk_h >= lo) & (D.mk_h < hi)]
    cell = lambda z: f"{len(z):,} games · said {pct(z.mk_h.mean())} · won {pct((z.hg > z.ag).mean())}" if len(z) else '–'
    L.append(f'| {pct(lo)}–{pct(hi)} | {cell(x[x.h2h_pts >= 2])} | {cell(x[(x.h2h_pts >= 1) & (x.h2h_pts < 2)])} | {cell(x[x.h2h_pts < 1])} |')
L += ['', '## Goals: do high-scoring past meetings mean more goals now?', '', '| Past meetings averaged | Games | Over 2.5 now |', '|---|---|---|']
for lo, hi in ((0, 2), (2, 3), (3, 4), (4, 99)):
    x = D[(D.h2h_goals >= lo) & (D.h2h_goals < hi)]
    L.append(f'| {lo}–{hi if hi < 99 else "+"} goals | {len(x):,} | {pct((x.hg + x.ag > 2).mean())} |')
open(os.path.join(AUD, 'H2H.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
import specialists as SPx
T = D.join(SPx.team_stats(m), how='inner', rsuffix='_s').join(WF.model(m)[['m_o25']], how='inner')
yy = (T.hg + T.ag > 2).values.astype(float)
base = np.column_stack([lg(T.m_o25), T.hh_o25, T.aa_o25, T.hh_gf + T.aa_ga, T.aa_gf + T.hh_ga])
_, _, l0 = logreg(base, yy); w, se, l1 = logreg(np.column_stack([base, T.h2h_goals]), yy)
L2 = ['', f'- **Past meetings\' goals, once the model and both teams\' own scoring records are known:** weight {w[-1]:+.3f} (± {se[-1]:.3f}), '
      f'likelihood-ratio {2 * (l1 - l0):.1f} ({len(T):,} games).']
open(os.path.join(AUD, 'H2H.md'), 'a').write('\n'.join(L2) + '\n'); print('\n'.join(L2))
