"""Send betting-bot summaries to Bayo's second brain (Aari reads it). Paper money only.
Usage: python3 brain.py "content" [tag ...]   -> queue + try to flush
       python3 brain.py --flush               -> flush the queue only
Goes through Aari's relay: POST /api/unlock with env AARI_PASSCODE -> token (memory only), then
POST /api/memory {items:[{content,tags}]} with header x-aari-token (max 80 items, 4000 chars each).
If AARI_PASSCODE is missing, entries wait in brain_queue.md. Passcode and token are never printed or saved."""
import json, os, sys, urllib.request
from datetime import datetime, timezone
Q = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'brain_queue.md')
HEAD = '# brain_queue.md: summaries waiting for the second brain (one JSON per line; flushed by brain.py)\n'


def load():
    if not os.path.exists(Q):
        return []
    return [json.loads(l[2:]) for l in open(Q).read().splitlines() if l.startswith('- {')]


def save(items):
    open(Q, 'w').write(HEAD + ''.join(f'- {json.dumps(i, ensure_ascii=False)}\n' for i in items))


AARI = 'https://project-0diw5.vercel.app/api/'


def _req(path, body, headers=None):
    h = {'Content-Type': 'application/json', 'User-Agent': 'betting-bot'}
    h.update(headers or {})
    r = urllib.request.Request(AARI + path, data=json.dumps(body).encode(), method='POST', headers=h)
    with urllib.request.urlopen(r, timeout=30) as resp:
        return resp.status, json.load(resp)


def flush():
    pc = os.environ.get('AARI_PASSCODE', '')
    items = load()
    if not items or not pc:
        return 0
    try:
        st, d = _req('unlock', {'passcode': pc})
        tok = d.get('token')
        if not tok:
            print('brain: unlock gave no token'); return 0
        batch = [{'content': i['content'][:4000], 'tags': i.get('tags', ['betting-bot'])} for i in items[:80]]
        st, _ = _req('memory', {'items': batch}, {'x-aari-token': tok})
    except Exception as e:
        print(f'brain: send failed ({type(e).__name__})'); return 0
    if 200 <= st < 300:
        save(items[80:]); print(f'brain: sent {len(batch)}, queued {len(items) - len(batch)}'); return len(batch)
    print(f'brain: HTTP {st}'); return 0


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] != '--flush':
        ts = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
        items = load()
        items.append({'content': f'[{ts}] ' + sys.argv[1], 'tags': ['betting-bot'] + sys.argv[2:], 'source': 'betting-bot'})
        save(items)
    flush()
