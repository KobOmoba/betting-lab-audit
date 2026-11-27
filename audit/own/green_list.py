"""🟢 list with the ORIGINAL standard (RULEBOOK section I): bot hit-rate AND model both 85%+, team news noted (FotMob),
fair price shown. One pick per game, tickets of up to 5. Logs every 🟢 to paper/mood_picks.csv (colour green) for settling.
Usage: python3 green_list.py 2026-11-20 [--send]"""
import csv, math, os, subprocess, sys, time
from datetime import datetime, timedelta, timezone
import pandas as pd
import settle_mood as S
HERE = os.path.dirname(os.path.abspath(__file__))


def say(pick, home=None, away=None):
    """Bayo 21 Nov: write the pick the way SportyBet shows it, nothing else."""
    if pick.endswith('handicap +3'):
        t = pick[:-12]; at_home = (t == home)
        return f"{t} doesn't lose by 3+ · SportyBet market: Handicap, line {'3:0' if at_home else '0:3'}, pick {'Home' if at_home else 'Away'}"
    if pick.endswith('& Over 1.5'):
        t = pick.split(' or draw')[0]; at_home = (t == home)
        return f"{t} win or draw AND Over 1.5 · SportyBet market: Double Chance & Over/Under 1.5, pick {'Home/Draw' if at_home else 'Draw/Away'} Over 1.5"
    if pick.startswith('At most 4'):
        return 'Under 4.5 · SportyBet market: Over/Under (match)'
    if pick.startswith('At least 3'):
        return 'Over 2.5 · SportyBet market: Over/Under (match)'
    if pick.startswith('At least 2'):
        return 'Over 1.5 · SportyBet market: Over/Under (match)'
    if pick.endswith(' win'):
        return f"{pick[:-4]} to WIN · SportyBet market: 1X2"
    t = pick.split(' score at least')[0]
    return f"{t} Over 0.5 · SportyBet market: {t} Over/Under"


def blocked(h, a):
    """True when this game's usual 🟢 markets are known not to be offered on SportyBet."""
    return h in NO_SCORE or a in NO_SCORE or h in NO_O15 or a in NO_O15


def pick_one(ok):
    """Rule 53 (Bayo 23 Nov: "results should be a combination, not one-dimensional"): every market competes.
    Straight win / Over 2.5 still come first when they pass (rule 44). Otherwise the pick is the market with the
    HIGHEST proven chance (lower of history and model) among all that pass: team to score, Over 1.5, 1X & Over 1.5, handicap +3."""
    for pre in (' win', 'At least 3'):
        hit = [o for o in ok if (o[1].endswith(pre) if pre == ' win' else o[1].startswith(pre))]
        if hit:
            return max(hit)
    return max(ok)


O15_MIN = 0.88   # rule 54: Over 1.5 needs bot AND model 88%+ (all 5 live Over 1.5 losses 20-22 Nov were at 85-87%; history: Over 1.5 is the weakest market)


def o15_ok(k, b, m):
    return not k.startswith('At least 2') or min(b, m) >= O15_MIN


def rely_of(k, h, a, two):
    if k.endswith('handicap +3'):
        return []
    if k.endswith('& Over 1.5'):
        return [k.split(' or draw')[0]]
    if 'score at least' in k:
        return [k.split(' score at least')[0]]
    if k.endswith(' win'):
        return [k[:-4]]
    return [max((h, a), key=lambda x: two[x])]


def market_of(pick, home, away):
    if pick.endswith('handicap +3'):
        return f"Handicap {pick[:-12]} +3"
    if pick.endswith('& Over 1.5'):
        t = pick.split(' or draw')[0]
        return 'DC 1X & Over 1.5' if t == home else 'DC X2 & Over 1.5'
    if pick.startswith('At most 4'):
        return 'Under 4.5'
    if pick.startswith('At least 3'):
        return 'Over 2.5'
    if pick.startswith('At least 2'):
        return 'Over 1.5'
    if pick.endswith(' win'):
        return '1X2 home' if pick[:-4] == home else '1X2 away'
    return pick.replace(' score at least 1 goal', ' to score')


TWO_MIN = 0.60   # rule 42: a team pick must score 2+ in 60%+ of its last 30 games
NO_O15 = set(pd.read_csv(os.path.join(HERE, 'paper', 'not_offered.csv')).query("market == 'over 1.5'").team) if os.path.exists(os.path.join(HERE, 'paper', 'not_offered.csv')) else set()
NO_SCORE = set(pd.read_csv(os.path.join(HERE, 'paper', 'not_offered.csv')).query("market == 'to score'").team) if os.path.exists(os.path.join(HERE, 'paper', 'not_offered.csv')) else set()


