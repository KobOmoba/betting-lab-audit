"""Third witness: "our analysis" (Bayo 25 Nov: "Keep our own analysis as the 3rd after the model, the bot and our analysis").
What a football analyst reads before a game, from results known BEFORE kick-off only:
  form over the last 19 league games (points per game, goal difference per game), the home team's last 10 HOME games,
  the away team's last 10 AWAY games, and the last 6 games (current form).
Turned into a chance of Team A beating Team B (and B beating A) by a logistic fit learned WALK-FORWARD (each year uses only earlier years).
Test: does it match real results, and does it add anything the model, the bot and the market do not already know?
Usage: python3 audit/analysis_witness.py   -> audit/ANALYSIS_WITNESS.md
"""
import os, sys
from collections import defaultdict, deque
import numpy as np, pandas as pd

AUD = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AUD)
import walkforward as WF
from witnesses import wilson, pct, logreg


def features(m):
    m = m.sort_values(['date', 'time']).copy()
    allg = defaultdict(lambda: deque(maxlen=19)); home = defaultdict(lambda: deque(maxlen=10)); away = defaultdict(lambda: deque(maxlen=10))
    rows = []
    for r in m.itertuples():
        kh, ka = (r.league, r.home), (r.league, r.away)
        A, B, H, W = allg[kh], allg[ka], home[kh], away[ka]
        if len(A) >= 8 and len(B) >= 8 and len(H) >= 4 and len(W) >= 4:
            ppg = lambda d: np.mean([p for p, _ in d]); gd = lambda d: np.mean([g for _, g in d])
            l6 = lambda d: np.mean([p for p, _ in list(d)[-6:]])
            rows.append((r.Index, ppg(A) - ppg(B), gd(A) - gd(B), ppg(H), ppg(W), gd(H), gd(W), l6(A) - l6(B)))
        if pd.notna(r.hg) and pd.notna(r.ag):
            ph = 3 if r.hg > r.ag else 1 if r.hg == r.ag else 0; pa = 3 if r.ag > r.hg else 1 if r.hg == r.ag else 0
            A.append((ph, r.hg - r.ag)); B.append((pa, r.ag - r.hg)); H.append((ph, r.hg - r.ag)); W.append((pa, r.ag - r.hg))
    return pd.DataFrame(rows, columns=['i', 'ppg_d', 'gd_d', 'h_home_ppg', 'a_away_ppg', 'h_home_gd', 'a_away_gd', 'form6_d']).set_index('i')


def walk(F, y, years):
    X0 = F.values; X = np.column_stack([np.ones(len(F)), X0]); out = pd.Series(np.nan, index=F.index)
    for yr in sorted(set(years)):
        tr = (years < yr); te = (years == yr)
        if tr.sum() < 5000:
            continue
        w, _, _ = logreg(X0[tr.values], y[tr.values].values.astype(float))
        out[te.values] = 1 / (1 + np.exp(-X[te.values] @ w))
    return out


def power(o):
    inv = 1 / o; lo, hi = np.ones(len(o)), np.full(len(o), 3.0)
    for _ in range(50):
        k = (lo + hi) / 2; s = (inv ** k[:, None]).sum(1); lo, hi = np.where(s > 1, k, lo), np.where(s > 1, hi, k)
    p = inv ** ((lo + hi) / 2)[:, None]; return p / p.sum(1, keepdims=True)


def main():
    m = WF.load(); m = m[m.hg.notna()]
    F = features(m); D = m.join(F, how='inner').join(WF.bot(m)).join(WF.model(m))
    D['yr'] = D.date.dt.year; D['hw'] = (D.hg > D.ag).astype(int); D['aw'] = (D.ag > D.hg).astype(int)
    cols = ['ppg_d', 'gd_d', 'h_home_ppg', 'a_away_ppg', 'h_home_gd', 'a_away_gd', 'form6_d']
    D['an_hwin'] = walk(D[cols], D.hw, D.yr)
    D['an_awin'] = walk(D[cols].assign(**{c: -D[c] for c in ('ppg_d', 'gd_d', 'form6_d')}), D.aw, D.yr)
    ok = D[['odds_h', 'odds_d', 'odds_a']].notna().all(1) & (D[['odds_h', 'odds_d', 'odds_a']] > 1).all(1)
    P = power(D.loc[ok, ['odds_h', 'odds_d', 'odds_a']].values); D.loc[ok, 'mk_hwin'] = P[:, 0]; D.loc[ok, 'mk_awin'] = P[:, 2]
    T = D[(D.date >= '2019-07-01') & D.an_hwin.notna() & D.m_hwin.notna() & D.b_hwin.notna() & D.mk_hwin.notna()]
    L = ['# Third witness: "our analysis" (form, table, home/away, last 6)', '',
         f'_Built {pd.Timestamp.now("UTC"):%Y-%m-%d %H:%M} UTC · walk-forward (each year learned only from earlier years) · '
         f'{len(T):,} league games Jul 2019 – {T.date.max():%b %Y}, {T.league.nunique()} leagues · results = final scores._', '']
    for side, y, cs in (('home team wins', 'hw', ('an_hwin', 'm_hwin', 'b_hwin', 'mk_hwin')), ('away team wins', 'aw', ('an_awin', 'm_awin', 'b_awin', 'mk_awin'))):
        L += [f'## {side.capitalize()}', '', '| Witness | Brier (lower = better) |', '|---|---|']
        for c, nm in zip(cs, ('our analysis', 'model', 'bot', 'market (power)')):
            L.append(f'| {nm} | {((T[c] - T[y]) ** 2).mean():.4f} |')
        L += ['', '| Analysis says | Games | Said | Won | Wilson 95% | Model said | Market said |', '|---|---|---|---|---|---|---|']
        for lo, hi in ((.5, .6), (.6, .7), (.7, .8), (.8, 1.01)):
            s = T[(T[cs[0]] >= lo) & (T[cs[0]] < hi)]
            if len(s):
                w = int(s[y].sum()); a, b = wilson(w, len(s))
                L.append(f'| {pct(lo)}–{pct(min(hi, 1))} | {len(s):,} | {pct(s[cs[0]].mean())} | {pct(w / len(s))} | {pct(a)}–{pct(b)} | {pct(s[cs[1]].mean())} | {pct(s[cs[3]].mean())} |')
        lg = lambda p: np.log(np.clip(p, 1e-4, 1 - 1e-4) / (1 - np.clip(p, 1e-4, 1 - 1e-4)))
        base = np.column_stack([lg(T[cs[1]]), lg(T[cs[2]]), lg(T[cs[3]])])
        full = np.column_stack([base, lg(T[cs[0]])]); yy = T[y].values.astype(float)
        w0, _, ll0 = logreg(base, yy); w1, se1, ll1 = logreg(full, yy)
        L += ['', f'- **Does it add anything to model + bot + market?** weight {w1[-1]:+.2f} (± {se1[-1]:.2f}); likelihood-ratio {2 * (ll1 - ll0):.1f} '
              f'(above 3.8 = adds real information at 95%)', '']
    L += ['## How to read', '- Brier: the lower, the closer the witness is to real results. The market is the bar to beat.',
          '- The likelihood-ratio line asks the key question: once we know the model, the bot AND the market, does our analysis still tell us something?',
          '- Limits: league games only (cups have no league form across leagues); key-player news not in history.']
    open(os.path.join(AUD, 'ANALYSIS_WITNESS.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


if __name__ == '__main__':
    main()
