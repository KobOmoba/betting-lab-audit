"""Level 2 (Data Scientist): calibration report. Paper money only.
Usage: python3 calibrate.py  -> CALIBRATION.md (needs data/matches.db from matchdb.py)
1. Our live picks: predicted hit-rate vs what actually happened (bot ledgers, mood colours).
2. Big backtest of the bot's method (average of both teams' last-30 rate, no look-ahead) on every
   league match since 2016: is it calibrated, and does it beat the bookmaker's O2.5 price?"""
import os, sqlite3
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
con = sqlite3.connect(os.path.join(HERE, 'data', 'matches.db'))
L = ['# CALIBRATION.md: Level 2 report (8-levels Phase 1)', '',
     'Built by `calibrate.py` from data/matches.db. "Calibrated" means picks we rate at X% win about X% of the time.', '']


def bins(p, y, edges=(0, .5, .6, .7, .8, .9, 1.01)):
    d = pd.DataFrame(dict(p=p, y=y)).dropna()
    d['b'] = pd.cut(d.p, edges, right=False)
    g = d.groupby('b', observed=True).agg(n=('y', 'size'), pred=('p', 'mean'), act=('y', 'mean'))
    return [f'| {b} | {int(r.n)} | {r.pred:.0%} | {r.act:.0%} | {r.act - r.pred:+.0%} |' for b, r in g.iterrows()]


HDR = ['| Predicted band | Picks | Avg predicted | Actual hit | Gap |', '|---|---|---|---|---|']

# 1. live picks
for t, lab in (('bot_goals', 'Bot goals picks (live ledger)'), ('bot_corners', 'Bot corners picks (live ledger)')):
    x = pd.read_sql(f"select hit_rate, result from {t} where result in ('W','L') and div != 'ACCA'", con)
    L += [f'## 1. {lab}: {len(x)} settled', ''] + HDR + bins(x.hit_rate.astype(float), (x.result == 'W').astype(int)) + ['']
p = pd.read_sql("select colour, result from picks where result in ('W','L')", con)
L += ['## 1c. Mood-check colours (live)', '', '| Colour | Picks | Hit |', '|---|---|---|']
L += [f'| {c} | {len(g)} | {(g.result == "W").mean():.0%} |' for c, g in p.groupby('colour')] + ['']

# 2. backtest
m = pd.read_sql("select league, date, home, away, hg, ag, odds_o25, odds_u25 from matches where hg is not null and date >= '2014-07-01'", con)
m = m.sort_values('date').reset_index(drop=True)
m['tot'] = m.hg + m.ag
long = pd.concat([m.assign(team=m.home, scored=m.hg > 0)[['date', 'team', 'tot', 'scored']].reset_index(),
                  m.assign(team=m.away, scored=m.ag > 0)[['date', 'team', 'tot', 'scored']].reset_index()]).sort_values(['team', 'date', 'index'])
for k, c in (('o15', long.tot > 1.5), ('o25', long.tot > 2.5)):
    long[k] = c.astype(float)
g = long.groupby('team')
for k in ('o15', 'o25', 'scored'):
    long[f'r_{k}'] = g[k].transform(lambda s: s.astype(float).shift(1).rolling(30, min_periods=15).mean())
r = long.set_index(['index', 'team'])
for side, col in (('h', 'home'), ('a', 'away')):
    idx = list(zip(m.index, m[col]))
    for k in ('o15', 'o25', 'scored'):
        m[f'{side}_{k}'] = r[f'r_{k}'].reindex(idx).values
m = m[m.date >= '2016-07-01']
m['p_o15'] = (m.h_o15 + m.a_o15) / 2
m['p_o25'] = (m.h_o25 + m.a_o25) / 2
m['p_hs'] = m.h_scored
L += [f'## 2. Backtest of the bot method: {m.p_o15.notna().sum():,} league matches since 2016/17 (no look-ahead)', '']
for k, lab, y in (('p_o15', 'Match Over 1.5', m.tot > 1.5), ('p_o25', 'Match Over 2.5', m.tot > 2.5), ('p_hs', 'Home team to score', m.hg > 0)):
    L += [f'### {lab}', ''] + HDR + bins(m[k], y.astype(int)) + ['']

# 2b. against the market (O2.5 odds)
o = m.dropna(subset=['odds_o25', 'odds_u25', 'p_o25']).copy()
o['mkt'] = (1 / o.odds_o25) / (1 / o.odds_o25 + 1 / o.odds_u25)
o['y'] = (o.tot > 2.5).astype(int)
brier = lambda p: ((p - o.y) ** 2).mean()
L += [f'## 3. Bot method v bookmaker on Over 2.5 ({len(o):,} matches with odds)', '',
      f'- Brier score (lower is better): **bot {brier(o.p_o25):.4f}** v **market {brier(o.mkt):.4f}**',
      f'- Blend (70% market + 30% bot): {brier(.7 * o.mkt + .3 * o.p_o25):.4f}', '',
      '| Bot rates it higher than the market by | Bets | Bot avg | Market avg | Actual | ROI at avg odds |', '|---|---|---|---|---|---|']
for lo, hi in ((.0, .05), (.05, .10), (.10, .15), (.15, 1)):
    s = o[((o.p_o25 - o.mkt) >= lo) & ((o.p_o25 - o.mkt) < hi)]
    if len(s):
        roi = (s.y * s.odds_o25).sum() / len(s) - 1
        L.append(f'| {lo:.0%}–{hi:.0%} | {len(s)} | {s.p_o25.mean():.0%} | {s.mkt.mean():.0%} | {s.y.mean():.0%} | {roi:+.1%} |')
L += ['', '## What it means', '',
      '- Bands with a big negative gap mean we are over-confident there; trim those picks or raise the bar.',
      '- If the market beats the bot on Brier score, the bot alone does not find value on O2.5. The edge has to come from our extra information (team news, mood, club size, rotation), which Phase 2 will test with a proper model.',
      '- ROI by edge band shows whether disagreeing with the market pays. A negative ROI everywhere means: do not bet O2.5 on stats alone.']
open(os.path.join(HERE, 'CALIBRATION.md'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
