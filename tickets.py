"""Fresh paper ticket book (started 12 Nov 2026). Paper money only, no real bets.
Every ticket records: the betting house, every leg with that house's REAL price (from the-odds-api cache),
the ticket as it would look on the slip, and the final outcome once FotMob has the score.
Usage:
  python3 tickets.py place tickets_spec.json   -> adds tickets (spec: [{"stake":1000,"legs":[{"sport":..,"home":..,"away":..,"market":"1X2 home"}]}])
  python3 tickets.py settle                    -> settles finished legs, rewrites the cards and TICKETS.md
  python3 tickets.py scan                      -> VALUE SINGLES: 1xBet price x Pinnacle fair chance >= 1.02 (max 5 a day)
  python3 tickets.py draws                     -> DRAW BOOKS (Serie B, China, Greece): draw in every even game, 2% of a NGN 10,000 book each, compounding
  python3 tickets.py close                     -> closing snapshot for legs kicking off within 90 min: CLV = our odds x Pinnacle closing fair chance - 1
CLV (closing line value) is the referee: on 97,522 past games, bets that beat the closing price by 2%+ made +6-7%,
bets 2%+ worse than the close lost 8-14% (PRO_REVIEW.md). Picks are committed to GitHub before kick-off (timestamp proof).
Markets: "1X2 home" / "1X2 away" / "1X2 draw" / "Over 2.5" / "Under 2.5" (any .5 line).
Files: paper/tickets.csv (one row per leg), tickets/T001.md (slip card), TICKETS.md (bankroll board)."""
import csv, json, os, sys
from datetime import datetime, timedelta, timezone
import odds_feed as O
import settle_mood as S

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(HERE, 'paper', 'tickets.csv')
CARDS = os.path.join(HERE, 'tickets')
HOUSE = '1xBet'            # Nigerian-available bookmaker in our odds feed (SportyBet/Bet9ja are not in it)
BANK0 = 100_000            # fresh paper bankroll, NGN
COLS = ['ticket', 'placed', 'house', 'stake', 'leg', 'ko_utc', 'match', 'market', 'pick', 'odds', 'fair', 'close', 'clv', 'sport', 'score', 'result']
WAT = timedelta(hours=1)   # Nigeria time


def rows():
    rs = list(csv.DictReader(open(LEDGER))) if os.path.exists(LEDGER) else []
    for r in rs:
        for c in COLS:
            r.setdefault(c, '')
            if r[c] is None: r[c] = ''
        if not r['sport']: r['sport'] = SPORT_GUESS.get(r['match'].split(' v ')[0], 'soccer_uefa_nations_league')
    return rs


SPORT_GUESS = {'Fleetwood Town': 'soccer_england_league2', 'Colchester United': 'soccer_england_league2'}


def write(rs):
    with open(LEDGER, 'w', newline='') as f:
        w = csv.DictWriter(f, COLS, lineterminator='\n'); w.writeheader(); w.writerows(rs)


def price(ev, market, house):
    """(house price, fair probability from Pinnacle no-vig) for one market."""
    def book(title):
        b = next((b for b in ev['bookmakers'] if b['title'] == title), None)
        out = {}
        for m in (b or {}).get('markets', []):
            for o in m['outcomes']:
                k = o['name'] if m['key'] == 'h2h' else f"{o['name']} {o.get('point')}"
                out[(m['key'], k)] = o['price']
        return out
    mk = market.lower()
    if mk.startswith('1x2'):
        side = mk.split()[-1]
        name = {'home': ev['home_team'], 'away': ev['away_team'], 'draw': 'Draw'}[side]
        key, group = ('h2h', name), [('h2h', ev['home_team']), ('h2h', ev['away_team']), ('h2h', 'Draw')]
        label = {'home': f"{ev['home_team']} to win", 'away': f"{ev['away_team']} to win", 'draw': 'Draw'}[side]
    else:
        side, line = market.split()
        key = ('totals', f'{side} {float(line)}')
        group = [('totals', f'Over {float(line)}'), ('totals', f'Under {float(line)}')]
        label = f'{side} {line} goals'
    h, p = book(house), book('Pinnacle')
    fair = ''
    if all(g in p for g in group):
        tot = sum(1 / p[g] for g in group); fair = round((1 / p[key]) / tot, 3)
    return h.get(key), fair, label


