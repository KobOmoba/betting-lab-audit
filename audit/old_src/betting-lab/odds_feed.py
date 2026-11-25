"""Live odds from the-odds-api.com (free plan: 500 credits/month). Paper money only.
Key: env var ODDS_API_KEY (never written to any file).
- api_odds(): {(date, 'Home v Away', 'Over 2.5'): best price} for today's/tomorrow's bot fixtures.
- CLI: python3 odds_feed.py soccer_uefa_europa_league   -> print h2h + totals for that competition.
One call = 1 credit per market per region. Results are cached per sport per day in paper/odds_cache/."""
import json, os, sys, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, 'paper', 'odds_cache')
SPORT_FOR_DIV = {
    'England PL': 'soccer_epl', 'England Champ': 'soccer_efl_champ', 'Spain 1': 'soccer_spain_la_liga',
    'Spain 2': 'soccer_spain_segunda_division', 'Italy 1': 'soccer_italy_serie_a', 'Italy 2': 'soccer_italy_serie_b',
    'Germany 1': 'soccer_germany_bundesliga', 'Germany 2': 'soccer_germany_bundesliga2', 'France 1': 'soccer_france_ligue_one',
    'France 2': 'soccer_france_ligue_two', 'Netherlands 1': 'soccer_netherlands_eredivisie', 'Portugal 1': 'soccer_portugal_primeira_liga',
    'Belgium 1': 'soccer_belgium_first_div', 'Scotland Prem': 'soccer_spl', 'Turkey 1': 'soccer_turkey_super_league',
    'Greece 1': 'soccer_greece_super_league', 'Austria Bundesliga': 'soccer_austria_bundesliga',
    'Switzerland Super League': 'soccer_switzerland_superleague', 'Denmark Superliga': 'soccer_denmark_superliga',
    'Norway Eliteserien': 'soccer_norway_eliteserien', 'Sweden Allsvenskan': 'soccer_sweden_allsvenskan',
    'Poland Ekstraklasa': 'soccer_poland_ekstraklasa', 'Brazil Serie A': 'soccer_brazil_campeonato',
    'Argentina Liga Profesional': 'soccer_argentina_primera_division', 'USA MLS': 'soccer_usa_mls',
    'Mexico Liga MX': 'soccer_mexico_ligamx', 'Japan J1 League': 'soccer_japan_j_league',
    'China Super League': 'soccer_china_superleague', 'Ireland Premier Division': 'soccer_league_of_ireland',
}


def fetch(sport, markets='totals', regions='eu', fresh=False):
    """fresh=True skips the day cache (used for closing-price snapshots near kick-off)."""
    key = os.environ.get('ODDS_API_KEY', '')
    if not key:
        return []
    day = datetime.now(timezone.utc).strftime('%Y-%m-%d')
    os.makedirs(CACHE, exist_ok=True)
    cp = os.path.join(CACHE, f'{day}_{sport}_{markets.replace(",", "-")}_{regions}.json')
    if fresh:
        cp = cp.replace('.json', datetime.now(timezone.utc).strftime('_%H%M.json'))
    elif os.path.exists(cp):
        return json.load(open(cp))
    q = urllib.parse.urlencode({'apiKey': key, 'regions': regions, 'markets': markets, 'oddsFormat': 'decimal'})
    try:
        with urllib.request.urlopen(f'https://api.the-odds-api.com/v4/sports/{sport}/odds?{q}', timeout=30) as r:
            data = json.load(r)
            print(f'odds-api {sport}: {len(data)} events, {r.headers.get("x-requests-remaining")} credits left')
    except Exception as e:  # never print the URL (it holds the key)
        print(f'odds-api {sport}: failed ({type(e).__name__})')
        return []
    json.dump(data, open(cp, 'w'))
    return data


def has_events(sport, hours=36):
    """FREE check (the events list costs 0 credits): any game in the next `hours`? True if unsure."""
    key = os.environ.get('ODDS_API_KEY', '')
    if not key:
        return False
    try:
        q = urllib.parse.urlencode({'apiKey': key})
        with urllib.request.urlopen(f'https://api.the-odds-api.com/v4/sports/{sport}/events?{q}', timeout=30) as r:
            evs = json.load(r)
    except Exception as e:
        print(f'odds-api {sport} events: failed ({type(e).__name__})')
        return not (isinstance(e, urllib.error.HTTPError) and e.code == 404)   # unsure -> True; unknown sport -> False
    now = datetime.now(timezone.utc).timestamp()
    for ev in evs:
        t = datetime.fromisoformat(ev['commence_time'].replace('Z', '+00:00')).timestamp()
        if now <= t <= now + hours * 3600:
            return True
    return False


def best_prices(ev):
    """{('Over', 2.5): best, ('Under', 2.5): best, ('h2h', team): best}"""
    out = {}
    for b in ev.get('bookmakers', []):
        for m in b.get('markets', []):
            for o in m.get('outcomes', []):
                k = (o['name'], o.get('point')) if m['key'] == 'totals' else ('h2h', o['name'])
                out[k] = max(out.get(k, 0), o['price'])
    return out


def api_odds():
    import common as C
    from settle_mood import sim
    fx = C.load_fixtures()
    out = {}
    for div, g in fx.groupby('Div'):
        sport = SPORT_FOR_DIV.get(div)
        if not sport:
            continue
        events = fetch(sport)
        for _, f in g.iterrows():
            best, sc = None, 0
            for ev in events:
                s = min(sim(f.HomeTeam, ev['home_team']), sim(f.AwayTeam, ev['away_team']))
                if s > sc:
                    best, sc = ev, s
            if not best or sc < 0.6:
                continue
            for (side, pt), price in best_prices(best).items():
                if side in ('Over', 'Under') and pt is not None:
                    out[(str(f.Date.date()), f'{f.HomeTeam} v {f.AwayTeam}', f'{side} {pt}')] = price
    return out


if __name__ == '__main__':
    sport = sys.argv[1] if len(sys.argv) > 1 else 'soccer_uefa_europa_league'
    for ev in fetch(sport, markets='h2h,totals'):
        p = best_prices(ev)
        tot = ' '.join(f'{s[0]}{s[1]}@{v}' for s, v in sorted(p.items(), key=str) if s[0] in ('Over', 'Under'))
        h2h = ' '.join(f'{s[1]}@{v}' for s, v in p.items() if s[0] == 'h2h')
        print(f"{ev['commence_time'][:16]} {ev['home_team']} v {ev['away_team']} | {h2h} | {tot}")
