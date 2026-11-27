"""Research (Bayo, 13 Nov 2026): money + management -> winning. Uses data_tm/club_seasons.csv (club_seasons.py). Paper research only.
Q4 (independent proof): every test predicts the NEXT season (out-of-sample), or compares like with like.
Usage: python3 management_test.py"""
import numpy as np, pandas as pd
C = pd.read_csv('data_tm/club_seasons.csv')
C = C[(C.season <= 2024) & (C.squad_value_m > 0)]                 # 2025/26 unfinished
C['share'] = C.squad_value_m / C.groupby(['lg', 'season']).squad_value_m.transform('mean')
C['lv'] = np.log(C.share)
fit = C.groupby('lg').apply(lambda g: pd.Series(np.polyfit(g.lv, g.ppg, 1), index=['b', 'a']))
C = C.merge(fit, left_on='lg', right_index=True)
C['exp_ppg'] = C.a + C.b * C.lv; C['over'] = C.ppg - C.exp_ppg
rk = lambda a, b: a.rank().corr(b.rank())
print('1) MONEY -> FINAL POSITION, 31 leagues 2012-2024 (1 = money decides everything)')
r = C.groupby('lg').apply(lambda g: pd.Series({'seasons': g.season.nunique(), 'money~table': g.groupby('season').apply(lambda d: rk(-d.squad_value_m, d.pos)).mean(),
                                                'richest won title': (g[g.groupby('season').squad_value_m.rank(ascending=False) == 1].pos == 1).mean()}))
print(r.sort_values('money~table', ascending=False).round(2).to_string())
C = C.sort_values(['club_id', 'season'])
nx = C.groupby('club_id')
C['next_over'] = nx.over.shift(-1); C['next_season'] = nx.season.shift(-1)
P = C[C.next_season == C.season + 1]
print(f'\n2) Does winning above your money REPEAT next season? correlation {P.over.corr(P.next_over):+.2f} ({len(P):,} club-seasons)')
for nm, col, bins in (('coach changes this season', 'coach_changes', [-1, 0, 1, 2, 99]),
                      ('main coach tenure (seasons in a row)', 'coach_tenure_seasons', [0, 1, 2, 3, 99]),
                      ('net transfer spend v league average (EUR m)', 'net_rel', None)):
    if col == 'net_rel':
        P = P.assign(net_rel=P.net_spend_m - P.groupby(['lg', 'season']).net_spend_m.transform('mean'))
        P['b'] = pd.qcut(P.net_rel, 5, labels=['sold most', 'Q2', 'Q3', 'Q4', 'bought most'])
    else:
        P['b'] = pd.cut(P[col], bins)
    t = P.groupby('b', observed=True).agg(n=('over', 'size'), this_season=('over', 'mean'), NEXT_season=('next_over', 'mean'))
    print(f'\n3) {nm} -> points per game above money expectation (this season / NEXT season)')
    print(t.round(3).to_string())
# new-coach bounce: mid-season change v similar slumping clubs that kept their coach (same league, same point of season)
import os
g = pd.read_csv('data_tm/open/games.csv.gz', parse_dates=['date'])
comp = pd.read_csv('data_tm/open/competitions.csv.gz'); lgs = set(comp[comp.type == 'domestic_league'].competition_id)
g = g[g.competition_id.isin(lgs) & g.season.between(2012, 2024)]
rows = []
for h in (True, False):
    a, b = ('home', 'away') if h else ('away', 'home')
    rows.append(pd.DataFrame({'club_id': g[f'{a}_club_id'], 'lg': g.competition_id, 'season': g.season, 'date': g.date, 'coach': g[f'{a}_club_manager_name'],
                              'pts': np.select([g[f'{a}_club_goals'] > g[f'{b}_club_goals'], g[f'{a}_club_goals'] == g[f'{b}_club_goals']], [3, 1], 0)}))
L = pd.concat(rows).dropna(subset=['coach']).sort_values(['club_id', 'date'])
L['n'] = L.groupby(['club_id', 'season']).cumcount()
L['prev_coach'] = L.groupby(['club_id', 'season']).coach.shift(1)
ch = L[(L.prev_coach.notna()) & (L.coach != L.prev_coach) & L.n.between(8, 30)]
res = []
for r in ch.itertuples():
    s = L[(L.club_id == r.club_id) & (L.season == r.season)]
    before = s[s.n.between(r.n - 8, r.n - 1)].pts.mean(); after = s[s.n.between(r.n, r.n + 9)].pts.mean()
    res.append((r.lg, r.season, r.n, before, after))
R = pd.DataFrame(res, columns=['lg', 'season', 'n', 'before', 'after']).dropna()
# control: clubs with the same bad 8-game run at the same point who did NOT change coach
L['last8'] = L.groupby(['club_id', 'season']).pts.transform(lambda s: s.shift(1).rolling(8).mean())
L['next10'] = L.groupby(['club_id', 'season']).pts.transform(lambda s: s[::-1].rolling(10, min_periods=10).mean()[::-1])
L['changed'] = L.prev_coach.notna() & (L.coach != L.prev_coach)
ctrl = L[~L.changed & L.n.between(8, 30) & L.last8.notna() & L.next10.notna()]
cmp = []
for lo, hi in ((0, .6), (.6, 1.0), (1.0, 1.4)):
    a = R[(R.before >= lo) & (R.before < hi)]; c = ctrl[(ctrl.last8 >= lo) & (ctrl.last8 < hi)]
    cmp.append((f'{lo}-{hi} ppg in last 8', len(a), a.before.mean(), a.after.mean(), len(c), c.last8.mean(), c.next10.mean()))
print('\n4) NEW-COACH BOUNCE: next 10 games after a mid-season change v clubs with the SAME bad run who kept their coach')
print(pd.DataFrame(cmp, columns=['slump', 'changes', 'ppg before', 'ppg after', 'kept coach (n)', 'their ppg before', 'their ppg next 10']).round(2).to_string(index=False))
C.to_csv('data_tm/club_seasons_scored.csv', index=False)
