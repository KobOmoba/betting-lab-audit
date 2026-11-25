"""Research (Bayo, 13 Nov 2026): 'small and consistent teams (Porto, Celtic, Galatasaray, PSV, Bodo, Como) are money makers;
consistency is not about money only.' Walk-forward: a club is CONSISTENT in season S if it finished top 3 in at least 2 of the
3 previous seasons (any league in our odds data). Then: does backing it to win in season S pay at average odds?
Splits: all consistent clubs; consistent but NOT the league's dominant giant ('small and consistent'). Paper research only.
Usage: python3 consistent_teams.py"""
import numpy as np, pandas as pd
T = pd.read_pickle('/tmp/team_long.pkl')
T['pts'] = np.where(T.gf > T.ga, 3, np.where(T.gf == T.ga, 1, 0))
tab = T.groupby(['lg', 'season', 'team']).agg(p=('pts', 'mean'), n=('pts', 'size')).reset_index()
tab = tab[tab.n >= 15]
tab['pos'] = tab.groupby(['lg', 'season']).p.rank(ascending=False, method='first')
tab['top3'] = tab.pos <= 3; tab['champ'] = tab.pos == 1
tab = tab.sort_values(['team', 'season'])
g = tab.groupby(['lg', 'team'])
tab['top3_last3'] = g.top3.transform(lambda s: s.shift(1).rolling(3, min_periods=3).sum())
tab['titles_last3'] = g.champ.transform(lambda s: s.shift(1).rolling(3, min_periods=3).sum())
tab['consistent'] = tab.top3_last3 >= 2
tab['giant'] = tab.titles_last3 >= 2            # won 2 of last 3 titles = the league's dominant giant
X = T.merge(tab[['lg', 'season', 'team', 'consistent', 'giant']], on=['lg', 'season', 'team'])
X = X[X.consistent & X.odds.notna() & (X.season >= 2015)]
X['won'] = X.gf > X.ga
def show(d, name):
    print(f'\n=== {name}: {d.team.nunique()} clubs, {len(d):,} games ===')
    print(f'won {d.won.mean():.1%} v priced {d.p_win.mean():.1%} | ROI back-to-win {d.r_win.mean():+.2%} | 2015-19 {d.r_win[d.season < 2020].mean():+.2%} | 2020-26 {d.r_win[d.season >= 2020].mean():+.2%}')
    for c in ('v small', 'v equal', 'v big'):
        s = d[d.cls == c]
        if len(s) > 100:
            print(f'   {c:8s}: {len(s):5d} games, won {s.won.mean():.1%} v priced {s.p_win.mean():.1%}, ROI {s.r_win.mean():+.2%} (2015-19 {s.r_win[s.season < 2020].mean():+.2%} / 2020-26 {s.r_win[s.season >= 2020].mean():+.2%})')
show(X, 'ALL consistent clubs (top 3 in 2 of last 3 seasons)')
show(X[~X.giant], "SMALL & CONSISTENT (consistent, but not winning 2 of the last 3 titles)")
show(X[X.giant], 'GIANTS (2 of last 3 titles)')
per = X[~X.giant].groupby(['lg', 'team']).agg(games=('won', 'size'), won=('won', 'mean'), priced=('p_win', 'mean'), roi=('r_win', 'mean'))
print('\nSmall & consistent clubs with 60+ games (best and worst for backing them):')
per = per[per.games >= 60].sort_values('roi', ascending=False)
print(per.head(15).round(3).to_string()); print('...'); print(per.tail(8).round(3).to_string())
for t in ['Porto', 'Celtic', 'Galatasaray', 'PSV Eindhoven', 'Bodo/Glimt', 'Como']:
    s = T[(T.team == t) & (T.season >= 2015) & T.odds.notna()]
    if len(s):
        print(f'{t:14s} all games 2015-26: {len(s)} games, won {(s.gf > s.ga).mean():.1%} v priced {s.p_win.mean():.1%}, ROI {s.r_win.mean():+.2%}')
