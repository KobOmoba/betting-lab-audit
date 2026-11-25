"""Owners / chairmen / presidents for every club (Bayo: management = owners + daily executives + coaches). Paper research only.
Free sources: Wikidata SPARQL (Transfermarkt club id P7223 -> owned by P127, chairperson P488, director/manager P1037,
with start/end dates) + the English Wikipedia infobox (owner, chairman, president fields).
Usage: python3 owners_collect.py   -> data_tm/owners_wikidata.csv, data_tm/owners_infobox.csv"""
import json, os, re, time, urllib.parse, urllib.request
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'data_tm')
UA = 'betting-lab-research/0.1 (paper research; contact via repo)'

def sparql(q):
    url = 'https://query.wikidata.org/sparql?' + urllib.parse.urlencode({'query': q, 'format': 'json'})
    for a in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=90) as r:
                return json.load(r)['results']['bindings']
        except Exception as e:
            print('  retry', type(e).__name__, flush=True); time.sleep(10 * (a + 1))
    return []

clubs = pd.read_csv(os.path.join(OUT, 'open', 'clubs.csv.gz'))[['club_id', 'name']]
ids = [str(int(i)) for i in clubs.club_id.dropna().unique()]
rows = []
if os.environ.get('INFOBOX_ONLY'):
    ids = []
for k in range(0, len(ids), 150):
    vals = ' '.join(f'"{i}"' for i in ids[k:k + 150])
    q = f'''SELECT ?tm ?item ?itemLabel ?article ?role ?whoLabel ?start ?end WHERE {{
      VALUES ?tm {{ {vals} }} ?item wdt:P7223 ?tm .
      OPTIONAL {{ ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> . }}
      OPTIONAL {{ VALUES ?prop {{ p:P127 p:P488 p:P1037 }} ?item ?prop ?st . ?st ?ps ?who .
                 ?pp wikibase:claim ?prop ; wikibase:statementProperty ?ps .
                 BIND(STRAFTER(STR(?prop), "prop/") AS ?role)
                 OPTIONAL {{ ?st pq:P580 ?start }} OPTIONAL {{ ?st pq:P582 ?end }} }}
      SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }} }}'''
    for b in sparql(q):
        g = lambda x: b.get(x, {}).get('value', '')
        rows.append(dict(tm_club_id=g('tm'), wikidata=g('item').rsplit('/', 1)[-1], club=g('itemLabel'), article=g('article'),
                         role={'P127': 'owner', 'P488': 'chairperson', 'P1037': 'director/manager'}.get(g('role'), ''),
                         who=g('whoLabel'), start=g('start')[:10], end=g('end')[:10]))
    print(f'clubs {k + 150}/{len(ids)}: {len(rows)} rows', flush=True); time.sleep(2)
W = pd.DataFrame(rows).drop_duplicates() if rows else pd.read_csv(os.path.join(OUT, 'owners_wikidata.csv'), dtype=str).fillna('')
W.to_csv(os.path.join(OUT, 'owners_wikidata.csv'), index=False)
print('wikidata rows', len(W), '| clubs found', W.tm_club_id.nunique(), '| with any owner/chair', W[W.role != ''].tm_club_id.nunique())
# Wikipedia infobox (current owner / chairman / president)
FIELDS = ('owner', 'chairman', 'president', 'chairperson', 'ceo', 'mgrtitle', 'manager', 'chrtitle')
arts = W[W.article != ''].drop_duplicates('tm_club_id')[['tm_club_id', 'article']]
ib = []
for r in arts.itertuples():
    title = urllib.parse.unquote(r.article.rsplit('/', 1)[-1])
    url = 'https://en.wikipedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'prop': 'revisions', 'rvprop': 'content', 'rvslots': 'main',
                                                                         'titles': title, 'format': 'json', 'formatversion': 2})
    txt = None
    for a in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=40) as resp:
                txt = json.load(resp)['query']['pages'][0]['revisions'][0]['slots']['main']['content']
            break
        except Exception:
            time.sleep(5 * (a + 1))
    if txt is None:
        continue
    d = {'tm_club_id': r.tm_club_id, 'title': title}
    for f in FIELDS:
        m = re.search(r'\|\s*' + f + r'\s*=\s*(.+)', txt[:20000])
        if m:
            v = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', m.group(1))
            v = re.sub(r'\{\{[^}]*\}\}|<ref.*?(</ref>|/>)|<[^>]+>', '', v).strip()
            d[f] = v[:200]
    ib.append(d); time.sleep(1.5)
pd.DataFrame(ib).to_csv(os.path.join(OUT, 'owners_infobox.csv'), index=False)
print('infoboxes', len(ib))
