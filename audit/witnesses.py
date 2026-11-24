"""Two witnesses or one? (auditor step 4). Paper research only.

For every past league match (football-data, 2017 onward) both numbers are rebuilt exactly as they stood BEFORE kick-off:
  model = the Dixon-Coles goals model (model.py), refitted at the start of each month on past games only (no look-ahead)
  bot   = each team's previous 30 league games (same formulas as one_list.py / world_green.bot), at least 10 games
Then, per market: how alike are the two numbers (Pearson, Spearman), and the questions that matter:
  - when they disagree at 85%, who is right? (both / model only / bot only)
  - given the model's number, does the bot still tell us something? (hit rate split by the bot inside each model band;
    logistic regression won ~ logit(model) + logit(bot), likelihood-ratio test for the bot)
  - Brier score: model alone, bot alone, average, lower of the two (our 🟢 rule)
Both eras are reported separately: before Jul 2025 and from Jul 2025 (Bayo's "both eras" rule).
Usage: python3 audit/witnesses.py   (needs data/matches.db: python3 matchdb.py)  -> audit/WITNESSES.md
"""
import math, os, sqlite3, sys
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import model as MD
WORK = os.path.join(ROOT, 'audit', 'work'); os.makedirs(WORK, exist_ok=True)
MARKETS = [('o15', 'match Over 1.5'), ('o25', 'match Over 2.5'), ('hsc', 'home team to score'), ('asc', 'away team to score'),
           ('hwin', 'home win'), ('awin', 'away win')]
ERA = pd.Timestamp('2025-07-01')


def load():
    con = sqlite3.connect(MD.DB)
    m = pd.read_sql("select league, date, home, away, hg, ag from matches where hg is not null and ag is not null", con)
    m['date'] = pd.to_datetime(m.date)
    return m[m.date >= '2015-07-01'].sort_values(['date', 'home']).reset_index(drop=True)


def bot_columns(m):
    """Each team's rates over its previous 30 league games (current game excluded), joined back to home and away."""
    h = pd.DataFrame(dict(i=m.index, league=m.league, date=m.date, team=m.home, gf=m.hg, ga=m.ag, side='h'))
    a = pd.DataFrame(dict(i=m.index, league=m.league, date=m.date, team=m.away, gf=m.ag, ga=m.hg, side='a'))
    t = pd.concat([h, a]).sort_values(['league', 'team', 'date', 'i']).reset_index(drop=True)
    t['scored'] = (t.gf > 0).astype(float); t['o15'] = (t.gf + t.ga >= 2).astype(float); t['o25'] = (t.gf + t.ga >= 3).astype(float)
    t['win'] = (t.gf > t.ga).astype(float); t['loss'] = (t.gf < t.ga).astype(float)
    g = t.groupby(['league', 'team'], sort=False)
    for c in ('scored', 'o15', 'o25', 'win', 'loss'):
        t['r_' + c] = g[c].transform(lambda s: s.shift(1).rolling(30, min_periods=10).mean())
    H = t[t.side == 'h'].set_index('i'); A = t[t.side == 'a'].set_index('i')
    b = pd.DataFrame(index=m.index)
    b['bot_o15'] = (H.r_o15 + A.r_o15) / 2; b['bot_o25'] = (H.r_o25 + A.r_o25) / 2
    b['bot_hsc'] = H.r_scored; b['bot_asc'] = A.r_scored
    b['bot_hwin'] = (H.r_win + A.r_loss) / 2; b['bot_awin'] = (A.r_win + H.r_loss) / 2
    return b


