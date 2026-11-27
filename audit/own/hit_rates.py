"""Hit-rates from Bayo's real settled slips (slips/results.csv): goals, corners, unders, and 🟢-only.
Usage: python3 hit_rates.py   -> short block for the Telegram summary."""
import csv, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'slips', 'results.csv')
rows = [r for r in csv.DictReader(open(p)) if r['result'] in ('W', 'L')]
def rate(rs):
    w = sum(r['result'] == 'W' for r in rs)
    return f"{w}/{len(rs)} ({round(100*w/len(rs))}%)" if rs else "0/0"
g = [r for r in rows if r.get('kind', r.get('type')) == 'goals']
c = [r for r in rows if r.get('kind', r.get('type')) == 'corners']
u = [r for r in rows if r.get('line', r.get('pick','')).lower().startswith('under')]
green = lambda rs: [r for r in rs if r.get('our_colour') == 'green']
print("📈 HIT-RATES (real slips, all time)")
print(f"Goals {rate(g)} · 🟢 {rate(green(g))}")
print(f"Corners {rate(c)} · 🟢 {rate(green(c))}")
print(f"Unders {rate(u)}")

# Every mood-check pick (green/amber/red), settled by settle_mood.py
mp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'paper', 'mood_picks.csv')
if os.path.exists(mp):
    picks = [r for r in csv.DictReader(open(mp)) if r.get('result') in ('W', 'L')]
    def mtype(r):
        m = r['market'].lower()
        if 'corner' in m: return 'corners'
        if m.startswith('under') or 'not to score' in m or m.startswith('btts no'): return 'unders'
        return 'goals over'
    print("🧠 ALL MOOD PICKS (settled)")
    print(' · '.join(f"{e} {rate([r for r in picks if r['colour'] == c])}" for e, c in (('🟢', 'green'), ('🟡', 'amber'), ('🔴', 'red'))))
    print(' · '.join(f"{t} {rate([r for r in picks if mtype(r) == t])}" for t in ('goals over', 'unders', 'corners')))

    def lst(r):
        m = r['market'].lower()
        return 'corners' if 'corner' in m else 'wins' if m.startswith(('1x2', 'double chance')) else 'goals'
    def slot(r):
        k = r.get('ko') or ''
        return 'early<19UTC' if k and k < '19:00' else 'late' if k else '?'
    print(' · '.join(f"{t} {rate([r for r in picks if lst(r) == t])}" for t in ('goals', 'wins', 'corners')))
    print(' · '.join(f"{t} {rate([r for r in picks if slot(r) == t])}" for t in ('early<19UTC', 'late')))
