"""Club money + management collector (Bayo, 13 Nov 2026). Source: transfermarkt.com (public pages), polite pace.
Paper research only. Writes data_tm/*.csv (resumable: finished pages are skipped).
  python3 tm_collect.py values     -> data_tm/squad_values.csv    league, season, club, club_id, squad, avg_age, foreigners, avg_value, total_value
  python3 tm_collect.py transfers  -> data_tm/transfers.csv       league, season, club, club_id, spent, arrivals, received, departures, balance
  python3 tm_collect.py coaches    -> data_tm/coaches.csv         club_id, club, coach, appointed, until, days, matches, ppm
Values in EUR (millions). Season = the year the season starts (Transfermarkt saison_id)."""
import csv, io, os, re, sys, time, urllib.request
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'data_tm')
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'
BASE = 'https://www.transfermarkt.com'
PAUSE = 3.0
# our league code -> Transfermarkt competition code
LEAGUES = {'E0': 'GB1', 'E1': 'GB2', 'E2': 'GB3', 'E3': 'GB4', 'EC': 'CNAT', 'SC0': 'SC1', 'SC1': 'SC2', 'SC2': 'SC3', 'SC3': 'SC4',
           'SP1': 'ES1', 'SP2': 'ES2', 'I1': 'IT1', 'I2': 'IT2', 'F1': 'FR1', 'F2': 'FR2', 'D1': 'L1', 'D2': 'L2', 'N1': 'NL1',
           'P1': 'PO1', 'B1': 'BE1', 'G1': 'GR1', 'T1': 'TR1', 'AUT': 'A1', 'DNK': 'DK1', 'FIN': 'FI1', 'IRL': 'IR1', 'NOR': 'NO1',
           'POL': 'PL1', 'ROU': 'RO1', 'RUS': 'RU1', 'SWE': 'SE1', 'SWZ': 'C1', 'ARG': 'AR1N', 'BRA': 'BRA1', 'CHN': 'CSL',
           'JPN': 'JAP1', 'MEX': 'MEXA', 'USA': 'MLS1'}
SEASONS = range(2012, 2027)


def get(path):
    for attempt in range(4):
        try:
            req = urllib.request.Request(BASE + path, headers={'User-Agent': UA, 'Accept-Language': 'en'})
            with urllib.request.urlopen(req, timeout=40) as r:
                html = r.read().decode('utf-8', 'ignore')
            time.sleep(PAUSE)
            return html
        except Exception as e:
            print(f'  retry {attempt + 1} ({type(e).__name__})', flush=True)
            time.sleep(PAUSE * (attempt + 2) * 2)
    return ''


def money(s):
    """'€1.46B' / '€40.63M' / '€500k' / '-€12.5m' -> millions of EUR."""
    s = str(s).replace(',', '').strip()
    m = re.search(r'(-?)\s*€?\s*(-?[\d.]+)\s*([bmk])', s, re.I)
    if not m:
        return None
    v = float(m.group(2)) * {'b': 1000, 'm': 1, 'k': 0.001}[m.group(3).lower()]
    return -abs(v) if (m.group(1) == '-' or s.startswith('-')) else v


def done(path, key_cols):
    if not os.path.exists(path):
        return set()
    d = pd.read_csv(path)
    return set(map(tuple, d[key_cols].astype(str).values))


def append(path, rows, cols):
    new = not os.path.exists(path)
    with open(path, 'a', newline='') as f:
        w = csv.DictWriter(f, cols, lineterminator='\n')
        if new:
            w.writeheader()
        w.writerows(rows)


def club_ids(html, season):
    out = []
    for slug, cid in re.findall(r'href="/([^/"]+)/startseite/verein/(\d+)/saison_id/' + str(season), html):
        if cid not in [c for _, c in out]:
            out.append((slug, cid))
    return out


