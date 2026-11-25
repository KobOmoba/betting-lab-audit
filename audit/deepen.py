"""Auditor's second review: deeper cuts of steps 4, 5 and 7 on the same walk-forward history. Paper research only.

  A. Where does the market beat us? Step 7 by market AND by price band (the market's fair price 1.05–1.15 / 1.15–1.30 / 1.30–1.50).
  B. Bot v model in numbers: rank correlation on all games and on the 🟢 zone, and where the agreement bar works best (80%–92%).
  C. Full reliability curves per market (model, bot, 🟢 number, market) — not just the aggregate.
  D. Rejected picks (failed the 85% filter) v accepted picks AT THE SAME MARKET CHANCE: does the filter add anything the market
     doesn't already know?
  E. How often is a better-than-sharp price even on offer? Best closing price in the market (football-data Max closing) v
     Pinnacle's fair closing chance, for the 1X2 and Over 2.5 legs in our chance zone (85%+).
Usage: python3 audit/deepen.py  -> audit/DEEPER.md
"""
import os, sys
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import walkforward as WF, market as MK
from witnesses import wilson, pct
LAB = MK.LAB
BANDS = [(1.0, 1.05), (1.05, 1.15), (1.15, 1.30), (1.30, 1.50), (1.50, 9)]
REL = [(0, .5), (.5, .6), (.6, .7), (.7, .8), (.8, .85), (.85, .9), (.9, .95), (.95, 1.01)]


def mk_of(df):
    hfav = df.ch <= df.ca
    return np.select([df.kind == 'hwin', df.kind == 'awin', df.kind == 'o25', df.kind == 'o15', df.kind == 'hsc', df.kind == 'asc',
                      df.kind == 'hcp', df.kind == 'dc'],
                     [df.mk_h, df.mk_a, df.mk_o25, df.mk_o15, df.mk_hsc, df.mk_asc,
                      np.where(hfav, 1 - df.mk_hm3, 1 - df.mk_am3), np.where(hfav, df.mk_h1x, df.mk_a1x)], np.nan)


def build():
    m = WF.load(); D = m.join(WF.bot(m)).join(WF.model(m)); D = D[D.date >= '2017-07-01']
    C = WF.candidates(D, WF.wf_bands(m)); C = C.join(D[['date', 'time', 'league', 'home', 'away']], on='g')
    C['said'] = np.minimum(C.bot, C.model)
    P = WF.apply_rule(C)
    c = MK.closing(); c = c.join(MK.market_probs(c))
    keep = ['league', 'date', 'home', 'away', 'ch', 'cd', 'ca', 'co', 'cu', 'src'] + [x for x in c.columns if x.startswith('mk_')]
    Cm = C.merge(c[keep], on=['league', 'date', 'home', 'away'], how='inner'); Cm['market'] = mk_of(Cm)
    Pm = P.merge(c[keep], on=['league', 'date', 'home', 'away'], how='inner'); Pm['market'] = mk_of(Pm)
    return D, C, P, Cm.dropna(subset=['market']), Pm.dropna(subset=['market']), c


def row(p, extra=''):
    n = len(p); w = int(p.won.sum()); lo, hi = wilson(w, n)
    roi = (p.won / p.market).mean() - 1 if 'market' in p and n else float('nan')
    return f'{n:,} | {pct(p.said.mean())} | {pct(p.market.mean())} | {pct(w / n)} | {pct(lo)}–{pct(hi)} | {roi:+.1%}{extra}'


