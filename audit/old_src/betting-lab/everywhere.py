"""Research (Bayo, 13 Nov 2026): 'go everywhere, do everything; life isn't 0s and 1s.'
Every league x every market x every price bucket, learned season by season (walk-forward, no hindsight),
each gap gets a shrunk edge estimate (between 0 and 1 of what history shows), stake = fractional Kelly on that edge,
compounded from NGN 10,000. Average bookmaker odds (like SportyBet). Paper research only.
Usage: python3 everywhere.py [prior_k] [kelly_frac]   -> prints the run; EVERYWHERE.md holds the write-up."""
import glob, os, sys, warnings
import numpy as np, pandas as pd
warnings.filterwarnings('ignore')
H = os.path.dirname(os.path.abspath(__file__))


def col(x, *names):
    out = pd.Series(np.nan, index=x.index)
    for n in names:
        if n in x:
            out = out.fillna(pd.to_numeric(x[n], errors='coerce'))
    return out


def load():
    rows = []
    for f in glob.glob(f'{H}/data_hist/*.csv') + glob.glob(f'{H}/data2/*.csv'):
        b = os.path.basename(f)
        try:
            x = pd.read_csv(f, encoding='utf-8-sig', on_bad_lines='skip', low_memory=False)
        except UnicodeDecodeError:
            x = pd.read_csv(f, encoding='latin-1', on_bad_lines='skip', low_memory=False)
        new = b.startswith('new_')
        if new:
            x = x.rename(columns={'HG': 'FTHG', 'AG': 'FTAG'})
        d = pd.DataFrame({'lg': b[4:7] if new else b.split('_')[0],
                          'date': pd.to_datetime(x.Date, dayfirst=True, errors='coerce'),
                          'hg': col(x, 'FTHG'), 'ag': col(x, 'FTAG'),
                          'oh': col(x, 'AvgCH') if new else col(x, 'AvgH', 'BbAvH'),
                          'od': col(x, 'AvgCD') if new else col(x, 'AvgD', 'BbAvD'),
                          'oa': col(x, 'AvgCA') if new else col(x, 'AvgA', 'BbAvA'),
                          'oo': col(x, 'Avg>2.5', 'BbAv>2.5'), 'ou': col(x, 'Avg<2.5', 'BbAv<2.5'),
                          'ahl': col(x, 'AHh', 'BbAHh'), 'oah': col(x, 'AvgAHH', 'BbAvAHH'), 'oaa': col(x, 'AvgAHA', 'BbAvAHA')})
        rows.append(d)
    x = pd.concat(rows, ignore_index=True).dropna(subset=['date', 'hg', 'ag', 'oh', 'od', 'oa'])
    x = x.drop_duplicates(subset=['lg', 'date', 'hg', 'ag', 'oh']).sort_values('date').reset_index(drop=True)
    x['season'] = np.where(x.date.dt.month >= 7, x.date.dt.year, x.date.dt.year - 1)
    return x


def ah_return(diff, line, odds):
    """Asian handicap return per 1 unit for the side with goal difference diff and handicap line (quarter lines split)."""
    def one(v):
        return np.where(v > 0, odds - 1, np.where(v == 0, 0.0, -1.0))
    q = np.isclose((line * 4) % 2, 1)            # quarter line
    return np.where(q, (one(diff + line - 0.25) + one(diff + line + 0.25)) / 2, one(diff + line))


