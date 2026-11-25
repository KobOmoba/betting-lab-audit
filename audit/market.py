"""The market as a third witness (auditor step 7). Paper research only.

For every past league game with CLOSING prices (football-data: Pinnacle closing 1X2 + Over/Under 2.5 from 2019/20;
market-average closing where Pinnacle is missing, e.g. the current season):
  1. remove the bookmaker's margin (proportional de-vig) -> the market's chance of home / draw / away and Over 2.5,
  2. find the expected goals (home, away) that best reproduce those four chances (Poisson grid),
  3. read the market's chance for EVERY 🟢 market from those goals: Over 1.5, team to score, handicap +3, win-or-draw & O1.5.
Then for the step-5 walk-forward 🟢 picks: what we said v what the market said v what happened, and the questions
  - who is better calibrated, and does our number add anything once the market's closing number is known?
  - would our picks have made money at the market's FAIR closing price (no margin)? at Pinnacle's real price where it
    exists (Over 2.5 / wins)? Positive at the fair close = we knew something the closing market did not.
Usage: python3 audit/market.py   -> audit/MARKET.md
"""
import glob, math, os, sys
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matchdb as MDB
from witnesses import wilson, pct, logreg, logit
LAB = {'hwin': 'home win', 'awin': 'away win', 'o25': 'Over 2.5', 'o15': 'Over 1.5', 'hsc': 'home team to score',
       'asc': 'away team to score', 'hcp': 'underdog +3', 'dc': 'fav win-or-draw & Over 1.5'}
G = np.arange(0.05, 4.51, 0.025)          # expected-goals grid
K = np.arange(0, 13)


def closing():
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'data_hist', '*.csv')) + glob.glob(os.path.join(ROOT, 'data2', '*.csv'))):
        b = os.path.basename(f)
        if b.startswith('new_'):
            continue
        try:
            x = pd.read_csv(f, encoding='utf-8-sig', on_bad_lines='skip', low_memory=False)
        except UnicodeDecodeError:
            x = pd.read_csv(f, encoding='latin-1', on_bad_lines='skip', low_memory=False)
        div = b[:-4].split('_')[0]
        pick = lambda *cs: next((x[c] for c in cs if c in x), pd.Series(np.nan, index=x.index))
        src = np.where(pick('PSCH').notna() & pick('PC>2.5').notna(), 'Pinnacle close', 'market-average close')
        d = pd.DataFrame(dict(league=MDB.NAMES.get(div, div), date=pd.to_datetime(x.Date, format='mixed', dayfirst=True, errors='coerce'),
                              home=x.HomeTeam, away=x.AwayTeam,
                              ch=pd.to_numeric(pick('PSCH').fillna(pick('AvgCH')), errors='coerce'),
                              cd=pd.to_numeric(pick('PSCD').fillna(pick('AvgCD')), errors='coerce'),
                              ca=pd.to_numeric(pick('PSCA').fillna(pick('AvgCA')), errors='coerce'),
                              co=pd.to_numeric(pick('PC>2.5').fillna(pick('AvgC>2.5')), errors='coerce'),
                              cu=pd.to_numeric(pick('PC<2.5').fillna(pick('AvgC<2.5')), errors='coerce'), src=src))
        out.append(d.dropna())
    c = pd.concat(out, ignore_index=True)
    c = c[(c[['ch', 'cd', 'ca', 'co', 'cu']] > 1).all(axis=1)]
    return c.drop_duplicates(['league', 'date', 'home', 'away'], keep='last')


