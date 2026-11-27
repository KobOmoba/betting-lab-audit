"""Worldwide BetExplorer collector (Bayo, 18 Nov 2026: 'a real deep dive on female football on all continents and countries,
and lower leagues in all countries; football happens every day worldwide'). Free, polite. Paper research only.
  python3 bx_world.py discover            -> data_bx/world_leagues.csv (country, slug, kind: women|youth|cup|league)
  python3 bx_world.py collect women 3     -> data_bx/world_women.csv   (3 seasons per women's league)
  python3 bx_world.py collect top 2       -> top 2 divisions per country only (fast; resumable, remembers empty leagues)
  python3 bx_world.py collect league 2    -> data_bx/world_leagues_matches.csv (men's leagues incl. lower divisions)"""
import csv, os, re, sys
import bx_collect as B
OUT = B.OUT
LIST = os.path.join(OUT, 'world_leagues.csv')
CUP = re.compile(r'cup|pokal|copa|coppa|coupe|taca|beker|kupa|trophy|shield|super-?cup|supercopa|supercoppa|play-?off|friendly|youth|reserve|amateur-cup|league-cup')

def discover():
    home = B.get('/football/')
    countries = sorted(set(re.findall(r'href="/football/([a-z0-9-]+)/"', home)))
    with open(LIST, 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['country', 'slug', 'kind'])
        for c in countries:
            page = B.get(f'/football/{c}/')
            slugs = sorted(set(re.findall(rf'href="/football/{c}/([a-z0-9-]+)/"', page)))
            for s in slugs:
                if re.search(r'-\d{4}(-\d{4})?$', s):
                    continue
                kind = 'women' if 'women' in s else 'youth' if re.search(r'u\d{2}|youth|junior|primavera', s) else 'cup' if CUP.search(s) else 'league'
                w.writerow([c, s, kind])
            f.flush(); print(c, len(slugs), flush=True)

DONE = os.path.join(OUT, 'world_done.txt')
TOP = os.path.join(OUT, 'world_top2.csv')


def top(n=2):
    """Top-n men's league slugs per country, in BetExplorer's own page order (= division order)."""
    kinds = {(r['country'], r['slug']): r['kind'] for r in csv.DictReader(open(LIST))}
    have = set(open(TOP).read().split()) if os.path.exists(TOP) else set()
    with open(TOP, 'a') as f:
        for c in sorted({c for c, _ in kinds}):
            if any(x.startswith(c + ',') for x in have):
                continue
            order = []
            for x in re.findall(rf'href="/football/{c}/([a-z0-9-]+)/"', B.get(f'/football/{c}/')):
                if x not in order and kinds.get((c, x)) == 'league':
                    order.append(x)
            pick = order[:n] + (['serie-a-betano', 'serie-b'] if c == 'brazil' else [])
            f.write(''.join(f'{c},{x}\n' for x in pick) or f'{c},-\n'); f.flush()
            print(c, pick, flush=True)


def collect(kind, back):
    if kind == 'top':
        top()
        wanted = {tuple(x.split(',')) for x in open(TOP).read().split()}
    out = os.path.join(OUT, f'world_{"women" if kind == "women" else "leagues_matches"}.csv')
    done = set()
    if os.path.exists(out):
        with open(out) as f:
            done = {(r['country'], r['slug']) for r in csv.DictReader(f)}
    have_top = set()
    if kind == 'league' and os.path.exists(os.path.join(OUT, 'matches.csv')):
        with open(os.path.join(OUT, 'matches.csv')) as f:
            have_top = {(r['country'], r['league']) for r in csv.DictReader(f)}
    finished = set(open(DONE).read().split('\n')) if os.path.exists(DONE) else set()
    rows = [r for r in csv.DictReader(open(LIST)) if (r['kind'] == kind if kind != 'top' else (r['country'], r['slug']) in wanted) and (r['country'], r['slug']) not in have_top]
    new = not os.path.exists(out)
    with open(out, 'a', newline='') as f:
        w = csv.DictWriter(f, ['country', 'slug', 'season', 'date', 'home', 'away', 'hg', 'ag', 'odd_1', 'odd_x', 'odd_2'], lineterminator='\n')
        if new:
            w.writeheader()
        for r in rows:
            if (r['country'], r['slug']) in done or f"{r['country']},{r['slug']}" in finished:
                continue
            n = 0
            for p in B.seasons(r['country'], r['slug'])[:back]:
                first = B.get(p + 'results/')
                subs = sorted(set(re.findall(r'href="(?:' + re.escape(p) + r'results/)?(\?(?:stage|month)=[A-Za-z0-9-]+)"', first)))[:12]
                seen = set()
                for h in [first] + [B.get(p + 'results/' + s) for s in subs]:
                    for m in B.parse(h):
                        k = (m['home'], m['away'], m['hg'], m['ag'], m['odd_1'])
                        if k not in seen:
                            seen.add(k); n += 1
                            w.writerow(dict(country=r['country'], slug=r['slug'], season=p.strip('/').rsplit('/', 1)[-1], **m))
            f.flush(); print(f"{r['country']} {r['slug']}: {n} games with odds", flush=True)
            open(DONE, 'a').write(f"{r['country']},{r['slug']}\n")

def current():
    """This season's results (no year in the URL) + re-collect seasons whose 2026 dates were missing. Resumable."""
    out = os.path.join(OUT, 'world_current.csv'); done_p = os.path.join(OUT, 'world_current_done.txt')
    done = set(open(done_p).read().split()) if os.path.exists(done_p) else set()
    leagues = [tuple(x.split(',')) for x in open(TOP).read().split() if not x.endswith(',-')]
    if os.path.exists(os.path.join(OUT, 'matches.csv')):
        with open(os.path.join(OUT, 'matches.csv')) as f:
            leagues += sorted({(r['country'], r['league']) for r in csv.DictReader(f)})
    new = not os.path.exists(out)
    with open(out, 'a', newline='') as f:
        w = csv.DictWriter(f, ['country', 'slug', 'season', 'date', 'home', 'away', 'hg', 'ag', 'odd_1', 'odd_x', 'odd_2'], lineterminator='\n')
        if new:
            w.writeheader()
        for c, sl in dict.fromkeys(leagues):
            pages = [f'/football/{c}/{sl}/'] + B.seasons(c, sl)[:1]      # current season + the latest archived one
            for p in pages:
                key = f'{c},{p}'
                if key in done:
                    continue
                first = B.get(p + 'results/'); n = 0
                subs = sorted(set(re.findall(r'href="(?:' + re.escape(p) + r'results/)?(\?(?:stage|month)=[A-Za-z0-9-]+)"', first)))[:12]
                seen = set()
                for h in [first] + [B.get(p + 'results/' + s) for s in subs]:
                    for m in B.parse(h):
                        k = (m['home'], m['away'], m['hg'], m['ag'], m['odd_1'])
                        if k not in seen:
                            seen.add(k); n += 1
                            w.writerow(dict(country=c, slug=sl, season=p.strip('/').rsplit('/', 1)[-1], **m))
                f.flush(); open(done_p, 'a').write(key + '\n')
                print(c, p, n, 'games', flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'current':
        current(); sys.exit()
    discover() if sys.argv[1] == 'discover' else collect(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 3)
