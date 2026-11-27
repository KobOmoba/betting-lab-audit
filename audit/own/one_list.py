"""ONE 🟢 list (Bayo, 23 Nov: "merge both lists... not selected knowledge but wholesome and complete").
Every game from BOTH sources goes through ONE engine:
  A) main-league data: football-data results + daily Dixon-Coles model (paper/model_<day>.csv) + team_ratings_goals.csv
  B) worldwide data: BetExplorer results/odds (data_bx) + a per-league Dixon-Coles fit + last-30 bot + price-band history
When a game is in both, every market keeps the LOWER bot and the LOWER model of the two (both sources must agree).
Every market competes (rule 53): win, Over 2.5, Over 1.5 (88% bar), team Over 0.5 (2+ rule), 1X & Over 1.5, handicap +3.
Then: not-offered list, key players (rule 43), fair price, tickets of 3.00+ (rule 41), one pick per game.
Cups (rule 56): price history + each team's last 30 games in any competition.
Usage: python3 one_list.py 2026-11-23 [--send] [--tonight] [--only=<league text>]"""
import csv, os, subprocess, sys, time
from datetime import datetime, timedelta, timezone
import pandas as pd
import model as MD
import green_list as GL, world_green as WG, daily_list as DL, settle_mood as S
HERE = os.path.dirname(os.path.abspath(__file__))
import re
CUPS = re.compile(r'champions-league|europa|conference-league|libertadores|sudamericana|cup|copa-(?!de-primera)|coupe|pokal|coppa|afc|caf|concacaf|club-world', re.I)
KINDS = ('hwin', 'awin', 'o25', 'o15', 'hsc', 'asc', 'hcp', 'dc')


def source_main(day, now):
    """Main leagues: {kind: (bot, model, known_price)} per game."""
    p = os.path.join(HERE, 'paper', f'model_{day}.csv')
    if not os.path.exists(p):
        p = os.path.join(HERE, 'paper', f"model_{(datetime.fromisoformat(day) - timedelta(days=1)).strftime('%Y-%m-%d')}.csv")
    if not os.path.exists(p):
        return []
    m = pd.read_csv(p); m = m[m.date == day]
    t = pd.read_csv(os.path.join(HERE, 'team_ratings_goals.csv')).set_index('Team')
    tw = lambda x, c: float(t.at[x, c]) if c in t.columns else 0.0
    out = []
    for r in m.itertuples():
        h, a = [x.strip() for x in r.match.split(' v ', 1)]
        if h not in t.index or a not in t.index or not isinstance(r.time, str):
            continue
        ko = datetime.fromisoformat(f'{r.date} {r.time}').replace(tzinfo=timezone.utc)
        o = {'hwin': ((tw(h, 'win') + tw(a, 'loss')) / 2, r.p_h, None), 'awin': ((tw(a, 'win') + tw(h, 'loss')) / 2, r.p_a, None),
             'o25': ((tw(h, 'o2.5') + tw(a, 'o2.5')) / 2, r.p_o25, r.odds_o25), 'o15': ((tw(h, 'o1.5') + tw(a, 'o1.5')) / 2, r.p_o15, r.odds_o15),
             'hsc': (tw(h, 'scored'), r.p_hs, None), 'asc': (tw(a, 'scored'), r.p_as, None)}
        hf = r.p_h >= r.p_a
        out.append(dict(ko=ko, league=r.league, home=h, away=a, opts=o, two={'h': tw(h, 'two'), 'a': tw(a, 'two')}, hfav=hf, src='main'))
    return out


