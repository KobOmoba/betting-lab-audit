"""Frozen pre-kickoff ledger (auditor step 1).

Every market the engine judges for a game is written here BEFORE kickoff: the chosen 🟢 pick, the other markets
that passed, and the ones that failed (the "shadow" ledger), each with the bot % and the model %.
The file is append-only and hash-chained: each entry carries the SHA-256 of the previous entry, so changing,
deleting or back-dating any old line breaks every hash after it. Each day's chain head is also committed to
GitHub, whose server time is an outside witness that the entries existed before kickoff.

Results are never written into the ledger. They go to a separate file keyed by entry hash (later steps).

Usage (from the repo root):
  python3 audit/ledger.py freeze <YYYY-MM-DD> [--tonight]   run the engine (no Telegram) and freeze what it judged
  python3 audit/ledger.py verify                              check the whole chain
  python3 audit/ledger.py summary [<YYYY-MM-DD>]              counts by status
"""
import hashlib, json, os, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(ROOT, 'audit', 'ledger.jsonl')
ANCHORS = os.path.join(ROOT, 'audit', 'anchors.md')
GENESIS = '0' * 64
FIELDS = ('seq', 'frozen_utc', 'day', 'ko', 'league', 'home', 'away', 'src', 'kind', 'pick', 'bot', 'model', 'fair', 'price', 'status', 'engine', 'prev')


def canon(e):
    """The exact bytes that are hashed: fixed field order, no spaces, no hash field."""
    return json.dumps({k: e.get(k) for k in FIELDS}, separators=(',', ':'), ensure_ascii=False, sort_keys=False)


def digest(e):
    return hashlib.sha256(canon(e).encode()).hexdigest()


def read():
    if not os.path.exists(LEDGER):
        return []
    return [json.loads(l) for l in open(LEDGER, encoding='utf-8') if l.strip()]


def verify(entries=None):
    """Returns (ok, message). Checks order, links and every hash."""
    entries = read() if entries is None else entries
    prev = GENESIS
    for i, e in enumerate(entries):
        if e.get('seq') != i:
            return False, f'entry {i}: sequence is {e.get("seq")}'
        if e.get('prev') != prev:
            return False, f'entry {i}: link to the previous entry is broken'
        if digest(e) != e.get('hash'):
            return False, f'entry {i}: contents changed after freezing (hash mismatch)'
        if e['ko'] <= e['frozen_utc']:
            return False, f'entry {i}: frozen after kickoff'
        prev = e['hash']
    return True, f'{len(entries)} entries, chain intact, head {prev[:16]}'


def engine_version():
    """Short git commit of the engine that made the judgement (blank outside git)."""
    try:
        import subprocess
        return subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    except Exception:
        return ''


def freeze(day, tonight=False):
    sys.path.insert(0, ROOT); os.chdir(ROOT)
    import one_list as OL
    OL.AUDIT.clear(); OL.AUDIT_GAMES.clear()
    OL.main(day, send=False, tonight=tonight)
    gp = os.path.join(ROOT, 'audit', f'games_{day}.json')          # favourite side + BetExplorer id per game (for price snapshots)
    games = json.load(open(gp)) if os.path.exists(gp) else {}
    games.update({f'{h}|{a}': v for (h, a), v in OL.AUDIT_GAMES.items()})
    json.dump(games, open(gp, 'w'), indent=0, ensure_ascii=False)
    entries = read()
    ok, msg = verify(entries)
    if not ok:
        raise SystemExit('LEDGER BROKEN, not adding to it: ' + msg)
    have = {(e['day'], e['home'], e['away'], e['kind']) for e in entries}
    now = datetime.now(timezone.utc).isoformat(timespec='seconds')
    prev = entries[-1]['hash'] if entries else GENESIS
    ver, added = engine_version(), 0
    with open(LEDGER, 'a', encoding='utf-8') as f:
        for r in OL.AUDIT:
            if r['ko'] <= now or (day, r['home'], r['away'], r['kind']) in have:
                continue                                   # never freeze after kickoff; freeze each market once
            e = {'seq': len(entries) + added, 'frozen_utc': now, 'day': day, 'fair': r.get('fair'), 'engine': ver, 'prev': prev,
                 **{k: r[k] for k in ('ko', 'league', 'home', 'away', 'src', 'kind', 'pick', 'bot', 'model', 'price', 'status')}}
            e['hash'] = digest(e)
            f.write(json.dumps(e, ensure_ascii=False) + '\n')
            have.add((day, r['home'], r['away'], r['kind'])); prev = e['hash']; added += 1
    ok, msg = verify()
    with open(ANCHORS, 'a', encoding='utf-8') as f:
        f.write(f"- {now} · {day}{' tonight' if tonight else ''} · +{added} entries · {msg}\n")
    print(f'froze {added} entries · {msg}')
    return ok


def summary(day=None):
    from collections import Counter
    es = [e for e in read() if day is None or e['day'] == day]
    c = Counter(e['status'] for e in es)
    print(f"{len(es)} entries" + (f" for {day}" if day else '') + ': ' + ', '.join(f'{k} {v}' for k, v in c.most_common()))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'freeze':
        sys.exit(0 if freeze(sys.argv[2], '--tonight' in sys.argv) else 1)
    elif cmd == 'verify':
        ok, msg = verify(); print(('OK ' if ok else 'BROKEN ') + msg); sys.exit(0 if ok else 1)
    elif cmd == 'summary':
        summary(sys.argv[2] if len(sys.argv) > 2 else None)
    else:
        print(__doc__)