def bets(x):
    s = 1 / x.oh + 1 / x.od + 1 / x.oa
    ph, pa = (1 / x.oh) / s, (1 / x.oa) / s
    gap = pd.cut((ph - pa).abs(), [0, .1, .2, .35, .5, 1.01], labels=['even', 'slight', 'clear', 'strong', 'mismatch'], right=False).astype(str)
    fav_home = ph >= pa
    tot, diff = x.hg + x.ag, x.hg - x.ag
    po = (1 / x.oo) / (1 / x.oo + 1 / x.ou)
    gb = pd.cut(po, [0, .4, .5, .6, .7, 1.01], labels=['low', 'midlow', 'mid', 'high', 'vhigh'], right=False).astype(str)
    fo = np.where(fav_home, x.oh, x.oa); do_ = np.where(fav_home, x.oa, x.oh)
    fw = np.where(fav_home, diff > 0, diff < 0); dw = np.where(fav_home, diff < 0, diff > 0)
    out = []
    base = dict(date=x.date, season=x.season, lg=x.lg)
    out.append(pd.DataFrame({**base, 'mk': 'favourite win', 'bk': gap, 'odds': fo, 'r': np.where(fw, fo - 1, -1.0)}))
    out.append(pd.DataFrame({**base, 'mk': 'underdog win', 'bk': gap, 'odds': do_, 'r': np.where(dw, do_ - 1, -1.0)}))
    out.append(pd.DataFrame({**base, 'mk': 'draw', 'bk': gap, 'odds': x.od, 'r': np.where(diff == 0, x.od - 1, -1.0)}))
    out.append(pd.DataFrame({**base, 'mk': 'over 2.5', 'bk': gb, 'odds': x.oo, 'r': np.where(tot > 2.5, x.oo - 1, -1.0)}))
    out.append(pd.DataFrame({**base, 'mk': 'under 2.5', 'bk': gb, 'odds': x.ou, 'r': np.where(tot < 2.5, x.ou - 1, -1.0)}))
    ok = x.ahl.notna() & x.oah.notna() & x.oaa.notna()
    dog_home = x.ahl > 0                                  # home receives goals = home is the underdog
    lab = 'AH ' + x.ahl.abs().round(2).astype(str)
    od_ = np.where(dog_home, x.oah, x.oaa); of_ = np.where(dog_home, x.oaa, x.oah)
    dd = np.where(dog_home, diff, -diff); L = x.ahl.abs()
    out.append(pd.DataFrame({**base, 'mk': 'handicap underdog', 'bk': lab, 'odds': od_, 'r': ah_return(dd, L, od_)})[ok])
    out.append(pd.DataFrame({**base, 'mk': 'handicap favourite', 'bk': lab, 'odds': of_, 'r': ah_return(-dd, -L, of_)})[ok])
    b = pd.concat(out, ignore_index=True)
    return b[(b.odds > 1.01) & (b.odds < 15) & b.r.notna()]


def run(b, k=400, kf=0.25, cap=0.02, min_edge=0.01, start=10000, first=2015):
    bank, log, picks = float(start), [], []
    for S in range(first, int(b.season.max()) + 1):
        past = b[b.season < S]
        g = past.groupby(['lg', 'mk', 'bk']).r.agg(['count', 'mean'])
        g['edge'] = g['mean'] * g['count'] / (g['count'] + k)          # shrink toward 0: confidence between 0 and 1
        live = g[g.edge > min_edge]
        cur = b[b.season == S].merge(live[['edge']].reset_index(), on=['lg', 'mk', 'bk'])
        n0, b0 = len(cur), bank
        for d, day in cur.groupby('date'):
            f = np.minimum(kf * day.edge / (day.odds - 1), cap)          # fractional Kelly, capped
            f = f * min(1, 0.5 / f.sum()) if f.sum() > 0.5 else f       # never more than half the bank in one day
            stake = bank * f
            bank += float((stake * day.r).sum())
            picks.append(day.assign(stake=stake.values))
        log.append((S, n0, b0, bank))
    return bank, log, (pd.concat(picks) if picks else pd.DataFrame())


if __name__ == '__main__':
    k = float(sys.argv[1]) if len(sys.argv) > 1 else 400
    kf = float(sys.argv[2]) if len(sys.argv) > 2 else 0.25
    x = load(); b = bets(x)
    print(f'{len(x):,} matches, {x.lg.nunique()} leagues, {len(b):,} priced bet options, seasons {x.season.min()}-{x.season.max()}')
    bank, log, P = run(b, k, kf)
    print(f'\nprior k={k:g}, Kelly fraction {kf:g}, cap 2% a bet, start NGN 10,000 in season 2015/16')
    for S, n, b0, b1 in log:
        print(f'  {S}/{(S + 1) % 100:02d}: {n:5d} bets  NGN {b0:>12,.0f} -> {b1:>12,.0f}  ({b1 / b0 - 1:+.1%})')
    if len(P):
        P['ret'] = P.stake * P.r
        print(f'\nflat ROI of all chosen bets {P.r.mean():+.2%}, staked-weighted ROI {P.ret.sum() / P.stake.sum():+.2%}')
        t = P.groupby('mk').agg(bets=('r', 'size'), flat_roi=('r', 'mean'), profit=('ret', 'sum')).sort_values('profit')
        print(t.round(3).to_string())
        top = P.groupby(['lg', 'mk', 'bk']).agg(bets=('r', 'size'), roi=('r', 'mean'), profit=('ret', 'sum')).sort_values('profit')
        print('\nworst 8 cells:\n' + top.head(8).round(3).to_string())
        print('\nbest 12 cells:\n' + top.tail(12).round(3).to_string())
        P.to_csv('/tmp/everywhere_picks.csv', index=False)