def source_world(day, now, tonight):
    D = WG.data(); ref = pd.Timestamp(now.date()); fits, out, done = {}, [], set()
    nxt = (datetime.fromisoformat(day) + timedelta(days=1)).strftime('%Y-%m-%d')
    pool = DL.games(day) + ([g for g in DL.games(nxt) if g['ko'] < datetime.fromisoformat(nxt + 'T04:00:00+00:00')] if tonight else [])
    for r in pool:
        if (r['home'], r['away']) in done:
            continue
        done.add((r['home'], r['away']))
        if CUPS.search(r['league']):                  # rule 56: cups use team form from ALL competitions, never the thin cup table
            cup = cup_game(D, r)
            if cup:
                out.append(cup)
            continue
        g = D[D.comp == r['league']]
        if r['league'] not in fits:
            fits[r['league']] = MD.fit(g, ref) if len(g) >= 120 else None
        P = MD.probs(fits[r['league']], r['home'], r['away'])
        bh, ba = WG.bot(g, r['home']), WG.bot(g, r['away'])
        if not (P and bh and ba):
            cup = cup_game(D, r)                     # rule 56: cups (AFC/CAF/UEFA...): price history + each team's own last 30 games in any competition
            if cup:
                out.append(cup)
            continue
        o = {'hwin': ((bh['win'] + ba['loss']) / 2, P['h'], None), 'awin': ((ba['win'] + bh['loss']) / 2, P['a'], None),
             'o25': ((bh['o25'] + ba['o25']) / 2, P['o25'], None), 'o15': ((bh['o15'] + ba['o15']) / 2, P['o15'], None),
             'hsc': (bh['scored'], P['hs'], None), 'asc': (ba['scored'], P['as_'], None)}
        fo = min(r['o1'] or 9, r['o2'] or 9); hfav = (r['o1'] or 9) <= (r['o2'] or 9)
        hb = next((v for lo, hi, v in WG.HCP3 if lo < fo <= hi), 0)
        if hb:
            pass   # handicap +3 RETIRED 24 Nov, rule 61
        dbv = next((v for lo, hi, v in WG.DC15 if lo < fo <= hi), 0)
        if dbv:
            o['dc'] = (dbv, P['h1x_o15'] if hfav else P['a1x_o15'], None)
        # rule 57 (underdog Under 2.5) stays SUSPENDED since the 24 Nov rollback
        out.append(dict(ko=r['ko'], league=r['league'], home=r['home'], away=r['away'], opts=o, two={'h': bh['two'], 'a': ba['two']}, hfav=hfav, src='world'))
    return out


def shrink(rate, n=30, prior=.75, a=10):
    """Audit decision E (Bayo 25 Nov): a raw last-30 record is not a probability (30 of 30 is not "100%"). Pull it toward an
    average with `a` pseudo-games: (rate*n + prior*a) / (n + a). 30/30 -> 94%, 27/30 -> 86%."""
    return (rate * n + prior * a) / (n + a)


def cup_game(D, r):
    """Continental/domestic cups have no league table to fit a model on. Two independent checks instead:
    (1) worldwide history at this favourite price (100k games, worse era), (2) the team's own last 30 games in ANY competition."""
    if not (r.get('o1') and r.get('o2')):
        return None
    bh, ba = WG.bot(D, r['home']), WG.bot(D, r['away'])
    if not (bh and ba):
        return None
    fo = min(r['o1'], r['o2']); hfav = r['o1'] <= r['o2']
    bf, bd = (bh, ba) if hfav else (ba, bh)
    o = {}
    v = next((x for lo, hi, x in WG.FAVSC if lo < fo <= hi), 0)
    if v and bf['two'] >= GL.TWO_MIN:
        o['hsc' if hfav else 'asc'] = (v, shrink(bf['scored'], prior=.75), None)       # audit E: no raw 100%
    v = next((x for lo, hi, x in WG.HCP3 if lo < fo <= hi), 0)
    if v:
        pass   # handicap +3 RETIRED 24 Nov, rule 61
    v = next((x for lo, hi, x in WG.DC15 if lo < fo <= hi), 0)
    if v:
        o['dc'] = (v, shrink(bf['nl_o15'], prior=.60), None)       # audit E
    if not o:
        return None
    return dict(ko=r['ko'], league=r['league'], home=r['home'], away=r['away'], opts=o, two={'h': bh['two'], 'a': ba['two']}, hfav=hfav, src='cup')


def merge(A, B):
    """Join the same game from both sources; keep the lower bot and lower model per market."""
    games, used = [], set()
    for b in B:
        hit = None
        for i, a in enumerate(A):
            if i in used or abs((a['ko'] - b['ko']).total_seconds()) > 3 * 3600:
                continue
            if S.sim(a['home'], b['home']) >= .6 and S.sim(a['away'], b['away']) >= .6:
                hit = i; break
        if hit is None:
            games.append(b); continue
        used.add(hit); a = A[hit]; o = dict(b['opts'])
        for k, (ba_, ma, pa) in a['opts'].items():
            if k in o:
                bb, mb, pb = o[k]; o[k] = (min(ba_, bb), min(ma, mb), pa if pa else pb)
            else:
                o[k] = (ba_, ma, pa)
        games.append({**b, 'opts': o, 'two': {s: min(a['two'][s], b['two'][s]) for s in 'ha'}, 'src': 'both', 'alias': (a['home'], a['away'])})
    games += [a for i, a in enumerate(A) if i not in used]
    return games