def place(spec, prefix='T'):
    rs = rows()
    n = len({r['ticket'] for r in rs if r['ticket'].startswith(prefix) and r['ticket'][len(prefix):].isdigit()})
    now = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M')
    for t in spec:
        n += 1; tid = f'{prefix}{n:03d}'; legs = []
        for i, L in enumerate(t['legs'], 1):
            ev = next((e for e in O.fetch(L['sport'], 'h2h,totals', 'eu')
                       if S.sim(L['home'], e['home_team']) >= .8 and S.sim(L['away'], e['away_team']) >= .8), None)
            if not ev:
                sys.exit(f'REFUSED: no odds found for {L["home"]} v {L["away"]}')
            od, fair, label = price(ev, L['market'], t.get('house', HOUSE))
            if not od:
                sys.exit(f'REFUSED: {HOUSE} has no price for {L["market"]} in {L["home"]} v {L["away"]}')
            legs.append(dict(ticket=tid, placed=now, house=t.get('house', HOUSE), stake=t['stake'], leg=i, ko_utc=ev['commence_time'][:16].replace('T', ' '),
                             match=f"{ev['home_team']} v {ev['away_team']}", market=L['market'], pick=label, odds=od, fair=fair, close='', clv='', sport=L['sport'], score='', result=''))
        rs += legs
        print(f'{tid}: {len(legs)} legs, total odds {prod(l["odds"] for l in legs):.2f}')
    write(rs); cards(rs)


def prod(xs):
    p = 1.0
    for x in xs:
        p *= float(x)
    return p


def status(legs):
    res = [l['result'] for l in legs]
    if 'L' in res:
        return 'LOST'
    if all(r in ('W', 'void') for r in res):
        return 'WON'
    return 'OPEN'


