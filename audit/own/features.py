"""Phase 4 (Level 8, AI Researcher): turn Bayo's football ideas into numbers and test them against the model AND the market.
Usage: python3 features.py   -> FEATURES.md (+ data/features.csv)
Ideas tested (from BAYO_SCHOOL.md / chats), built only from information known BEFORE kick-off:
  rest      Rotation / tiredness: days since each team's last league game (short rest = rotation risk).
  size      Club size: points per game over the last 2 years (big club >= 2.0 ppg).
  form      Mood / momentum: points in last 5 games minus the team's 2-year average (hot or cold streak).
  volatile  Consistency (Bayo: 'only Bayern stays on point'): spread of goal difference over the last 10 games.
  bounce    Reaction after a heavy defeat (lost by 3+ last time).
  pressure  Priority: late season (75%+ of games played) and the team is in the title race (top 2),
            the relegation fight (bottom 4) or mid-table with nothing to play for.
Test: in each bucket, compare what happened with what the model said and what the bookmaker said.
A real edge must beat the MARKET (not just the model), in BOTH halves of history (before / after July 2022),
with 300+ games in each half. Paper money only: this decides what the agents look at, nothing is bet automatically."""
import os, sqlite3
from collections import defaultdict
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
SPLIT = '2022-07-01'


def build():
    con = sqlite3.connect(os.path.join(HERE, 'data', 'matches.db'))
    m = pd.read_sql('select league, season, date, home, away, hg, ag from matches where hg is not null', con)
    m = m.sort_values('date').reset_index(drop=True)
    hist = defaultdict(list)                     # team -> [(date, gf, ga, pts)]
    table = defaultdict(lambda: defaultdict(lambda: [0, 0, 0]))   # (league, season) -> team -> [pts, gd, played]
    out = []
    for r in m.itertuples():
        d = pd.Timestamp(r.date)
        tb = table[(r.league, r.season)]
        tb[r.home]; tb[r.away]                   # register teams
        n = len(tb); rounds = max(2 * (n - 1), 1)
        order = sorted(tb, key=lambda t: (-tb[t][0], -tb[t][1]))
        row = dict(league=r.league, date=r.date, home=r.home, away=r.away)
        for side, t in (('h', r.home), ('a', r.away)):
            hs = hist[t]
            prev = [x for x in hs[-60:] if (d - x[0]).days <= 730]
            row[f'rest_{side}'] = (d - hs[-1][0]).days if hs else np.nan
            ppg = np.mean([x[3] for x in prev]) if len(prev) >= 10 else np.nan
            row[f'size_{side}'] = ppg
            row[f'form_{side}'] = (np.mean([x[3] for x in hs[-5:]]) - ppg) if len(prev) >= 10 else np.nan
            row[f'vol_{side}'] = np.std([x[1] - x[2] for x in hs[-10:]]) if len(hs) >= 10 else np.nan
            row[f'bounce_{side}'] = int(bool(hs) and hs[-1][2] - hs[-1][1] >= 3 and (d - hs[-1][0]).days <= 21)
            pos = order.index(t) + 1
            late = tb[t][2] >= 0.75 * rounds and n >= 10
            row[f'press_{side}'] = ('none' if not late else 'title' if pos <= 2 else 'relegation' if pos > n - 4 else 'mid')
        out.append(row)
        ph, pa = (3, 0) if r.hg > r.ag else (1, 1) if r.hg == r.ag else (0, 3)
        hist[r.home].append((d, r.hg, r.ag, ph)); hist[r.away].append((d, r.ag, r.hg, pa))
        for t, p, gd in ((r.home, ph, r.hg - r.ag), (r.away, pa, r.ag - r.hg)):
            tb[t][0] += p; tb[t][1] += gd; tb[t][2] += 1
    f = pd.DataFrame(out)
    b = pd.read_csv(os.path.join(HERE, 'data', 'model_backtest.csv'))
    b['date'] = pd.to_datetime(b.date).dt.strftime('%Y-%m-%d')
    x = b.merge(f, on=['league', 'date', 'home', 'away'], how='inner')
    x.to_csv(os.path.join(HERE, 'data', 'features.csv'), index=False)
    return x


def buckets(x):
    """name -> boolean mask over x."""
    B = {}
    rmin = np.minimum(x.rest_h, x.rest_a)
    B['Home team short rest (≤3 days)'] = x.rest_h <= 3
    B['Away team short rest (≤3 days)'] = x.rest_a <= 3
    B['Home rested 7+ days more than away'] = (x.rest_h - x.rest_a) >= 7
    B['Big club at home (2.0+ ppg)'] = x.size_h >= 2.0
    B['Big club away (2.0+ ppg)'] = x.size_a >= 2.0
    B['Home hot streak (form +0.8)'] = x.form_h >= 0.8
    B['Home cold streak (form -0.8)'] = x.form_h <= -0.8
    B['Away hot streak (form +0.8)'] = x.form_a >= 0.8
    B['Away cold streak (form -0.8)'] = x.form_a <= -0.8
    B['Home team volatile (top 20%)'] = x.vol_h >= x.vol_h.quantile(.8)
    B['Home team steady (bottom 20%)'] = x.vol_h <= x.vol_h.quantile(.2)
    B['Both teams steady'] = (x.vol_h <= x.vol_h.quantile(.3)) & (x.vol_a <= x.vol_a.quantile(.3))
    B['Home bounce-back (lost by 3+ last game)'] = x.bounce_h == 1
    B['Away bounce-back (lost by 3+ last game)'] = x.bounce_a == 1
    for p in ('title', 'relegation', 'mid'):
        B[f'Late season: home in {p} spot'] = x.press_h == p
        B[f'Late season: away in {p} spot'] = x.press_a == p
    B['Late season: home fighting, away mid-table'] = x.press_h.isin(['title', 'relegation']) & (x.press_a == 'mid')
    B['Late season: away fighting, home mid-table'] = x.press_a.isin(['title', 'relegation']) & (x.press_h == 'mid')
    B['Bundesliga (Bayo: only Bayern steady)'] = x.league == 'Germany Bundesliga'
    B['Bayern at home'] = x.home == 'Bayern Munich'
    B['Bayern away'] = x.away == 'Bayern Munich'
    del rmin
    return B


