"""🟡 RESEARCH tracker (Bayo, 24 Nov: "Yes track"): "Favourite or Under 2.5" (SportyBet: "Home Team or Under 2.5" / "Away or Under 2.5").
History (101,870 games, worse era): fav <=1.15 95% · 1.15-1.25 92% · 1.25-1.40 89% · 1.40-1.60 86%.
Every game with the favourite at 1.60 or shorter is logged in paper/research_picks.csv (key '{f} win or Under 2.5', p = history),
and SportyBet's real price is read (public pages, read-only) into paper/or_u25_prices.csv, so after 100 settled picks we can see
BOTH the hit rate and whether SportyBet paid fair. Research only — never on a 🟢 ticket until rule 48 says so.
Usage: python3 track_fav_or_u25.py 2026-11-25"""
import csv, json, os, re, subprocess, sys
from datetime import datetime, timedelta, timezone
import daily_list as DL, settle_mood as S
HERE = os.path.dirname(os.path.abspath(__file__))
BANDS = [(1.00, 1.15, .946), (1.15, 1.25, .923), (1.25, 1.40, .890), (1.40, 1.60, .858)]
KEY = '{f} win or Under 2.5'


def sportybet_prices(games):
    js = os.path.join(HERE, 'sb_fetch.js')
    try:
        L = json.loads(subprocess.run(['node', js, 'list'], capture_output=True, text=True, timeout=900).stdout or '[]')
    except Exception:
        return {}
    want = {}
    for g in games:
        b = max(L, key=lambda x: S.sim(x['home'], g['home']) + S.sim(x['away'], g['away']), default=None)
        if b and S.sim(b['home'], g['home']) >= .6 and S.sim(b['away'], g['away']) >= .6:
            want[(g['home'], g['away'])] = b['id']
    try:
        P = json.loads(subprocess.run(['node', js, 'pages', *want.values()], capture_output=True, text=True, timeout=3000).stdout or '{}')
    except Exception:
        P = {}
    out = {}
    for g in games:
        t = P.get(want.get((g['home'], g['away']), ''), '')
        title = 'Home Team or Under 2.5' if g['hfav'] else 'Away or Under 2.5'
        i = t.find(f' {title} \n'); x = re.search(r'Yes\n([\d.]+)', t[i:i + 80]) if i >= 0 else None
        out[(g['home'], g['away'])] = float(x.group(1)) if x else None
    return out


def main(day):
    now = datetime.now(timezone.utc); games = []
    for r in DL.games(day):
        if not (r.get('o1') and r.get('o2')) or r['ko'] < now + timedelta(minutes=15):
            continue
        fo = min(r['o1'], r['o2']); p = next((v for lo, hi, v in BANDS if lo < fo <= hi), None)
        if p:
            games.append({**r, 'fo': fo, 'p': p, 'hfav': r['o1'] <= r['o2']})
    P = os.path.join(HERE, 'paper', 'research_picks.csv'); have = list(csv.DictReader(open(P))); cols = list(have[0].keys())
    seen = {(x['date'], x['home'], x['away'], x['key']) for x in have}
    new = [g for g in games if (day, g['home'], g['away'], KEY) not in seen]
    prices = sportybet_prices(new) if new else {}
    with open(P, 'a', newline='') as f:
        w = csv.DictWriter(f, cols, lineterminator='\n')
        for g in new:
            fav = g['home'] if g['hfav'] else g['away']
            w.writerow({**{c: '' for c in cols}, 'date': day, 'ko_utc': g['ko'].strftime('%Y-%m-%d %H:%M'), 'league': g['league'], 'home': g['home'], 'away': g['away'],
                        'fav': 'home' if g['hfav'] else 'away', 'fav_odds': g['fo'], 'key': KEY, 'pick': f'{fav} win or Under 2.5', 'p': g['p']})
    PP = os.path.join(HERE, 'paper', 'or_u25_prices.csv'); first = not os.path.exists(PP)
    with open(PP, 'a', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        if first:
            w.writerow(['date', 'home', 'away', 'fav_odds', 'p_history', 'fair', 'sportybet', 'at_or_above_fair'])
        for g in new:
            pr = prices.get((g['home'], g['away']))
            w.writerow([day, g['home'], g['away'], g['fo'], g['p'], round(1 / g['p'], 3), pr or '', '' if pr is None else ('yes' if pr >= 1 / g['p'] else 'no')])
    ok = [prices.get((g['home'], g['away'])) for g in new]
    print(f"🟡 Fav-or-Under-2.5 tracker: {len(new)} games logged · SportyBet price found {sum(x is not None for x in ok)} · at/above fair "
          f"{sum(1 for g in new if prices.get((g['home'], g['away'])) and prices[(g['home'], g['away'])] >= 1 / g['p'])}")


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else datetime.now(timezone.utc).strftime('%Y-%m-%d'))
