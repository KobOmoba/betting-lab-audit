"""International (national team) results + average 1X2 odds from BetExplorer, free (Bayo, 13 Nov: 'add odds').
Friendlies 2016-2025 (by month) + World Cups, AFCON, Asian Cup, Euro, Copa America, Gold Cup, Nations Leagues (by stage).
Usage: python3 bx_intl.py -> data_bx/intl.csv. Paper research only."""
import csv, os, re
import bx_collect as B
OUT = os.path.join(B.OUT, 'intl.csv')
COMPS = ([f'/football/world/friendly-international-{y}/' for y in range(2016, 2026)] +
         [f'/football/world/world-cup-{y}/' for y in (2014, 2018, 2022)] +
         [f'/football/africa/africa-cup-of-nations-{y}/' for y in (2015, 2017, 2019, 2021, 2023, 2025)] +
         [f'/football/asia/asian-cup-{y}/' for y in (2015, 2019, 2023)] +
         [f'/football/europe/euro-{y}/' for y in (2016, 2020, 2024)] +
         [f'/football/south-america/copa-america-{y}/' for y in (2015, 2016, 2019, 2021)] +
         [f'/football/north-central-america/gold-cup-{y}/' for y in (2015, 2017, 2019, 2021, 2023)] +
         [f'/football/europe/uefa-nations-league-{s}/' for s in ('2018-2019', '2020-2021', '2022-2023', '2024-2025')] +
         [f'/football/north-central-america/concacaf-nations-league-{s}/' for s in ('2019-2020', '2022-2023', '2023-2024', '2024-2025')])
done = set()
if os.path.exists(OUT):
    with open(OUT) as f:
        done = {r['comp'] for r in csv.DictReader(f)}
new = not os.path.exists(OUT)
with open(OUT, 'a', newline='') as f:
    w = csv.DictWriter(f, ['comp', 'page', 'date', 'home', 'away', 'hg', 'ag', 'odd_1', 'odd_x', 'odd_2'], lineterminator='\n')
    if new:
        w.writeheader()
    for c in COMPS:
        comp = c.strip('/').rsplit('/', 1)[-1]
        if comp in done:
            continue
        first = B.get(c + 'results/')
        subs = sorted(set(re.findall(r'href="(?:' + re.escape(c) + r'results/)?(\?(?:stage|month)=[A-Za-z0-9-]+)"', first)))
        pages = [('', first)] + [(s, B.get(c + 'results/' + s)) for s in subs]
        seen = set(); n = 0
        for s, h in pages:
            for r in B.parse(h):
                k = (r['home'], r['away'], r['hg'], r['ag'], r['odd_1'])
                if k in seen:
                    continue
                seen.add(k); n += 1
                w.writerow(dict(comp=comp, page=s, **r))
        f.flush(); print(f'{comp}: {n} games with odds ({len(pages)} pages)', flush=True)
