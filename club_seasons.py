"""Build one row per club per season from the open Transfermarkt dataset (data_tm/open, free bulk download, 31 leagues 2012-2025):
squad value (players who played for the club that season, valued at the latest valuation before 1 Sep), transfer spend/income
(fees), coaches used, coach changes, final position and points per game. Paper research only.
Usage: python3 club_seasons.py   -> data_tm/club_seasons.csv"""
import os
import numpy as np, pandas as pd
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data_tm', 'open')
rd = lambda f, **k: pd.read_csv(os.path.join(D, f + '.csv.gz'), **k)
comp = rd('competitions'); leagues = set(comp[comp.type == 'domestic_league'].competition_id)
g = rd('games', parse_dates=['date']); g = g[g.competition_id.isin(leagues) & (g.season >= 2012)]
# long table: one row per club per league game
side = []
for h in (True, False):
    a, b = ('home', 'away') if h else ('away', 'home')
    side.append(pd.DataFrame({'club_id': g[f'{a}_club_id'], 'club': g[f'{a}_club_name'], 'lg': g.competition_id, 'season': g.season, 'date': g.date,
                              'gf': g[f'{a}_club_goals'], 'ga': g[f'{b}_club_goals'], 'coach': g[f'{a}_club_manager_name']}))
L = pd.concat(side).dropna(subset=['gf', 'ga']).sort_values('date')
L['pts'] = np.where(L.gf > L.ga, 3, np.where(L.gf == L.ga, 1, 0))
def coach_stats(x):
    seq = x.coach.fillna('?').tolist()
    changes = sum(1 for i in range(1, len(seq)) if seq[i] != seq[i - 1])
    return pd.Series({'games': len(x), 'ppg': x.pts.mean(), 'gd': (x.gf - x.ga).sum(), 'coaches': len(set(seq)), 'coach_changes': changes,
                      'main_coach': max(set(seq), key=seq.count), 'club': x.club.iloc[-1]})
CS = L.groupby(['lg', 'season', 'club_id']).apply(coach_stats).reset_index()
CS = CS[CS.games >= 15]
CS['pos'] = CS.sort_values(['ppg', 'gd'], ascending=False).groupby(['lg', 'season']).cumcount() + 1
CS['nteams'] = CS.groupby(['lg', 'season']).club_id.transform('size')
# coach continuity: same main coach as last season? seasons in a row with the same main coach
CS = CS.sort_values(['club_id', 'season'])
CS['same_coach_as_last'] = CS.groupby('club_id').main_coach.shift(1) == CS.main_coach
run = []
for cid, x in CS.groupby('club_id', sort=False):
    r, prev = 0, None
    for c in x.main_coach:
        r = r + 1 if c == prev else 1; prev = c; run.append(r)
CS['coach_tenure_seasons'] = run
# squad value from player valuations of players who appeared in league games
ap = rd('appearances', usecols=['player_id', 'game_id', 'player_club_id', 'competition_id'])
ap = ap[ap.competition_id.isin(leagues)].merge(g[['game_id', 'season']], on='game_id')
pl = ap.groupby(['player_club_id', 'season']).player_id.unique().reset_index()
pv = rd('player_valuations', parse_dates=['date']).sort_values('date')
vals = []
for S, x in pl.groupby('season'):
    cut = pd.Timestamp(f'{S}-09-01')
    last = pv[pv.date <= cut].groupby('player_id').market_value_in_eur.last()
    for r in x.itertuples():
        vals.append((r.player_club_id, S, float(last.reindex(r.player_id).fillna(0).sum()) / 1e6))
V = pd.DataFrame(vals, columns=['club_id', 'season', 'squad_value_m'])
CS = CS.merge(V, on=['club_id', 'season'], how='left')
# transfers: fees in/out by season (transfer_season like '23/24')
t = rd('transfers')
t['season'] = 2000 + pd.to_numeric(t.transfer_season.str[:2], errors='coerce')
t['fee_m'] = pd.to_numeric(t.transfer_fee, errors='coerce').fillna(0) / 1e6
spent = t.groupby(['to_club_id', 'season']).fee_m.sum().rename('spent_m'); recv = t.groupby(['from_club_id', 'season']).fee_m.sum().rename('received_m')
CS = CS.merge(spent, left_on=['club_id', 'season'], right_index=True, how='left').merge(recv, left_on=['club_id', 'season'], right_index=True, how='left')
CS[['spent_m', 'received_m']] = CS[['spent_m', 'received_m']].fillna(0)
CS['net_spend_m'] = CS.spent_m - CS.received_m
CS.to_csv(os.path.join(os.path.dirname(D), 'club_seasons.csv'), index=False)
print(f'{len(CS):,} club-seasons, {CS.lg.nunique()} leagues, {CS.season.min()}-{CS.season.max()}')
print(CS[(CS.club.str.contains('Bayern|Manchester United', regex=True)) & (CS.season >= 2019)][['club', 'season', 'pos', 'ppg', 'main_coach', 'coaches', 'coach_tenure_seasons', 'squad_value_m', 'net_spend_m']].round(1).to_string(index=False))
