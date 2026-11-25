"""Phase 2 (Levels 3 + 7): Dixon-Coles style goals model + walk-forward backtest. Paper money only.
Usage: python3 model.py backtest   -> MODEL_BACKTEST.md
       python3 model.py predict "League" "Home" "Away"   -> probabilities for one match
Method (Maher 1982 / Dixon & Coles 1997, numpy only):
- Each team has attack a and defence d; home goals ~ Poisson(H * a_home * d_away), away ~ Poisson(a_away * d_home).
- Fitted by iterative proportional fitting on the last 2 years of league games, weighted by time decay (half-life 180 days).
- Shrinkage: every team gets 4 pseudo-games at the league average (fixes the bot's over-confidence, lesson 15).
- Dixon-Coles low-score correction (rho fitted per league by grid search).
- Market blend: final = w * model + (1 - w) * bookmaker, with w chosen on the backtest."""
import math, os, sqlite3, sys
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, 'data', 'matches.db')
HALF, WINDOW, PRIOR, MAXG = 180, 730, 4.0, 10
FACT = np.array([math.factorial(k) for k in range(MAXG + 1)], dtype=float)


def load():
    con = sqlite3.connect(DB)
    m = pd.read_sql("select league, date, home, away, hg, ag, odds_h, odds_d, odds_a, odds_o25, odds_u25 from matches where hg is not null", con)
    m['date'] = pd.to_datetime(m.date)
    return m.sort_values('date').reset_index(drop=True)


def fit(g, ref):
    g = g[(g.date < ref) & (g.date >= ref - pd.Timedelta(days=WINDOW))]
    if len(g) < 120:
        return None
    w = 0.5 ** ((ref - g.date).dt.days.values / HALF)
    teams = sorted(set(g.home) | set(g.away)); ix = {t: i for i, t in enumerate(teams)}; n = len(teams)
    hi, ai = g.home.map(ix).values, g.away.map(ix).values
    hg, ag = g.hg.values.astype(float), g.ag.values.astype(float)
    mh, ma = np.average(hg, weights=w), np.average(ag, weights=w)
    H = mh / ma if ma > 0 else 1.3
    a, d = np.ones(n), np.ones(n)
    for _ in range(40):
        # attack: goals scored / expected given opponents' defence (+ prior)
        num = np.bincount(hi, w * hg, n) + np.bincount(ai, w * ag, n) + PRIOR * (mh + ma) / 2
        den = np.bincount(hi, w * H * d[ai] * ma, n) + np.bincount(ai, w * d[hi] * ma, n) + PRIOR * (mh + ma) / 2
        a = num / den
        num = np.bincount(ai, w * hg, n) + np.bincount(hi, w * ag, n) + PRIOR * (mh + ma) / 2
        den = np.bincount(ai, w * H * a[hi] * ma, n) + np.bincount(hi, w * a[ai] * ma, n) + PRIOR * (mh + ma) / 2
        d = num / den
        a /= np.exp(np.log(a).mean())
    lh, la = H * a[hi] * d[ai] * ma, a[ai] * d[hi] * ma
    best, rho = -1e18, 0.0
    for r in np.arange(-0.2, 0.11, 0.02):
        t = np.ones(len(g))
        t[(hg == 0) & (ag == 0)] = 1 - lh[(hg == 0) & (ag == 0)] * la[(hg == 0) & (ag == 0)] * r
        t[(hg == 0) & (ag == 1)] = 1 + lh[(hg == 0) & (ag == 1)] * r
        t[(hg == 1) & (ag == 0)] = 1 + la[(hg == 1) & (ag == 0)] * r
        t[(hg == 1) & (ag == 1)] = 1 - r
        if (t <= 0).any():
            continue
        ll = (w * np.log(t)).sum()
        if ll > best:
            best, rho = ll, r
    return dict(ix=ix, a=a, d=d, H=H, ma=ma, rho=rho)