def cards(rs):
    os.makedirs(CARDS, exist_ok=True)
    tix = {}
    for r in rs:
        tix.setdefault(r['ticket'], []).append(r)
    board, bank, staked, ret = [], BANK0, 0, 0
    bk = {p: dict(bank=BOOK0, staked=0.0, ret=0.0, n=0, won=0) for p in list(DRAW_BOOKS) + list(BX_BOOKS) + ['CC', 'EN', 'WF', 'WL']}
    icon = {'W': '✅', 'L': '❌', 'void': '➖', '': '⏳'}
    for tid, legs in tix.items():
        stake = float(legs[0]['stake']); odds = prod(l['odds'] for l in legs if l['result'] != 'void')
        st = status(legs); win = stake * odds
        pnl = win - stake if st == 'WON' else -stake if st == 'LOST' else 0
        pre = next((p for p in list(DRAW_BOOKS) + list(BX_BOOKS) + ['CC', 'EN', 'WF', 'WL'] if tid.startswith(p) and tid[len(p):].isdigit()), None)
        if pre:
            b = bk[pre]; b['bank'] += pnl
            if st != 'OPEN':
                b['staked'] += stake; b['ret'] += win if st == 'WON' else 0; b['n'] += 1; b['won'] += st == 'WON'
        else:
            if st != 'OPEN':
                staked += stake; ret += win if st == 'WON' else 0
            bank += pnl
        C = [f"# 🎫 Ticket {tid} · {legs[0]['house']} (paper)", '',
             f"Placed {legs[0]['placed']} UTC · kick-off times in Nigeria time (WAT)", '',
             '| # | Kick-off | Match | Pick | Odds | Fair % | CLV | Score | Result |', '|---|---|---|---|---|---|---|---|---|']
        for l in legs:
            ko = (datetime.fromisoformat(l['ko_utc']) + WAT).strftime('%a %d %b %H:%M')
            fair = f"{float(l['fair']):.0%}" if l['fair'] else '-'
            clv = f"{float(l['clv']):+.1%}" if l['clv'] else '-'
            C.append(f"| {l['leg']} | {ko} | {l['match']} | {l['pick']} | {float(l['odds']):.2f} | {fair} | {clv} | {l['score'] or '-'} | {icon[l['result']]} |")
        C += ['', f'**Total odds {odds:.2f} · Stake ₦{stake:,.0f} · Potential return ₦{stake * odds:,.0f}**', '',
              {'OPEN': '⏳ **OPEN**', 'WON': f'✅ **WON** · returned ₦{win:,.0f} (profit ₦{win - stake:,.0f})', 'LOST': f'❌ **LOST** · -₦{stake:,.0f}'}[st], '',
              '_Fair % = Pinnacle price with the margin removed (the sharpest bookmaker\'s view of the real chance). CLV = our odds × Pinnacle\'s closing fair chance − 1: positive means we beat the closing price._']
        open(os.path.join(CARDS, f'{tid}.md'), 'w').write('\n'.join(C) + '\n')
        board.append(f"| [{tid}](tickets/{tid}.md) | {legs[0]['house']} | {len(legs)} | {odds:.2f} | ₦{stake:,.0f} | {st} | {'₦{:+,.0f}'.format(pnl) if st != 'OPEN' else '-'} |")
    B = ['# TICKETS.md: fresh paper ticket book (from 12 Nov 2026)', '',
         f'**Bankroll ₦{bank:,.0f}** (started ₦{BANK0:,}) · settled stake ₦{staked:,.0f} · returned ₦{ret:,.0f} · '
         f"ROI {((ret - staked) / staked if staked else 0):+.1%}", '',
         clv_line(rs), '',
         '**Paper books** (each from ₦10,000, 2% of its balance per bet, compounding; draws = even games only, CLOSE_GAMES.md):', ''] + [
         f"- {(DRAW_BOOKS.get(p) or (None, BX_BOOKS[p][2] if p in BX_BOOKS else '⭐ Consistent clubs (Porto, PSV, Galatasaray, Bodø/Glimt): back to WIN' if p == 'CC' else '🌍 Elo nations: back the home nation when our Elo rates it much stronger than the odds' if p == 'EN' else "👩 Women's internationals: back every favourite" if p == 'WF' else "👩 Women's leagues: favourites (DE/FR/NO/BR) + Bayern W, Real Madrid W, KC Current"))[1]}: balance **₦{b['bank']:,.0f}** · settled {b['n']} (won {b['won']}) · ROI {((b['ret'] - b['staked']) / b['staked'] if b['staked'] else 0):+.1%}"
         for p, b in bk.items()] + ['',
         'Every leg has a real price from the named betting house. Paper money only. Singles (1 leg) are value bets from `scan`.', '',
         '| Ticket | House | Legs | Odds | Stake | Status | P&L |', '|---|---|---|---|---|---|---|'] + board
    open(os.path.join(HERE, 'TICKETS.md'), 'w').write('\n'.join(B) + '\n')


def clv_line(rs):
    c = [float(r['clv']) for r in rs if r['clv']]
    if not c:
        return '**CLV:** no closing prices recorded yet.'
    beat = sum(x > 0 for x in c)
    return (f'**CLV (the referee):** {len(c)} legs measured · average {sum(c) / len(c):+.1%} · beat the close {beat}/{len(c)}. '
            'Needs about 50+ legs before it means anything.')


def close():
    rs = rows(); now = datetime.now(timezone.utc).replace(tzinfo=None); n = 0; snaps = {}
    for r in rs:
        ko = datetime.fromisoformat(r['ko_utc'])
        if r['close'] or r['result'] or not (now <= ko <= now + timedelta(minutes=90)):
            continue
        if r['sport'].startswith('bx:'):
            import bx_odds as BX
            o = BX.odds(r['sport'][3:])
            if o:
                tot = 1 / o[0] + 1 / o[1] + 1 / o[2]
                i = {'1X2 home': 0, '1X2 draw': 1, '1X2 away': 2}.get(r['market'], 1)     # the leg's own outcome (was always the draw: bug fixed 14 Nov)
                r['close'] = round((1 / o[i]) / tot, 3); r['clv'] = round(float(r['odds']) * r['close'] - 1, 4); n += 1
            continue
        if r['sport'] not in snaps:
            snaps[r['sport']] = O.fetch(r['sport'], 'h2h,totals', 'eu', fresh=True)
        home, away = r['match'].split(' v ')
        ev = next((e for e in snaps[r['sport']] if S.sim(home, e['home_team']) >= .8 and S.sim(away, e['away_team']) >= .8), None)
        if not ev:
            continue
        _, fair, _ = price(ev, r['market'], r['house'])
        if fair:
            r['close'] = fair; r['clv'] = round(float(r['odds']) * fair - 1, 4); n += 1
    write(rs); cards(rs)
    print(f'tickets: closing price for {n} legs')


