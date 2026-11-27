"""Freshest results, every day (Bayo 25 Nov: "the statistics are available if you find it"; supervisor: newest form was missing).
world_current.csv is a one-off crawl (last 20 Nov) and its newest round had EMPTY dates ("Today/Yesterday"), so world_green.data()
dropped them. This reads BetExplorer's full day results page for each recent day (every competition worldwide, read-only)
and keeps finished games in data_bx/world_recent.csv with their real date. world_green.data() merges it.
Usage: python3 bx_recent.py [days_back=10]"""
import csv, os, re, sys, html as H
from datetime import datetime, timedelta, timezone
import bx_odds as X

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'data_bx', 'world_recent.csv')
COLS = ['country', 'slug', 'season', 'date', 'home', 'away', 'hg', 'ag', 'odd_1', 'odd_x', 'odd_2']


def day_results(day):
    y, m, d = day.split('-'); page = X._get(f'/football/results/?year={y}&month={int(m)}&day={int(d)}'); out = []
    for r in re.finditer(r'<tr data-dt="(\d+),(\d+),(\d+),\d+,\d+"[^>]*>(.*?)</tr>', page, re.S):
        dd, mm, yy, row = int(r.group(1)), int(r.group(2)), int(r.group(3)), r.group(4)
        link = re.search(r'href="/football/([^/"]+)/([^/"]+)/[^/"]+/[A-Za-z0-9]{8}/">(.*?)</a>', row, re.S)
        sc = re.search(r'table-main__result">.*?(\d+):(\d+)', row, re.S)
        if not link or not sc:
            continue
        teams = H.unescape(re.sub(r'<[^>]+>', '', link.group(3))).split(' - ')
        if len(teams) != 2:
            continue
        out.append(dict(country=link.group(1), slug=link.group(2), season=link.group(2), date=f'{dd:02d}.{mm:02d}.{yy}',
                        home=teams[0].strip(), away=teams[1].strip(), hg=int(sc.group(1)), ag=int(sc.group(2)), odd_1='', odd_x='', odd_2=''))
    return out


def main(back=10):
    have = {}
    if os.path.exists(OUT):
        for r in csv.DictReader(open(OUT)):
            have[(r['country'], r['slug'], r['date'], r['home'], r['away'])] = r
    today = datetime.now(timezone.utc).date(); n0 = len(have)
    for i in range(back, -1, -1):
        for r in day_results((today - timedelta(days=i)).isoformat()):
            have[(r['country'], r['slug'], r['date'], r['home'], r['away'])] = r
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', newline='') as f:
        w = csv.DictWriter(f, COLS, lineterminator='\n'); w.writeheader(); w.writerows(have.values())
    print(f'world_recent.csv: {len(have)} results ({len(have) - n0} new), last {back} days + today')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 10)
