"""BetExplorer results + average 1X2 odds for leagues outside Europe (Bayo: 'best draw value is in South America, Asia, Africa').
Free, polite (3 s between pages). Paper research only.
Usage: python3 bx_collect.py [seasons_back=6]   -> data_bx/matches.csv  (league, season, date, home, away, hg, ag, odd_1, odd_x, odd_2)
League = the first (top) competition listed on BetExplorer's country page; the archive page gives the season links."""
import csv, html as H, os, re, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'data_bx'); PATH = os.path.join(OUT, 'matches.csv')
BASE = 'https://www.betexplorer.com'
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'
# country slug -> top-league slug on BetExplorer (checked against the country page at run time)
LEAGUES = {
    # South America
    'brazil': 'serie-a-betano', 'argentina': 'liga-profesional', 'chile': 'liga-de-primera', 'colombia': 'primera-a', 'peru': 'liga-1',
    'ecuador': 'liga-pro', 'uruguay': 'liga-auf', 'paraguay': 'copa-de-primera', 'bolivia': 'division-profesional', 'venezuela': 'liga-futve',
    # Asia
    'japan': 'j1-league', 'south-korea': 'k-league-1', 'china': 'super-league', 'saudi-arabia': 'saudi-professional-league',
    'iran': 'persian-gulf-pro-league', 'thailand': 'thai-league-1', 'indonesia': 'liga-1', 'vietnam': 'v-league', 'india': 'indian-super-league',
    'qatar': 'qsl', 'united-arab-emirates': 'uae-league', 'australia': 'a-league',
    # Africa
    'nigeria': 'npfl', 'south-africa': 'premiership', 'egypt': 'premier-league', 'morocco': 'botola-pro', 'algeria': 'ligue-1',
    'tunisia': 'ligue-professionnelle-1', 'ghana': 'premier-league', 'kenya': 'premier-league', 'tanzania': 'ligi-kuu-bara', 'zambia': 'super-league',
}


def get(path):
    for a in range(4):
        try:
            req = urllib.request.Request(BASE + path, headers={'User-Agent': UA, 'Accept-Language': 'en'})
            with urllib.request.urlopen(req, timeout=40) as r:
                txt = r.read().decode('utf-8', 'ignore')
            time.sleep(3)
            return txt
        except Exception as e:
            print(f'  retry {a + 1} {path} ({type(e).__name__})', flush=True); time.sleep(8 * (a + 1))
    return ''


def seasons(country, league):
    """Season pages from the country page: /football/<country>/<league>-YYYY[-YYYY]/ (newest first) plus the current one."""
    page = get(f'/football/{country}/')
    found = set(re.findall(rf'href="/football/{country}/({re.escape(league)}(?:-\d{{4}}(?:-\d{{4}})?)?)/"', page))
    key = lambda sl: int((re.findall(r'(\d{4})', sl) or ['9999'])[-1])
    return [f"/football/{country}/{sl}/" for sl in sorted(found, key=key, reverse=True) if re.search(r"\d{4}", sl)]


def parse(page):
    rows = []
    for tr in re.findall(r'<tr[^>]*>(.*?)</tr>', page, re.S):
        odds = re.findall(r'data-odd="([\d.]+)"', tr)
        m = re.search(r'<a[^>]*href="/football/[^"]*"[^>]*>(.*?)</a>', tr, re.S)
        sc = re.search(r'>\s*(\d+):(\d+)\s*(?:<|ET|pen)', tr)
        dt = re.search(r'(\d{2}\.\d{2}\.(?:\d{4})?)', tr)
        if not (m and sc and len(odds) >= 3):
            continue
        teams = re.sub(r'<[^>]+>', '', m.group(1))
        if ' - ' not in teams:
            continue
        home, away = [H.unescape(t).strip() for t in teams.split(' - ', 1)]
        ds = dt.group(1) if dt else ''
        if ds and len(ds) == 6:                     # 'dd.mm.' = current year on BetExplorer (fix 20 Nov 2026)
            ds += str(__import__('datetime').date.today().year)
        rows.append(dict(date=ds, home=home, away=away, hg=sc.group(1), ag=sc.group(2),
                         odd_1=odds[0], odd_x=odds[1], odd_2=odds[2]))
    return rows


def main(back=6):
    os.makedirs(OUT, exist_ok=True)
    done = set()
    if os.path.exists(PATH):
        with open(PATH) as f:
            done = {(r['country'], r['season_slug']) for r in csv.DictReader(f)}
    cols = ['country', 'league', 'season_slug', 'date', 'home', 'away', 'hg', 'ag', 'odd_1', 'odd_x', 'odd_2']
    new = not os.path.exists(PATH)
    with open(PATH, 'a', newline='') as f:
        w = csv.DictWriter(f, cols, lineterminator='\n')
        if new:
            w.writeheader()
        for country, league in LEAGUES.items():
            ss = seasons(country, league)
            if not ss:
                print(f'{country}/{league}: no archive found (slug?)', flush=True); continue
            for s in ss[:back]:
                slug = s.rstrip('/').rsplit('/', 1)[-1]
                if (country, slug) in done:
                    continue
                rows = parse(get(s + 'results/'))
                for r in rows:
                    w.writerow(dict(country=country, league=league, season_slug=slug, **r))
                f.flush()
                print(f'{country} {slug}: {len(rows)} matches with odds', flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 6)