# 2 odds credits per sport per day: keep this list short on the free plan (500 credits/month).
SCAN_SPORTS = ['soccer_epl', 'soccer_efl_champ', 'soccer_england_league1', 'soccer_spain_la_liga', 'soccer_italy_serie_a',
               'soccer_germany_bundesliga', 'soccer_uefa_nations_league']
EDGE, MAX_PER_DAY, STAKE = 0.02, 5, 1000


def scan(sports=None):
    """Value singles only: 1xBet odds x Pinnacle fair chance >= 1 + EDGE. Odds 1.25-4.0, kick-off within 36 h."""
    now = datetime.now(timezone.utc); rs = rows()
    have = {(r['match'], r['market']) for r in rs}
    today = now.strftime('%Y-%m-%d')
    done = sum(1 for r in rs if r['placed'].startswith(today) and r['leg'] == '1' and
               sum(1 for x in rs if x['ticket'] == r['ticket']) == 1)
    cands = []
    for sp in sports or SCAN_SPORTS:
        if not O.has_events(sp, 36):      # free check: skip leagues with no games soon (saves odds credits)
            continue
        for ev in O.fetch(sp, 'h2h,totals', 'eu'):
            ko = datetime.fromisoformat(ev['commence_time'].replace('Z', '+00:00'))
            if not (now + timedelta(minutes=30) <= ko <= now + timedelta(hours=36)):
                continue
            for mk in ('1X2 home', '1X2 away', '1X2 draw', 'Over 1.5', 'Under 1.5', 'Over 2.5', 'Under 2.5', 'Over 3.5', 'Under 3.5'):
                od, fair, label = price(ev, mk, HOUSE)
                if od and fair and 1.25 <= od <= 4.0 and od * fair - 1 >= EDGE:
                    cands.append((od * fair - 1, sp, ev, mk))
    cands.sort(key=lambda t: -t[0])
    spec, seen = [], set()
    for edge, sp, ev, mk in cands:
        mt = f"{ev['home_team']} v {ev['away_team']}"
        if (mt, mk) in have or mt in seen or done + len(spec) >= MAX_PER_DAY:
            continue
        seen.add(mt)
        spec.append({'stake': STAKE, 'legs': [{'sport': sp, 'home': ev['home_team'], 'away': ev['away_team'], 'market': mk}]})
        print(f'value single: {mt} {mk} edge {edge:+.1%}')
    if spec:
        place(spec)
    else:
        print('tickets scan: no value singles today (1xBet price never beat the Pinnacle fair chance by 2%+)')


BOOK0, BOOK_PCT, BOOK_GAP = 10000, 0.02, 0.35
# prefix -> (odds-api sport, label). Bayo: 'go Serie B' + 'add China and Greece' (13 Nov). Lesson 19.
DRAW_BOOKS = {'SB': ('soccer_italy_serie_b', '🇮🇹 Serie B'), 'CN': ('soccer_china_superleague', '🇨🇳 China Super League'),
              'GR': ('soccer_greece_super_league', '🇬🇷 Greece Super League')}


def book_bank(rs, prefix):
    tix = {}
    for r in rs:
        if r['ticket'].startswith(prefix) and r['ticket'][len(prefix):].isdigit():
            tix.setdefault(r['ticket'], []).append(r)
    b = BOOK0
    for legs in tix.values():
        st = status(legs); stake = float(legs[0]['stake'])
        b += stake * (prod(l['odds'] for l in legs) - 1) if st == 'WON' else -stake if st == 'LOST' else 0
    return b


