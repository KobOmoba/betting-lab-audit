"""Walk-forward backtest of the WHOLE 🟢 rule (auditor step 5). Paper research only.

Every past league match (football-data, Jul 2017 onward) gets the numbers it would have had before kick-off:
  model = Dixon-Coles refitted monthly on past games only (model.py) · bot = each team's previous 30 league games.
The live rule (one_list.py, 24 Nov) is then applied unchanged:
  bot AND model 85%+, model at most 96.5% · Over 1.5 needs both 88%+ (rule 54) · a team pick needs 2+ goals in 60%+
  of the team's last 30 (rule 42) · handicap +3 / win-or-draw & Over 1.5 use the price-band history (WG.HCP3 / DC15)
  · ONE pick per game: a win or Over 2.5 first if they pass, else the market with the highest lower-of-two number.
Reports:
  1. Season by season (Jul–Jun): picks, what we said, what won (Wilson 95%), per market.
  2. STRICT HOLD-OUT: for each season the pass bar is chosen ONLY from earlier seasons (lowest bar whose picks won 85%+
     there), then used on the new season. If the fixed 85% rule was tuned on hindsight, this is where it shows.
  3. 3.00 TICKETS: each day's picks in kick-off order, cut into tickets of combined fair odds 3.00+ (ticket_rule.py);
     how often a ticket lands v how often it should.
Limits: main European leagues only; the price-band tables and the 88% / 60% rules were set in Nov 2026 with all of this
history in view (in-sample), which is exactly why report 2 exists.
Usage: python3 audit/walkforward.py   -> audit/WALKFORWARD.md
"""
import math, os, sqlite3, sys
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model as MD, world_green as WG, ticket_rule as TR
from witnesses import wilson, pct
WORK = os.path.join(ROOT, 'audit', 'work'); os.makedirs(WORK, exist_ok=True)
LABEL = {'hwin': 'home win', 'awin': 'away win', 'o25': 'Over 2.5', 'o15': 'Over 1.5', 'hsc': 'home team to score',
         'asc': 'away team to score', 'hcp': 'underdog +3', 'dc': 'fav win-or-draw & Over 1.5'}


def load():
    con = sqlite3.connect(MD.DB)
    m = pd.read_sql("select league, date, time, home, away, hg, ag, odds_h, odds_d, odds_a from matches where hg is not null and ag is not null", con)
    m['date'] = pd.to_datetime(m.date)
    return m[m.date >= '2015-07-01'].sort_values(['date', 'time', 'home']).reset_index(drop=True)


def bot(m):
    h = pd.DataFrame(dict(i=m.index, league=m.league, date=m.date, team=m.home, gf=m.hg, ga=m.ag, side='h'))
    a = pd.DataFrame(dict(i=m.index, league=m.league, date=m.date, team=m.away, gf=m.ag, ga=m.hg, side='a'))
    t = pd.concat([h, a]).sort_values(['league', 'team', 'date', 'i']).reset_index(drop=True)
    t['scored'] = (t.gf > 0) * 1.0; t['two'] = (t.gf > 1) * 1.0; t['o15'] = (t.gf + t.ga >= 2) * 1.0; t['o25'] = (t.gf + t.ga >= 3) * 1.0
    t['win'] = (t.gf > t.ga) * 1.0; t['loss'] = (t.gf < t.ga) * 1.0
    g = t.groupby(['league', 'team'], sort=False)
    for c in ('scored', 'two', 'o15', 'o25', 'win', 'loss'):
        t['r_' + c] = g[c].transform(lambda s: s.shift(1).rolling(30, min_periods=10).mean())
    H = t[t.side == 'h'].set_index('i'); A = t[t.side == 'a'].set_index('i')
    return pd.DataFrame(dict(b_hwin=(H.r_win + A.r_loss) / 2, b_awin=(A.r_win + H.r_loss) / 2, b_o25=(H.r_o25 + A.r_o25) / 2,
                             b_o15=(H.r_o15 + A.r_o15) / 2, b_hsc=H.r_scored, b_asc=A.r_scored, two_h=H.r_two, two_a=A.r_two), index=m.index)


def model(m):
    cache = os.path.join(WORK, 'walkforward_model.csv')
    if os.path.exists(cache):
        return pd.read_csv(cache, index_col=0)
    out = {}
    for lg, g in m.groupby('league'):
        for ref in pd.date_range(max(g.date.min() + pd.Timedelta(days=400), pd.Timestamp('2017-07-01')), g.date.max(), freq='MS'):
            M = MD.fit(g, ref)
            if M is None:
                continue
            for r in g[(g.date >= ref) & (g.date < ref + pd.offsets.MonthBegin(1))].itertuples():
                p = MD.probs(M, r.home, r.away)
                if p:
                    out[r.Index] = dict(m_hwin=p['h'], m_awin=p['a'], m_o25=p['o25'], m_o15=p['o15'], m_hsc=p['hs'], m_asc=p['as_'],
                                        hm3=p['hm3'], am3=p['am3'], h1x=p['h1x_o15'], a1x=p['a1x_o15'])
        print(lg, len(out), flush=True)
    d = pd.DataFrame.from_dict(out, orient='index'); d.to_csv(cache)
    return d


