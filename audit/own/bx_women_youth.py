"""Women's and youth football with odds, from BetExplorer, free (Bayo, 13 Nov: 'you haven't done the women teams, leagues and
national teams, and youth games'). Paper research only. Usage: python3 bx_women_youth.py -> data_bx/women_youth.csv
category: women_league | women_intl | youth_intl | youth_league"""
import csv, os, re
import bx_collect as B
OUT = os.path.join(B.OUT, 'women_youth.csv')
WOMEN_LEAGUES = {'england': 'wsl', 'usa': 'nwsl-women', 'spain': 'liga-f-women', 'germany': 'bundesliga-women', 'france': 'premiere-ligue-women',
                 'sweden': 'allsvenskan-women', 'italy': 'serie-a-women', 'netherlands': 'eredivisie-women', 'norway': 'toppserien-women',
                 'denmark': 'a-liga-women', 'australia': 'a-league-women', 'japan': 'we-league-women', 'brazil': 'brasileiro-women',
                 'mexico': 'liga-mx-women', 'scotland': 'swpl-1-women', 'portugal': 'liga-bpi-women', 'south-korea': 'wk-league-women',
                 'china': 'super-league-women', 'south-africa': 'super-league-women'}
YOUTH_LEAGUES = {'england': 'premier-league-2', 'italy': 'primavera-1', 'germany': 'dfb-youth-league'}
W = 'world'; E = 'europe'; A = 'africa'; S = 'south-america'; AS = 'asia'
COMPS = ([('women_intl', W, f'friendly-international-women-{y}') for y in (2022, 2023, 2024, 2025)] +
         [('women_intl', W, 'world-cup-women-2023'), ('women_intl', W, 'olympic-games-women-2024'), ('women_intl', E, 'euro-women-2022'),
          ('women_intl', E, 'uefa-nations-league-women-2023-2024'), ('women_intl', E, 'uefa-nations-league-women-2025'),
          ('women_intl', A, 'africa-cup-of-nations-women-2022'), ('women_intl', A, 'africa-cup-of-nations-women-2024'),
          ('women_intl', S, 'copa-america-women-2022'), ('women_intl', AS, 'asian-cup-women-2022')] +
         [('youth_intl', W, c) for c in ('world-cup-u17-2023', 'world-cup-u17-2025', 'world-cup-u20-2023')] +
         [('youth_intl', E, f'euro-u{a}-{y}') for a in (17, 19) for y in (2022, 2023, 2024, 2025)] +
         [('youth_intl', E, c) for c in ('euro-u21-2023', 'euro-u21-2025')] +
         [('youth_intl', E, f'elite-league-u20-{s}') for s in ('2022-2023', '2023-2024', '2024-2025')] +
         [('youth_intl', A, c) for c in ('africa-cup-of-nations-u17-2023', 'africa-cup-of-nations-u17-2025', 'africa-cup-of-nations-u20-2023',
                                         'africa-cup-of-nations-u20-2025', 'africa-cup-of-nations-u23-2023')] +
         [('youth_intl', AS, c) for c in ('afc-asian-cup-u17-2023', 'afc-asian-cup-u17-2025', 'afc-asian-cup-u20-2023', 'afc-asian-cup-u20-2025',
                                          'afc-asian-cup-u23-2022', 'afc-asian-cup-u23-2024')])

def grab(path):
    first = B.get(path + 'results/')
    subs = sorted(set(re.findall(r'href="(?:' + re.escape(path) + r'results/)?(\?(?:stage|month)=[A-Za-z0-9-]+)"', first)))
    seen, out = set(), []
    for h in [first] + [B.get(path + 'results/' + s) for s in subs]:
        for r in B.parse(h):
            k = (r['home'], r['away'], r['hg'], r['ag'], r['odd_1'])
            if k not in seen:
                seen.add(k); out.append(r)
    return out

done = set()
if os.path.exists(OUT):
    with open(OUT) as f:
        done = {r['comp'] for r in csv.DictReader(f)}
new = not os.path.exists(OUT)
with open(OUT, 'a', newline='') as f:
    w = csv.DictWriter(f, ['category', 'region', 'comp', 'date', 'home', 'away', 'hg', 'ag', 'odd_1', 'odd_x', 'odd_2'], lineterminator='\n')
    if new:
        w.writeheader()
    jobs = [(cat, reg, c, f'/football/{reg}/{c}/') for cat, reg, c in COMPS]
    for cat, lg in (('women_league', WOMEN_LEAGUES), ('youth_league', YOUTH_LEAGUES)):
        for country, slug in lg.items():
            for p in B.seasons(country, slug)[:4]:
                jobs.append((cat, country, p.strip('/').rsplit('/', 1)[-1], p))
    for cat, reg, comp, path in jobs:
        if comp in done:
            continue
        rows = grab(path)
        for r in rows:
            w.writerow(dict(category=cat, region=reg, comp=comp, **r))
        f.flush(); print(f'{cat} {reg} {comp}: {len(rows)} games with odds', flush=True)
