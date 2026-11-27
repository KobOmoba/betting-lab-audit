"""🟢 worldwide: the same ORIGINAL standard (bot hit-rate AND Dixon-Coles model both 85%+) on every league in the
BetExplorer world data (data_bx: 251 competitions, 151 countries). Fixtures and names from BetExplorer (same source).
Usage: python3 world_green.py 2026-11-20 [--send]   (games already covered by green_list.py are skipped)"""
import os, re, sys, subprocess, time
from datetime import datetime, timedelta, timezone
import numpy as np, pandas as pd
import model as MD
import green_list as GL, daily_list as DL, settle_mood as S
HERE = os.path.dirname(os.path.abspath(__file__))


def data():
    frames = []
    for f, lg in (('world_current.csv', 'slug'), ('world_leagues_matches.csv', 'slug'), ('matches.csv', 'league'), ('world_recent.csv', 'slug')):
        p = os.path.join(HERE, 'data_bx', f)
        if os.path.exists(p):
            d = pd.read_csv(p); d['comp'] = d.country + '/' + d[lg]; frames.append(d)
    d = pd.concat(frames)
    for c in ('hg', 'ag'):
        d[c] = pd.to_numeric(d[c], errors='coerce')
    d['date'] = pd.to_datetime(d.date, format='%d.%m.%Y', errors='coerce')
    # world_recent.csv (bx_recent.py, daily) carries the newest rounds with real dates; rows with odds are kept first when both have a game
    d = d.dropna(subset=['hg', 'ag', 'date']).sort_values('odd_1', na_position='last')
    return d.drop_duplicates(['comp', 'date', 'home', 'away']).sort_values('date')


HCP3 = [(1.60, 1.80, .868), (1.80, 2.00, .903), (2.00, 2.40, .928), (2.40, 3.00, .950)]   # underdog doesn't lose by 3+ (worse era)
FAVSC = [(1.00, 1.15, .960), (1.15, 1.25, .942), (1.25, 1.40, .912), (1.40, 1.60, .869)]   # favourite scores 1+ by its price (worse era)
DC15 = [(1.00, 1.08, .896), (1.08, 1.12, .852)]                                          # favourite win-or-draw & Over 1.5 (worse era)


def bot(g, team):
    x = g[(g.home == team) | (g.away == team)].tail(30)
    if len(x) < 10:
        return None
    gf = np.where(x.home == team, x.hg, x.ag)
    ga = np.where(x.home == team, x.ag, x.hg)
    return dict(o15=((x.hg + x.ag) >= 2).mean(), o25=((x.hg + x.ag) >= 3).mean(), u45=((x.hg + x.ag) <= 4).mean(), scored=(gf > 0).mean(), two=(gf > 1).mean(), win=(gf > ga).mean(), loss=(gf < ga).mean(),
                nl3=((ga - gf) < 3).mean(), nl_o15=((gf >= ga) & ((x.hg + x.ag) >= 2)).mean())


