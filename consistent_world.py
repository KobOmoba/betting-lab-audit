"""Find consistent clubs WORLDWIDE (Bayo, 13 Nov 2026: 'find them yourself, higher or lower leagues; winning, scoring,
conceding, corners'). Paper research only. Free data: matches.db (football-data, 38 leagues incl. corners for 22) +
open Transfermarkt games (Saudi, Korea, Croatia, Serbia, Czechia, Ukraine, Australia).
Consistency score = the club's WORST season of its last 3 completed seasons (it must be good every year, not once).
Q4 proof: does a trait in one season predict the next season? (persistence across ALL clubs and seasons)
Usage: python3 consistent_world.py   -> CONSISTENT_CLUBS.md, data/consistent_clubs.csv"""
import os, sqlite3
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
m = pd.read_sql('select league, season, date, home, away, hg, ag, hc, ac from matches where hg is not null', sqlite3.connect(os.path.join(HERE, 'data', 'matches.db')))
m['s'] = pd.to_numeric(m.season.astype(str).str[:4], errors='coerce')
g = pd.read_csv(os.path.join(HERE, 'data_tm', 'open', 'games.csv.gz'))
NAMES = {'SA1': 'Saudi Pro League', 'RSK1': 'Korea K League 1', 'KR1': 'Croatia HNL', 'SER1': 'Serbia SuperLiga', 'TS1': 'Czechia First League',
         'UKR1': 'Ukraine Premier League', 'AUS1': 'Australia A-League'}
g = g[g.competition_id.isin(NAMES)]
m = pd.concat([m, pd.DataFrame({'league': g.competition_id.map(NAMES), 's': g.season, 'date': g.date, 'home': g.home_club_name, 'away': g.away_club_name,
                                'hg': g.home_club_goals, 'ag': g.away_club_goals, 'hc': np.nan, 'ac': np.nan})], ignore_index=True).dropna(subset=['s', 'hg', 'ag'])
rows = []
for h in (True, False):
    t, gf, ga, cf, ca = ('home', 'hg', 'ag', 'hc', 'ac') if h else ('away', 'ag', 'hg', 'ac', 'hc')
    rows.append(pd.DataFrame({'league': m.league, 's': m.s, 'team': m[t], 'gf': m[gf], 'ga': m[ga], 'cf': m[cf], 'ca': m[ca]}))
L = pd.concat(rows, ignore_index=True)
for c in ('gf', 'ga', 'cf', 'ca'):
    L[c] = pd.to_numeric(L[c], errors='coerce')
L = L.dropna(subset=['gf', 'ga'])
TR = {'win %': lambda d: d.gf > d.ga, 'unbeaten %': lambda d: d.gf >= d.ga, 'scored %': lambda d: d.gf >= 1, 'scored 2+ %': lambda d: d.gf >= 2,
      'clean sheet %': lambda d: d.ga == 0, 'conceded 0-1 %': lambda d: d.ga <= 1, 'over 2.5 %': lambda d: d.gf + d.ga > 2.5,
      'under 2.5 %': lambda d: d.gf + d.ga < 2.5, 'BTTS %': lambda d: (d.gf > 0) & (d.ga > 0), 'conceded 1+ %': lambda d: d.ga >= 1,
      'corners won 5+ %': lambda d: d.cf >= 5, 'corners conceded 0-3 %': lambda d: d.ca <= 3}
for k, f in TR.items():
    L[k] = np.where((('corner' in k) & L.cf.isna()), np.nan, f(L).astype(float))
S = L.groupby(['league', 's', 'team']).agg(games=('gf', 'size'), **{k: (k, 'mean') for k in TR}).reset_index()
full = S.groupby(['league', 's']).games.transform('max')
S = S[(S.games >= 0.75 * full) & (S.games >= 10)]
# completed seasons only: drop each league's newest season if it is clearly unfinished
last = S.groupby('league').s.transform('max')
S = S[~((S.s == last) & (S.groupby(['league', 's']).games.transform('max') < 0.8 * S.groupby('league').games.transform('max')))]
# Q4 persistence
S = S.sort_values(['league', 'team', 's'])
print('PERSISTENCE (does this season predict next season? correlation across all clubs; top 10% last season -> next season v league avg)')
pers = []
for k in TR:
    d = S[['league', 'team', 's', k]].dropna()
    d['next'] = d.groupby(['league', 'team'])[k].shift(-1); d['ns'] = d.groupby(['league', 'team']).s.shift(-1)
    d = d[d.ns == d.s + 1]
    if len(d) < 300:
        continue
    lg_avg = S.groupby(['league', 's'])[k].mean().rename('lgavg')
    d = d.merge(lg_avg, left_on=['league', 'ns'], right_index=True)
    top = d[d[k] >= d[k].quantile(0.9)]
    pers.append((k, len(d), d[k].corr(d.next), top[k].mean(), top.next.mean(), top.lgavg.mean()))
P = pd.DataFrame(pers, columns=['trait', 'pairs', 'season-to-season r', 'top10% this season', 'same clubs NEXT season', 'league avg'])
print(P.round(2).to_string(index=False))
# current consistency: last 3 completed seasons per league
S['rk'] = S.groupby('league').s.rank(method='dense', ascending=False)
R3 = S[S.rk <= 3]
C = R3.groupby(['league', 'team']).agg(n=('s', 'size'), **{k: (k, 'min') for k in TR}).reset_index()
C = C[C.n == 3]
C.to_csv(os.path.join(HERE, 'data', 'consistent_clubs.csv'), index=False)
out = ['# CONSISTENT_CLUBS.md: consistent clubs worldwide, found by data (13 Nov 2026)', '',
       "Bayo: 'find them yourself; higher or lower leagues; winning, scoring, conceding, corners.' Built by `consistent_world.py`.",
       f'{C.team.nunique():,} clubs in {C.league.nunique()} leagues with 3 complete recent seasons. **Score = the club\'s WORST of its last 3 seasons** (good every year, not once).', '',
       '## Q4: is the trait real? (does one season predict the next, all clubs, all seasons)', '',
       '| Trait | Pairs | Season-to-season correlation | Top 10% this season | Same clubs NEXT season | League average |', '|---|---|---|---|---|---|']
out += [f'| {r.trait} | {r.pairs:,} | {r[2]:+.2f} | {r[3]:.0%} | {r[4]:.0%} | {r[5]:.0%} |' for r in P.itertuples(index=False)]
out += ['', 'Read it: a trait is real when the same clubs stay well above the league average next season.', '']
for k in TR:
    top = C.dropna(subset=[k]).sort_values(k, ascending=False).head(15)
    out += [f'## {k} (worst of last 3 seasons)', '', '| Club | League | Worst season |', '|---|---|---|']
    out += [f'| {r.team} | {r.league} | {getattr(r, "_" + str(list(C.columns).index(k) + 1)) if False else r[list(C.columns).index(k) + 1]:.0%} |' for r in top.itertuples()]
    out += ['']
open(os.path.join(HERE, 'CONSISTENT_CLUBS.md'), 'w').write('\n'.join(out) + '\n')
for k in ['win %', 'scored 2+ %', 'clean sheet %', 'BTTS %', 'under 2.5 %', 'corners won 5+ %']:
    print(f'\nTOP 8 {k} (worst of last 3 seasons):')
    print(C.dropna(subset=[k]).sort_values(k, ascending=False).head(8)[['team', 'league', k]].round(2).to_string(index=False))