def values():
    path = os.path.join(OUT, 'squad_values.csv')
    cols = ['league', 'tm', 'season', 'club', 'club_id', 'slug', 'squad', 'avg_age', 'foreigners', 'avg_value', 'total_value']
    have = {(a, b) for a, b, *_ in done(path, ['league', 'season'])} if os.path.exists(path) else set()
    for lg, tm in LEAGUES.items():
        for s in SEASONS:
            if (lg, str(s)) in have:
                continue
            html = get(f'/x/startseite/wettbewerb/{tm}/plus/?saison_id={s}')
            if not html:
                print(f'{lg} {s}: no page'); continue
            ids = club_ids(html, s)
            try:
                t = max((t for t in pd.read_html(io.StringIO(html)) if 'Squad' in ' '.join(map(str, t.columns))), key=len)
            except ValueError:
                print(f'{lg} {s}: no table'); continue
            t = t[t.iloc[:, 1].notna() & ~t.iloc[:, 1].astype(str).str.startswith('Total')]
            rows = []
            for i, r in enumerate(t.itertuples(index=False)):
                # Transfermarkt's header row is shifted by one: values sit at positions 2..6 (club name at 1)
                r = list(r) + [None] * 8
                slug, cid = ids[i] if i < len(ids) else ('', '')
                rows.append(dict(league=lg, tm=tm, season=s, club=r[1], club_id=cid, slug=slug, squad=r[2], avg_age=r[3],
                                 foreigners=r[4], avg_value=money(r[5]), total_value=money(r[6])))
            append(path, rows, cols)
            print(f'{lg} {s}: {len(rows)} clubs', flush=True)


def transfers():
    path = os.path.join(OUT, 'transfers.csv')
    cols = ['league', 'tm', 'season', 'club', 'club_id', 'spent', 'arrivals', 'received', 'departures', 'balance']
    have = {(a, b) for a, b in done(path, ['league', 'season'])} if os.path.exists(path) else set()
    for lg, tm in LEAGUES.items():
        for s in SEASONS:
            if (lg, str(s)) in have:
                continue
            html = get(f'/x/einnahmenausgaben/wettbewerb/{tm}/plus/0?ids=a&sa=&saison_id={s}&saison_id_bis={s}&nat=&pos=&altersklasse=&w_s=&leihe=&intern=0')
            if not html:
                print(f'{lg} {s}: no page'); continue
            ids = []
            for slug, cid in re.findall(r'href="/([^/"]+)/(?:startseite|transfers)/verein/(\d+)', html):
                if cid not in [c for _, c in ids]:
                    ids.append((slug, cid))
            try:
                t = max((t for t in pd.read_html(io.StringIO(html)) if 'Expenditure' in ' '.join(map(str, t.columns))), key=len)
            except ValueError:
                print(f'{lg} {s}: no table'); continue
            rows = []
            for i, r in enumerate(t.itertuples(index=False)):
                vals = [str(v) for v in r]
                club = next((v for v in vals[1:4] if v and v != 'nan' and not re.match(r'^[-€\d.,]', v)), '')
                if not club:
                    continue
                cash = [money(v) for v in vals if '€' in v or v.strip() in ('-', '0')]
                nums = [v for v in vals if re.fullmatch(r'\d+', v.strip())]
                spent, received, bal = (cash + [None, None, None])[:3]
                rows.append(dict(league=lg, tm=tm, season=s, club=club, club_id='',  # join to squad_values by club name
                                 spent=spent, arrivals=nums[1] if len(nums) > 1 else '', received=received,
                                 departures=nums[2] if len(nums) > 2 else '', balance=bal))
            append(path, rows, cols)
            print(f'{lg} {s}: {len(rows)} clubs', flush=True)


def coaches():
    path = os.path.join(OUT, 'coaches.csv')
    cols = ['club_id', 'club', 'coach', 'appointed', 'until', 'days', 'matches', 'ppm']
    v = pd.read_csv(os.path.join(OUT, 'squad_values.csv'), dtype=str).dropna(subset=['club_id'])
    clubs = v.drop_duplicates('club_id')[['club_id', 'slug', 'club']]
    have = {c for (c,) in done(path, ['club_id'])} if os.path.exists(path) else set()
    for r in clubs.itertuples():
        if r.club_id in have:
            continue
        html = get(f'/{r.slug}/mitarbeiterhistorie/verein/{r.club_id}')
        rows = []
        try:
            for t in pd.read_html(io.StringIO(html)):
                cs = ' '.join(map(str, t.columns))
                if 'Appointed' in cs and 'Until' in cs:
                    for x in t.itertuples(index=False):
                        d = dict(zip(map(str, t.columns), x))
                        name = next((str(d[k]) for k in d if 'Name' in k or k.startswith('Unnamed')), '')
                        rows.append(dict(club_id=r.club_id, club=r.club, coach=name, appointed=d.get('Appointed'), until=d.get('Until'),
                                         days=d.get('Days in charge'), matches=d.get('Matches'), ppm=d.get('PPM')))
        except ValueError:
            pass
        if not rows:
            rows = [dict(club_id=r.club_id, club=r.club, coach='', appointed='', until='', days='', matches='', ppm='')]
        append(path, rows, cols)
        print(f'{r.club}: {len(rows)} coaches', flush=True)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    {'values': values, 'transfers': transfers, 'coaches': coaches}[sys.argv[1]]()
