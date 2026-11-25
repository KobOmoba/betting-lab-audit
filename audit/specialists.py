"""Specialist bots (Bayo 25 Nov: "Each bot will think according to the market it has, winning bot thinks along winning, goals bot along goals
GG along GG line etc"). Each market gets its OWN evidence, from league results known before kick-off, and its own walk-forward fit
(each year learned only from earlier years). Tested against real results and against the model.
Usage: python3 audit/specialists.py -> audit/SPECIALISTS.md and audit/SPECIALISTS_COEFS.json
"""
import json, os, sys
from collections import defaultdict, deque
import numpy as np, pandas as pd
AUD = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AUD)
import walkforward as WF
from witnesses import wilson, pct, logreg


def team_stats(m):
    """Per match, BEFORE kick-off: each team's record over its last 19 games, its last 10 at this venue, and its last 6."""
    m = m.sort_values(['date', 'time'])
    allg = defaultdict(lambda: deque(maxlen=19)); ven = defaultdict(lambda: deque(maxlen=10)); rows = []
    for r in m.itertuples():
        H, A = allg[(r.league, r.home)], allg[(r.league, r.away)]; HH, AA = ven[(r.league, r.home, 'h')], ven[(r.league, r.away, 'a')]
        if len(H) >= 8 and len(A) >= 8 and len(HH) >= 4 and len(AA) >= 4:
            f = lambda d, i: float(np.mean([x[i] for x in d]))
            row = {'i': r.Index}
            for tag, d in (('h', H), ('a', A), ('hh', HH), ('aa', AA)):
                row.update({f'{tag}_gf': f(d, 0), f'{tag}_ga': f(d, 1), f'{tag}_pts': f(d, 2), f'{tag}_scored': f(d, 3), f'{tag}_conc': f(d, 4),
                            f'{tag}_o25': f(d, 5), f'{tag}_o15': f(d, 6), f'{tag}_gg': f(d, 7), f'{tag}_unb': f(d, 8)})
            row['h_f6'] = float(np.mean([x[2] for x in list(H)[-6:]])); row['a_f6'] = float(np.mean([x[2] for x in list(A)[-6:]]))
            rows.append(row)
        if pd.notna(r.hg) and pd.notna(r.ag):
            for d, gf, ga in ((H, r.hg, r.ag), (A, r.ag, r.hg), (HH, r.hg, r.ag), (AA, r.ag, r.hg)):
                pts = 3 if gf > ga else 1 if gf == ga else 0
                d.append((gf, ga, pts, gf > 0, ga > 0, gf + ga > 2, gf + ga > 1, gf > 0 and ga > 0, gf >= ga))
    return pd.DataFrame(rows).set_index('i')


# each specialist: the question it answers, the outcome, and ITS OWN evidence
SPEC = {
    'Home win':      (lambda d: d.hg > d.ag, ['hh_pts', 'aa_pts', 'h_pts', 'a_pts', 'hh_gf', 'hh_ga', 'aa_gf', 'aa_ga', 'h_f6', 'a_f6'], 'm_hwin'),
    'Away win':      (lambda d: d.ag > d.hg, ['aa_pts', 'hh_pts', 'a_pts', 'h_pts', 'aa_gf', 'aa_ga', 'hh_gf', 'hh_ga', 'a_f6', 'h_f6'], 'm_awin'),
    'Home or Draw':  (lambda d: d.hg >= d.ag, ['hh_unb', 'aa_pts', 'h_unb', 'a_pts', 'hh_ga', 'aa_gf', 'h_f6', 'a_f6'], None),
    'Draw or Away':  (lambda d: d.ag >= d.hg, ['aa_unb', 'hh_pts', 'a_unb', 'h_pts', 'aa_ga', 'hh_gf', 'a_f6', 'h_f6'], None),
    'Over 1.5':      (lambda d: d.hg + d.ag > 1, ['hh_o15', 'aa_o15', 'h_o15', 'a_o15', 'hh_gf', 'hh_ga', 'aa_gf', 'aa_ga'], 'm_o15'),
    'Over 2.5':      (lambda d: d.hg + d.ag > 2, ['hh_o25', 'aa_o25', 'h_o25', 'a_o25', 'hh_gf', 'hh_ga', 'aa_gf', 'aa_ga'], 'm_o25'),
    'GG':            (lambda d: (d.hg > 0) & (d.ag > 0), ['hh_gg', 'aa_gg', 'hh_scored', 'hh_conc', 'aa_scored', 'aa_conc', 'h_gg', 'a_gg'], None),
    'Home to score': (lambda d: d.hg > 0, ['hh_scored', 'hh_gf', 'aa_conc', 'aa_ga', 'h_scored', 'a_conc'], 'm_hsc'),
    'Away to score': (lambda d: d.ag > 0, ['aa_scored', 'aa_gf', 'hh_conc', 'hh_ga', 'a_scored', 'h_conc'], 'm_asc'),
}


