"""Level 1 (Data Engineer): build one clean match database from all our sources. Paper money only.
Sources: data_hist/ (football-data seasons 2012/13-2024/25; `python3 matchdb.py --history` downloads them, auto on first run) + data2/ (current files the bots refresh).
Usage: python3 matchdb.py   -> data/matches.db (SQLite, git-ignored; rebuild any time)
Tables:
  matches(league, season, date, time, home, away, hg, ag, hc, ac, hs, as_, hst, ast, hxg, axg,
          odds_h, odds_d, odds_a, odds_o25, odds_u25, source)   club games, football-data.co.uk
  intl(date, home, away, hg, ag, tournament, neutral, gender)   national teams
  picks(...)   paper/mood_picks.csv (our coloured picks + results)
  bot_goals / bot_corners(...)   paper/ledger_*.csv (bot picks with predicted hit_rate + result)
  slips(...)   slips/results.csv (Bayo's real slips)
  teams(name, norm)   one normalised key per team name, so all sources can be joined."""
import glob, os, re, sqlite3, unicodedata
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, 'data', 'matches.db')
NAMES = {'E0': 'England PL', 'E1': 'England Championship', 'E2': 'England L1', 'E3': 'England L2', 'EC': 'England National',
         'SC0': 'Scotland Prem', 'SC1': 'Scotland Champ', 'SP1': 'Spain La Liga', 'SP2': 'Spain Segunda', 'I1': 'Italy Serie A',
         'I2': 'Italy Serie B', 'F1': 'France Ligue 1', 'F2': 'France Ligue 2', 'D1': 'Germany Bundesliga', 'D2': 'Germany 2. Bundesliga',
         'N1': 'Netherlands Eredivisie', 'P1': 'Portugal Primeira', 'B1': 'Belgium Pro League', 'G1': 'Greece Super League', 'T1': 'Turkey Super Lig',
         'SC2': 'Scotland League One', 'SC3': 'Scotland League Two'}
DROP = {'fc', 'cf', 'sc', 'ac', 'afc', 'fk', 'sk', 'if', 'bk', 'cd', 'club', 'the', 'w'}


def norm(s):
    s = unicodedata.normalize('NFKD', str(s)).encode('ascii', 'ignore').decode().lower()
    return ' '.join(t for t in re.split(r'[^a-z0-9]+', s) if t and t not in DROP)


def num(x, cols):
    for c in cols:
        if c in x:
            x[c] = pd.to_numeric(x[c], errors='coerce')
    return x


def clubs():
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, 'data_hist', '*.csv')) + glob.glob(os.path.join(HERE, 'data2', '*.csv'))):
        b = os.path.basename(f)
        try:
            x = pd.read_csv(f, encoding='utf-8-sig', on_bad_lines='skip', low_memory=False)
        except UnicodeDecodeError:
            x = pd.read_csv(f, encoding='latin-1', on_bad_lines='skip', low_memory=False)
        if b.startswith('new_'):
            x = x.rename(columns={'Home': 'HomeTeam', 'Away': 'AwayTeam', 'HG': 'FTHG', 'AG': 'FTAG', 'AvgCH': 'AvgH', 'AvgCD': 'AvgD', 'AvgCA': 'AvgA'})
            x['league'] = (x.Country.astype(str) + ' ' + x.League.astype(str)).str.split().str.join(' ')
            x['season'] = x.Season.astype(str)
        else:
            div, yy = b[:-4].split('_')
            x['league'] = NAMES.get(div, div)
            x['season'] = f'20{yy[:2]}/{yy[2:]}'
        for new, old in (('AvgH', 'BbAvH'), ('AvgD', 'BbAvD'), ('AvgA', 'BbAvA'), ('Avg>2.5', 'BbAv>2.5'), ('Avg<2.5', 'BbAv<2.5')):
            if new not in x and old in x:
                x[new] = x[old]   # football-data used 'BbAv' names before 2019/20
        x['Date'] = pd.to_datetime(x.Date, dayfirst=True, errors='coerce').dt.strftime('%Y-%m-%d')
        x = num(x, ['FTHG', 'FTAG', 'HC', 'AC', 'HS', 'AS', 'HST', 'AST', 'HxG', 'AxG', 'AvgH', 'AvgD', 'AvgA', 'Avg>2.5', 'Avg<2.5'])
        g = lambda c: x[c] if c in x else None
        out.append(pd.DataFrame(dict(league=x.league, season=x.season, date=x.Date, time=g('Time'), home=x.HomeTeam, away=x.AwayTeam,
                                     hg=x.FTHG, ag=x.FTAG, hc=g('HC'), ac=g('AC'), hs=g('HS'), as_=g('AS'), hst=g('HST'), ast=g('AST'),
                                     hxg=g('HxG'), axg=g('AxG'), odds_h=g('AvgH'), odds_d=g('AvgD'), odds_a=g('AvgA'),
                                     odds_o25=g('Avg>2.5'), odds_u25=g('Avg<2.5'), source=b)))
    m = pd.concat(out, ignore_index=True).dropna(subset=['home', 'away', 'date'])
    return m.drop_duplicates(subset=['date', 'home', 'away'], keep='last')


