"""The replica's OWN Telegram sender (Bayo 27 Nov: "i can give it its own telegram bot to send its picks").
Reads AUDIT_TELEGRAM_BOT_TOKEN and AUDIT_TELEGRAM_CHAT_ID from the environment (never from a file). Refuses to use the main
betting bot's token. Every message starts with [AUDIT BOT]. Without the two variables, messages go to audit/outbox.txt.
Usage: python3 own_send.py "text"   or   import own_send; own_send.send(text)"""
import json, os, sys, time, urllib.error, urllib.parse, urllib.request

OUTBOX = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'outbox.txt')


def send(text):
    text = '[AUDIT BOT]\n' + str(text)
    tok, chat = os.environ.get('AUDIT_TELEGRAM_BOT_TOKEN'), os.environ.get('AUDIT_TELEGRAM_CHAT_ID')
    if not tok or not chat or tok == os.environ.get('TELEGRAM_BOT_TOKEN'):
        with open(OUTBOX, 'a') as f:
            f.write(f"\n--- {time.strftime('%Y-%m-%d %H:%M:%SZ', time.gmtime())} (held: replica bot not connected)\n{text}\n")
        return 'held'
    try:
        data = urllib.parse.urlencode({'chat_id': chat, 'text': text[:4000]}).encode()
        with urllib.request.urlopen(f'https://api.telegram.org/bot{tok}/sendMessage', data=data, timeout=30) as r:
            return 'sent' if json.loads(r.read()).get('ok') else 'ERROR: Telegram not ok'
    except urllib.error.HTTPError as e:                   # Telegram's own reason (e.g. "chat not found"); never the URL (it holds the token)
        try:
            why = json.loads(e.read()).get('description', '')
        except Exception:
            why = ''
        return f'ERROR: Telegram {e.code} {why}'.strip()
    except Exception as e:
        return f'ERROR: Telegram {type(e).__name__}'


if __name__ == '__main__':
    print(send(' '.join(sys.argv[1:])))