def probs(M, home, away):
    if M is None or home not in M['ix'] or away not in M['ix']:
        return None
    i, j = M['ix'][home], M['ix'][away]
    lh = M['H'] * M['a'][i] * M['d'][j] * M['ma']; la = M['a'][j] * M['d'][i] * M['ma']
    k = np.arange(MAXG + 1)
    ph = np.exp(-lh) * lh ** k / FACT; pa = np.exp(-la) * la ** k / FACT
    P = np.outer(ph, pa); r = M['rho']
    P[0, 0] *= 1 - lh * la * r; P[0, 1] *= 1 + lh * r; P[1, 0] *= 1 + la * r; P[1, 1] *= 1 - r
    P /= P.sum()
    tot = k[:, None] + k[None, :]
    return dict(lh=lh, la=la, o05=1 - P[0, 0], o15=P[tot > 1.5].sum(), o25=P[tot > 2.5].sum(), btts=P[1:, 1:].sum(),
                hs=P[1:, :].sum(), as_=P[:, 1:].sum(), h=np.tril(P, -1).sum(), d=np.trace(P), a=np.triu(P, 1).sum(),
                h15=P[2:, :].sum(), a15=P[:, 2:].sum(), u45=P[tot < 4.5].sum(),
                hm3=P[(k[:, None] - k[None, :]) >= 3].sum(), am3=P[(k[None, :] - k[:, None]) >= 3].sum(),
                h1x_o15=P[((k[:, None] - k[None, :]) >= 0) & (tot >= 2)].sum(), a1x_o15=P[((k[None, :] - k[:, None]) >= 0) & (tot >= 2)].sum())


def matrix(M, home, away):
    """Full score grid P[home_goals, away_goals] (same maths as probs). Used by the market council."""
    if M is None or home not in M['ix'] or away not in M['ix']:
        return None
    i, j = M['ix'][home], M['ix'][away]
    lh = M['H'] * M['a'][i] * M['d'][j] * M['ma']; la = M['a'][j] * M['d'][i] * M['ma']
    k = np.arange(MAXG + 1)
    ph = np.exp(-lh) * lh ** k / FACT; pa = np.exp(-la) * la ** k / FACT
    P = np.outer(ph, pa); r = M['rho']
    P[0, 0] *= 1 - lh * la * r; P[0, 1] *= 1 + lh * r; P[1, 0] *= 1 + la * r; P[1, 1] *= 1 - r
    return P / P.sum()


def backtest():
    m = load()
    m = m[m.date >= '2015-07-01']
    rows = []
    for lg, g in m.groupby('league'):
        months = pd.date_range(max(g.date.min() + pd.Timedelta(days=400), pd.Timestamp('2017-07-01')), g.date.max(), freq='MS')
        for ref in months:
            M = fit(g, ref)
            test = g[(g.date >= ref) & (g.date < ref + pd.offsets.MonthBegin(1))]
            for r in test.itertuples():
                p = probs(M, r.home, r.away)
                if p:
                    rows.append(dict(league=lg, date=r.date, home=r.home, away=r.away, hg=r.hg, ag=r.ag, odds_h=r.odds_h, odds_d=r.odds_d, odds_a=r.odds_a,
                                     odds_o25=r.odds_o25, odds_u25=r.odds_u25, **p))
        print(lg, len(rows), flush=True)
    b = pd.DataFrame(rows)
    b.to_csv(os.path.join(HERE, 'data', 'model_backtest.csv'), index=False)
    report(b)