def market(x):
    s = 1 / x.odds_h + 1 / x.odds_d + 1 / x.odds_a
    x['mk_h'] = (1 / x.odds_h) / s; x['mk_a'] = (1 / x.odds_a) / s
    x['mk_o25'] = (1 / x.odds_o25) / (1 / x.odds_o25 + 1 / x.odds_u25)
    x['y_h'] = (x.hg > x.ag).astype(int); x['y_a'] = (x.ag > x.hg).astype(int); x['y_o25'] = ((x.hg + x.ag) > 2.5).astype(int)
    return x


TESTS = (('Home win', 'y_h', 'h', 'mk_h', 'odds_h'), ('Away win', 'y_a', 'a', 'mk_a', 'odds_a'), ('Over 2.5', 'y_o25', 'o25', 'mk_o25', 'odds_o25'),
         ('Under 2.5', None, None, None, 'odds_u25'))


def stat(s, y, mp, kp, oc):
    if y is None:   # under 2.5 = mirror of over
        yy, mm, kk = 1 - s.y_o25, 1 - s.o25, 1 - s.mk_o25
    else:
        yy, mm, kk = s[y], s[mp], s[kp]
    o = s.dropna(subset=[oc])
    yo = (1 - o.y_o25) if y is None else o[y]
    ko = (1 - o.mk_o25) if y is None else o[kp]
    roi = (yo * o[oc]).sum() / len(o) - 1 if len(o) else np.nan
    return dict(n=len(s), act=yy.mean(), model=mm.mean(), n_odds=len(o), mkt=ko.mean() if len(o) else np.nan,
                act_o=yo.mean() if len(o) else np.nan, roi=roi)


def main():
    x = market(build())
    B = buckets(x)
    early, late = x.date < SPLIT, x.date >= SPLIT
    L = ['# FEATURES.md: Phase 4, testing Bayo\'s ideas as numbers (paper only)', '',
         f'{len(x):,} league matches (2017–2026) with the model\'s prediction. Built with `features.py`.',
         'For each idea: **Actual** v **Model** (Dixon-Coles) v **Market** (bookmaker, games with odds only).',
         'Edge test: beats the market by 2+ points in BOTH halves (before / after July 2022), with ROI > 0 in both and 150+ priced games each.', '']
    winners, rows = [], []
    for name, mask in B.items():
        mask = mask.fillna(False)
        if mask.sum() < 300:
            continue
        for lab, y, mp, kp, oc in TESTS:
            a, e, l = stat(x[mask], y, mp, kp, oc), stat(x[mask & early], y, mp, kp, oc), stat(x[mask & late], y, mp, kp, oc)
            rows.append((name, lab, a, e, l))
            ok = all(h['n_odds'] >= 150 and h['act_o'] - h['mkt'] >= 0.02 and h['roi'] > 0 for h in (e, l))
            if ok:
                winners.append((name, lab, a, e, l))
    L += ['## ✅ Ideas that beat the market in both halves', '']
    if winners:
        L += ['| Idea | Bet | Games | Actual | Model | Market | ROI early | ROI late |', '|---|---|---|---|---|---|---|---|']
        for name, lab, a, e, l in winners:
            L.append(f"| {name} | {lab} | {a['n']:,} | {a['act']:.0%} | {a['model']:.0%} | {a['mkt']:.0%} | {e['roi']:+.1%} | {l['roi']:+.1%} |")
    else:
        L.append('None. No idea, on its own, beat the bookmaker in both halves.')
    L += ['', '## Where the MODEL is wrong (actual v model 3+ points, both halves): fix the base number', '',
          '| Idea | Bet | Games | Actual | Model | Gap |', '|---|---|---|---|---|---|']
    for name, lab, a, e, l in rows:
        if abs(e['act'] - e['model']) >= .03 and abs(l['act'] - l['model']) >= .03 and np.sign(e['act'] - e['model']) == np.sign(l['act'] - l['model']):
            L.append(f"| {name} | {lab} | {a['n']:,} | {a['act']:.0%} | {a['model']:.0%} | {a['act'] - a['model']:+.0%} |")
    L += ['', '## Full table (priced games: actual v market, ROI of backing every game)', '',
          '| Idea | Bet | Priced games | Actual | Market | ROI | ROI early | ROI late |', '|---|---|---|---|---|---|---|---|']
    for name, lab, a, e, l in rows:
        if a['n_odds'] >= 100:
            L.append(f"| {name} | {lab} | {a['n_odds']:,} | {a['act_o']:.0%} | {a['mkt']:.0%} | {a['roi']:+.1%} | {e['roi']:+.1%} | {l['roi']:+.1%} |")
    open(os.path.join(HERE, 'FEATURES.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[:60]))


if __name__ == '__main__':
    main()
