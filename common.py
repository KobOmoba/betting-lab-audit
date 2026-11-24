"""Shared helpers for goals_bot.py and corners_bot.py (paper money only, no real bets)."""
import datetime as dt, glob, json, os, time, urllib.parse, urllib.request
import warnings
import pandas as pd
warnings.simplefilter('ignore')

HERE = os.path.dirname(os.path.abspath(__file__))
D2 = os.path.join(HERE, 'data2')
FD = 'https://football-data.co.uk'          # NOT www (www is blocked)
INTL = {'Intl men': 'https://raw.githubusercontent.com/martj42/international_results/master/results.csv',
        'Intl women': 'https://raw.githubusercontent.com/martj42/womens-international-results/master/results.csv'}
SEASON, PREV = '2627', '2526'
NEW = ['ARG', 'AUT', 'BRA', 'CHN', 'DNK', 'FIN', 'IRL', 'JPN', 'MEX', 'NOR', 'POL', 'ROU', 'RUS', 'SWE', 'SWZ', 'USA']
STAKE = 1000
TODAY = dt.date.today()
LEAGUE = {'B1': 'Belgium 1', 'D1': 'Germany 1', 'D2': 'Germany 2', 'E0': 'England PL', 'E1': 'England Champ',
          'E2': 'England L1', 'E3': 'England L2', 'EC': 'England Natl', 'F1': 'France 1', 'F2': 'France 2',
          'G1': 'Greece 1', 'I1': 'Italy 1', 'I2': 'Italy 2', 'N1': 'Netherlands 1', 'P1': 'Portugal 1',
          'SC0': 'Scotland Prem', 'SC1': 'Scotland Champ', 'SP1': 'Spain 1', 'SP2': 'Spain 2', 'T1': 'Turkey 1'}


def fetch(url, path):
    try:
        with urllib.request.urlopen(url, timeout=40) as r:
            b = r.read()
        if len(b) > 200:
            open(path, 'wb').write(b)
            return True
    except Exception as e:
        print('download failed', url, type(e).__name__)
    return False


def download(intl=False):
    """Refresh results + fixtures. Falls back to the copy on disk if a download fails."""
    ok = bad = 0
    os.makedirs(D2, exist_ok=True)
    jobs = [(f'{FD}/mmz4281/{y}/{c}.csv', f'{D2}/{c}_{y}.csv') for c in LEAGUE for y in (PREV, SEASON)
            if y == SEASON or not os.path.exists(f'{D2}/{c}_{y}.csv')]
    jobs += [(f'{FD}/new/{c}.csv', f'{D2}/new_{c}.csv') for c in NEW]
    for u, f in jobs:
        ok, bad = (ok + 1, bad) if fetch(u, f) else (ok, bad + 1)
    fetch(f'{FD}/fixtures.csv', os.path.join(HERE, 'fixtures.csv'))
    fetch(f'{FD}/new_league_fixtures.csv', os.path.join(HERE, 'fixtures_new.csv'))
    if intl:
        os.makedirs(os.path.join(HERE, 'data_intl'), exist_ok=True)
        for k, u in INTL.items():
            fetch(u, os.path.join(HERE, 'data_intl', k.replace(' ', '_') + '.csv'))
    print(f'downloaded {ok} league files, {bad} failed')


def _read(f):
    d = pd.read_csv(f, encoding='latin1', on_bad_lines='skip')
    d.columns = [c.replace("\u00ef\u00bb\u00bf", "").replace("\ufeff", "").strip() for c in d.columns]
    if 'Home' in d.columns:  # "new league" format
        d = d.rename(columns={'Home': 'HomeTeam', 'Away': 'AwayTeam', 'HG': 'FTHG', 'AG': 'FTAG'})
        d['Div'] = d['Country'] + ' ' + d['League']
    else:
        d['Div'] = d['Div'].map(LEAGUE).fillna(d['Div'])
    d['Date'] = pd.to_datetime(d['Date'], dayfirst=True, errors='coerce')
    return d


def load_results(intl=False):
    d = pd.concat([_read(f) for f in glob.glob(f'{D2}/*.csv')], ignore_index=True)
    d = d.dropna(subset=['FTHG', 'FTAG', 'HomeTeam', 'Date'])
    d = d[d.Date >= pd.Timestamp('2024-07-01')]
    if intl:
        for k in INTL:
            p = os.path.join(HERE, 'data_intl', k.replace(' ', '_') + '.csv')
            if os.path.exists(p):
                x = pd.read_csv(p).rename(columns={'date': 'Date', 'home_team': 'HomeTeam', 'away_team': 'AwayTeam',
                                                   'home_score': 'FTHG', 'away_score': 'FTAG'})
                x['Date'] = pd.to_datetime(x.Date, errors='coerce'); x['Div'] = k
                d = pd.concat([d, x[x.Date >= pd.Timestamp('2022-01-01')].dropna(subset=['FTHG'])], ignore_index=True)
    return d.sort_values('Date')