def main(day, send=False):
    m = pd.read_csv(os.path.join(HERE, 'paper', f'model_{day}.csv')) if os.path.exists(os.path.join(HERE, 'paper', f'model_{day}.csv')) else None
    if m is None:   # the model file is written by the daily run for today + tomorrow
        prev = (datetime.fromisoformat(day) - timedelta(days=1)).strftime('%Y-%m-%d')
        m = pd.read_csv(os.path.join(HERE, 'paper', f'model_{prev}.csv'))
    m = m[m.date == day]
    t = pd.read_csv(os.path.join(HERE, 'team_ratings_goals.csv')).set_index('Team')
    now = datetime.now(timezone.utc)
    rows = []
    for r in m.itertuples():
        h, a = [x.strip() for x in r.match.split(' v ', 1)]
        if h not in t.index or a not in t.index:
            continue
        ko = datetime.fromisoformat(f'{r.date} {r.time}').replace(tzinfo=timezone.utc) if isinstance(r.time, str) else None
        if ko and ko < now + timedelta(minutes=15):
            continue
        tw = lambda x, c: t.at[x, c] if c in t.columns else 0
        opts = [(f'{h} win', (tw(h, 'win') + tw(a, 'loss')) / 2, r.p_h, None),
                (f'{a} win', (tw(a, 'win') + tw(h, 'loss')) / 2, r.p_a, None),
                ('At least 3 goals in the match (Over 2.5)', (t.at[h, 'o2.5'] + t.at[a, 'o2.5']) / 2, r.p_o25, r.odds_o25),
                ('At least 2 goals in the match (Over 1.5)', (t.at[h, 'o1.5'] + t.at[a, 'o1.5']) / 2, r.p_o15, r.odds_o15),
                (f'{h} score at least 1 goal', t.at[h, 'scored'], r.p_hs, None),
                (f'{a} score at least 1 goal', t.at[a, 'scored'], r.p_as, None)]
        two = {h: t.at[h, 'two'] if 'two' in t.columns else 1, a: t.at[a, 'two'] if 'two' in t.columns else 1}
        ok = [(min(b, mo), k, b, mo, od) for k, b, mo, od in opts if b >= .85 and mo >= .85 and o15_ok(k, b, mo) and k.split(' score at least')[0] not in NO_SCORE and not (k.startswith('At least') and (h in NO_O15 or a in NO_O15))
              and (not k.endswith('score at least 1 goal') or two[k.split(' score at least')[0]] >= TWO_MIN)]
        if False and not ok and blocked(h, a):   # rule 47: main pick not offered on SportyBet -> Under 4.5 at the same 🟢 standard
            lam = r.lh + r.la; mo45 = sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(5))
            b45 = 1 - (tw(h, 'o4.5') + tw(a, 'o4.5')) / 2 if 'o4.5' in t.columns else 0
            if .85 <= b45 and .85 <= mo45 <= .965:
                ok = [(min(b45, mo45), 'At most 4 goals in the match (Under 4.5)', b45, mo45, None)]
        if not ok:
            continue
        _, k, b, mo, od = pick_one(ok)
        fair = 1 / mo
        if pd.notna(od) and od and float(od) < fair:
            continue                                       # known price below fair: not a 🟢
        rows.append(dict(ko=ko, league=r.league, match=r.match, pick=k, bot=b, model=mo, fair=fair, home=h, away=a,
                         rely=rely_of(k, h, a, two)))
    rows.sort(key=lambda z: z['ko'] or now)
    import key_players as KP
    rows = KP.screen(day, rows)   # rule 43: key scorer/creator missing -> team out for the week
    for z in rows:   # rule 43 already removed any pick whose team lacks its top scorer/creator
        z['news'] = f"key players fit ({', '.join(z['rely'])})" if KP.ON else ''
    lines = [f"🟢 {day} (Nigeria time) · ORIGINAL STANDARD: bot AND model both 85%+ · {len(rows)} picks",
             "Play only at the fair price or better. Tickets: combined odds 3.00+ (rule 41), one pick per game.", '']
    import ticket_rule as TR
    tk, tko = TR.tickets([z['fair'] for z in rows])
    for i, z in enumerate(rows):
        if i == 0 or tk[i] != tk[i - 1]:
            lines.append(f"🎫 TICKET {tk[i]} · combined fair odds {tko[tk[i] - 1]:.2f} · {tk.count(tk[i])} picks")
        wat = (z['ko'] + timedelta(hours=1)).strftime('%H:%M') if z['ko'] else '?'
        lines.append(f"{wat} {z['match']} [{z['league']}]\n   🟢 PLAY: {say(z['pick'])}\n   bot {z['bot']:.0%} · model {z['model']:.0%} · fair price {z['fair']:.2f} · {z['news']}")
    txt = '\n'.join(lines)
    with open(os.path.join(HERE, 'reports', f'{day}-green.md'), 'w') as f:
        f.write('```\n' + txt + '\n```\n')
    # log for settling (settle_mood.py understands these markets)
    P = os.path.join(HERE, 'paper', 'mood_picks.csv'); have = list(csv.DictReader(open(P))); cols = list(have[0].keys())
    seen = {(x['date'], x['match']) for x in have}
    with open(P, 'a', newline='') as f:
        w = csv.DictWriter(f, cols, lineterminator='\n')
        for i, z in enumerate(rows):
            if (day, z['match']) in seen:
                continue
            mk = market_of(z['pick'], z['home'], z['away'])
            w.writerow({**{c: '' for c in cols}, 'date': day, 'match': z['match'], 'market': mk, 'colour': 'green', 'ticket': f'G{tk[i]}'})
    print(txt)
    if send:
        parts, cur = [], ''
        for blk in txt.split('\n🎫'):
            blk = blk if not cur and not parts else '🎫' + blk
            if len(cur) + len(blk) > 3600:
                parts.append(cur); cur = ''
            cur += blk + '\n'
        parts.append(cur)
        for p in parts:
            subprocess.run(['python3', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'own_send.py'), p], check=True, capture_output=True, cwd='.'); time.sleep(1)


if __name__ == '__main__':
    main(sys.argv[1], '--send' in sys.argv)
