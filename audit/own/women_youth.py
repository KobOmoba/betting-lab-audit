"""Women's + youth football v the odds (Bayo, 13 Nov). BetExplorer average 1X2 odds (data_bx/women_youth.csv) +
women's Elo from data_intl/Intl_women.csv. Paper research only. Usage: python3 women_youth.py -> WOMEN_YOUTH.md"""
import os, re, unicodedata
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
d = pd.read_csv(os.path.join(HERE, 'data_bx', 'women_youth.csv'))
for c in ['hg', 'ag', 'odd_1', 'odd_x', 'odd_2']:
    d[c] = pd.to_numeric(d[c], errors='coerce')
d = d.dropna(subset=['hg', 'ag', 'odd_1', 'odd_x', 'odd_2']); d = d[(d.odd_1 > 1) & (d.odd_x > 1) & (d.odd_2 > 1)]
s = 1 / d.odd_1 + 1 / d.odd_x + 1 / d.odd_2
d['f1'], d['fx'], d['f2'] = (1 / d.odd_1) / s, (1 / d.odd_x) / s, (1 / d.odd_2) / s
fh = d.f1 >= d.f2
d['fav_p'] = np.where(fh, d.f1, d.f2); d['fav_o'] = np.where(fh, d.odd_1, d.odd_2)
d['fav_w'] = np.where(fh, d.hg > d.ag, d.ag > d.hg); d['dog_o'] = np.where(fh, d.odd_2, d.odd_1); d['dog_w'] = np.where(fh, d.ag > d.hg, d.hg > d.ag)
d['draw'] = d.hg == d.ag; d['gap'] = (d.f1 - d.f2).abs()
d['r_fav'] = d.fav_w * d.fav_o - 1; d['r_dog'] = d.dog_w * d.dog_o - 1; d['r_draw'] = d.draw * d.odd_x - 1
d['goals'] = d.hg + d.ag
L = ['# WOMEN_YOUTH.md: women\'s and youth football v the odds (13 Nov 2026)', '',
     f'{len(d):,} games with BetExplorer average odds (recent seasons). Built by `women_youth.py` (data: `bx_women_youth.py`).', '',
     '| Group | Games | Goals/game | Favourite won v priced | Back favourite | Back fav ≥70% | Draws v priced | Back draw | Back draw, even games | Back underdog |',
     '|---|---|---|---|---|---|---|---|---|---|']
def row(nm, x):
    if len(x) < 60:
        return
    big = x[x.fav_p >= .7]; ev = x[x.gap < .35]
    L.append(f'| {nm} | {len(x):,} | {x.goals.mean():.2f} | {x.fav_w.mean():.0%} v {x.fav_p.mean():.0%} | {x.r_fav.mean():+.1%} | '
             f'{big.r_fav.mean():+.1%} ({len(big)}) | {x.draw.mean():.0%} v {x.fx.mean():.0%} | {x.r_draw.mean():+.1%} | {ev.r_draw.mean():+.1%} ({len(ev)}) | {x.r_dog.mean():+.1%} |')
for cat in ('women_league', 'women_intl', 'youth_intl', 'youth_league'):
    row(f'**{cat.replace("_", " ").upper()}**', d[d.category == cat])
L.append('| | | | | | | | | | |')
for (cat, reg), x in d[d.category.isin(['women_league', 'youth_league'])].groupby(['category', 'region']):
    row(f'{"W" if cat.startswith("women") else "Y"} · {reg}', x)
# women's Elo v market (internationals)
w = pd.read_csv(os.path.join(HERE, 'data_intl', 'Intl_women.csv')).dropna(subset=['home_score', 'away_score']).sort_values('date')
nk = lambda s: re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', str(s)).encode('ascii', 'ignore').decode().lower()).replace('women', '').replace('w', '') if False else re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', re.sub(r'\b(W|Women)\b', '', str(s))).encode('ascii', 'ignore').decode().lower())
elo, pre = {}, {}
for r in w.itertuples():
    a, b = elo.get(r.home_team, 1500.0), elo.get(r.away_team, 1500.0)
    nt = str(r.neutral).upper() == 'TRUE'
    we = 1 / (10 ** (-(a - b + (0 if nt else 100)) / 400) + 1)
    res = 1.0 if r.home_score > r.away_score else 0.5 if r.home_score == r.away_score else 0.0
    gd = abs(r.home_score - r.away_score); g = 1 if gd <= 1 else 1.5 if gd == 2 else (11 + gd) / 8
    k = 20 if r.tournament == 'Friendly' else 40
    pre[(r.date[:4], nk(r.home_team), nk(r.away_team))] = (a, b, nt)
    ch = k * g * (res - we); elo[r.home_team] = a + ch; elo[r.away_team] = b - ch
wi = d[d.category == 'women_intl'].copy()
wi['year'] = wi.comp.str.extract(r'(\d{4})')[0]
key = list(zip(wi.year, wi.home.map(nk), wi.away.map(nk)))
got = [pre.get(k) for k in key]
wi['eh'] = [g[0] if g else np.nan for g in got]; wi['ea'] = [g[1] if g else np.nan for g in got]; wi['nt'] = [g[2] if g else np.nan for g in got]
e = wi.dropna(subset=['eh']).copy()
e['elo_exp'] = 1 / (10 ** (-(e.eh - e.ea + np.where(e.nt.astype(bool), 0, 100)) / 400) + 1)
e['diff'] = e.elo_exp - (e.f1 + 0.5 * e.fx); e['r_home'] = (e.hg > e.ag) * e.odd_1 - 1
L += ['', f'## Women\'s internationals: our Elo v the market ({len(e):,} matched games)', '', '| Elo says home is… | Games | Home won | Back home |', '|---|---|---|---|']
for lo, hi, nm in ((-1, -.05, 'weaker than priced'), (-.05, .05, 'about the same'), (.05, .10, 'a bit stronger'), (.10, 1, 'much stronger (≥ .10)')):
    x = e[(e['diff'] >= lo) & (e['diff'] < hi)]
    if len(x) >= 20:
        L.append(f'| {nm} | {len(x)} | {(x.hg > x.ag).mean():.0%} | {x.r_home.mean():+.1%} |')
# consistent women's clubs (win rate per club across collected seasons)
wl = d[d.category == 'women_league']
t = pd.concat([pd.DataFrame({'team': wl.home, 'lg': wl.region, 'won': wl.hg > wl.ag, 'p': wl.f1, 'r': (wl.hg > wl.ag) * wl.odd_1 - 1}),
               pd.DataFrame({'team': wl.away, 'lg': wl.region, 'won': wl.ag > wl.hg, 'p': wl.f2, 'r': (wl.ag > wl.hg) * wl.odd_2 - 1})])
c = t.groupby(['lg', 'team']).agg(games=('won', 'size'), won=('won', 'mean'), priced=('p', 'mean'), roi=('r', 'mean'))
c = c[c.games >= 30].sort_values('won', ascending=False)
L += ['', '## Most dominant women\'s clubs (win %, 30+ priced games)', '', '| Club | League | Games | Won | Priced | Back to win |', '|---|---|---|---|---|---|']
L += [f'| {t_} | {lg} | {r.games} | {r.won:.0%} | {r.priced:.0%} | {r.roi:+.1%} |' for (lg, t_), r in c.head(15).iterrows()]
open(os.path.join(HERE, 'WOMEN_YOUTH.md'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
