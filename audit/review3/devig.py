# Auditor fourth review, point 2/6: which way of removing the bookmaker margin gives calibrated chances on short prices?
# Pinnacle closing 1X2 (football-data, main European leagues): proportional (used now) v power v Shin. Run from repo root.
import glob, numpy as np, pandas as pd
from scipy.optimize import brentq
rows = []
for f in sorted(glob.glob('data_hist/*.csv') + glob.glob('data2/*.csv')):
    try: x = pd.read_csv(f, encoding='latin-1', on_bad_lines='skip', low_memory=False)
    except Exception: continue
    if not all(c in x for c in ('PSCH', 'PSCD', 'PSCA')) or not ('FTR' in x or 'Res' in x): continue
    r = (x['FTR'] if 'FTR' in x else x['Res']); y = x[['PSCH', 'PSCD', 'PSCA']].apply(pd.to_numeric, errors='coerce')
    ok = y.notna().all(1) & r.isin(['H', 'D', 'A']) & (y > 1).all(1)
    rows.append(pd.DataFrame({'h': y.PSCH[ok], 'd': y.PSCD[ok], 'a': y.PSCA[ok], 'r': r[ok]}))
D = pd.concat(rows).drop_duplicates(); s_ = (1 / D[['h', 'd', 'a']]).sum(1); D = D[(s_ > 1.0) & (s_ < 1.15)]; O = D[['h', 'd', 'a']].values; inv = 1 / O
prop = inv / inv.sum(1, keepdims=True)
def power(i):
    k = brentq(lambda k: (i ** k).sum() - 1, 1, 3); return i ** k
pw = np.array([power(i) for i in inv])
def shin(i):
    S = i.sum()
    def p(z): return (np.sqrt(z * z + 4 * (1 - z) * i * i / S) - z) / (2 * (1 - z))
    z = brentq(lambda z: p(z).sum() - 1, 0, .4); return p(z)
sh = np.array([shin(i) for i in inv])
won = np.stack([(D.r == 'H').values, (D.r == 'D').values, (D.r == 'A').values], 1)
print(f'{len(D):,} matches')
print('| Band (fair chance) | Legs | Won | Proportional said | Power said | Shin said |'); print('|---|---|---|---|---|---|')
for lo, hi in ((.6, .7), (.7, .8), (.8, .85), (.85, .9), (.9, 1.01)):
    m = (prop >= lo) & (prop < hi)
    print(f'| {lo:.0%}–{min(hi,1):.0%} | {m.sum():,} | {won[m].mean():.1%} | {prop[m].mean():.1%} | {pw[m].mean():.1%} | {sh[m].mean():.1%} |')
for nm, p in (('proportional', prop), ('power', pw), ('shin', sh)):
    print(nm, 'Brier', round(((p - won) ** 2).sum(1).mean(), 5))