def label(k, g):
    h, a = g['home'], g['away']; hf = g.get('hfav', True)
    fav, dog = (h, a) if hf else (a, h)
    return {'hwin': f'{h} win', 'awin': f'{a} win', 'o25': 'At least 3 goals in the match (Over 2.5)', 'o15': 'At least 2 goals in the match (Over 1.5)',
            'hsc': f'{h} score at least 1 goal', 'asc': f'{a} score at least 1 goal', 'hcp': f'{dog} handicap +3', 'dc': f'{fav} or draw & Over 1.5',
            'du2': f'{dog} score 2 or fewer'}[k]


def ordered(ok):
    """All passing markets for a game, best first (same order as GL.pick_one)."""
    top = sorted([o for o in ok if o[1].endswith(' win') or o[1].startswith('At least 3')], reverse=True)
    main = sorted([o for o in ok if o not in top and not o[1].endswith('score 2 or fewer')], reverse=True)
    return top + main + sorted([o for o in ok if o[1].endswith('score 2 or fewer')], reverse=True)


def price_aware(rows):
    """Rule 60 (curiosity loop, 24 Nov): for each game read SportyBet's REAL price of every passing 🟢 market
    (read-only public pages) and keep the best one that SportyBet pays at fair or better. Game on SportyBet but no
    market at fair -> dropped (no value). Game not found on SportyBet -> kept as before, marked 'price not checked'."""
    import price_check as PC
    games = PC.node('list') or []
    for z in rows:
        best = max(games, key=lambda g: S.sim(g['home'], z['home']) + S.sim(g['away'], z['away']), default=None)
        ok_ = best and S.sim(best['home'], z['home']) >= .6 and S.sim(best['away'], z['away']) >= .6
        z['sid'], z['sbh'], z['sba'] = (best['id'], best['home'], best['away']) if ok_ else ('', None, None)
    pages = PC.node('pages', *[z['sid'] for z in rows if z['sid']]) or {}
    out = []
    for z in rows:
        if not z['sid'] or not pages.get(z['sid']):
            z['sbnote'] = 'SportyBet price not checked'; out.append(z); continue
        chosen, seen = None, []
        for _, key, b, m, fair in z['options']:
            pr = PC.price(pages[z['sid']], GL.say(key, z['home'], z['away']), z['home'], z['away'], z['sbh'], z['sba'])
            seen.append(f"{GL.say(key, z['home'], z['away']).split(' · ')[0]} {pr or 'not offered'} v fair {fair:.2f}")
            if pr and pr >= fair:
                chosen = (key, b, m, fair, pr); break
        if not chosen:
            print('NO FAIR PRICE ON SPORTYBET:', z['match'], '|', '; '.join(seen)); continue
        key, b, m, fair, pr = chosen
        z.update(pick=key, bot=b, model=m, fair=fair, sb=pr, sbnote=f'SportyBet {pr:.2f} ✅',
                 rely=GL.rely_of(key, z['home'], z['away'], {z['home']: z['two']['h'], z['away']: z['two']['a']}))
        out.append(z)
    return out