def report(b):
    tot = b.hg + b.ag
    y = dict(o15=tot > 1.5, o25=tot > 2.5, btts=(b.hg > 0) & (b.ag > 0), hs=b.hg > 0, as_=b.ag > 0, h15=b.hg > 1.5)
    L = ['# MODEL_BACKTEST.md: Phase 2 goals model (Dixon-Coles style), walk-forward backtest', '',
         f'{len(b):,} league matches, {b.league.nunique()} leagues, 2017–2026.',
         'The model is refitted at the start of every month using only past games (no look-ahead).', '',
         '## Calibration (model says X%, actual Y%)', '', '| Market | Band | Games | Model | Actual |', '|---|---|---|---|---|']
    for k, lab in (('o15', 'Match O1.5'), ('o25', 'Match O2.5'), ('btts', 'BTTS'), ('hs', 'Home to score'), ('as_', 'Away to score'), ('h15', 'Home O1.5')):
        d = pd.DataFrame(dict(p=b[k], y=y[k].astype(int)))
        d['band'] = pd.cut(d.p, [0, .5, .6, .7, .8, .9, 1.01], right=False)
        for band, s in d.groupby('band', observed=True):
            if len(s) >= 200:
                L.append(f'| {lab} | {band} | {len(s):,} | {s.p.mean():.0%} | {s.y.mean():.0%} |')
    L += ['', '## Model v bookmaker (Brier, lower is better)', '']
    o = b.dropna(subset=['odds_o25', 'odds_u25']).copy()
    if len(o):
        o['mkt'] = (1 / o.odds_o25) / (1 / o.odds_o25 + 1 / o.odds_u25); yy = ((o.hg + o.ag) > 2.5).astype(int)
        br = lambda p: ((p - yy) ** 2).mean()
        best = min(((w, br(w * o.o25 + (1 - w) * o.mkt)) for w in np.arange(0, 1.01, .1)), key=lambda t: t[1])
        L += [f'- **O2.5** ({len(o):,} games): model {br(o.o25):.4f} · market {br(o.mkt):.4f} · best blend w={best[0]:.1f} → {best[1]:.4f}']
        L += ['', '| Model above market by | Bets | Model | Market | Actual | ROI |', '|---|---|---|---|---|---|']
        for lo, hi in ((.03, .06), (.06, .10), (.10, 1)):
            s = o[((o.o25 - o.mkt) >= lo) & ((o.o25 - o.mkt) < hi)]; ys = yy[s.index]
            if len(s): L.append(f'| O2.5 +{lo:.0%}–{hi:.0%} | {len(s)} | {s.o25.mean():.0%} | {s.mkt.mean():.0%} | {ys.mean():.0%} | {(ys * s.odds_o25).sum() / len(s) - 1:+.1%} |')
            s = o[((o.mkt - o.o25) >= lo) & ((o.mkt - o.o25) < hi)]; ys = 1 - yy[s.index]
            if len(s): L.append(f'| U2.5 +{lo:.0%}–{hi:.0%} | {len(s)} | {1 - s.o25.mean():.0%} | {1 - s.mkt.mean():.0%} | {ys.mean():.0%} | {(ys * s.odds_u25).sum() / len(s) - 1:+.1%} |')
    x = b.dropna(subset=['odds_h', 'odds_d', 'odds_a']).copy()
    if len(x):
        s_ = 1 / x.odds_h + 1 / x.odds_d + 1 / x.odds_a
        for side, oc, win in (('Home', 'odds_h', x.hg > x.ag), ('Away', 'odds_a', x.ag > x.hg)):
            mk = (1 / x[oc]) / s_; md = x['h' if side == 'Home' else 'a']
            L += [f'- **{side} win** ({len(x):,} games): model Brier {((md - win) ** 2).mean():.4f} · market {((mk - win) ** 2).mean():.4f}']
            for lo in (.05, .10):
                s = x[(md - mk) >= lo]
                if len(s): L.append(f'  - model ≥{lo:.0%} above market: {len(s)} bets, hit {win[s.index].mean():.0%}, ROI {(win[s.index] * s[oc]).sum() / len(s) - 1:+.1%}')
    L += ['', '## How we use it', '',
          '- The model replaces the bot\'s raw averages as the **Stats & Data** number for each pick (calibrated, venue-aware, shrunk).',
          '- **Value rule:** a leg needs model (or blend) × odds > 1.05, AND the agents\' news/mood check must not contradict it.',
          '- Where the market beats the model, we follow the market price and only act on information the market lacks.']
    open(os.path.join(HERE, 'MODEL_BACKTEST.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'backtest':
        backtest()
    elif len(sys.argv) > 1 and sys.argv[1] == 'report':
        report(pd.read_csv(os.path.join(HERE, 'data', 'model_backtest.csv'), parse_dates=['date']))
    elif len(sys.argv) == 5 and sys.argv[1] == 'predict':
        m = load(); g = m[m.league == sys.argv[2]]
        print({k: round(float(v), 3) for k, v in (probs(fit(g, pd.Timestamp.today()), sys.argv[3], sys.argv[4]) or {}).items()})
    else:
        print(__doc__)