def drawbook(prefix):
    """Paper-bet the DRAW in every even game (|home - away fair chance| < 35%) at the real 1xBet price,
    stake 2% of that league's book (compounding from NGN 10,000). Uses the free events list first, so odds credits
    are only spent on days the league has games in the next 36 h."""
    sport, label = DRAW_BOOKS[prefix]
    now = datetime.now(timezone.utc)
    if not O.has_events(sport, 36):
        print(f'{label}: no games in the next 36 h (free check, no credits used)'); return
    rs = rows()
    have = {r['match'] for r in rs if r['ticket'].startswith(prefix)}
    stake = round(max(book_bank(rs, prefix), 0) * BOOK_PCT)
    spec = []
    for ev in O.fetch(sport, 'h2h,totals', 'eu'):
        ko = datetime.fromisoformat(ev['commence_time'].replace('Z', '+00:00'))
        if not (now + timedelta(minutes=30) <= ko <= now + timedelta(hours=36)):
            continue
        mt = f"{ev['home_team']} v {ev['away_team']}"
        _, fh, _ = price(ev, '1X2 home', HOUSE); _, fa, _ = price(ev, '1X2 away', HOUSE)
        od, _, _ = price(ev, '1X2 draw', HOUSE)
        if mt in have or not (fh and fa and od) or abs(fh - fa) >= BOOK_GAP or stake < 1:
            continue
        spec.append({'stake': stake, 'legs': [{'sport': sport, 'home': ev['home_team'], 'away': ev['away_team'], 'market': '1X2 draw'}]})
        print(f'{label} draw: {mt} @ {od} (fair home {fh:.0%} / away {fa:.0%}), stake NGN {stake:,}')
    if spec:
        place(spec, prefix=prefix)
    else:
        print(f'{label}: no even games in the next 36 h')


# BetExplorer-priced draw books (no odds-API coverage). Bayo: 'Add Thailand and any other team, full authority' (13 Nov).
# Evidence (CLOSE_GAMES §7, even games): Thailand +17.8% (313), UAE +7.4% (217); watch books (small samples): Tanzania, Egypt, Nigeria.
BX_BOOKS = {'TH': ('thailand', 'thai-league-1', '🇹🇭 Thailand Thai League 1'), 'AE': ('united-arab-emirates', 'uae-league', '🇦🇪 UAE Pro League'),
            'TZ': ('tanzania', 'ligi-kuu-bara', '🇹🇿 Tanzania (watch)'), 'EG': ('egypt', 'premier-league', '🇪🇬 Egypt (watch)'),
            'NG': ('nigeria', 'npfl', '🇳🇬 Nigeria NPFL (watch)'),
            # 19 Nov 2026 world test (72k games): draw in even games held on the hidden season (Bayo OK'd watch books)
            'VN': ('vietnam', 'v-league-1', '🇻🇳 Vietnam V-League (watch)'), 'IZ': ('iran', 'azadegan-league', '🇮🇷 Iran Azadegan, 2nd div (watch)'),
            'MX': ('mexico', 'liga-de-expansion-mx', '🇲🇽 Mexico Expansión, 2nd div (watch)'), 'RU': ('russia', 'premier-league', '🇷🇺 Russia Premier League (watch)'),
            'AR': ('argentina', 'liga-profesional', '🇦🇷 Argentina Liga Profesional (watch)')}


def bx_drawbook(prefix):
    import bx_odds as BX
    country, league, label = BX_BOOKS[prefix]
    rs = rows(); have = {r['match'] for r in rs if r['ticket'].startswith(prefix)}
    stake = round(max(book_bank(rs, prefix), 0) * BOOK_PCT)
    n = len({r['ticket'] for r in rs if r['ticket'].startswith(prefix) and r['ticket'][len(prefix):].isdigit()})
    now = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M'); new = []
    for mid, home, away, ko in BX.fixtures(country, league, 36):
        mt = f'{home} v {away}'
        if mt in have:
            continue
        o = BX.odds(mid)
        if not o:
            continue
        o1, ox, o2, nb = o
        tot = 1 / o1 + 1 / ox + 1 / o2; fh, fx, fa = (1 / o1) / tot, (1 / ox) / tot, (1 / o2) / tot
        if abs(fh - fa) >= BOOK_GAP or stake < 1:
            continue
        n += 1
        new.append(dict(ticket=f'{prefix}{n:03d}', placed=now, house=f'BetExplorer avg ({nb} books)', stake=stake, leg=1, ko_utc=ko, match=mt,
                        market='1X2 draw', pick='Draw', odds=ox, fair=round(fx, 3), close='', clv='', sport=f'bx:{mid}', score='', result=''))
        print(f'{label} draw: {mt} @ {ox} (fair home {fh:.0%} / away {fa:.0%}), stake NGN {stake:,}')
    if new:
        rs += new; write(rs); cards(rs)
    else:
        print(f'{label}: no even games with odds in the next 36 h')


