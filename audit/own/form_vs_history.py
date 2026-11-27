"""Research (Bayo, 13 Nov 2026): 'history misleads when money, recruitment and management change; use actual form.'
For every team before every game (no look-ahead): how much it BEAT ITS OWN ODDS over its last N games (N = 5, 10, 20, 38)
and over the last 3 seasons (history). Then: do teams in hot form keep beating the price next game? Paper research only.
Usage: python3 form_vs_history.py"""
import numpy as np, pandas as pd
T = pd.read_pickle('/tmp/team_long.pkl').sort_values(['team', 'date']).reset_index(drop=True)
T['won'] = (T.gf > T.ga).astype(float)
T['over'] = ((T.gf + T.ga) > 2.5).astype(float)
T['res_win'] = T.won - T.p_win                     # beat the win price?
T['res_over'] = np.where(T.p_over.notna(), T.over - T.p_over, np.nan)
g = T.groupby('team')
for N in (5, 10, 20, 38):
    T[f'fw{N}'] = g.res_win.transform(lambda s: s.shift(1).rolling(N, min_periods=N).mean())
    T[f'fo{N}'] = g.res_over.transform(lambda s: s.shift(1).rolling(N, min_periods=max(3, N // 2)).mean())
T['fw114'] = g.res_win.transform(lambda s: s.shift(1).rolling(114, min_periods=60).mean())     # ~3 seasons = 'history'
T['fo114'] = g.res_over.transform(lambda s: s.shift(1).rolling(114, min_periods=40).mean())
T['half'] = np.where(T.season < 2020, '2012-20', '2020-26')

def table(market, rcol, prefix, subset, label):
    print(f'\n=== {label}: next-game ROI by the team\'s recent "beat the price" form (quintiles; Q5 = hottest) ===')
    print(f"{'window':16s} " + ' '.join(f'{q:>14s}' for q in ['Q1 cold', 'Q2', 'Q3', 'Q4', 'Q5 hot']) + '   hot-cold (early / late)')
    for N, nm in ((5, 'last 5'), (10, 'last 10'), (20, 'last 20'), (38, 'last 38 (season)'), (114, '3 seasons')):
        d = subset.dropna(subset=[f'{prefix}{N}', rcol])
        d = d.assign(q=pd.qcut(d[f'{prefix}{N}'], 5, labels=False, duplicates='drop'))
        r = d.groupby('q')[rcol].mean()
        sp = {h: (lambda x: x[x.q == x.q.max()][rcol].mean() - x[x.q == 0][rcol].mean())(d[d.half == h]) for h in ('2012-20', '2020-26')}
        print(f"{nm:16s} " + ' '.join(f'{v:+14.1%}' for v in r.values) + f"   {sp['2012-20']:+.1%} / {sp['2020-26']:+.1%}")

table('win', 'r_win', 'fw', T, 'BACK THE TEAM TO WIN (all games)')
table('win', 'r_win', 'fw', T[T.cls == 'v small'], 'BACK THE TEAM TO WIN v SMALL TEAMS')
table('over', 'r_over', 'fo', T[T.p_over.notna()], 'OVER 2.5 in the team\'s games (all)')
table('over', 'r_over', 'fo', T[T.p_over.notna() & (T.cls == 'v small')], 'OVER 2.5 when the team plays a SMALL team')
T.to_pickle('/tmp/team_form.pkl')
