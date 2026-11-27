"""Yesterday's tickets, leg by leg (Bayo 25 Nov: "I did not see any of these results... presentation on Telegram has to be properly presented").
Sends ONE clear message: each ticket that was really sent (council C#/CN# and 💎 V#/VN#), every leg ✅/❌ with the score, and the ticket verdict.
Usage: python3 results_msg.py [YYYY-MM-DD] [--send]   (default = yesterday)"""
import csv, os, subprocess, sys
from datetime import date, timedelta
HERE = os.path.dirname(os.path.abspath(__file__))


def main(day, send=False):
    rows = [r for r in csv.DictReader(open(os.path.join(HERE, 'paper', 'mood_picks.csv')))
            if r['date'] == day and r['date'] >= '2026-11-25' and r['colour'] in ('green', 'value', 'win') and r['ticket'][:1] in ('C', 'V', 'W')]
    nice = date.fromisoformat(day).strftime('%a %d %b')
    if not rows:
        txt = f"📊 RESULTS · {nice}\nNo ticket was sent that day."
    else:
        out = [f"📊 RESULTS · {nice} (tickets sent that day)"]
        for t in sorted({r['ticket'] for r in rows}):
            legs = [r for r in rows if r['ticket'] == t]
            res = [r['result'] for r in legs]
            verdict = '⏳ still playing' if any(x not in ('W', 'L', 'void') for x in res) else ('✅ WON' if all(x in ('W', 'void') for x in res) else '❌ LOST')
            name = ('💎 VALUE TICKET ' if t.startswith('V') else '🏆 WIN VALUE TICKET ' if t.startswith('W') else '🎫 TICKET ') + t.lstrip('CVWN') + (' (tonight)' if 'N' in t else '')
            out.append(f"{name} · {verdict} · {sum(x == 'W' for x in res)} of {len(legs)} legs won")
            for r in legs:
                mark = {'W': '✅', 'L': '❌', 'void': '➖'}.get(r['result'], '⏳')
                out.append(f"  {mark} {r['match']} · {r['market'].replace('COUNCIL ', '')} · {r['score'] or 'not settled'}")
        g = [r for r in csv.DictReader(open(os.path.join(HERE, 'paper', 'mood_picks.csv'))) if r['date'] >= '2026-11-25' and r['colour'] == 'green' and r['ticket'][:1] == 'C' and r['result'] in ('W', 'L')]
        if g:
            out.append(f"\nCouncil 🟢 legs on real tickets since 25 Nov: {sum(r['result'] == 'W' for r in g)} won, {sum(r['result'] == 'L' for r in g)} lost")
        txt = '\n'.join(out)
    print(txt)
    if send:
        subprocess.run(['python3', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'own_send.py'), txt[:3900]], capture_output=True, cwd='.')


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    main(a[0] if a else (date.today() - timedelta(days=1)).isoformat(), '--send' in sys.argv)