def main(day, send=False, tonight=False):
    D = data(); now = datetime.now(timezone.utc); ref = pd.Timestamp(now.date())
    prev = (datetime.fromisoformat(day) - timedelta(days=1)).strftime('%Y-%m-%d')
    covered = ''.join(open(p).read() for p in [os.path.join(HERE, 'reports', f'{d}-{k}.md') for d in (day, prev) for k in ('green', 'green-world')] if os.path.exists(p) and (tonight or not p.endswith(f'{day}-green-world.md')))   # also skip games already sent yesterday (late kick-offs)
    fits, rows = {}, []
    done = set()
    nxt = (datetime.fromisoformat(day) + timedelta(days=1)).strftime('%Y-%m-%d')
    pool = DL.games(day) + ([g for g in DL.games(nxt) if g['ko'] < datetime.fromisoformat(nxt + 'T04:00:00+00:00')] if tonight else [])
    for r in pool:
        tok = lambda n: [w for w in n.replace('.', ' ').split() if len(w) >= 4]
        listed = any(any(w in ln for w in tok(r['home'])) and (any(w in ln for w in tok(r['away'])) or not tok(r['away'])) for ln in covered.splitlines())
        if r['ko'] < now + timedelta(minutes=15) or listed or (r['home'], r['away']) in done:
            continue
        done.add((r['home'], r['away']))
        g = D[D.comp == r['league']]
        if r['league'] not in fits:
            fits[r['league']] = MD.fit(g.rename(columns={}), ref) if len(g) >= 120 else None
        P = MD.probs(fits[r['league']], r['home'], r['away'])
        bh, ba = bot(g, r['home']), bot(g, r['away'])
        if not (P and bh and ba):
            continue
        opts = [(f"{r['home']} win", (bh['win'] + ba['loss']) / 2, P['h']), (f"{r['away']} win", (ba['win'] + bh['loss']) / 2, P['a']),
                ('At least 3 goals in the match (Over 2.5)', (bh['o25'] + ba['o25']) / 2, P['o25']),
                ('At least 2 goals in the match (Over 1.5)', (bh['o15'] + ba['o15']) / 2, P['o15']),
                (f"{r['home']} score at least 1 goal", bh['scored'], P['hs']), (f"{r['away']} score at least 1 goal", ba['scored'], P['as_'])]
        # rules 50-51 (Bayo 22 Nov "finish the handicap and 1X o/u market"): history by favourite price (MARKETS_TEST.md, worse era) + model, both 85%+
        fo = min(r['o1'] or 9, r['o2'] or 9); hfav = (r['o1'] or 9) <= (r['o2'] or 9)
        fav, dog = (r['home'], r['away']) if hfav else (r['away'], r['home'])
        hb = next((v for lo, hi, v in HCP3 if lo < fo <= hi), 0)
        if hb:
            opts.append((f"{dog} handicap +3", hb, 1 - (P['hm3'] if hfav else P['am3'])))
        db = next((v for lo, hi, v in DC15 if lo < fo <= hi), 0)
        if db:
            opts.append((f"{fav} or draw & Over 1.5", db, P['h1x_o15'] if hfav else P['a1x_o15']))
        two = {r['home']: bh['two'], r['away']: ba['two']}
        ok = [(min(b, m), k, b, m) for k, b, m in opts if b >= .85 and .85 <= m <= .965 and GL.o15_ok(k, b, m) and k.split(' score at least')[0] not in GL.NO_SCORE and not (k.startswith('At least') and (r['home'] in GL.NO_O15 or r['away'] in GL.NO_O15))
              and (not k.endswith('score at least 1 goal') or two[k.split(' score at least')[0]] >= GL.TWO_MIN)]
        if False and not ok and GL.blocked(r['home'], r['away']):   # rule 47
            b45 = (bh['u45'] + ba['u45']) / 2
            if b45 >= .85 and .85 <= P['u45'] <= .965:
                ok = [(min(b45, P['u45']), 'At most 4 goals in the match (Under 4.5)', b45, P['u45'])]
        if not ok:
            continue
        _, k, b, m = GL.pick_one(ok)
        rows.append(dict(ko=r['ko'], league=r['league'], match=f"{r['home']} v {r['away']}", pick=k, bot=b, model=m, fair=1 / (min(b, m) if ('handicap' in k or '& Over' in k) else m), home=r['home'], away=r['away'],
                         rely=GL.rely_of(k, r['home'], r['away'], two)))
    rows.sort(key=lambda z: z['ko'])
    import key_players as KP
    rows = KP.screen(day, rows)   # rule 43
    lines = [("🌙 TONIGHT (from 6pm Nigeria) · " if tonight else '') + f"🌍 🟢 WORLDWIDE {day} (Nigeria time) · same standard: bot AND model 85%+ · {len(rows)} more picks",
             "Play only at the fair price or better. Tickets: combined odds 3.00+ (rule 41), one pick per game.", '']
    import ticket_rule as TR
    tk, tko = TR.tickets([z['fair'] for z in rows])
    for i, z in enumerate(rows):
        if i == 0 or tk[i] != tk[i - 1]:
            same_day = open(os.path.join(HERE, 'reports', f'{day}-green.md')).read() if os.path.exists(os.path.join(HERE, 'reports', f'{day}-green.md')) else ''
            short = tko[tk[i] - 1] < TR.MIN_ODDS and not tonight and same_day and re.findall(r'🎫 TICKET (\d+) · combined fair odds ([\d.]+)', same_day)
            if short:   # rule 41: too short to stand alone -> these legs join the last main ticket
                n_, o_ = short[-1]
                lines.append(f"🎫 ADD THESE {tk.count(tk[i])} PICKS TO TICKET {n_} (Ticket {n_} becomes {float(o_) * tko[tk[i] - 1]:.2f})")
            else:
                lines.append(f"🎫 WORLD TICKET {tk[i]} · combined fair odds {tko[tk[i] - 1]:.2f} · {tk.count(tk[i])} picks")
        lines.append(f"{(z['ko'] + timedelta(hours=1)).strftime('%H:%M')} {z['match']} [{z['league'].split('/')[0]}]\n   🟢 PLAY: {GL.say(z['pick'], z['home'], z['away'])}\n   bot {z['bot']:.0%} · model {z['model']:.0%} · fair price {z['fair']:.2f}" + (f" · key players fit ({', '.join(z['rely'])})" if z['rely'] else '') + "")
    txt = '\n'.join(lines)
    open(os.path.join(HERE, 'reports', f'{day}-green-world.md'), 'w').write('```\n' + txt + '\n```\n')
    import csv
    P_ = os.path.join(HERE, 'paper', 'mood_picks.csv'); have = list(csv.DictReader(open(P_))); cols = list(have[0].keys())
    seen = {(x['date'], x['match']) for x in have}
    with open(P_, 'a', newline='') as f:
        w = csv.DictWriter(f, cols, lineterminator='\n')
        for i, z in enumerate(rows):
            if (day, z['match']) not in seen:
                mk = GL.market_of(z['pick'], z['home'], z['away'])
                w.writerow({**{c: '' for c in cols}, 'date': day, 'match': z['match'], 'market': mk, 'colour': 'green', 'ticket': f'W{tk[i]}'})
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
    main(sys.argv[1], '--send' in sys.argv, '--tonight' in sys.argv)
