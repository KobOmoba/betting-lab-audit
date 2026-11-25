"""Research (Bayo, 13 Nov 2026): team-by-team 'mentality' by opponent strength. Paper research only.
Atletico defensive v big teams / attacking v small; Arsenal narrow 1-0 wins; Barcelona loves small teams; Bayern doesn't care.
For every team in 38 leagues: results and goals v the bookmaker's price, split by opponent class
(team is a big favourite = 'v small', near even = 'v equal', underdog = 'v big').
Proof test: does a team's trait in 2012-2020 repeat in 2020-2026? Usage: python3 team_mentality.py"""
import os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import everywhere as E

SPLIT = 2020


def long_table(x):
    s = 1 / x.oh + 1 / x.od + 1 / x.oa
    ph, pa = (1 / x.oh) / s, (1 / x.oa) / s
    po = (1 / x.oo) / (1 / x.oo + 1 / x.ou)
    T = []
    for side in ('home', 'away'):
        h = side == 'home'
        p = ph if h else pa
        gf, ga = (x.hg, x.ag) if h else (x.ag, x.hg)
        odds = x.oh if h else x.oa
        line = x.ahl if h else -x.ahl
        aho = x.oah if h else x.oaa
        T.append(pd.DataFrame({
            'team': x.home if h else x.away, 'date': x.date, 'lg': x.lg, 'season': x.season, 'venue': side,
            'cls': pd.cut(p, [0, .3, .55, 1.01], labels=['v big', 'v equal', 'v small'], right=False).astype(str),
            'p_win': p, 'gf': gf, 'ga': ga, 'odds': odds,
            'r_win': np.where(gf > ga, odds - 1, -1.0),
            'p_over': po, 'r_over': np.where(gf + ga > 2.5, x.oo - 1, -1.0), 'r_under': np.where(gf + ga < 2.5, x.ou - 1, -1.0),
            'r_ah': E.ah_return((gf - ga).values, line.values, aho.values), 'ah_ok': x.ahl.notna() & aho.notna()}))
    return pd.concat(T, ignore_index=True)


def main():
    x = E.load()
    import glob
    # team names: reload with names (E.load drops them) via a light second pass
    names = []
    for f in glob.glob(f'{E.H}/data_hist/*.csv') + glob.glob(f'{E.H}/data2/*.csv'):
        b = os.path.basename(f)
        try:
            y = pd.read_csv(f, encoding='utf-8-sig', on_bad_lines='skip', low_memory=False)
        except UnicodeDecodeError:
            y = pd.read_csv(f, encoding='latin-1', on_bad_lines='skip', low_memory=False)
        y = y.rename(columns={'Home': 'HomeTeam', 'Away': 'AwayTeam', 'HG': 'FTHG', 'AG': 'FTAG'})
        oh = E.col(y, 'AvgCH') if b.startswith('new_') else E.col(y, 'AvgH', 'BbAvH')
        names.append(pd.DataFrame({'lg': b[4:7] if b.startswith('new_') else b.split('_')[0],
                                   'date': pd.to_datetime(y.Date, dayfirst=True, errors='coerce'),
                                   'hg': E.col(y, 'FTHG'), 'ag': E.col(y, 'FTAG'), 'oh': oh,
                                   'home': y.HomeTeam, 'away': y.AwayTeam}))
    nm = pd.concat(names).dropna().drop_duplicates(subset=['lg', 'date', 'hg', 'ag', 'oh'])
    x = x.merge(nm, on=['lg', 'date', 'hg', 'ag', 'oh'], how='inner')
    T = long_table(x)
    T.to_pickle('/tmp/team_long.pkl')
    print(f'{len(x):,} matches, {T.team.nunique():,} teams')
    return T


if __name__ == '__main__':
    main()
