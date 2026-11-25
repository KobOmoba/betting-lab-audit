import csv, re, sys, os
sys.path.insert(0, '.')
import bx_world as W
B = W.B
out = 'audit/work/ucl.csv'
w = csv.writer(open(out, 'w', newline=''))
w.writerow(['comp', 'season', 'home', 'away', 'hg', 'ag', 'odd_1', 'odd_x', 'odd_2'])
for comp in ('champions-league', 'europa-league'):
    for p in B.seasons('europe', comp)[:10]:
        first = B.get(p + 'results/')
        subs = sorted(set(re.findall(r'href="(?:' + re.escape(p) + r'results/)?(\?(?:stage|month)=[A-Za-z0-9-]+)"', first)))[:14]
        seen = set(); n = 0
        for h in [first] + [B.get(p + 'results/' + s) for s in subs]:
            for m in B.parse(h):
                k = (m['home'], m['away'], m['hg'], m['ag'], m['odd_1'])
                if k not in seen:
                    seen.add(k); n += 1
                    w.writerow([comp, p.strip('/').rsplit('/', 1)[-1], m['home'], m['away'], m['hg'], m['ag'], m['odd_1'], m['odd_x'], m['odd_2']])
        print(comp, p, n, flush=True)
