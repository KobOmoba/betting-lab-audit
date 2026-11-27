"""A+ market scan (Bayo 19 Nov: 'increase your parameters'). Every market that lands 93%+ in BOTH older (<Jul 2019)
and newer seasons, per favourite price band. Source: football-data history with half-time scores (data_hist + data2).
Usage: python3 aplus_scan.py -> data/aplus_markets.csv"""
import glob, os, pandas as pd, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
fs = []
for f in glob.glob(os.path.join(HERE, 'data_hist', '*.csv')) + glob.glob(os.path.join(HERE, 'data2', '*.csv')):
    try:
        d = pd.read_csv(f, encoding='latin-1', usecols=lambda c: c in ('Date', 'FTHG', 'FTAG', 'HTHG', 'HTAG', 'AvgH', 'AvgA', 'BbAvH', 'BbAvA', 'B365H', 'B365A', 'HG', 'AG', 'PSCH', 'PSCA'))
    except Exception:
        continue
    fs.append(d)
d = pd.concat(fs, ignore_index=True)
for a, b in (('FTHG', 'HG'), ('FTAG', 'AG')):
    if b in d: d[a] = d[a].fillna(d[b])
oh = d.get('AvgH').fillna(d.get('BbAvH')).fillna(d.get('B365H')).fillna(d.get('PSCH'))
oa = d.get('AvgA').fillna(d.get('BbAvA')).fillna(d.get('B365A')).fillna(d.get('PSCA'))
d['oh'], d['oa'] = oh, oa
d['dt'] = pd.to_datetime(d.Date, dayfirst=True, errors='coerce')
d = d.dropna(subset=['FTHG', 'FTAG', 'oh', 'oa', 'dt'])
fh = d.oh <= d.oa
x = pd.DataFrame({'fo': np.where(fh, d.oh, d.oa), 'home': fh, 'fg': np.where(fh, d.FTHG, d.FTAG), 'dg': np.where(fh, d.FTAG, d.FTHG),
                  'f1': np.where(fh, d.HTHG, d.HTAG), 'd1': np.where(fh, d.HTAG, d.HTHG), 'era': np.where(d.dt < '2019-07-01', 'old', 'new')})
x['t'] = x.fg + x.dg; x['h1'] = x.f1 + x.d1; x['h2'] = x.t - x.h1; x['f2'] = x.fg - x.f1; x['d2'] = x.dg - x.d1
M = {'Fav to score': x.fg >= 1, 'Fav win or draw (DC)': x.fg >= x.dg, 'Over 0.5 goals': x.t >= 1, 'Over 1.5 goals': x.t >= 2,
     'Underdog 1 goal or fewer': x.dg <= 1, 'Underdog under 2.5 goals': x.dg <= 2, 'Under 5.5 goals': x.t <= 5, 'Under 4.5 goals': x.t <= 4,
     'Fav not to lose by 2+ (dog AH -1.5 no)': x.dg - x.fg <= 1, 'Fav to score 2+': x.fg >= 2, 'Fav win': x.fg > x.dg,
     'Both halves under 1.5 = No': (x.h1 >= 2) | (x.h2 >= 2), 'A goal in the 2nd half': x.h2 >= 1, 'A goal in the 1st half': x.h1 >= 1,
     'Fav scores in 2nd half': x.f2 >= 1, 'Fav scores in 1st half': x.f1 >= 1, 'Fav leading or level at HT': x.f1 >= x.d1,
     'Underdog not to score 2 in a half': (x.d1 <= 1) & (x.d2 <= 1)}
bands = [(1.0, 1.10), (1.10, 1.20), (1.20, 1.30), (1.30, 1.40), (1.40, 1.50), (1.50, 1.70), (1.70, 2.0), (2.0, 2.4), (2.4, 4.0)]
rows = []
for a, b in bands:
    s = x[(x.fo >= a) & (x.fo < b)]
    for k, v in M.items():
        v = v[s.index]
        if k in ('Both halves under 1.5 = No',) or 'half' in k or 'HT' in k:
            v = v[s.h1.notna()]
        o, n = v[s.loc[v.index, 'era'] == 'old'].mean(), v[s.loc[v.index, 'era'] == 'new'].mean()
        rows.append(dict(band=f'{a:.2f}-{b:.2f}', market=k, old=o, new=n, games=len(v), fair=1 / min(o, n)))
r = pd.DataFrame(rows)
r.to_csv(os.path.join(HERE, 'data', 'aplus_markets.csv'), index=False)
a = r[(r.old >= .93) & (r.new >= .93)]
print(f"{len(x):,} games. A+ markets (93%+ in BOTH eras):")
for band, g in a.groupby('band'):
    print(f"\nfav {band}: " + ' | '.join(f"{m} {min(o, n):.0%} (fair {fr:.2f})" for m, o, n, fr in zip(g.market, g.old, g.new, g.fair)))
