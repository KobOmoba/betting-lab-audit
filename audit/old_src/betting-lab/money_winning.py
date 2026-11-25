"""Research (Bayo, 13 Nov 2026): does money (squad market value, Transfermarkt) explain WINNING? Who wins more or less than
their money says (recruitment + management)? Paper research only. Usage: python3 money_winning.py"""
import re, unicodedata
import numpy as np, pandas as pd
import settle_mood as S

def norm(s):
    s = unicodedata.normalize('NFKD', str(s)).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\b(fc|afc|cf|sc|ac|ssc|ss|as|us|calcio|club|de|cd|ud|sd|rcd|real|sporting)\b', ' ', s)
    for a, b in (('manchester', 'man'), ('nottingham', "nott m"), ('wolverhampton wanderers', 'wolves'), ('tottenham hotspur', 'tottenham'),
                 ('queens park rangers', 'qpr'), ('west bromwich albion', 'west brom'), ('brighton hove albion', 'brighton'),
                 ('sheffield wednesday', 'sheffield weds'), ('athletic bilbao', 'ath bilbao'), ('atletico madrid', 'ath madrid'),
                 ('atletico de madrid', 'ath madrid'), ('united', 'united'), ('utd', 'united')):
        s = s.replace(a, b)
    return ' '.join(s.split())

T = pd.read_pickle('/tmp/team_long.pkl')
T['pts'] = np.where(T.gf > T.ga, 3, np.where(T.gf == T.ga, 1, 0)); T['gd'] = T.gf - T.ga
tab = T.groupby(['lg', 'season', 'team']).agg(p=('pts', 'sum'), gd=('gd', 'sum'), n=('pts', 'size')).reset_index()
tab = tab[tab.n >= 10].sort_values(['lg', 'season', 'p', 'gd'], ascending=[True, True, False, False])
tab['pos'] = tab.groupby(['lg', 'season']).cumcount() + 1
tab['nteams'] = tab.groupby(['lg', 'season']).team.transform('size')
V = pd.read_csv('data_tm/squad_values.csv')
V = V.dropna(subset=['total_value'])
rows = []
for (lg, s), v in V.groupby(['league', 'season']):
    t = tab[(tab.lg == lg) & (tab.season == s)]
    if t.empty or t.n.max() < 20:          # skip unfinished seasons
        continue
    pairs = sorted(((max(S.sim(x, r.club), S.sim(norm(x), norm(r.club))), x, r) for r in v.itertuples() for x in t.team.unique()),
                   key=lambda z: -z[0])
    used_t, used_c = set(), set()
    for sc, x, r in pairs:                       # one-to-one: best pairs first
        if sc < 0.55 or x in used_t or r.club in used_c:
            continue
        used_t.add(x); used_c.add(r.club)
        rows.append(dict(lg=lg, season=s, team=x, tm_club=r.club, value=r.total_value, age=r.avg_age))
M = pd.DataFrame(rows).drop_duplicates(['lg', 'season', 'team']).merge(tab, on=['lg', 'season', 'team'])
M['vrank'] = M.groupby(['lg', 'season']).value.rank(ascending=False, method='first')
M['vshare'] = M.value / M.groupby(['lg', 'season']).value.transform('sum')
M['ppg'] = M.p / M.n
print(f'matched {len(M):,} club-seasons ({M.lg.nunique()} leagues)\n')
print('1) MONEY -> FINAL POSITION (rank correlation, 1 = money decides everything)')
out = []
for lg, g in M.groupby('lg'):
    rc = g.groupby('season').apply(lambda d: d.vrank.corr(d.pos.rank())).mean()
    ch = g[g.pos == 1]
    out.append((lg, g.season.nunique(), rc, (ch.vrank == 1).mean(), (ch.vrank <= 3).mean(), (g[g.vrank == 1].pos <= 3).mean()))
print(pd.DataFrame(out, columns=['league', 'seasons', 'money~position', 'champion = richest', 'champion in top-3 richest', 'richest finishes top-3']).round(2).to_string(index=False))
# expected ppg from money share (log) per league
M['lv'] = np.log(M.vshare * M.nteams)
M['exp_ppg'] = M.groupby('lg', group_keys=False).apply(lambda g: pd.Series(np.polyval(np.polyfit(g.lv, g.ppg, 1), g.lv), index=g.index))
M['over'] = M.ppg - M.exp_ppg
club = M.groupby(['lg', 'team']).agg(seasons=('over', 'size'), over_ppg=('over', 'mean'), value=('value', 'mean'), ppg=('ppg', 'mean')).reset_index()
club = club[club.seasons >= 6]
pd.set_option('display.width', 200)
print('\n2) WIN MORE THAN THEIR MONEY SAYS (good recruitment/management), points per game above expectation, 6+ seasons:')
print(club.sort_values('over_ppg', ascending=False).head(15).round(2).to_string(index=False))
print('\n3) WIN LESS THAN THEIR MONEY SAYS:')
print(club.sort_values('over_ppg').head(12).round(2).to_string(index=False))
# persistence: does over-achievement repeat next season?
M = M.sort_values(['lg', 'team', 'season'])
M['next_over'] = M.groupby(['lg', 'team']).over.shift(-1)
p = M.dropna(subset=['next_over'])
print(f'\n4) Does over/under-achieving REPEAT next season? correlation {p.over.corr(p.next_over):+.2f} over {len(p):,} club-seasons')
M.to_csv('data_tm/money_winning.csv', index=False)