def grid_tables():
    """Market chances for every (lambda_home, lambda_away) on the grid."""
    F = np.array([math.factorial(k) for k in K], float)
    pk = lambda lam: np.exp(-lam[:, None]) * lam[:, None] ** K / F
    ph = pk(G); pa = pk(G)                                         # (n, 13)
    P = ph[:, None, :, None] * pa[None, :, None, :]                # (nh, na, 13, 13)
    i, j = np.meshgrid(K, K, indexing='ij'); tot = i + j; diff = i - j
    T = {'h': (P * (diff > 0)).sum((2, 3)), 'd': (P * (diff == 0)).sum((2, 3)), 'a': (P * (diff < 0)).sum((2, 3)),
         'o25': (P * (tot >= 3)).sum((2, 3)), 'o15': (P * (tot >= 2)).sum((2, 3)), 'hsc': 1 - P[:, :, 0, :].sum(2),
         'asc': 1 - P[:, :, :, 0].sum(2), 'hm3': (P * (diff >= 3)).sum((2, 3)), 'am3': (P * (diff <= -3)).sum((2, 3)),
         'h1x': (P * ((diff >= 0) & (tot >= 2))).sum((2, 3)), 'a1x': (P * ((diff <= 0) & (tot >= 2))).sum((2, 3))}
    return {k: v.ravel() for k, v in T.items()}


def market_probs(c):
    T = grid_tables()
    inv = 1 / c[['ch', 'cd', 'ca']].values; m3 = inv / inv.sum(1, keepdims=True)
    ou = 1 / c[['co', 'cu']].values; mo = (ou / ou.sum(1, keepdims=True))[:, 0]
    target = np.column_stack([m3, mo])
    grid = np.column_stack([T['h'], T['d'], T['a'], T['o25']])
    best = np.empty(len(c), int)
    for s in range(0, len(c), 200):
        e = ((target[s:s + 200, None, :] - grid[None, :, :]) ** 2).sum(2); best[s:s + 200] = e.argmin(1)
    out = pd.DataFrame({f'mk_{k}': v[best] for k, v in T.items()}, index=c.index)
    out['mk_h'], out['mk_a'], out['mk_o25'] = m3[:, 0], m3[:, 2], mo      # use the de-vigged prices themselves where they exist
    out['margin_1x2'] = inv.sum(1) - 1; out['margin_ou'] = ou.sum(1) - 1
    return out