def intl():
    out = []
    for g in ('men', 'women'):
        p = os.path.join(HERE, 'data_intl', f'Intl_{g}.csv')
        if os.path.exists(p):
            x = pd.read_csv(p)
            out.append(pd.DataFrame(dict(date=x.date, home=x.home_team, away=x.away_team, hg=x.home_score, ag=x.away_score,
                                         tournament=x.tournament, neutral=x.neutral, gender=g)))
    return pd.concat(out, ignore_index=True)


def history():
    """One-off: download football-data seasons 2012/13-2024/25 for the 20 main leagues into data_hist/."""
    import requests
    os.makedirs(os.path.join(HERE, 'data_hist'), exist_ok=True)
    for y in range(12, 25):
        for c in NAMES:
            p = os.path.join(HERE, 'data_hist', f'{c}_{y:02d}{y + 1:02d}.csv')
            if not os.path.exists(p):
                r = requests.get(f'https://football-data.co.uk/mmz4281/{y:02d}{y + 1:02d}/{c}.csv', timeout=60)
                if r.ok and b'HomeTeam' in r.content[:400]:
                    open(p, 'wb').write(r.content)


def main():
    os.makedirs(os.path.dirname(DB), exist_ok=True)
    con = sqlite3.connect(DB)
    m = clubs(); m.to_sql('matches', con, if_exists='replace', index=False)
    i = intl(); i.to_sql('intl', con, if_exists='replace', index=False)
    for name, path in (('picks', 'paper/mood_picks.csv'), ('bot_goals', 'paper/ledger_goals.csv'),
                       ('bot_corners', 'paper/ledger_corners.csv'), ('slips', 'slips/results.csv')):
        p = os.path.join(HERE, path)
        if os.path.exists(p):
            pd.read_csv(p).to_sql(name, con, if_exists='replace', index=False)
    names = pd.concat([m.home, m.away, i.home, i.away]).dropna().unique()
    pd.DataFrame(dict(name=names, norm=[norm(n) for n in names])).to_sql('teams', con, if_exists='replace', index=False)
    for t in ('matches', 'intl', 'picks', 'bot_goals', 'bot_corners', 'slips', 'teams'):
        try:
            print(t, con.execute(f'select count(*) from {t}').fetchone()[0])
        except Exception:
            pass
    q = con.execute("select count(*), sum(hc is not null), sum(hxg is not null), sum(odds_o25 is not null), min(date), max(date) from matches").fetchone()
    print('club matches: %d · with corners %d · with xG %d · with O2.5 odds %d · %s to %s' % q)
    con.execute('create index if not exists ix_m on matches(home, away, date)')
    con.commit(); con.close()


if __name__ == '__main__':
    import sys
    if '--history' in sys.argv or not os.path.isdir(os.path.join(HERE, 'data_hist')):
        history()
    main()