def load_fixtures(intl=False):
    fx = pd.concat([_read(os.path.join(HERE, 'fixtures.csv')), _read(os.path.join(HERE, 'fixtures_new.csv'))],
                   ignore_index=True)
    if intl:
        for k in INTL:
            p = os.path.join(HERE, 'data_intl', k.replace(' ', '_') + '.csv')
            if os.path.exists(p):
                x = pd.read_csv(p).rename(columns={'date': 'Date', 'home_team': 'HomeTeam', 'away_team': 'AwayTeam'})
                x['Date'] = pd.to_datetime(x.Date, errors='coerce'); x['Div'] = k
                fx = pd.concat([fx, x[x.home_score.isna()]], ignore_index=True)
    lo, hi = pd.Timestamp(TODAY), pd.Timestamp(TODAY + dt.timedelta(days=1))
    fx = fx[(fx.Date >= lo) & (fx.Date <= hi)]
    # Drop games that already kicked off (fixture times are UK time, = UTC in winter).
    if 'Time' in fx:
        ko = pd.to_datetime(fx.Date.dt.strftime('%Y-%m-%d') + ' ' + fx.Time.fillna('23:59').astype(str), errors='coerce')
        fx = fx[ko.isna() | (ko > pd.Timestamp.utcnow().tz_localize(None))]
    return fx


def streak(bools):
    """+n = last n games hit, -n = last n games missed."""
    b = list(bools)[::-1]
    if not b: return 0
    n = next((i for i, v in enumerate(b) if v != b[0]), len(b))
    return n if b[0] else -n


# ---------- odds ----------
def manual_odds():
    """paper/odds_input.csv: date,match,market,odds  (typed from SportyBet screenshots)."""
    p = os.path.join(HERE, 'paper', 'odds_input.csv')
    if not os.path.exists(p): return {}
    o = pd.read_csv(p)
    return {(str(r.date), r.match, r.market): float(r.odds) for r in o.itertuples() if pd.notna(r.odds)}


def sportybet_odds():
    """Placeholder: the SportyBet API is blocked by the network allowlist (tested 2026-11-01).
    When www.sportybet.com is allowed, fill this to return {(date, 'Home v Away', market): odds}.
    Meanwhile returns live best prices from the-odds-api.com (odds_feed.py, needs ODDS_API_KEY)."""
    try:
        import odds_feed
        return odds_feed.api_odds()
    except Exception as e:
        print(f'odds feed skipped: {type(e).__name__}')
        return {}


# ---------- ledger ----------
COLS = ['date', 'div', 'match', 'home', 'away', 'market', 'line', 'side', 'hit_rate', 'stake', 'odds',
        'odds_source', 'ref_odds', 'result', 'pnl', 'acca_id']


def ledger_path(bot): return os.path.join(HERE, 'paper', f'ledger_{bot}.csv')


def load_ledger(bot):
    p = ledger_path(bot)
    led = pd.read_csv(p, dtype={'date': str, 'result': str, 'acca_id': str}) if os.path.exists(p) else pd.DataFrame(columns=COLS)
    # pandas 3: mixed blank/number columns must be object, else writing '' raises TypeError
    for c in ('odds', 'odds_source', 'pnl', 'result', 'acca_id'):
        if c in led.columns: led[c] = led[c].astype(object)
    return led


def add_picks(bot, led, picks):
    """picks: DataFrame with COLS minus result/pnl/acca_id. One acca per market from that day's picks."""
    if picks.empty: return led
    key = set(zip(led.date, led.match, led.market))
    picks = picks[[(d, m, k) not in key for d, m, k in zip(picks.date, picks.match, picks.market)]].copy()
    if picks.empty: return led
    picks['result'] = ''; picks['pnl'] = ''; picks['acca_id'] = ''
    rows = [picks]
    for mk, g in picks.groupby('market'):
        if len(g) < 2: continue  # no 1-leg accas
        aid = f'{TODAY}-{bot}-{mk}'.replace(' ', '')
        picks.loc[g.index, 'acca_id'] = aid
        rows.append(pd.DataFrame([dict(date=str(TODAY), div='ACCA', match=f'ACCA {len(g)} legs', market=mk,
                                       stake=STAKE, odds='', odds_source='', result='', pnl='', acca_id=aid,
                                       hit_rate=round(g.hit_rate.prod(), 3))]))
    return pd.concat([led] + rows, ignore_index=True)[COLS]