def main():
    import walkforward as WF
    m = WF.load(); D = m.join(WF.bot(m)).join(WF.model(m)); D = D[D.date >= '2017-07-01']
    C = WF.candidates(D, WF.wf_bands(m)); C = C.join(D[['date', 'time', 'league', 'home', 'away', 'odds_h', 'odds_a']], on='g')
    P = WF.apply_rule(C)
    c = closing(); c = c.join(market_probs(c))
    P = P.merge(c, on=['league', 'date', 'home', 'away'], how='inner')
    hfav = P.ch <= P.ca
    mk = np.select([P.kind == 'hwin', P.kind == 'awin', P.kind == 'o25', P.kind == 'o15', P.kind == 'hsc', P.kind == 'asc',
                    P.kind == 'hcp', P.kind == 'dc'],
                   [P.mk_h, P.mk_a, P.mk_o25, P.mk_o15, P.mk_hsc, P.mk_asc,
                    np.where(hfav, 1 - P.mk_hm3, 1 - P.mk_am3), np.where(hfav, P.mk_h1x, P.mk_a1x)], np.nan)
    P['market'] = mk; P = P.dropna(subset=['market'])
    y = P.won.values.astype(float)
    L = ['# The market as a third witness (auditor step 7)', '',
         f'_Built {pd.Timestamp.now("UTC"):%Y-%m-%d %H:%M} UTC · {len(P):,} walk-forward 🟢 picks with closing prices '
         f'({(P.src == "Pinnacle close").mean():.0%} Pinnacle close, the rest market-average close), {P.date.min():%b %Y} – {P.date.max():%b %Y}. '
         f'Average margin removed: 1X2 {P.margin_1x2.mean():.1%}, Over/Under {P.margin_ou.mean():.1%}._', '',
         '## 1. Three witnesses side by side (🟢 picks)', '',
         '| Market | Picks | We said (🟢) | Model | Market said | Won | Wilson 95% |', '|---|---|---|---|---|---|---|']
    for k in list(LAB) + ['all']:
        p = P if k == 'all' else P[P.kind == k]
        if len(p) < 20:
            continue
        w = int(p.won.sum()); lo, hi = wilson(w, len(p))
        L.append(f'| {"**all**" if k == "all" else LAB[k]} | {len(p):,} | {pct(p.said.mean())} | {pct(p.model.mean())} | {pct(p.market.mean())} | '
                 f'{pct(w / len(p))} | {pct(lo)}–{pct(hi)} |')
    # 2. who knows more
    b1, s1, ll1 = logreg(logit(P.market.values)[:, None], y)
    b2, s2, ll2 = logreg(np.column_stack([logit(P.market.values), logit(P.model.values)]), y)
    b3, s3, ll3 = logreg(np.column_stack([logit(P.market.values), logit(P.model.values), logit(P.bot.values)]), y)
    br = {k: float(((v - y) ** 2).mean()) for k, v in (('market', P.market.values), ('model', P.model.values), ('🟢 number', P.said.values),
                                                        ('model+market average', (P.model.values + P.market.values) / 2))}
    L += ['', '## 2. Does our number add anything once the closing market is known?', '',
          f'- Logistic test, market alone v market + model: model weight {b2[2]:+.2f} (± {1.96 * s2[2]:.2f}), likelihood-ratio {2 * (ll2 - ll1):.1f} '
          '(above 3.8 = our model knows something the closing price did not, at 95%).',
          f'- Adding the bot as well: bot weight {b3[3]:+.2f} (± {1.96 * s3[3]:.2f}), likelihood-ratio {2 * (ll3 - ll2):.1f}.',
          '- Brier (lower is better): ' + ' · '.join(f'{k} {v:.4f}' for k, v in br.items()), '']
    # 3. money at the fair close
    L += ['## 3. Would the 🟢 picks have made money at the closing price?', '',
          '| Market | Picks | Market\'s fair price (avg) | Return at the fair close | Picks where we rated higher than the market | Their return |',
          '|---|---|---|---|---|---|']
    for k in list(LAB) + ['all']:
        p = P if k == 'all' else P[P.kind == k]
        if len(p) < 20:
            continue
        roi = (p.won / p.market).mean() - 1
        q = p[p.said > p.market]; rq = (q.won / q.market).mean() - 1 if len(q) else float('nan')
        L.append(f'| {"**all**" if k == "all" else LAB[k]} | {len(p):,} | {(1 / p.market).mean():.3f} | {roi:+.1%} | {len(q):,} | '
                 f'{"–" if rq != rq else f"{rq:+.1%}"} |')
    real = P[P.kind.isin(['hwin', 'awin', 'o25'])]
    if len(real):
        px = np.select([real.kind == 'hwin', real.kind == 'awin'], [real.ch, real.ca], real.co)
        L.append(f'\n- At Pinnacle\'s REAL closing price (with margin), win / Over 2.5 picks: {len(real)} picks, return {(real.won * px).mean() - 1:+.1%}.')
    L += ['', '## How to read this',
          '- **Market said ≈ won**: the closing market is well calibrated (it usually is). **We said < market said**: the market rates our picks even safer than we do.',
          '- **Return at the fair close** is the cleanest edge test: no bookmaker margin at all. Near 0 = no edge over the closing market; '
          'below 0 = the market knew better; above 0 = a real edge (then check it survives the margin).',
          '- A real bookmaker adds a margin (here ~' + f'{P.margin_1x2.mean():.0%}' + ' on 1X2), and SportyBet usually more: an edge must beat that.',
          '- Limits: market chances for Over 1.5 / team to score / handicap / win-or-draw come from a Poisson fit to the 1X2 + Over 2.5 '
          'closing prices (no direct closing price for those markets in football-data). Main European leagues only.']
    open(os.path.join(ROOT, 'audit', 'MARKET.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
