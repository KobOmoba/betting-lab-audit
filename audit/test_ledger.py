"""Tamper tests for the frozen ledger: python3 audit/test_ledger.py"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ledger as L

def chain(n):
    es, prev = [], L.GENESIS
    for i in range(n):
        e = {'seq': i, 'frozen_utc': '2026-11-24T09:00:00+00:00', 'day': '2026-11-24', 'ko': '2026-11-24T19:45:00+00:00', 'league': 'X',
             'home': f'H{i}', 'away': f'A{i}', 'src': 'main', 'kind': 'o15', 'pick': 'Over 1.5', 'bot': 0.9, 'model': 0.88, 'fair': 1.136,
             'price': None, 'status': 'chosen', 'engine': 'abc', 'prev': prev}
        e['hash'] = L.digest(e); prev = e['hash']; es.append(e)
    return es

good = chain(5)
assert L.verify(good)[0], 'clean chain passes'
t = copy.deepcopy(good); t[2]['model'] = 0.95
assert not L.verify(t)[0], 'changed number is caught'
t = copy.deepcopy(good); t[2]['model'] = 0.95; t[2]['hash'] = L.digest(t[2])
assert not L.verify(t)[0], 're-hashing one entry still breaks the next link'
t = copy.deepcopy(good); del t[1]
assert not L.verify(t)[0], 'deleted entry is caught'
t = copy.deepcopy(good); t[3]['frozen_utc'] = '2026-11-24T20:00:00+00:00'; t[3]['hash'] = L.digest(t[3])
assert not L.verify(t)[0], 'after-kickoff entry is caught'
print('ledger tamper tests: 5/5 passed')