def main():
    D, C, P, Cm, Pm, c = build()
    L = ['# Deeper cuts for the auditor\'s second review', '',
         f'_Built {pd.Timestamp.now("UTC"):%Y-%m-%d %H:%M} UTC on the step-5 walk-forward history ({len(P):,} 🟢 picks; '
         f'{len(Pm):,} of them with closing prices, 2019–2026)._', '']
    # A
    Pm['fair'] = 1 / Pm.market
    L += ['## A. Where does the market beat us? (🟢 picks, by market and by the market\'s fair price)', '',
          '"Return at fair close" = winnings at the market\'s own no-margin closing price. Negative = the market knew better.', '',
          '| Market | Fair-price band | Picks | We said | Market said | Won | Wilson 95% | Return at fair close |', '|---|---|---|---|---|---|---|---|']
    for k in LAB:
        for lo, hi in BANDS:
            p = Pm[(Pm.kind == k) & (Pm.fair >= lo) & (Pm.fair < hi)]
            if len(p) >= 30:
                L.append(f'| {LAB[k]} | {lo:.2f}–{hi if hi < 9 else "up":} | ' + row(p) + ' |')
    L.append('| **all** | all | ' + row(Pm) + ' |')
    # B
    from scipy.stats import spearmanr
    L += ['', '## B. Bot v model in numbers', '', '| Market | Games | Spearman, all games | Spearman, either 80%+ | Spearman, 🟢 picks |', '|---|---|---|---|---|']
    for k in ('o15', 'hsc', 'asc', 'hcp', 'hwin', 'o25'):
        a = C[C.kind == k]; z = a[(a.bot >= .8) | (a.model >= .8)]; g = P[P.kind == k]
        f = lambda x: f'{spearmanr(x.bot, x.model)[0]:.2f}' if len(x) > 30 else '–'
        L.append(f'| {LAB[k]} | {len(a):,} | {f(a)} | {f(z)} ({len(z):,}) | {f(g)} ({len(g):,}) |')
    L += ['', 'Where should the agreement bar sit? (team to score + Over 1.5, both witnesses at or above the bar; market\'s view alongside)', '',
          '| Bar | Picks | We said | Market said | Won | Wilson 95% | Return at fair close |', '|---|---|---|---|---|---|---|']
    T = Cm[Cm.kind.isin(['hsc', 'asc', 'o15'])]
    for bar in (.80, .82, .85, .88, .90, .92):
        p = T[(T.bot >= bar) & (T.model >= bar) & (T.model <= .965)]
        if len(p) >= 30:
            L.append(f'| {bar:.0%} | ' + row(p) + ' |')
    # C
    L += ['', '## C. Reliability curves per market (every judged market, not only picks)', '',
          'Each cell: what was said on average → what won (games). A calibrated witness has both numbers close.', '']
    for k in ('o15', 'hsc', 'asc', 'hcp', 'o25', 'hwin'):
        a = Cm[Cm.kind == k]
        if len(a) < 200:
            continue
        L += [f'**{LAB[k]}** ({len(a):,} games)', '', '| Band | Model | Bot | 🟢 number | Market |', '|---|---|---|---|---|']
        for lo, hi in REL:
            cells = []
            for col in ('model', 'bot', 'said', 'market'):
                s = a[(a[col] >= lo) & (a[col] < hi)]
                cells.append(f'{pct(s[col].mean())} → {pct(s.won.mean())} ({len(s):,})' if len(s) >= 30 else '–')
            L.append(f'| {pct(lo)}–{pct(min(hi, 1))} | ' + ' | '.join(cells) + ' |')
        L.append('')
    # D
    acc = set(P.index) if False else None
    Pk = set(zip(P.g, P.kind))
    Cm['accepted'] = [(g, k) in Pk for g, k in zip(Cm.g, Cm.kind)]
    L += ['## D. Rejected v accepted at the SAME market chance (does our filter add anything the market doesn\'t know?)', '',
          '| Market chance | Accepted 🟢: picks, won | Rejected: picks, won | Difference |', '|---|---|---|---|']
    for lo, hi in ((.85, .88), (.88, .91), (.91, .94), (.94, .97)):
        s = Cm[(Cm.market >= lo) & (Cm.market < hi) & Cm.kind.isin(['hsc', 'asc', 'o15', 'hcp'])]
        a, r = s[s.accepted], s[~s.accepted]
        if len(a) >= 30 and len(r) >= 30:
            L.append(f'| {pct(lo)}–{pct(hi)} | {len(a):,}, {pct(a.won.mean())} | {len(r):,}, {pct(r.won.mean())} | {a.won.mean() - r.won.mean():+.1%} |')
    # E
    L += ['', '## E. How often is a better-than-sharp price on offer?', '',
          'Legs where Pinnacle\'s fair closing chance is 85%+ (1X2 favourites and Over 2.5). "Beats sharp" = the best price among '
          'all bookmakers at the close (football-data Max closing) pays more than Pinnacle\'s fair price.', '']
    import glob
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'data_hist', '*.csv')) + glob.glob(os.path.join(ROOT, 'data2', '*.csv'))):
        try:
            x = pd.read_csv(f, encoding='latin-1', on_bad_lines='skip', low_memory=False)
        except Exception:
            continue
        need = ['PSCH', 'PSCD', 'PSCA', 'MaxCH', 'MaxCA']
        if not all(n in x for n in need):
            continue
        x = x[need].apply(pd.to_numeric, errors='coerce').dropna()
        inv = 1 / x[['PSCH', 'PSCD', 'PSCA']].values; fair = inv / inv.sum(1, keepdims=True)
        for side, col, j in (('home', 'MaxCH', 0), ('away', 'MaxCA', 2)):
            q = fair[:, j]; best = x[col].values; z = q >= .80
            rows += [dict(q=a, best=b) for a, b in zip(q[z], best[z])]
    E = pd.DataFrame(rows)
    if len(E):
        for lo, hi in ((.80, .85), (.85, .90), (.90, 1.01)):
            s = E[(E.q >= lo) & (E.q < hi)]
            if len(s):
                beat = (s.best * s.q > 1).mean(); edge = (s.best * s.q - 1)[s.best * s.q > 1].mean()
                L.append(f'- 1X2 favourites, Pinnacle fair {pct(lo)}–{pct(min(hi, 1))}: {len(s):,} legs · best price beats sharp fair on '
                         f'**{beat:.1%}** of legs · average edge when it does {edge:+.1%}')
    L += ['', '_Limits: main European leagues; markets other than 1X2 / Over 2.5 use the Poisson conversion of closing prices (step 7)._']
    open(os.path.join(ROOT, 'audit', 'DEEPER.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