def model_columns(m):
    cache = os.path.join(WORK, 'witness_model.csv')
    if os.path.exists(cache):
        return pd.read_csv(cache, index_col=0)
    out = {}
    for lg, g in m.groupby('league'):
        months = pd.date_range(max(g.date.min() + pd.Timedelta(days=400), pd.Timestamp('2017-07-01')), g.date.max(), freq='MS')
        for ref in months:
            M = MD.fit(g, ref)
            if M is None:
                continue
            test = g[(g.date >= ref) & (g.date < ref + pd.offsets.MonthBegin(1))]
            for r in test.itertuples():
                p = MD.probs(M, r.home, r.away)
                if p:
                    out[r.Index] = dict(mod_o15=p['o15'], mod_o25=p['o25'], mod_hsc=p['hs'], mod_asc=p['as_'], mod_hwin=p['h'], mod_awin=p['a'])
        print(lg, len(out), flush=True)
    d = pd.DataFrame.from_dict(out, orient='index'); d.to_csv(cache)
    return d


def outcomes(m):
    return pd.DataFrame(dict(won_o15=(m.hg + m.ag >= 2), won_o25=(m.hg + m.ag >= 3), won_hsc=m.hg > 0, won_asc=m.ag > 0,
                             won_hwin=m.hg > m.ag, won_awin=m.ag > m.hg), index=m.index).astype(int)


# ---------------------------------------------------------------- statistics
def wilson(w, n, z=1.96):
    if not n:
        return float('nan'), float('nan')
    p = w / n; d = 1 + z * z / n; c = p + z * z / (2 * n); s = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (c - s) / d, (c + s) / d


def logit(p):
    p = np.clip(p, 1e-4, 1 - 1e-4); return np.log(p / (1 - p))


def logreg(X, y, iters=50):
    """Plain Newton-Raphson logistic regression. Returns (coefficients, standard errors, log-likelihood)."""
    X = np.column_stack([np.ones(len(X)), X]); b = np.zeros(X.shape[1])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-X @ b)); W = p * (1 - p)
        H = X.T @ (X * W[:, None]) + 1e-9 * np.eye(len(b)); g = X.T @ (y - p)
        step = np.linalg.solve(H, g); b += step
        if np.abs(step).max() < 1e-8:
            break
    p = np.clip(1 / (1 + np.exp(-X @ b)), 1e-12, 1 - 1e-12)
    se = np.sqrt(np.diag(np.linalg.inv(H)))
    return b, se, float((y * np.log(p) + (1 - y) * np.log(1 - p)).sum())


def pct(x):
    return '–' if x != x else f'{x:.0%}'


