"""League-by-league consistency analysis (the Bundesliga method, for every league in data2/).
Paper money only. Usage: python3 league_profiles.py  -> writes LEAGUE_PROFILES.md
Per league: favourite (<1.6) win %, home win %, O1.5/O2.5/BTTS %, goals/game.
Per team (last 2 seasons): scored %, points per game home vs away -> steady / home-only / upside-down / coin-flip.
Then a one-line verdict per league: which markets to trust."""
import glob, os
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = {'E0': 'England PL', 'E1': 'England Championship', 'E2': 'England L1', 'E3': 'England L2', 'EC': 'England National',
         'SC0': 'Scotland Prem', 'SC1': 'Scotland Champ', 'SP1': 'Spain La Liga', 'SP2': 'Spain Segunda', 'I1': 'Italy Serie A',
         'I2': 'Italy Serie B', 'F1': 'France Ligue 1', 'F2': 'France Ligue 2', 'D1': 'Germany Bundesliga', 'D2': 'Germany 2. Bundesliga',
         'N1': 'Netherlands Eredivisie', 'P1': 'Portugal Primeira', 'B1': 'Belgium Pro League', 'G1': 'Greece Super League', 'T1': 'Turkey Super Lig'}


def load():
    out = {}
    for f in glob.glob(os.path.join(HERE, 'data2', '*.csv')):
        b = os.path.basename(f)
        try:
            x = pd.read_csv(f, encoding='utf-8-sig', on_bad_lines='skip')
        except Exception:
            continue
        if b.startswith('new_'):
            x = x.rename(columns={'Home': 'HomeTeam', 'Away': 'AwayTeam', 'HG': 'FTHG', 'AG': 'FTAG', 'Res': 'FTR', 'AvgCH': 'AvgH', 'AvgCA': 'AvgA'})
            x['Date'] = pd.to_datetime(x.Date, dayfirst=True, errors='coerce')
            seasons = sorted(x.Season.astype(str).unique())[-2:]
            x = x[x.Season.astype(str).isin(seasons)]
            key = f"{x.Country.iloc[0]} {x.League.iloc[0]}" if len(x) else b
        else:
            div = b.split('_')[0]
            key = NAMES.get(div, div)
            x['Date'] = pd.to_datetime(x.Date, dayfirst=True, errors='coerce')
        for c in ('FTHG', 'FTAG', 'AvgH', 'AvgA'):
            if c in x: x[c] = pd.to_numeric(x[c], errors='coerce')
        x = x.dropna(subset=['FTHG', 'FTAG'])
        out[key] = pd.concat([out[key], x]) if key in out else x
    return out


def team_rows(x):
    rows = []
    for t in sorted(set(x.HomeTeam) | set(x.AwayTeam)):
        h, a = x[x.HomeTeam == t], x[x.AwayTeam == t]
        n = len(h) + len(a)
        if n < 15:
            continue
        hp = [3 if r > s else 1 if r == s else 0 for r, s in zip(h.FTHG, h.FTAG)]
        ap = [3 if r > s else 1 if r == s else 0 for r, s in zip(a.FTAG, a.FTHG)]
        sc = (sum(h.FTHG > 0) + sum(a.FTAG > 0)) / n
        rows.append(dict(team=t, n=n, scored=sc, ppg=(sum(hp) + sum(ap)) / n,
                         hppg=sum(hp) / max(len(h), 1), appg=sum(ap) / max(len(a), 1)))
    return pd.DataFrame(rows)


def main():
    L = ['# LEAGUE_PROFILES.md: consistency by league (Bayo, 7 Nov: "use the same analysis on all leagues")', '',
         'Built by `league_profiles.py` from data2/ (last 2 seasons per league). Re-run weekly.',
         '- **Fav win %:** how often a favourite priced under 1.6 (average odds) wins.',
         '- **Steady:** scored ≥90% of games and ≥1.8 points per game both home and away.',
         '- **Home-only:** home ppg − away ppg ≥ 0.8.',
         '- **Upside-down:** away ppg > home ppg + 0.3.',
         '- **Coin-flip share:** % of teams on 1.0–1.4 ppg.', '',
         '| League | Games | Goals/g | O1.5 % | O2.5 % | BTTS % | Home win % | Fav<1.6 win % | Coin-flip teams | Verdict |',
         '|---|---|---|---|---|---|---|---|---|---|']
    detail = []
    for lg, x in sorted(load().items()):
        if len(x) < 150:
            continue
        t = x.FTHG + x.FTAG
        o15, o25 = (t > 1.5).mean(), (t > 2.5).mean()
        btts = ((x.FTHG > 0) & (x.FTAG > 0)).mean()
        hw = (x.FTHG > x.FTAG).mean()
        fav = None
        if {'AvgH', 'AvgA'} <= set(x.columns):
            y = x.dropna(subset=['AvgH', 'AvgA'])
            f = y[(y.AvgH < 1.6) | (y.AvgA < 1.6)]
            if len(f) >= 20:
                fav = (((f.AvgH < 1.6) & (f.FTHG > f.FTAG)) | ((f.AvgA < 1.6) & (f.FTAG > f.FTHG))).mean()
        tr = team_rows(x)
        if tr.empty:
            continue
        steady = tr[(tr.scored >= .9) & (tr.hppg >= 1.8) & (tr.appg >= 1.8)].team.tolist()
        homeonly = tr[(tr.hppg - tr.appg >= .8)].sort_values('hppg', ascending=False).team.tolist()
        upside = tr[(tr.appg > tr.hppg + .3)].team.tolist()
        coin = ((tr.ppg >= 1.0) & (tr.ppg <= 1.4)).mean()
        v = []
        v.append('GOALS league' if o25 >= .58 else 'UNDERS league' if o25 <= .45 else 'normal goals')
        if fav is not None:
            v.append('favourites reliable' if fav >= .78 else 'AVOID 1X2 favourites' if fav <= .68 else 'favourites ok')
        if hw >= .47: v.append('strong home edge')
        if len(steady) == 1: v.append('only ' + steady[0] + ' steady')
        if not steady: v.append('no steady team')
        L.append(f"| {lg} | {len(x)} | {t.mean():.2f} | {o15:.0%} | {o25:.0%} | {btts:.0%} | {hw:.0%} | "
                 f"{'n/a' if fav is None else f'{fav:.0%}'} | {coin:.0%} | {'; '.join(v)} |")
        detail += [f'### {lg}', f"- **Steady (any market):** {', '.join(steady) or 'none'}",
                   f"- **Home-only (back at home, never away):** {', '.join(homeonly[:8]) or 'none'}",
                   f"- **Upside-down (better away):** {', '.join(upside) or 'none'}", '']
    L += ['', '## Team types per league', ''] + detail
    open(os.path.join(HERE, 'LEAGUE_PROFILES.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[:60]))


if __name__ == '__main__':
    main()