def main(day, send=False, tonight=False, early=False):
    now = datetime.now(timezone.utc)
    prev = (datetime.fromisoformat(day) - timedelta(days=1)).strftime('%Y-%m-%d')
    files = [f'{prev}-green.md', f'{prev}-green-world.md', f'{prev}-green-tonight.md', f'{day}-green-early.md'] + ([f'{day}-green.md', f'{day}-green-world.md'] if tonight else [])
    sent_before = ''.join(open(os.path.join(HERE, 'reports', f)).read() for f in files if os.path.exists(os.path.join(HERE, 'reports', f)) and not (early and f == f'{day}-green-early.md'))
    games = merge(source_main(day, now), source_world(day, now, tonight))
    rows = []
    for g in games:
        if g['ko'] < now + timedelta(minutes=15) or (early and g['ko'] >= datetime.fromisoformat(day + 'T11:00:00+00:00')):   # --early: games before noon Nigeria (the daily run comes at 11:17)
            continue
        names = {g['home'], g['away'], *g.get('alias', ())}
        tok = lambda n: [w for w in n.replace('.', ' ').split() if len(w) >= 4]
        if any(any(w in ln for w in tok(g['home'])) and (any(w in ln for w in tok(g['away'])) or not tok(g['away'])) for ln in sent_before.splitlines()):
            continue                                               # already sent (late kick-off from yesterday's list)
        ok = []
        for k, (b, m, od) in g['opts'].items():
            key = label(k, g)
            team = key.split(' score at least')[0] if k in ('hsc', 'asc') else None
            if b < .85 or m < .85 or m > .965 or not GL.o15_ok(key, b, m):
                continue
            if team and (team in GL.NO_SCORE or (g.get('alias') and g['alias'][0 if k == 'hsc' else 1] in GL.NO_SCORE) or g['two']['h' if k == 'hsc' else 'a'] < GL.TWO_MIN):
                continue
            if k in ('o15', 'o25') and names & GL.NO_O15:
                continue
            fair = 1 / (min(b, m) if k in ('hcp', 'dc') else m)
            if od and pd.notna(od) and float(od) < fair:
                continue                                           # known price below fair
            ok.append((min(b, m), key, b, m, fair))
        if not ok:
            continue
        _, key, b, m, fair = GL.pick_one(ok)
        rows.append(dict(ko=g['ko'], league=g['league'], match=f"{g['home']} v {g['away']}", pick=key, bot=b, model=m, fair=fair,
                         home=g['home'], away=g['away'], src=g['src'], rely=GL.rely_of(key, g['home'], g['away'], {g['home']: g['two']['h'], g['away']: g['two']['a']}),
                         options=ordered(ok), two=g['two'], sb=None))
    rows.sort(key=lambda z: z['ko'])
    if '--noprice' not in sys.argv:
        rows = price_aware(rows)
    import key_players as KP, ticket_rule as TR
    rows = KP.screen(day, rows)
    tk, tko = TR.tickets([z['fair'] for z in rows])   # tickets sized on fair odds (SportyBet pays at least this on ✅ legs)
    both = sum(z['src'] == 'both' for z in rows)
    lines = [("🌙 TONIGHT (from 6pm Nigeria) · " if tonight else "🌅 EARLY GAMES (before noon Nigeria) · " if early else '') + f"🟢 {day} (Nigeria time) · ONE LIST, every market competes · {len(rows)} picks ({both} checked by both data sources)",
             "Play only at the fair price or better. Tickets: combined odds 3.00+, one pick per game. Copy each pick exactly.", '']
    for i, z in enumerate(rows):
        if i == 0 or tk[i] != tk[i - 1]:
            if tko[tk[i] - 1] < TR.MIN_ODDS:   # rule 41: below 3.00 is not a ticket
                lines.append(f"⛔ NO 3.00 TICKET TODAY · these {tk.count(tk[i])} legs only reach {tko[tk[i] - 1]:.2f} (rule 41) · tracked, not for a ticket")
            else:
                lines.append(f"🎫 TICKET {tk[i]} · combined fair odds {tko[tk[i] - 1]:.2f} · {tk.count(tk[i])} picks")
        lines.append(f"{(z['ko'] + timedelta(hours=1)).strftime('%H:%M')} {z['match']} [{z['league'].split('/')[0]}]\n   🟢 PLAY: {GL.say(z['pick'], z['home'], z['away'])}\n"
                     f"   bot {z['bot']:.0%} · model {z['model']:.0%} · fair price {z['fair']:.2f}" + (f" · {z['sbnote']}" if z.get('sbnote') else '') + (f" · key players fit ({', '.join(z['rely'])})" if z['rely'] else ''))
    txt = '\n'.join(lines)
    name = f'{day}-green-tonight.md' if tonight else f'{day}-green-early.md' if early else f'{day}-green.md'
    open(os.path.join(HERE, 'reports', name), 'w').write('```\n' + txt + '\n```\n')
    P = os.path.join(HERE, 'paper', 'mood_picks.csv'); have = list(csv.DictReader(open(P))); cols = list(have[0].keys())
    seen = {(x['date'], x['match']) for x in have}
    with open(P, 'a', newline='') as f:
        w = csv.DictWriter(f, cols, lineterminator='\n')
        for i, z in enumerate(rows):
            if (day, z['match']) not in seen:
                w.writerow({**{c: '' for c in cols}, 'date': day, 'match': z['match'], 'market': GL.market_of(z['pick'], z['home'], z['away']),
                            'colour': 'green', 'ticket': f"{'N' if tonight else 'E' if early else 'G'}{tk[i]}", 'ko': z['ko'].strftime('%H:%M')})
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
    main(sys.argv[1], '--send' in sys.argv, '--tonight' in sys.argv, '--early' in sys.argv)
