"""National teams (Bayo, 13 Nov 2026): consistency worldwide, found by data. Free data: international results 1872-2026 (data_intl).
Elo rating for every nation (computed here, World Football Elo style) so each game is judged against who they played.
Traits per nation per year; consistency = WORST of the last 3 full years (2023-2025, 5+ games a year).
Q4: does a trait in one year predict the next? Q5: friendlies v competitive games behave differently. Paper research only.
Usage: python3 nations.py -> NATIONS_CONSISTENT.md"""
import os
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
d = pd.read_csv(os.path.join(HERE, 'data_intl', 'Intl_men.csv'), parse_dates=['date']).dropna(subset=['home_score', 'away_score']).sort_values('date')
d['neutral'] = d.neutral.astype(str).str.upper().eq('TRUE')
K = lambda t: 20 if t == 'Friendly' else 60 if t == 'FIFA World Cup' else 50 if any(x in t for x in ('Euro', 'Copa Am', 'African Cup of Nations', 'Asian Cup', 'Gold Cup')) and 'qualification' not in t else 40
elo = {}; pre_h, pre_a = [], []
for r in d.itertuples():
    a, b = elo.get(r.home_team, 1500.0), elo.get(r.away_team, 1500.0)
    pre_h.append(a); pre_a.append(b)
    dr = a - b + (0 if r.neutral else 100)
    we = 1 / (10 ** (-dr / 400) + 1)
    w = 1.0 if r.home_score > r.away_score else 0.5 if r.home_score == r.away_score else 0.0
    gd = abs(r.home_score - r.away_score); g = 1 if gd <= 1 else 1.5 if gd == 2 else (11 + gd) / 8
    ch = K(r.tournament) * g * (w - we)
    elo[r.home_team] = a + ch; elo[r.away_team] = b - ch
d['elo_h'], d['elo_a'] = pre_h, pre_a
rows = []
for h in (True, False):
    t, o, gf, ga, et, eo = ('home_team', 'away_team', 'home_score', 'away_score', 'elo_h', 'elo_a') if h else ('away_team', 'home_team', 'away_score', 'home_score', 'elo_a', 'elo_h')
    rows.append(pd.DataFrame({'nation': d[t], 'opp': d[o], 'date': d.date, 'year': d.date.dt.year, 'gf': d[gf], 'ga': d[ga], 'friendly': d.tournament.eq('Friendly'),
                              'venue': np.where(d.neutral, 'neutral', 'home' if h else 'away'), 'gap': d[et] - d[eo]}))
L = pd.concat(rows, ignore_index=True)
L['cls'] = pd.cut(L.gap, [-9999, -100, 100, 9999], labels=['v stronger', 'v similar', 'v weaker'])
TR = {'win %': L.gf > L.ga, 'unbeaten %': L.gf >= L.ga, 'scored %': L.gf >= 1, 'scored 2+ %': L.gf >= 2, 'clean sheet %': L.ga == 0,
      'under 2.5 %': L.gf + L.ga < 2.5, 'over 2.5 %': L.gf + L.ga > 2.5, 'BTTS %': (L.gf > 0) & (L.ga > 0), 'draw %': L.gf == L.ga}
for k, v in TR.items():
    L[k] = v.astype(float)
M = L[L.year >= 2000]
out = ['# NATIONS_CONSISTENT.md: national teams, consistency found by data (13 Nov 2026)', '',
       f'{len(d):,} men\'s internationals 1872–2026; analysis on {M.nation.nunique()} nations since 2000. Elo strength computed from all results. `nations.py`.', '']
# Q5: friendlies v competitive
out += ['## 1. Friendlies v competitive games (since 2000)', '', '| | Games | Favourite (Elo +100) wins | Draws | Goals/game | Under 2.5 |', '|---|---|---|---|---|---|']
for nm, x in (('Competitive', M[~M.friendly]), ('Friendly', M[M.friendly])):
    fav = x[x.cls == 'v weaker']
    out.append(f"| {nm} | {len(x) // 2:,} | {fav['win %'].mean():.0%} | {x['draw %'].mean():.0%} | {(x.gf + x.ga).mean():.2f} | {x['under 2.5 %'].mean():.0%} |")
out += ['', '## 2. Home advantage by venue (competitive, since 2000)', '', '| Venue | Win % v similar-strength opponent |', '|---|---|']
for v in ('home', 'neutral', 'away'):
    x = M[(~M.friendly) & (M.venue == v) & (M.cls == 'v similar')]
    out.append(f"| {v} | {x['win %'].mean():.0%} ({len(x):,} games) |")
# yearly traits, persistence
Y = M.groupby(['nation', 'year']).agg(games=('gf', 'size'), **{k: (k, 'mean') for k in TR}).reset_index()
Y = Y[Y.games >= 5].sort_values(['nation', 'year'])
out += ['', '## 3. Q4: is the trait real? (one year predicts the next, all nations since 2000)', '', '| Trait | Year-to-year correlation | Top 10% this year | Same nations next year | Average |', '|---|---|---|---|---|']
for k in TR:
    x = Y[['nation', 'year', k]].copy(); x['nx'] = x.groupby('nation')[k].shift(-1); x['ny'] = x.groupby('nation').year.shift(-1)
    x = x[x.ny == x.year + 1]; top = x[x[k] >= x[k].quantile(.9)]
    out.append(f'| {k} | {x[k].corr(x.nx):+.2f} | {top[k].mean():.0%} | {top.nx.mean():.0%} | {x[k].mean():.0%} |')
R = Y[Y.year.between(2023, 2025)].groupby('nation').agg(n=('year', 'size'), **{k: (k, 'min') for k in TR}).reset_index()
R = R[R.n == 3]
cur = pd.Series(elo).rename('elo')
R = R.merge(cur, left_on='nation', right_index=True)
out += ['', f'## 4. Most consistent nations, worst of 2023, 2024, 2025 ({len(R)} nations with 5+ games each year)', '']
for k in ['win %', 'unbeaten %', 'scored 2+ %', 'clean sheet %', 'under 2.5 %', 'over 2.5 %', 'draw %']:
    top = R.sort_values(k, ascending=False).head(12)
    out += [f'**{k}:** ' + ' · '.join(f'{r.nation} {getattr(r, "_" + str(list(R.columns).index(k) + 1)) if False else r[k]:.0%}' for _, r in top.iterrows()), '']
out += ['## 5. Strongest nations now (Elo, computed from results)', '', ' · '.join(f'{i + 1}. {n} {int(v)}' for i, (n, v) in enumerate(cur.sort_values(ascending=False).head(20).items())), '']
open(os.path.join(HERE, 'NATIONS_CONSISTENT.md'), 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
R.to_csv(os.path.join(HERE, 'data', 'nations_consistent.csv'), index=False)
