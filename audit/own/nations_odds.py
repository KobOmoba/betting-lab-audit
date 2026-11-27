"""National teams v the odds (Bayo, 13 Nov: 'add odds'). BetExplorer average 1X2 odds (data_bx/intl.csv) matched to
international results (venue, competition) and our Elo (nations.py). Paper research only. Usage: python3 nations_odds.py"""
import os, re, unicodedata
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
b = pd.read_csv(os.path.join(HERE, 'data_bx', 'intl.csv'))
for c in ['hg', 'ag', 'odd_1', 'odd_x', 'odd_2']:
    b[c] = pd.to_numeric(b[c], errors='coerce')
b = b.dropna(subset=['hg', 'ag', 'odd_1', 'odd_x', 'odd_2'])
b['year'] = b.comp.str.extract(r'(\d{4})').astype(int)
b['friendly'] = b.comp.str.startswith('friendly')
nk = lambda s: re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', str(s)).encode('ascii', 'ignore').decode().lower()).replace('andherzegovina', '').replace('republic', '')
# Elo + venue from the results file (re-run nations.py logic quickly)
import nations as N    # builds d with elo_h / elo_a and neutral
d = N.d.copy(); d['year'] = d.date.dt.year
d['k'] = d.home_team.map(nk) + '|' + d.away_team.map(nk) + '|' + d.home_score.astype(int).astype(str) + '-' + d.away_score.astype(int).astype(str)
b['k'] = b.home.map(nk) + '|' + b.away.map(nk) + '|' + b.hg.astype(int).astype(str) + '-' + b.ag.astype(int).astype(str)
m = b.merge(d[['k', 'year', 'neutral', 'elo_h', 'elo_a']], on=['k', 'year'], how='left').drop_duplicates(subset=['comp', 'k'])
print(f'{len(b):,} international games with odds; matched to Elo/venue: {m.elo_h.notna().sum():,}')
s = 1 / m.odd_1 + 1 / m.odd_x + 1 / m.odd_2
m['f1'], m['fx'], m['f2'] = (1 / m.odd_1) / s, (1 / m.odd_x) / s, (1 / m.odd_2) / s
fav_home = m.f1 >= m.f2
m['fav_odds'] = np.where(fav_home, m.odd_1, m.odd_2); m['fav_p'] = np.where(fav_home, m.f1, m.f2)
m['fav_won'] = np.where(fav_home, m.hg > m.ag, m.ag > m.hg); m['dog_odds'] = np.where(fav_home, m.odd_2, m.odd_1)
m['dog_won'] = np.where(fav_home, m.ag > m.hg, m.hg > m.ag); m['draw'] = m.hg == m.ag
m['r_fav'] = m.fav_won * m.fav_odds - 1; m['r_dog'] = m.dog_won * m.dog_odds - 1; m['r_draw'] = m.draw * m.odd_x - 1
m['r_home'] = (m.hg > m.ag) * m.odd_1 - 1
m['favb'] = pd.cut(m.fav_p, [0, .5, .65, .8, 1.01], labels=['fav <50%', 'fav 50-65%', 'fav 65-80%', 'fav 80%+'], right=False)
L = []
def row(nm, x):
    if len(x) >= 60:
        L.append(f'| {nm} | {len(x):,} | {x.fav_won.mean():.0%} v {x.fav_p.mean():.0%} | {x.r_fav.mean():+.1%} | {x.draw.mean():.0%} v {x.fx.mean():.0%} | {x.r_draw.mean():+.1%} | {x.r_dog.mean():+.1%} |')
L += ['| Group | Games | Favourite won v priced | Back favourite | Draws v priced | Back draw | Back underdog |', '|---|---|---|---|---|---|---|']
row('ALL internationals', m); row('Friendlies', m[m.friendly]); row('Competitive', m[~m.friendly])
for fb, x in m.groupby('favb', observed=True):
    row(f'{fb} (all)', x)
for fb, x in m[m.friendly].groupby('favb', observed=True):
    row(f'{fb} (friendlies)', x)
row('Home side, not neutral (back home win col = favourite col only)', m[m.neutral == False])
row('Neutral venue', m[m.neutral == True])
# Elo v market: where our Elo rates the favourite clearly higher/lower than the market does
e = m.dropna(subset=['elo_h']).copy()
dr = e.elo_h - e.elo_a + np.where(e.neutral, 0, 100)
e['elo_home_exp'] = 1 / (10 ** (-dr / 400) + 1)
e['mkt_home_exp'] = e.f1 + 0.5 * e.fx
e['diff'] = e.elo_home_exp - e.mkt_home_exp
L += ['', '**Our Elo v the market** (Elo expected score minus market expected score for the HOME side):', '',
      '| Elo says home is… | Games | Home won | Back home | Back away |', '|---|---|---|---|---|']
for lo, hi, nm in ((-1, -.08, 'much weaker than priced'), (-.08, -.03, 'a bit weaker'), (-.03, .03, 'same'), (.03, .08, 'a bit stronger'), (.08, 1, 'much stronger than priced')):
    x = e[(e['diff'] >= lo) & (e['diff'] < hi)]
    if len(x) >= 40:
        L.append(f'| {nm} | {len(x):,} | {(x.hg > x.ag).mean():.0%} | {x.r_home.mean():+.1%} | {((x.ag > x.hg) * x.odd_2 - 1).mean():+.1%} |')
# consistent nations (NATIONS_CONSISTENT top lists) backed to win
C = pd.read_csv(os.path.join(HERE, 'data', 'nations_consistent.csv'))
top_win = set(C.sort_values('win %', ascending=False).head(15).nation.map(nk))
t = []
for h in (True, False):
    x = m[(m.home if h else m.away).map(nk).isin(top_win)]
    t.append(pd.DataFrame({'won': (x.hg > x.ag) if h else (x.ag > x.hg), 'odds': x.odd_1 if h else x.odd_2, 'p': x.f1 if h else x.f2, 'friendly': x.friendly}))
t = pd.concat(t); t['r'] = t.won * t.odds - 1
L += ['', f'**Top-15 consistent winning nations (2023–25 list), backed to win in every priced game:** {len(t)} games, won {t.won.mean():.0%} v priced {t.p.mean():.0%}, ROI {t.r.mean():+.1%} (friendlies {t[t.friendly].r.mean():+.1%}, competitive {t[~t.friendly].r.mean():+.1%}). Note: the list was made from 2023–25 results, which overlap these games (hindsight).']
txt = '\n'.join(L); print(txt)
open(os.path.join(HERE, 'NATIONS_CONSISTENT.md'), 'a').write('\n## 7. Add odds (BetExplorer average 1X2, 2019–2025), `nations_odds.py`\n\n' + txt + '\n')