def fill_odds(led, odds):
    for i, r in led.iterrows():
        k = (str(r.date), r.match, r.market)
        if k in odds and (pd.isna(r.odds) or r.odds == ''):
            led.at[i, 'odds'] = odds[k]; led.at[i, 'odds_source'] = 'sportybet'
    return led


def settle(led, outcome):
    """outcome(row) -> True/False/None (None = no result yet)."""
    for i, r in led.iterrows():
        if r['div'] == 'ACCA' or str(r.result) in ('W', 'L'): continue
        w = outcome(r)
        if w is None: continue
        led.at[i, 'result'] = 'W' if w else 'L'
        o = pd.to_numeric(r.odds, errors='coerce')
        led.at[i, 'pnl'] = -STAKE if not w else (round((o - 1) * STAKE) if pd.notna(o) else '')
        if w and pd.isna(o): led.at[i, 'odds_source'] = 'unknown'
    for i, r in led[led['div'] == 'ACCA'].iterrows():
        if str(r.result) in ('W', 'L'): continue
        legs = led[(led.acca_id == r.acca_id) & (led['div'] != 'ACCA')]
        res = legs.result.astype(str)
        if (res == 'L').any(): led.at[i, 'result'] = 'L'; led.at[i, 'pnl'] = -STAKE
        elif (res == 'W').all():
            o = pd.to_numeric(legs.odds, errors='coerce')
            led.at[i, 'result'] = 'W'
            led.at[i, 'pnl'] = round((o.prod() - 1) * STAKE) if o.notna().all() else ''
            led.at[i, 'odds'] = round(o.prod(), 2) if o.notna().all() else ''
            led.at[i, 'odds_source'] = 'sportybet' if o.notna().all() else 'unknown'
    return led


def pnl_summary(led):
    out = {}
    for name, g in (('Singles', led[led['div'] != 'ACCA']), ('Accas', led[led['div'] == 'ACCA'])):
        s = g[g.result.astype(str).isin(['W', 'L'])]
        p = pd.to_numeric(s.pnl, errors='coerce')
        out[name] = dict(w=int((s.result == 'W').sum()), l=int((s.result == 'L').sum()),
                         open=int(len(g) - len(s)), pnl=int(p.sum()), unk=int(((s.result == 'W') & p.isna()).sum()),
                         staked=int(len(s) * STAKE))
    return out


def pnl_lines(led):
    L = ['| Bet | Won | Lost | Open | P&L (NGN) |', '|---|---|---|---|---|']
    for k, v in pnl_summary(led).items():
        u = f" (+{v['unk']} wins, odds unknown)" if v['unk'] else ''
        L.append(f"| {k} | {v['w']} | {v['l']} | {v['open']} | {v['pnl']:+,}{u} |")
    return L


def honesty(r):
    for col, src in (('odds', 'SportyBet'), ('ref_odds', 'bookie avg')):
        o = pd.to_numeric(r.get(col), errors='coerce')
        if pd.notna(o) and o > 1:
            imp = 1 / o; edge = r.hit_rate - imp
            v = 'value?' if edge > 0.05 else ('no edge' if edge < 0 else 'thin')
            return f'{r.hit_rate:.0%} vs {imp:.0%} implied @ {o:g} ({src}) → {v}'
    return f'{r.hit_rate:.0%} hit-rate, odds unknown'


def telegram(text):
    # AUDIT COPY: Telegram is locked OFF so the original bot stays the only voice on Bayo's phone.
    # Messages are written to audit/outbox.txt instead. Unlock only with Bayo's OK (AUDIT_TELEGRAM_OK=1).
    if os.environ.get('AUDIT_TELEGRAM_OK') != '1':
        os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audit'), exist_ok=True)
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audit', 'outbox.txt'), 'a') as f:
            f.write(f"\n--- {time.strftime('%Y-%m-%d %H:%M:%SZ', time.gmtime())}\n[AUDIT BOT]\n{text}\n")
        return 'held (audit copy: Telegram locked)'
    text = '[AUDIT BOT] ' + text
    tok, chat = os.environ.get('TELEGRAM_BOT_TOKEN'), os.environ.get('TELEGRAM_CHAT_ID')
    if not tok or not chat: return 'ERROR: Telegram env vars not set'
    try:
        data = urllib.parse.urlencode({'chat_id': chat, 'text': text[:4000]}).encode()
        with urllib.request.urlopen(f'https://api.telegram.org/bot{tok}/sendMessage', data=data, timeout=30) as r:
            return 'sent' if json.loads(r.read()).get('ok') else 'ERROR: Telegram not ok'
    except Exception as e:
        return f'ERROR: Telegram {type(e).__name__}'  # never include the URL (it holds the token)