# Consistent clubs book (Bayo, 13 Nov: 'small and consistent teams are money makers'; full authority). Registered 13 Nov 2026.
# Evidence 2015-26 at average odds: Porto +3.3%, Bodo/Glimt +3.0%, PSV +2.3%, Galatasaray +1.1% (TEAM_MENTALITY §5).
CC_CLUBS = {'FC Porto': 'soccer_portugal_primeira_liga', 'PSV Eindhoven': 'soccer_netherlands_eredivisie',
            'Galatasaray': 'soccer_turkey_super_league', 'Bodø/Glimt': 'soccer_norway_eliteserien'}


def clubsbook():
    """Back each consistent club to WIN every league game, real 1xBet price, 2% of a NGN 10,000 'CC' book (compounding)."""
    rs = rows(); have = {r['match'] for r in rs if r['ticket'].startswith('CC')}
    stake = round(max(book_bank(rs, 'CC'), 0) * BOOK_PCT); now = datetime.now(timezone.utc); spec = []
    for sport in sorted(set(CC_CLUBS.values())):
        if not O.has_events(sport, 36):
            continue
        for ev in O.fetch(sport, 'h2h,totals', 'eu'):
            ko = datetime.fromisoformat(ev['commence_time'].replace('Z', '+00:00'))
            if not (now + timedelta(minutes=30) <= ko <= now + timedelta(hours=36)):
                continue
            for club in CC_CLUBS:
                side = 'home' if S.sim(club, ev['home_team']) >= .75 else 'away' if S.sim(club, ev['away_team']) >= .75 else None
                mt = f"{ev['home_team']} v {ev['away_team']}"
                if side and mt not in have and stake >= 1 and price(ev, f'1X2 {side}', HOUSE)[0]:
                    spec.append({'stake': stake, 'legs': [{'sport': sport, 'home': ev['home_team'], 'away': ev['away_team'], 'market': f'1X2 {side}'}]})
                    print(f'Consistent club: {club} to win in {mt}, stake NGN {stake:,}')
    if spec:
        place(spec, prefix='CC')
    else:
        print('consistent clubs: no games in the next 36 h')


# Elo nations book (Bayo, 13 Nov: 'Add an Elo nations paper book; there are plenty this week'). NATIONS_CONSISTENT §7, lesson 30:
# where our Elo rates the HOME nation much stronger than the market (Elo expected score - market expected score >= 0.10): +7.8% (512 games).
EN_COMPS = [('world', 'friendly-international'), ('europe', 'uefa-nations-league'), ('north-central-america', 'concacaf-nations-league'),
            ('africa', 'africa-cup-of-nations'), ('asia', 'asian-cup'), ('south-america', 'copa-america'), ('world', 'world-cup')]
EN_GAP = 0.10