def band(table, fo):
    return next((v for lo, hi, v in table if lo < fo <= hi), 0)


def wf_bands(m):
    """Price-band hit rates learned WALK-FORWARD: for season S, each band's rate uses only seasons before S
    (the live tables WG.HCP3 / DC15 were built with all history in view). Returns {(table, season, band_index): rate}."""
    x = m[(m.odds_h > 1) & (m.odds_a > 1)].copy()
    x['season'] = season_of(x.date); hfav = x.odds_h <= x.odds_a; fo = np.minimum(x.odds_h, x.odds_a)
    fav = np.where(hfav, x.hg, x.ag); dog = np.where(hfav, x.ag, x.hg)
    out = {}
    for name, table, won in (('hcp', WG.HCP3, fav - dog <= 2), ('dc', WG.DC15, (fav >= dog) & (x.hg + x.ag >= 2))):
        for i, (lo, hi, _) in enumerate(table):
            inb = (fo > lo) & (fo <= hi)
            for S in sorted(x.season.unique()):
                past = inb & (x.season < S)
                if past.sum() >= 200:
                    out[(name, S, i)] = float(won[past].mean())
    return out


def band_wf(B, name, table, season, fo):
    for i, (lo, hi, _) in enumerate(table):
        if lo < fo <= hi:
            return B.get((name, season, i), 0)
    return 0


def candidates(D, B=None):
    """Every market of every game with (bot, model, won), as the live engine sees it (before its pass rules).
    B = walk-forward band rates (else the live tables)."""
    rows = []
    for r in D.itertuples():
        h, a = r.hg, r.ag
        o = {'hwin': (r.b_hwin, r.m_hwin, h > a), 'awin': (r.b_awin, r.m_awin, a > h), 'o25': (r.b_o25, r.m_o25, h + a >= 3),
             'o15': (r.b_o15, r.m_o15, h + a >= 2), 'hsc': (r.b_hsc, r.m_hsc, h >= 1), 'asc': (r.b_asc, r.m_asc, a >= 1)}
        if r.odds_h == r.odds_h and r.odds_a == r.odds_a and r.odds_h and r.odds_a:
            hfav = r.odds_h <= r.odds_a; fo = min(r.odds_h, r.odds_a); fav, dog = (h, a) if hfav else (a, h)
            S = r.date.year - (r.date.month < 7)
            hb = band_wf(B, 'hcp', WG.HCP3, S, fo) if B is not None else band(WG.HCP3, fo)
            if hb:
                o['hcp'] = (hb, 1 - (r.hm3 if hfav else r.am3), fav - dog <= 2)
            db = band_wf(B, 'dc', WG.DC15, S, fo) if B is not None else band(WG.DC15, fo)
            if db:
                o['dc'] = (db, r.h1x if hfav else r.a1x, fav >= dog and h + a >= 2)
        for k, (b, mm, won) in o.items():
            if b == b and mm == mm:
                rows.append((r.Index, k, float(b), float(mm), bool(won), r.two_h, r.two_a))
    return pd.DataFrame(rows, columns=['g', 'kind', 'bot', 'model', 'won', 'two_h', 'two_a'])


def apply_rule(C, bar=.85, o15_bar=.88):
    c = C[(C.bot >= bar) & (C.model >= bar) & (C.model <= .965)].copy()
    c = c[(c.kind != 'o15') | (np.minimum(c.bot, c.model) >= max(o15_bar, bar))]
    c = c[~((c.kind == 'hsc') & (c.two_h < .60)) & ~((c.kind == 'asc') & (c.two_a < .60))]
    c['said'] = np.where(c.kind.isin(['hcp', 'dc']), np.minimum(c.bot, c.model), np.minimum(c.bot, c.model))
    c['pri'] = np.where(c.kind.isin(['hwin', 'awin']), 2, np.where(c.kind == 'o25', 1, 0))
    c = c.sort_values(['g', 'pri', 'said'], ascending=[True, False, False])
    return c.drop_duplicates('g')                                   # ONE pick per game


def season_of(d):
    return d.dt.year - (d.dt.month < 7)


def line(p):
    n = len(p); w = int(p.won.sum()); lo, hi = wilson(w, n)
    return f'{n:,} | {pct(p.said.mean()) if n else "–"} | {pct(w / n) if n else "–"} | {pct(lo)}–{pct(hi)} | {(w / n - p.said.mean()) if n else 0:+.1%}'


