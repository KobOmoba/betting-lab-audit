"""🟡 Research tracker (curiosity 0d, 26 Nov): every council bid on a match the odds API covers gets Pinnacle's margin-free chance
(power method) and 1xBet's price next to SportyBet's. Pinnacle = the sharpest public price, our independent judge (Q4).
26 Nov Europa test: Pinnacle expected 34.0 wins on 85 prices, 34 won; SportyBet at/above Pinnacle fair 7 of 12 favourite wins.
Writes paper/pinnacle_check.csv; settles earlier days from data_bx/world_recent.csv. Paper research only; no rule uses it yet.
Usage: python3 pinnacle_check.py [day]   (odds API: 2 credits per competition, only competitions with a council bid that day)"""
import csv, os, sys
from datetime import datetime, timezone
import pandas as pd
import odds_feed as OF, consensus as CS, settle_mood as S

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'paper', 'pinnacle_check.csv')
SPORT = {'europe/champions-league': 'soccer_uefa_champs_league', 'europe/europa-league': 'soccer_uefa_europa_league',
         'europe/conference-league': 'soccer_uefa_europa_conference_league', 'england/premier-league': 'soccer_epl',
         'england/championship': 'soccer_efl_champ', 'spain/laliga': 'soccer_spain_la_liga', 'italy/serie-a': 'soccer_italy_serie_a',
         'germany/bundesliga': 'soccer_germany_bundesliga', 'france/ligue-1': 'soccer_france_ligue_one', 'netherlands/eredivisie': 'soccer_netherlands_eredivisie',
         'portugal/liga-portugal': 'soccer_portugal_primeira_liga', 'turkey/super-lig': 'soccer_turkey_super_league', 'brazil/serie-a': 'soccer_brazil_campeonato',
         'argentina/liga-profesional': 'soccer_argentina_primera_division', 'mexico/liga-mx': 'soccer_mexico_ligamx', 'usa/mls': 'soccer_usa_mls',
         'japan/j1-league': 'soccer_japan_j_league', 'saudi-arabia/saudi-professional-league': 'soccer_saudi_arabia_pro_league'}
COLS = ['date', 'match', 'market', 'pin_fair', 'sportybet', 'onexbet', 'value', 'result']


def won(m, h, a):
    if m == 'Home win': return h > a
    if m == 'Away win': return a > h
    side, line = m.split(); line = float(line)
    return (h + a > line) if side == 'Over' else (h + a < line)


def check(day):
    cm = pd.read_csv(os.path.join(HERE, 'paper', 'council_market.csv')); cm = cm[cm.date == day].drop_duplicates(['match', 'market'], keep='last')
    cov = os.path.join(HERE, 'reports', f'{day}-coverage.csv')
    lg = pd.read_csv(cov).set_index('match').league.to_dict() if os.path.exists(cov) else {}
    sports = sorted({SPORT[lg[m]] for m in cm.match if lg.get(m) in SPORT})
    have = {(r['date'], r['match'], r['market']) for r in csv.DictReader(open(OUT))} if os.path.exists(OUT) else set()
    rows = []
    for sp in sports:
        for e in OF.fetch(sp, markets='h2h,totals'):
            bk = {b['key']: {m['key']: m['outcomes'] for m in b['markets']} for b in e['bookmakers']}
            pin, x1 = bk.get('pinnacle'), bk.get('onexbet') or {}
            if not pin:
                continue
            mt = next((m for m in cm.match.unique() if SPORT.get(lg.get(m)) == sp and S.sim(m.split(' v ')[0], e['home_team']) >= .6 and S.sim(m.split(' v ')[-1], e['away_team']) >= .6), None)
            if not mt:
                continue
            fair = {}
            ph = {o['name']: o['price'] for o in pin.get('h2h', [])}
            if len(ph) == 3:
                p = CS.power([ph[e['home_team']], ph['Draw'], ph[e['away_team']]])
                xh = {o['name']: o['price'] for o in x1.get('h2h', [])}
                fair['Home win'] = (p[0], xh.get(e['home_team'])); fair['Away win'] = (p[2], xh.get(e['away_team']))
            for line in {o.get('point') for o in pin.get('totals', [])}:
                po = {o['name']: o['price'] for o in pin['totals'] if o.get('point') == line}
                xo = {o['name']: o['price'] for o in x1.get('totals', []) if o.get('point') == line}
                if len(po) == 2:
                    p = CS.power([po['Over'], po['Under']]); fair[f'Over {line}'] = (p[0], xo.get('Over')); fair[f'Under {line}'] = (p[1], xo.get('Under'))
            for r in cm[cm.match == mt].itertuples():
                if r.market in fair and (day, mt, r.market) not in have:
                    f, x = fair[r.market]; sb = r.sportybet if pd.notna(r.sportybet) else None
                    rows.append(dict(date=day, match=mt, market=r.market, pin_fair=round(f, 4), sportybet=sb or '', onexbet=x or '',
                                     value=round(f * sb - 1, 4) if sb else '', result=''))
    new = not os.path.exists(OUT)
    with open(OUT, 'a', newline='') as fh:
        w = csv.DictWriter(fh, COLS, lineterminator='\n')
        if new:
            w.writeheader()
        w.writerows(rows)
    print(f'pinnacle_check {day}: {len(rows)} council bids priced by Pinnacle ({len(sports)} competitions)')


def settle():
    if not os.path.exists(OUT):
        return
    d = pd.read_csv(OUT, dtype={'result': str}); r = pd.read_csv(os.path.join(HERE, 'data_bx', 'world_recent.csv'))
    r['day'] = pd.to_datetime(r.date, format='%d.%m.%Y').dt.strftime('%Y-%m-%d')
    for i, x in d[d.result.isna() | (d.result == '')].iterrows():
        h, a = x.match.split(' v ', 1); g = r[(r.day == x.date)]
        g = g[[S.sim(y, h) >= .6 and S.sim(z, a) >= .6 for y, z in zip(g.home, g.away)]]
        if len(g):
            d.loc[i, 'result'] = 'W' if won(x.market, int(g.hg.iloc[0]), int(g.ag.iloc[0])) else 'L'
    d.to_csv(OUT, index=False)
    s = d[d.result.isin(['W', 'L']) & pd.to_numeric(d.value, errors='coerce').notna()]
    s = s.assign(value=pd.to_numeric(s.value), sportybet=pd.to_numeric(s.sportybet))
    up = s[s.value >= 0]
    if len(up):
        print(f"🟡 SportyBet at/above Pinnacle fair: {len(up)} settled · won {(up.result == 'W').sum()} · expected {up.pin_fair.sum():.1f} · "
              f"profit {((up.result == 'W') * up.sportybet).sum() - len(up):+.2f} units")


if __name__ == '__main__':
    settle()
    check(sys.argv[1] if len(sys.argv) > 1 else datetime.now(timezone.utc).strftime('%Y-%m-%d'))
