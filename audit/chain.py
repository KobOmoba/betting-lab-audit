"""Append-only, hash-chained JSON-lines files (shared by the price snapshots; the ledger keeps its own copy in ledger.py).
Each record holds the SHA-256 of the one before it, so editing, deleting or re-ordering any line breaks the chain."""
import hashlib, json, os

GENESIS = '0' * 64


def _canon(rec, fields):
    return json.dumps({k: rec.get(k) for k in fields}, separators=(',', ':'), ensure_ascii=False)


def digest(rec, fields):
    return hashlib.sha256(_canon(rec, fields).encode()).hexdigest()


def read(path):
    if not os.path.exists(path):
        return []
    return [json.loads(l) for l in open(path, encoding='utf-8') if l.strip()]


def verify(path, fields):
    prev = GENESIS
    rows = read(path)
    for i, r in enumerate(rows):
        if r.get('seq') != i or r.get('prev') != prev or digest(r, fields) != r.get('hash'):
            return False, f'{os.path.basename(path)} entry {i}: chain broken'
        prev = r['hash']
    return True, f'{len(rows)} entries, chain intact, head {prev[:16]}'


def append(path, fields, recs):
    """Append records (dicts) after checking the existing chain. Returns how many were added."""
    ok, msg = verify(path, fields)
    if not ok:
        raise SystemExit('NOT WRITING: ' + msg)
    rows = read(path)
    prev = rows[-1]['hash'] if rows else GENESIS
    with open(path, 'a', encoding='utf-8') as f:
        for i, r in enumerate(recs):
            r = {**r, 'seq': len(rows) + i, 'prev': prev}
            r['hash'] = digest(r, fields)
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
            prev = r['hash']
    return len(recs)


def witness(paths, msg):
    """Outside witness for time-critical records (auditor's third review, point 6): commit + push the given files to GitHub at once,
    so GitHub's clock shows they existed before kick-off. Never raises; retries a rejected push after a rebase."""
    import subprocess, time
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    run = lambda *a: subprocess.run(['git', *a], cwd=root, capture_output=True, text=True)
    try:
        run('add', *paths)
        if run('diff', '--cached', '--quiet').returncode == 0:
            return True
        run('commit', '-q', '-m', msg)
        for i in range(4):
            if run('push', '-q', 'origin', 'HEAD:main').returncode == 0:
                return True
            run('pull', '-q', '--rebase', '--autostash', 'origin', 'main'); time.sleep(2 ** i)
    except Exception:
        pass
    return False