def analyse(D, k, name):
    d = D[[f'mod_{k}', f'bot_{k}', f'won_{k}', 'date']].dropna()
    d.columns = ['mod', 'bot', 'won', 'date']
    if len(d) < 500:
        return [f'### {name}', f'- too few games ({len(d)})', '']
    pear = d['mod'].corr(d['bot']); spear = d['mod'].corr(d['bot'], method='spearman')
    hi = d[(d['mod'] >= .8) | (d['bot'] >= .8)]
    hpear = hi['mod'].corr(hi['bot']) if len(hi) > 30 else float('nan')
    L = [f'### {name}', f'- {len(d):,} games · correlation model v bot: **Pearson {pear:.2f}**, Spearman {spear:.2f} · '
         f'in the high zone (either 80%+): Pearson {hpear:.2f} on {len(hi):,} games']
    # disagreement at 85%
    rows = ['| At 85% | Games | Model says | Bot says | Won | Wilson 95% |', '|---|---|---|---|---|---|']
    for lab, msk in (('both 85%+ (our 🟢 rule)', (d['mod'] >= .85) & (d['bot'] >= .85)), ('model only', (d['mod'] >= .85) & (d['bot'] < .85)),
                     ('bot only', (d['mod'] < .85) & (d['bot'] >= .85))):
        s = d[msk]; w = int(s.won.sum()); lo, up = wilson(w, len(s))
        rows.append(f'| {lab} | {len(s):,} | {pct(s["mod"].mean()) if len(s) else "–"} | {pct(s.bot.mean()) if len(s) else "–"} | '
                    f'{pct(w / len(s)) if len(s) else "–"} | {pct(lo)}–{pct(up)} |')
    L += ['', *rows, '']
    # bot inside model bands
    rows = ['| Model band | Bot 85%+ : games, won | Bot below 85% : games, won |', '|---|---|---|']
    for lo_, up_ in ((.8, .85), (.85, .9), (.9, .95), (.95, 1.01)):
        s = d[(d['mod'] >= lo_) & (d['mod'] < up_)]
        if len(s) < 30:
            continue
        a, b = s[s.bot >= .85], s[s.bot < .85]
        rows.append(f'| {pct(lo_)}–{pct(min(up_, 1))} | {len(a):,}, {pct(a.won.mean()) if len(a) else "–"} | {len(b):,}, {pct(b.won.mean()) if len(b) else "–"} |')
    if len(rows) > 2:
        L += ['Does the bot add anything once we know the model? (same model band, split by the bot)', '', *rows, '']
    # logistic regression + Brier
    y = d.won.values.astype(float)
    b1, se1, ll1 = logreg(logit(d['mod'].values)[:, None], y)
    b2, se2, ll2 = logreg(np.column_stack([logit(d['mod'].values), logit(d.bot.values)]), y)
    lr = 2 * (ll2 - ll1)
    br = {lab: float(((p - y) ** 2).mean()) for lab, p in (('model', d['mod'].values), ('bot', d.bot.values),
          ('average', (d['mod'].values + d.bot.values) / 2), ('lower of the two', np.minimum(d['mod'].values, d.bot.values)))}
    best = min(br, key=br.get)
    L.append(f'- Logistic test: bot weight {b2[2]:+.2f} (± {1.96 * se2[2]:.2f}) next to model weight {b2[1]:+.2f}; '
             f'likelihood-ratio {lr:.1f} (above 3.8 = the bot adds real information at 95%)')
    L.append('- Brier (lower is better): ' + ' · '.join(f'{k_} {v:.4f}' for k_, v in br.items()) + f' → best: **{best}**')
    # eras
    for lab, s in (('before Jul 2025', d[d.date < ERA]), ('from Jul 2025', d[d.date >= ERA])):
        both = s[(s['mod'] >= .85) & (s.bot >= .85)]; mo = s[(s['mod'] >= .85) & (s.bot < .85)]
        L.append(f'- {lab}: correlation {s["mod"].corr(s.bot):.2f} · both 85%+ won {pct(both.won.mean()) if len(both) else "–"} ({len(both):,}) · '
                 f'model only won {pct(mo.won.mean()) if len(mo) else "–"} ({len(mo):,})')
    return L + ['']


def main():
    m = load()
    print('matches', len(m), flush=True)
    D = m[['date']].join(bot_columns(m)).join(model_columns(m)).join(outcomes(m))
    D = D[D.date >= '2017-07-01']
    L = ['# Two witnesses or one? (auditor step 4)', '',
         f'_Built {pd.Timestamp.utcnow():%Y-%m-%d %H:%M} UTC from {len(D):,} league matches (football-data, Jul 2017 – {D.date.max():%b %Y}). '
         'Model refitted monthly on past games only; bot = each team\'s previous 30 league games. Nothing here was known after kick-off._', '']
    for k, name in MARKETS:
        L += analyse(D, k, name)
    L += ['## How to read this', '- **Correlation near 1** = the two numbers move together: "both agree" adds little.',
          '- **"Model only" winning as often as "both"** = the bot filter mostly throws away good picks.',
          '- **Bot only winning less** = the model is the stronger witness.',
          '- **Logistic test**: the bot\'s weight next to the model; if its likelihood-ratio is small, the bot repeats the model.',
          '- Live 🟢 uses the LOWER of the two numbers; the Brier line shows whether that beats the model alone.',
          '- Limits: main European leagues only (football-data); world leagues (BetExplorer) and cups are not in this test.']
    open(os.path.join(ROOT, 'audit', 'WITNESSES.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[:40]))


if __name__ == '__main__':
    main()