def tickets(P):
    """Daily 3.00 tickets of fair legs in kick-off order; a ticket lands if every leg wins."""
    out = []
    for day, p in P.sort_values(['date', 'time']).groupby('date'):
        fair = list(1 / p.said.values)
        if not fair:
            continue
        tk, tko = TR.tickets(fair)
        for t in sorted(set(tk)):
            legs = p[[x == t for x in tk]]
            out.append(dict(day=day, legs=len(legs), odds=tko[t - 1], should=float(np.prod(legs.said.values)), landed=bool(legs.won.all())))
    return pd.DataFrame(out)


def main():
    m = load()
    D = m.join(bot(m)).join(model(m))
    D = D[D.date >= '2017-07-01']
    C = candidates(D, wf_bands(m))                                # price bands learned from earlier seasons only
    C = C.join(D[['date', 'time']], on='g'); C['season'] = season_of(C.date)
    P = apply_rule(C)
    seasons = sorted(P.season.unique())
    L = ['# Walk-forward backtest of the whole 🟢 rule (auditor step 5)', '',
         f'_Built {pd.Timestamp.utcnow():%Y-%m-%d %H:%M} UTC · {len(D):,} league matches, Jul 2017 – {D.date.max():%b %Y} · '
         'every number rebuilt from games played BEFORE kick-off, price-band rates included (learned from earlier seasons only) · "said" = the 🟢 number (lower of bot and model)._', '',
         '## 1. Season by season (the live rule, unchanged)', '', '| Season | Picks | Said | Won | Wilson 95% | Gap |', '|---|---|---|---|---|---|']
    for s in seasons:
        L.append(f'| {s}/{str(s + 1)[2:]} | ' + line(P[P.season == s]) + ' |')
    L.append('| **all** | ' + line(P) + ' |')
    Q = apply_rule(C[~C.kind.isin(['hcp', 'dc'])])
    L += ['', '**Without the price-band markets** (handicap +3 and win-or-draw & Over 1.5 left out, so every pick rests on bot + model alone):', '',
          '| Season | Picks | Said | Won | Wilson 95% | Gap |', '|---|---|---|---|---|---|']
    for s_ in seasons:
        L.append(f'| {s_}/{str(s_ + 1)[2:]} | ' + line(Q[Q.season == s_]) + ' |')
    L.append('| **all** | ' + line(Q) + ' |')
    L += ['', '**By market (all seasons):**', '', '| Market | Picks | Said | Won | Wilson 95% | Gap |', '|---|---|---|---|---|---|']
    for k in LABEL:
        p = P[P.kind == k]
        if len(p):
            L.append(f'| {LABEL[k]} | ' + line(p) + ' |')
    # 2. strict hold-out bar
    L += ['', '## 2. Strict hold-out: each season\'s bar is chosen from EARLIER seasons only', '',
          'Bar = the lowest level (80%–92%) whose picks won 85%+ in all earlier seasons together; then used, untouched, on the new season.', '',
          '| Season | Bar learned | Picks | Said | Won | Wilson 95% | Gap | Fixed 85% rule won |', '|---|---|---|---|---|---|---|---|']
    grid = [round(x, 2) for x in np.arange(.80, .925, .01)]
    held = []
    for i, s in enumerate(seasons):
        if i < 2:
            continue                                                 # need two earlier seasons to learn from
        past = C[C.season < s]
        bar = next((b for b in grid if len(q := apply_rule(past, b, max(.88, b))) >= 200 and q.won.mean() >= .85), grid[-1])
        p = apply_rule(C[C.season == s], bar, max(.88, bar)); held.append(p)
        fx = P[P.season == s]
        L.append(f'| {s}/{str(s + 1)[2:]} | {bar:.0%} | ' + line(p) + f' | {pct(fx.won.mean()) if len(fx) else "–"} |')
    if held:
        L.append('| **all held-out** | | ' + line(pd.concat(held)) + ' | |')
    # 3. tickets
    T = tickets(P)
    L += ['', '## 3. 3.00 tickets (each day\'s picks in kick-off order, fair legs)', '']
    if len(T):
        w = int(T.landed.sum()); lo, hi = wilson(w, len(T))
        L.append(f'- {len(T):,} tickets · {T.legs.mean():.1f} legs on average · combined fair odds {T.odds.mean():.2f} · '
                 f'should land {T.should.mean():.0%} · **landed {w / len(T):.0%}** (Wilson 95% {pct(lo)}–{pct(hi)})')
        for s in sorted(T.day.dt.year.unique())[-3:]:
            t = T[T.day.dt.year == s]
            L.append(f'- {s}: {len(t)} tickets · should {t.should.mean():.0%} · landed {t.landed.mean():.0%}')
    L += ['', '## Honest limits', '- Main European leagues (football-data) only; world leagues and cups are not in this test.',
          '- The price-band tables (handicap +3, win-or-draw & Over 1.5) and the 88% / 60% rules were set with this history in view: '
          'report 2 is the out-of-sample check for the bar; the bands are not re-learned here.',
          '- No SportyBet price filter (no historical SportyBet prices); CLV (step 2) covers prices going forward.']
    open(os.path.join(ROOT, 'audit', 'WALKFORWARD.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