def elobook():
    import re as _re
    import bx_odds as BX, elo_nations as EN
    elo = EN.ratings(); rs = rows(); have = {r['match'] for r in rs if r['ticket'].startswith('EN')}
    stake = round(max(book_bank(rs, 'EN'), 0) * BOOK_PCT)
    n = len({r['ticket'] for r in rs if r['ticket'].startswith('EN') and r['ticket'][2:].isdigit()})
    now = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M'); new = []; seen = 0
    for country, comp in EN_COMPS:
        for mid, home, away, ko in BX.fixtures(country, comp, 36):
            if _re.search(r'\bU\d{2}\b|\bW\b|Women', f'{home} {away}'):        # senior men only here
                continue
            eh, ea = elo.get(EN.norm(home)), elo.get(EN.norm(away))
            mt = f'{home} v {away}'
            if eh is None or ea is None or mt in have:
                continue
            o = BX.odds(mid); seen += 1
            if not o:
                continue
            o1, ox, o2, nb = o
            tot = 1 / o1 + 1 / ox + 1 / o2; f1, fx = (1 / o1) / tot, (1 / ox) / tot
            elo_exp = 1 / (10 ** (-(eh - ea + 100) / 400) + 1)        # venue unknown in advance: home advantage assumed
            diff = elo_exp - (f1 + 0.5 * fx)
            if diff < EN_GAP or stake < 1:
                continue
            n += 1
            new.append(dict(ticket=f'EN{n:03d}', placed=now, house=f'BetExplorer avg ({nb} books)', stake=stake, leg=1, ko_utc=ko, match=mt,
                            market='1X2 home', pick=f'{home} to win', odds=o1, fair=round(f1, 3), close='', clv='', sport=f'bx:{mid}', score='', result=''))
            print(f'Elo nations: {home} to win v {away} @ {o1} (Elo {elo_exp:.0%} v market {f1 + 0.5 * fx:.0%} expected), stake NGN {stake:,}')
    if new:
        rs += new; write(rs); cards(rs)
    else:
        print(f'Elo nations: {seen} senior games checked, none with Elo gap >= {EN_GAP}')


# Women's internationals favourite book (Bayo: women's football + full authority, 13 Nov). WOMEN_YOUTH.md / lesson 31:
# favourites win more than priced every year 2022-25 (+3.3% overall at average odds).
WF_COMPS = [('world', 'friendly-international-women'), ('europe', 'uefa-nations-league-women'), ('europe', 'euro-women'), ('world', 'world-cup-women'),
            ('africa', 'africa-cup-of-nations-women'), ('south-america', 'copa-america-women'), ('asia', 'asian-cup-women'), ('world', 'olympic-games-women')]


def womenbook():
    import bx_odds as BX
    rs = rows(); have = {r['match'] for r in rs if r['ticket'].startswith('WF')}
    stake = round(max(book_bank(rs, 'WF'), 0) * BOOK_PCT)
    n = len({r['ticket'] for r in rs if r['ticket'].startswith('WF') and r['ticket'][2:].isdigit()})
    now = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M'); new = []
    for country, comp in WF_COMPS:
        for mid, home, away, ko in BX.fixtures(country, comp, 36):
            mt = f'{home} v {away}'
            if mt in have or 'U1' in mt or 'U2' in mt:
                continue
            o = BX.odds(mid)
            if not o or stake < 1:
                continue
            o1, ox, o2, nb = o
            side, od, nm = ('home', o1, home) if o1 <= o2 else ('away', o2, away)
            if od < WL_MIN_ODDS:      # same short-price rule as the women's leagues book
                continue
            tot = 1 / o1 + 1 / ox + 1 / o2
            n += 1
            new.append(dict(ticket=f'WF{n:03d}', placed=now, house=f'BetExplorer avg ({nb} books)', stake=stake, leg=1, ko_utc=ko, match=mt,
                            market=f'1X2 {side}', pick=f'{nm} to win', odds=od, fair=round((1 / od) / tot, 3), close='', clv='', sport=f'bx:{mid}', score='', result=''))
            print(f"Women's favourite: {nm} to win ({mt}) @ {od}, stake NGN {stake:,}")
    if new:
        rs += new; write(rs); cards(rs)
    else:
        print("women's internationals: no games with odds in the next 36 h")


# Women's leagues book (Bayo, 14 Nov: 'Female football league is on'; full authority). WOMEN_YOUTH.md / lesson 31:
# favourites beat the price in Germany (+1.7%), France (+1.5%), Norway (+3.8%), Brazil (+9.3%); clubs Bayern W (+10.9%),
# Real Madrid W (+29%), Kansas City Current (+20%). Never back draws in women's football (-23%).
WL_LEAGUES = {'germany': 'bundesliga-women', 'france': 'premiere-ligue-women', 'norway': 'toppserien-women', 'brazil': 'brasileiro-women',
              'spain': 'liga-f-women', 'usa': 'nwsl-women'}