def walk(X, y, years):
    out = np.full(len(y), np.nan)
    for yr in sorted(set(years)):
        tr, te = years < yr, years == yr
        if tr.sum() < 5000:
            continue
        w, _, _ = logreg(X[tr], y[tr])
        out[te] = 1 / (1 + np.exp(-np.column_stack([np.ones(te.sum()), X[te]]) @ w))
    return out


def main():
    m = WF.load(); m = m[m.hg.notna()]
    D = m.join(team_stats(m), how='inner').join(WF.model(m)); D = D[D.date >= '2017-07-01']
    yrs = D.date.dt.year.values; T0 = (D.date >= '2019-07-01').values
    L = ['# Specialist bots: each market thinks in its own language', '',
         f'_Built {pd.Timestamp.now("UTC"):%Y-%m-%d %H:%M} UTC · walk-forward · tested on {T0.sum():,} league games Jul 2019 – {D.date.max():%b %Y} · '
         'results = final scores · Bayo 25 Nov: "winning bot thinks along winning, goals bot along goals, GG along GG line"._', '',
         '| Bot | Its own evidence | Brier: specialist | Brier: model | When it says 80%+: games, said → won | When it says 85%+: games, said → won |',
         '|---|---|---|---|---|---|']
    coefs = {}
    for name, (fy, cols, mc) in SPEC.items():
        y = fy(D).values.astype(float); X = D[cols].values.astype(float)
        p = walk(X, y, yrs); ok = T0 & ~np.isnan(p)
        bs = ((p[ok] - y[ok]) ** 2).mean()
        bm = f"{((D[mc].values[ok] - y[ok]) ** 2)[~np.isnan(D[mc].values[ok])].mean():.4f}" if mc else '–'
        def band(lo):
            s = ok & (p >= lo)
            return f'{s.sum():,}, {pct(p[s].mean())} → {pct(y[s].mean())}' if s.sum() else '–'
        L.append(f"| **{name}** | {', '.join(cols)} | {bs:.4f} | {bm} | {band(.8)} | {band(.85)} |")
        w, _, _ = logreg(X, y); coefs[name] = dict(features=cols, coef=[round(float(x), 5) for x in w])
    L += ['', '## How to read', '- Each bot uses only the evidence that fits its question (e.g. GG uses how often each side scores AND concedes).',
          '- Brier: lower = closer to real results. The model column shows the same market from our goal model, where it has one.',
          '- "said → won" shows whether a bot is honest at the top end, where tickets are built.',
          '- Feature names: hh = home team in its last 10 HOME games, aa = away team in its last 10 AWAY games, h/a = last 19 games; '
          'gf/ga = goals for/against per game; scored/conc = share of games it scored / conceded; o15/o25/gg = share of its games with that outcome; '
          'unb = share unbeaten; pts = points per game; f6 = points per game in the last 6.',
          '- Limits: league games only; no injuries or money-at-stake yet (cups: see EUROPE_MONEY.md).']
    open(os.path.join(AUD, 'SPECIALISTS.md'), 'w').write('\n'.join(L) + '\n')
    json.dump(dict(note='Specialist bots (Bayo 25 Nov). p = 1/(1+exp(-(c0 + sum ci*xi))), coef[0] = intercept; features as in SPECIALISTS.md.',
                   min_history='8+ league games each, 4+ home (home team), 4+ away (away team)', bots=coefs),
              open(os.path.join(AUD, 'SPECIALISTS_COEFS.json'), 'w'), indent=1)
    print('\n'.join(L[:16]))


if __name__ == '__main__':
    main()