WL_FAV_LEAGUES = {'germany', 'france', 'norway', 'brazil'}
WL_CLUBS = ('bayern', 'real madrid', 'kansas city')
WL_MIN_ODDS = 1.25


def womenleaguebook():
    import bx_odds as BX
    rs = rows(); have = {r['match'] for r in rs if r['ticket'].startswith('WL')}
    stake = round(max(book_bank(rs, 'WL'), 0) * BOOK_PCT)
    n = len({r['ticket'] for r in rs if r['ticket'].startswith('WL') and r['ticket'][2:].isdigit()})
    now = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M'); new = []
    for country, comp in WL_LEAGUES.items():
        for mid, home, away, ko in BX.fixtures(country, comp, 36):
            mt = f'{home} v {away}'
            club = next((c for c in WL_CLUBS if c in home.lower() or c in away.lower()), None)
            if mt in have or not (country in WL_FAV_LEAGUES or club) or stake < 1:
                continue
            o = BX.odds(mid)
            if not o:
                continue
            o1, ox, o2, nb = o
            if club:
                side, od, nm = ('home', o1, home) if club in home.lower() else ('away', o2, away)
            else:
                side, od, nm = ('home', o1, home) if o1 <= o2 else ('away', o2, away)
            if od < WL_MIN_ODDS:      # Bayo questioned RM W @1.12 (14 Nov): women's legs under 1.25 lose (555 legs <1.20: 89.7% won v 92.2% needed)
                continue
            tot = 1 / o1 + 1 / ox + 1 / o2; n += 1
            new.append(dict(ticket=f'WL{n:03d}', placed=now, house=f'BetExplorer avg ({nb} books)', stake=stake, leg=1, ko_utc=ko, match=mt,
                            market=f'1X2 {side}', pick=f'{nm} to win', odds=od, fair=round((1 / od) / tot, 3), close='', clv='', sport=f'bx:{mid}', score='', result=''))
            print(f"Women's league: {nm} to win ({mt}, {country}) @ {od}, stake NGN {stake:,}")
    if new:
        rs += new; write(rs); cards(rs)
    else:
        print("women's leagues: no qualifying games with odds in the next 36 h")


def draws():
    try:
        womenleaguebook()
    except Exception as e:
        print(f"women's league book failed ({type(e).__name__}: {e})")
    try:
        womenbook()
    except Exception as e:
        print(f"women's book failed ({type(e).__name__}: {e})")
    try:
        elobook()
    except Exception as e:
        print(f'Elo nations book failed ({type(e).__name__}: {e})')
    try:
        clubsbook()
    except Exception as e:
        print(f'consistent clubs book failed ({type(e).__name__})')
    for p in BX_BOOKS:
        try:
            bx_drawbook(p)
        except Exception as e:
            print(f'{BX_BOOKS[p][2]}: failed ({type(e).__name__})')
    for p in DRAW_BOOKS:
        try:
            drawbook(p)
        except Exception as e:
            print(f'{DRAW_BOOKS[p][1]}: failed ({type(e).__name__})')


def settle():
    rs = rows(); now = datetime.now(timezone.utc).replace(tzinfo=None); n = 0
    for r in rs:
        if r['result'] or datetime.fromisoformat(r['ko_utc']) + timedelta(hours=2) > now:
            continue
        home, away = r['match'].split(' v ')
        m = S.find_match(r['ko_utc'][:10], home, away)
        d = S.details(m['id']) if m else None
        if not d:
            continue
        h, a, c = d
        r['score'] = f'{h}-{a}'; r['result'] = S.judge(r['market'], home, away, h, a, c); n += 1
    write(rs); cards(rs)
    print(f'tickets: settled {n} legs')
    return n


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'place':
        place(json.load(open(sys.argv[2])))
    elif len(sys.argv) == 2 and sys.argv[1] == 'settle':
        settle()
    elif len(sys.argv) == 2 and sys.argv[1] == 'close':
        close()
    elif len(sys.argv) == 2 and sys.argv[1] in ('serieb', 'draws'):
        draws()
    elif len(sys.argv) >= 2 and sys.argv[1] == 'scan':
        scan(sys.argv[2:] or None)
    else:
        print(__doc__)
