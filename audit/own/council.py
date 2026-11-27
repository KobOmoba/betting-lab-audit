"""🤖 MARKET COUNCIL (Bayo, 24 Nov: "creat sub-bots. Each would defend an option... a ticket is a variety of different options at the best odd, value and price").
One bot per SportyBet market. For every game each bot states:
  chance  = the LOWER of (a) the Dixon-Coles model's full score grid and (b) both teams' last-30 history read in the same roles
  price   = SportyBet's REAL price for that exact market (public match page, read-only)
  value   = chance x price - 1   (above 0 = SportyBet pays more than it's worth)
A bot may only bid if chance is 85%+ (our 🟢 bar, max 96.5%) and value >= 0. The game goes to the bot with the BEST value;
ties go to the market type used least on the ticket so far (variety). Handicap +3 stays retired (rule 61).
AUDIT DECISIONS A-G (Bayo 25 Nov: "decisions on A-G is approved go ahead and do them"; evidence: betting-lab-audit AUDIT_OUTCOME.md):
  A  the list is a SAFETY screen + a PRICE-TAKER: the market already knows what we know, money only comes from the price
  B  value is judged against the MARKET's own chance too (consensus.py: BetExplorer average prices, margin removed);
     🟢 needs BOTH our chance and the market's chance at 85%+ (else it can only be 💎):
     value = min(our chance, market chance) x SportyBet price - 1. 💎 legs need a market check.
  C  Over 1.5: our chance minus 4 points (it says 90%, wins 86% in 9 seasons); away team to score: the model's number
     (the history bot is over-confident there: says 91%, wins 80%), and both witnesses must still say 85%+ for 🟢
  G  no tickets are built around the SportyBet multiple bonus until BONUS_PREREG.md (audit repo) passes
Usage: python3 council.py 2026-11-25 [--send] [--tonight]"""
import csv, json, os, re, subprocess, sys, time
from datetime import datetime, timedelta, timezone
import numpy as np, pandas as pd
import analysis as AN, specialists as SP, model as MD, world_green as WG, daily_list as DL, settle_mood as S, green_list as GL, one_list as OL, consensus as CS
HERE = os.path.dirname(os.path.abspath(__file__))
BAR, CAP = .85, .965
O15_SHIFT = .04   # audit C: Over 1.5 over-confident by ~4 points (says 90%, wins 86%)
VBAR, VEDGE = .70, .05
FLOOR = {'GG': .55, 'Over 2.5': .55}   # specialists (audit 25 Nov): GG never reaches 80%, Over 2.5 rarely 70% -> judged on PRICE from 55%
WBAR, WMKT = .50, .55   # 🏆 WIN VALUE tier (Bayo 25 Nov: "the right question is Inter or Bayern winning?"): market 55%+, model/bot/analysis all 50%+ on the same winner, price at or above fair   # 💎 value tier (Bayo 24 Nov "Yes"): 70-85% chance AND SportyBet pays 5%+ more than it's worth; kept apart from 🟢, tracked

# Each bot: (name, outcome(hg, ag) -> bool, how SportyBet shows it: (block title, outcome label or regex), SportyBet wording)
def bots(h, a):
    return [
        ('Home win', lambda x, y: x > y, ('1X2', r'Home\n([\d.]+)'), f'{h} to WIN · SportyBet: 1X2, pick Home'),
        ('Away win', lambda x, y: y > x, ('1X2', r'Away\n([\d.]+)'), f'{a} to WIN · SportyBet: 1X2, pick Away'),
        ('Home or Draw', lambda x, y: x >= y, ('Double Chance', r'Home or Draw\n([\d.]+)'), f'{h} or Draw · SportyBet: Double Chance, Home or Draw'),
        ('Draw or Away', lambda x, y: y >= x, ('Double Chance', r'Draw or Away\n([\d.]+)'), f'{a} or Draw · SportyBet: Double Chance, Draw or Away'),
        ('Over 1.5', lambda x, y: x + y >= 2, ('Over/Under', r'Over 1\.5\n([\d.]+)'), 'Over 1.5 · SportyBet: Over/Under'),
        ('Over 2.5', lambda x, y: x + y >= 3, ('Over/Under', r'Over 2\.5\n([\d.]+)'), 'Over 2.5 · SportyBet: Over/Under'),
        ('Under 3.5', lambda x, y: x + y <= 3, ('Over/Under', r'Under 3\.5\n([\d.]+)'), 'Under 3.5 · SportyBet: Over/Under'),
        ('Home Over 0.5', lambda x, y: x >= 1, ('TEAM:H', r'Over 0\.5\n([\d.]+)'), f'{h} Over 0.5 · SportyBet: {h} Over/Under'),
        ('Away Over 0.5', lambda x, y: y >= 1, ('TEAM:A', r'Over 0\.5\n([\d.]+)'), f'{a} Over 0.5 · SportyBet: {a} Over/Under'),
        ('Home Over 1.5', lambda x, y: x >= 2, ('TEAM:H', r'Over 1\.5\n([\d.]+)'), f'{h} Over 1.5 · SportyBet: {h} Over/Under'),
        ('Away Over 1.5', lambda x, y: y >= 2, ('TEAM:A', r'Over 1\.5\n([\d.]+)'), f'{a} Over 1.5 · SportyBet: {a} Over/Under'),
        ('Home Under 1.5', lambda x, y: x <= 1, ('TEAM:H', r'Under 1\.5\n([\d.]+)'), f'{h} Under 1.5 · SportyBet: {h} Over/Under'),
        ('Away Under 1.5', lambda x, y: y <= 1, ('TEAM:A', r'Under 1\.5\n([\d.]+)'), f'{a} Under 1.5 · SportyBet: {a} Over/Under'),
        ('Home Under 2.5', lambda x, y: x <= 2, ('TEAM:H', r'Under 2\.5\n([\d.]+)'), f'{h} Under 2.5 · SportyBet: {h} Over/Under'),
        ('Away Under 2.5', lambda x, y: y <= 2, ('TEAM:A', r'Under 2\.5\n([\d.]+)'), f'{a} Under 2.5 · SportyBet: {a} Over/Under'),
        ('GG', lambda x, y: x >= 1 and y >= 1, ('GG/NG', r'Yes\n([\d.]+)'), 'Both teams score (GG) · SportyBet: GG/NG, Yes'),
        ('Home or Over 2.5', lambda x, y: x > y or x + y >= 3, ('Home Team or Over 2.5', r'Yes\n([\d.]+)'), f'{h} win or Over 2.5 · SportyBet: Home Team or Over 2.5'),
        ('Away or Over 2.5', lambda x, y: y > x or x + y >= 3, ('Away or Over 2.5', r'Yes\n([\d.]+)'), f'{a} win or Over 2.5 · SportyBet: Away or Over 2.5'),
        ('Home or Under 2.5', lambda x, y: x > y or x + y <= 2, ('Home Team or Under 2.5', r'Yes\n([\d.]+)'), f'{h} win or Under 2.5 · SportyBet: Home Team or Under 2.5'),
        ('Away or Under 2.5', lambda x, y: y > x or x + y <= 2, ('Away or Under 2.5', r'Yes\n([\d.]+)'), f'{a} win or Under 2.5 · SportyBet: Away or Under 2.5'),
        ('Home or GG', lambda x, y: x > y or (x >= 1 and y >= 1), ('Home Team or GG', r'Yes\n([\d.]+)'), f'{h} win or GG · SportyBet: Home Team or GG'),
        ('Away or GG', lambda x, y: y > x or (x >= 1 and y >= 1), ('Away Team or GG', r'Yes\n([\d.]+)'), f'{a} win or GG · SportyBet: Away Team or GG'),
        ('1X & Over 1.5', lambda x, y: x >= y and x + y >= 2, ('Double Chance & Over/Under 1.5', 'DCO:1'), f'{h} or Draw AND Over 1.5 · SportyBet: Double Chance & Over/Under 1.5, Home/Draw Over'),
        ('X2 & Over 1.5', lambda x, y: y >= x and x + y >= 2, ('Double Chance & Over/Under 1.5', 'DCO:3'), f'{a} or Draw AND Over 1.5 · SportyBet: Double Chance & Over/Under 1.5, Draw/Away Over'),
    ]


def sb_price(txt, title, pat, sbh, sba):
    if not txt:
        return None
    if title.startswith('TEAM:'):
        team = sbh if title.endswith('H') else sba
        if not team:
            return None
        for blk in re.findall(rf'(?:^|\n) {re.escape(team)} Over/Under \n(.*?)(?=\n [A-Z0-9])', txt, re.S):
            x = re.search(pat, blk)
            if x:
                return float(x.group(1))
        return None
    if pat.startswith('DCO:'):
        i = txt.find(f'\n {title} \n'); x = re.search(r'Over 1\.5\n([\d.]+)\n([\d.]+)\n([\d.]+)', txt[i:i + 300]) if i >= 0 else None
        return float(x.group(int(pat[-1]))) if x else None
    for blk in re.findall(rf'(?:^|\n) {re.escape(title)} \n(.*?)(?=\n [A-Z0-9])', txt, re.S):
        x = re.search(pat, blk)
        if x:
            return float(x.group(1))
    return None


def sbsay(z, w):
    """Write the pick with SportyBet's OWN team spelling and say it is the WHOLE MATCH line (Bayo 25 Nov: he found the 1st-half
    "Jubilo Iwata Under 2.5" at 1.02; our pick was the full-match line, then 1.27-1.31)."""
    s = w['say']
    if z.get('sbh'):
        s = s.replace(z['home'], z['sbh'])
    if z.get('sba'):
        s = s.replace(z['away'], z['sba'])
    if 'Over/Under' in s or 'Over 1.5' in s or 'GG' in s:
        s += ' (WHOLE MATCH, not the 1st/2nd-half lines)'
    return s


def where(z, w):
    """Exactly where to tap on SportyBet: (block, pick)."""
    n = w['name']; H, A = z.get('sbh') or z['home'], z.get('sba') or z['away']
    team = H if n.startswith('Home') else A
    if n in ('Home win', 'Away win'):
        return '1X2', 'Home' if n == 'Home win' else 'Away'
    if n in ('Home or Draw', 'Draw or Away'):
        return 'Double Chance', n
    if n in ('Over 1.5', 'Over 2.5', 'Under 3.5'):
        return 'Over/Under (whole match)', n
    if n == 'GG':
        return 'GG/NG', 'Yes'
    if n.split(' ', 1)[1].startswith(('Over', 'Under')):
        return f'{team} Over/Under (whole match, NOT 1st/2nd half)', n.split(' ', 1)[1]
    if ' or ' in n:   # ONE market on SportyBet, one tap (Bayo 25 Nov mistook it for two choices)
        side = H if n.startswith('Home') else A
        what = n.split(' or ', 1)[1].replace('GG', 'both teams score')
        return f"{w['sbk'][0]} — ONE market, ONE tap", f"Yes   (wins if {side} win OR {what}; either one is enough)"
    if n.startswith(('1X', 'X2')):
        return 'Double Chance & Over/Under 1.5', ('Home/Draw' if n.startswith('1X') else 'Draw/Away') + ' · Over 1.5'
    return w['sbk'][0], n


def split_msg(t, n=3800):
    parts, cur = [], ''
    for block in t.split('\n\n'):
        if len(cur) + len(block) > n:
            parts.append(cur); cur = ''
        cur += block + '\n\n'
    return parts + ([cur] if cur.strip() else [])


def telegram_text(day, tonight, legs, tk, tko, vlegs, vk, vko, MIN, wlegs=(), wk=(), wko=()):
    """Bayo 25 Nov: "The presentation on Telegram has to be properly presented." Only real tickets, exact taps, one clear price."""
    nice = datetime.fromisoformat(day).strftime('%a %d %b')
    out = [f"{'🌙 TONIGHT' if tonight else '⚽ TODAY'} · {nice} · times = Nigeria"]
    any_ticket = False
    for group, tks, tkos, icon, name, note in ((legs, tk, tko, '🎫', 'TICKET', '🟢 safe legs (85%+)'),
                                               (wlegs, wk, wko, '🏆', 'WIN VALUE TICKET', 'team to WIN, 55–85%, SportyBet pays fair or better — smaller stake'),
                                               (vlegs, vk, vko, '💎', 'VALUE TICKET', 'higher odds, 70–85% legs — smaller stake')):
        for t in sorted(set(tks)):
            idx = [i for i, x in enumerate(tks) if x == t]
            if tkos[t - 1] < MIN:
                continue
            any_ticket = True
            block = [f"{icon} {name} {t} · {len(idx)} legs · total about {tkos[t - 1]:.2f}  ({note})"]
            for n_, i in enumerate(idx, 1):
                z = group[i]; w = z['win']; b, p = where(z, w)
                fair = 1 / min(w['p'], w['pk'] if w.get('pk') else w['p'])
                block.append(f"{n_}) {(z['ko'] + timedelta(hours=1)).strftime('%H:%M')} {z.get('sbh') or z['home']} v {z.get('sba') or z['away']}\n"
                             f"   ➜ {b} → {p}   @ {w['price']:.2f}  (skip if below {fair:.2f})"
                             + (f"\n   💰 {z['best'][0]} pays {z['best'][1]:.2f} for the same pick" if z.get('best') else ''))
            out.append('\n'.join(block))
    if not any_ticket:
        out.append(f"⛔ NO TICKET {'TONIGHT' if tonight else 'TODAY'} — not enough legs that SportyBet prices fairly to reach 3.00. Nothing to play.")
    else:
        out.append("How to play: open the match on SportyBet → find the block → tap the pick. If the price is lower than 'skip if below', leave that leg out.")
    return '\n\n'.join(out)


def time_ok(t, ko):
    """SportyBet list time (HH:MM) must sit within 20 min of our kick-off (UTC or Nigeria time); unknown time = no veto."""
    m = re.search(r'(\d{1,2}):(\d{2})', t or '')
    if not m:
        return True
    mins = int(m.group(1)) * 60 + int(m.group(2))
    return any(min(abs(mins - x), 1440 - abs(mins - x)) <= 20 for x in (ko.hour * 60 + ko.minute, ((ko.hour + 1) % 24) * 60 + ko.minute))


def history(D, team, home_role):
    """The team's last 30 games, scores turned into (this game's home goals, away goals) as if it played the same role."""
    x = D[(D.home == team) | (D.away == team)].tail(30)
    if len(x) < 10:
        return None
    gf = np.where(x.home == team, x.hg, x.ag); ga = np.where(x.home == team, x.ag, x.hg)
    return list(zip(gf, ga)) if home_role else list(zip(ga, gf))


def main(day, send=False, tonight=False):
    now = datetime.now(timezone.utc); D = WG.data(); ref = pd.Timestamp(now.date()); fits = {}
    prev = (datetime.fromisoformat(day) - timedelta(days=1)).strftime('%Y-%m-%d')
    sent = ''.join(open(os.path.join(HERE, 'reports', f)).read() for f in (f'{prev}-green.md', f'{prev}-green-tonight.md', f'{prev}-council.md')
                   + ((f'{day}-green.md', f'{day}-council.md') if tonight else ()) if os.path.exists(os.path.join(HERE, 'reports', f)))
    nxt = (datetime.fromisoformat(day) + timedelta(days=1)).strftime('%Y-%m-%d')
    pool = DL.games(day, unpriced=True) + ([g for g in DL.games(nxt, unpriced=True) if g['ko'] < datetime.fromisoformat(nxt + 'T04:00:00+00:00')] if tonight else [])
    cand, done = [], set()
    cov = []                                                   # coverage audit (Bayo 25 Nov: "anywhere there is a game of football is your job")
    for r in pool:
        if r['ko'] < now + timedelta(minutes=15) or (r['home'], r['away']) in done or (tonight and r['ko'] < datetime.fromisoformat(day + 'T17:00:00+00:00')):
            continue
        done.add((r['home'], r['away']))
        cov.append(dict(league=r['league'], match=f"{r['home']} v {r['away']}", status='checked'))
        tok = lambda n: [w for w in n.replace('.', ' ').split() if len(w) >= 4]
        if any(any(w in ln for w in tok(r['home'])) and (any(w in ln for w in tok(r['away'])) or not tok(r['away'])) for ln in sent.splitlines()):
            cov[-1]['status'] = 'already sent'; continue
        if r.get('o1') is None:                                # bookmakers have not posted prices yet: named, rechecked next run
            cov[-1]['status'] = 'SKIPPED: no prices posted yet'; continue
        g = D[D.comp == r['league']]
        if OL.CUPS.search(r['league']) or len(g) < 120:
            M = None
        else:
            if r['league'] not in fits:
                fits[r['league']] = MD.fit(g, ref)
            M = fits[r['league']]
        P = MD.matrix(M, r['home'], r['away']) if M else None
        if P is None and r.get('mid'):
            # cups (Champions League, Europa, AFC, domestic cups) have no league table for our model (Bayo 25 Nov: "even the champions
            # League matches?"): use the MARKET's score grid (BetExplorer average prices, margin removed) as the model witness instead
            try:
                P = CS.matrix(r['mid'], day)
            except Exception:
                P = None
        Hh, Ha = history(D, r['home'], True), history(D, r['away'], False)
        cupg = bool(OL.CUPS.search(r['league']))
        if P is None or (not (Hh and Ha) and not cupg):          # cups (U17 World Cup, youth, nations) use the market grid only: no team history needed
            cov[-1]['status'] = 'SKIPPED: no score grid' if P is None else 'SKIPPED: under 10 past games for a team'
            continue
        k = np.arange(P.shape[0])
        cup = bool(OL.CUPS.search(r['league']))
        an = None if cup else AN.chances(D, r['league'], r['home'], r['away'])   # 3rd witness "our analysis" (league games only)
        sp = {} if cup else SP.chances(D, r['league'], r['home'], r['away'])     # each market's own specialist (Bayo: "each bot thinks along its market")
        bids = []
        for name, f, sbk, say in bots(r['home'], r['away']):
            pm = sum(P[i, j] for i in k for j in k if f(i, j))
            pb = (np.mean([f(x, y) for x, y in Hh]) + np.mean([f(x, y) for x, y in Ha])) / 2 if (Hh and Ha) else None
            if cup:                   # cup games: each team's last 30 came in DIFFERENT leagues (Sabah's home games
                pb = pm                                        # are v Azerbaijani sides, not Barcelona), so history can't witness; market grid only
            pa = (an[0] if name == 'Home win' else an[1]) if an and name in ('Home win', 'Away win') else None
            p = min(pm, pb, pa) if pa is not None else min(pm, pb)
            if name in sp:                                        # specialist speaks for its own market; the model must agree on the tier
                p = sp[name]
            else:
                if name == 'Over 1.5':
                    p = p - O15_SHIFT                             # audit C (only where no specialist number)
                if name == 'Away Over 0.5':
                    p = pm if pb >= BAR else min(pm, pb)          # audit C: the model's number; the bot must still agree at 85%+
            if name.endswith('Over 0.5') and not (Hh and Ha):
                continue                                         # rule 42 can't be checked without the team's own games
            if name.endswith('Over 0.5') and GL.TWO_MIN > (np.mean([x >= 2 for x, _ in Hh]) if name.startswith('Home') else np.mean([y >= 2 for _, y in Ha])):
                continue                                         # rule 42: team picks must score 2+ often
            sv = sp.get(name)
            if name in ('Home win', 'Away win') and WBAR <= p < BAR and min(x for x in (pm, pb, pa, sv) if x is not None) >= WBAR:
                bids.append(dict(name=name, p=p, pm=pm, pb=pb, pa=pa, sp=sv, sbk=sbk, say=say, tier='win'))   # 🏆 every witness 50%+ on the same winner
            elif FLOOR.get(name, VBAR) <= p and pm <= CAP:       # 🟢 (85%+, model agrees) and 💎 (own floor-85%) go to the price round
                bids.append(dict(name=name, p=p, pm=pm, pb=pb, pa=pa, sp=sv, sbk=sbk, say=say, tier='green' if (p >= BAR and pm >= BAR) else 'value'))
        cov[-1]['status'] = 'bid' if bids else 'no market reached 70% (no win at 50%+)'
        if bids:
            cand.append(dict(ko=r['ko'], league=r['league'], home=r['home'], away=r['away'], bids=bids, mid=r.get('mid')))
    if '--coverage-only' in sys.argv:                          # fast audit: which games/competitions can't be checked at all
        cv = pd.DataFrame(cov); cv.to_csv(os.path.join(HERE, 'reports', f'{day}-coverage.csv'), index=False)
        print(cv.status.value_counts().to_string())
        sk = cv[cv.status.str.startswith('SKIPPED')]
        print(sk.groupby(['league', 'status']).size().sort_values(ascending=False).head(40).to_string())
        return
    # read SportyBet once for every candidate game
    import price_check as PC
    L = PC.node('list') or []
    for c in cand:
        b = max(L, key=lambda g: S.sim(g['home'], c['home']) + S.sim(g['away'], c['away']), default=None)
        ok_ = b and S.sim(b['home'], c['home']) >= .6 and S.sim(b['away'], c['away']) >= .6 and time_ok(b.get('time'), c['ko'])
        c['sid'], c['sbh'], c['sba'] = (b['id'], b['home'], b['away']) if ok_ else ('', None, None)
    pages = PC.node('pages', *[c['sid'] for c in cand if c['sid']]) or {}
    # coverage fix (Bayo: "your price system sucks"): games not on SportyBet's main pages are found through its search page
    miss = [c for c in cand if not c['sid']]
    if miss:
        cache = os.path.join(HERE, 'data', f'sb_search_{day}.json')     # searches are slow: keep them for the day
        found = json.load(open(cache)) if os.path.exists(cache) else {}
        todo = [c for c in miss if f"{c['home']}|{c['away']}" not in found]
        if todo:
            try:
                found.update(json.loads(subprocess.run(['node', os.path.join(HERE, 'sb_search.js'), json.dumps([[c['home'], c['away']] for c in todo])],
                                                       capture_output=True, text=True, timeout=60 * 50).stdout or '{}'))
            except Exception:
                pass
            os.makedirs(os.path.dirname(cache), exist_ok=True); json.dump(found, open(cache, 'w'))
        for c in miss:
            v = found.get(f"{c['home']}|{c['away']}")
            if v:
                c['sid'] = v['id']; pages[v['id']] = v['text']
                ttl = re.findall(r' ([^\n]+?) Over/Under \n', v['text'])
                teams = [x for x in dict.fromkeys(ttl) if not x.startswith(('1st', '2nd'))][:2]
                c['sbh'], c['sba'] = (teams + [None, None])[:2]
    legs, vlegs, wlegs, used, log, mlog = [], [], [], {}, [], []
    fns = {}
    for c in sorted(cand, key=lambda z: z['ko']):
        t = pages.get(c['sid'], '') if c['sid'] else ''
        try:
            Mk = CS.matrix(c['mid'], day) if c['sid'] else None      # audit B: the market's own chance (BetExplorer averages)
        except Exception:
            Mk = None
        if c['home'] not in fns:
            fns[c['home']] = {n: f for n, f, _, _ in bots(c['home'], c['away'])}
        for b in c['bids']:
            b['price'] = sb_price(t, b['sbk'][0], b['sbk'][1], c['sbh'], c['sba'])
            b['pk'] = CS.chance(Mk, fns[c['home']][b['name']]) if Mk is not None else None
            pv = min(b['p'], b['pk']) if b['pk'] is not None else b['p']
            if b['tier'] == 'win' and (b['pk'] is None or b['pk'] < WMKT):
                b['tier'] = 'none'                                # 🏆 needs the market (power) at 55%+
            if b['tier'] == 'green' and pv < BAR:                 # audit A: "safe" must hold on the market's number too
                b['tier'] = 'value' if pv >= FLOOR.get(b['name'], VBAR) else 'none'
            b['value'] = pv * b['price'] - 1 if b['price'] else None
            if b['tier'] == 'value' and b['pk'] is None:
                b['value'] = None                                 # audit B: no 💎 without a market check
            mlog.append([day, f"{c['home']} v {c['away']}", b['name'], round(b['p'], 3), '' if b['pk'] is None else round(b['pk'], 3), b['price'] or '',
                         '' if b['value'] is None else round(b['value'], 3)])
            log.append([day, f"{c['home']} v {c['away']}", b['name'], round(b['p'], 3), b['price'] or '', '' if b['value'] is None else round(b['value'], 3)])
        good = [b for b in c['bids'] if b['tier'] == 'green' and b['value'] is not None and b['value'] >= 0]
        val = [b for b in c['bids'] if b['tier'] == 'value' and b['value'] is not None and b['value'] >= VEDGE]
        wins = [b for b in c['bids'] if b['tier'] == 'win' and b['value'] is not None and b['value'] >= 0]
        if good:
            top = max(b['value'] for b in good)
            best = min([b for b in good if b['value'] >= top - .01], key=lambda b: (used.get(b['name'].split()[0], 0), -b['value']))
            used[best['name'].split()[0]] = used.get(best['name'].split()[0], 0) + 1
            legs.append({**c, 'win': best, 'rivals': sorted([b for b in good + val if b is not best], key=lambda b: -b['value'])[:2]})
        elif wins:                                                # one pick per game: 🟢 first, then 🏆, then 💎
            best = max(wins, key=lambda b: b['value'])
            wlegs.append({**c, 'win': best, 'rivals': []})
        elif val:
            best = max(val, key=lambda b: b['value'])
            vlegs.append({**c, 'win': best, 'rivals': sorted([b for b in val if b is not best], key=lambda b: -b['value'])[:2]})
    # log every bid (the council's record)
    lp = os.path.join(HERE, 'paper', 'council_bids.csv'); first = not os.path.exists(lp)
    with open(lp, 'a', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        if first:
            w.writerow(['date', 'match', 'market', 'chance', 'sportybet', 'value'])
        w.writerows(log)
    mp = os.path.join(HERE, 'paper', 'council_market.csv'); first = not os.path.exists(mp)   # audit B: our chance v market chance per bid
    with open(mp, 'a', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        if first:
            w.writerow(['date', 'match', 'market', 'our_chance', 'market_chance', 'sportybet', 'value'])
        w.writerows(mlog)
    try:                                                          # audit F: best price across 8 Nigerian bookmakers (show + log only)
        import nigeria_books as NB
        NB.annotate(day, legs + vlegs + wlegs)
    except Exception as e:
        print('Nigerian bookmaker comparison skipped:', type(e).__name__)
    import ticket_rule as TR
    tk, tko = TR.tickets([z['win']['price'] for z in legs])
    shown_tk, shown_vk, shown_wk = set(), set(), set()
    head = ("🌙 TONIGHT · " if tonight else '') + f"🤖 MARKET COUNCIL {day} (Nigeria time) · {len(legs)} legs · each leg = the market with the best VALUE at SportyBet's real price, chance 85%+"
    lines = [head, f"{len(cand)} games had a bot bid · {sum(1 for c in cand if c['sid'])} found on SportyBet · value = lower of (our chance, market's chance) × price − 1",
             "🛡 Safety list + price check: the picks are safe; money only comes where SportyBet pays more than the market says they're worth.", '']
    for i, z in sorted(enumerate(legs), key=lambda t: (tk[t[0]], t[0])):   # legs grouped by ticket
        if tk[i] not in shown_tk:
            shown_tk.add(tk[i])
            o = tko[tk[i] - 1]
            lines.append(f"🎫 TICKET {tk[i]} · SportyBet odds {o:.2f} · {tk.count(tk[i])} legs" if o >= TR.MIN_ODDS else f"⛔ NO 3.00 TICKET · these {tk.count(tk[i])} legs reach {o:.2f}")
        w_ = z['win']
        riv = '; '.join(f"{b['name']} {b['price']:.2f} ({b['value']:+.0%})" for b in z['rivals'])
        lines.append(f"{(z['ko'] + timedelta(hours=1)).strftime('%H:%M')} {z['home']} v {z['away']} [{z['league'].split('/')[0]}]\n"
                     f"   🟢 PLAY: {sbsay(z, w_)}\n   chance {w_['p']:.0%}" + (f" · market {w_['pk']:.0%}" if w_.get('pk') is not None else " · market n/a") + f" · SportyBet {w_['price']:.2f} · value {w_['value']:+.0%}" + (f"\n   beat: {riv}" if riv else '') + (f"\n   💰 best Nigerian price: {z['best'][0]} {z['best'][1]:.2f}" if z.get('best') else ''))
    vk, vko = TR.tickets([z['win']['price'] for z in vlegs]) if vlegs else ([], [])
    if vlegs:
        lines += ['', f"💎 VALUE TIER · {len(vlegs)} legs · chance 70–85% and SportyBet pays 5%+ MORE than both we and the market think they're worth · separate from 🟢, tracked until proven"]
        for i, z in sorted(enumerate(vlegs), key=lambda t: (vk[t[0]], t[0])):   # legs grouped by ticket
            if vk[i] not in shown_vk:
                shown_vk.add(vk[i])
                lines.append(f"💎 VALUE TICKET {vk[i]} · SportyBet odds {vko[vk[i] - 1]:.2f} · {vk.count(vk[i])} legs")
            w_ = z['win']
            lines.append(f"{(z['ko'] + timedelta(hours=1)).strftime('%H:%M')} {z['home']} v {z['away']} [{z['league'].split('/')[0]}]\n"
                         f"   💎 VALUE: {sbsay(z, w_)}\n   chance {w_['p']:.0%} · market {w_['pk']:.0%} · SportyBet {w_['price']:.2f} · value {w_['value']:+.0%}" + (f"\n   💰 best Nigerian price: {z['best'][0]} {z['best'][1]:.2f}" if z.get('best') else ''))
    wk, wko = TR.tickets([z['win']['price'] for z in wlegs]) if wlegs else ([], [])
    if wlegs:
        lines += ['', f"🏆 WIN VALUE · {len(wlegs)} legs · a team to WIN: market 55%+, model + bot + our analysis all 50%+ on the same team, SportyBet at or above fair · separate from 🟢, tracked until proven"]
        for i, z in sorted(enumerate(wlegs), key=lambda t: (wk[t[0]], t[0])):   # legs grouped by ticket
            if wk[i] not in shown_wk:
                shown_wk.add(wk[i])
                lines.append(f"🏆 WIN VALUE TICKET {wk[i]} · SportyBet odds {wko[wk[i] - 1]:.2f} · {wk.count(wk[i])} legs")
            w_ = z['win']
            lines.append(f"{(z['ko'] + timedelta(hours=1)).strftime('%H:%M')} {z['home']} v {z['away']} [{z['league'].split('/')[0]}]\n"
                         f"   🏆 WIN: {sbsay(z, w_)}\n   model {w_['pm']:.0%} · bot {w_['pb']:.0%} · analysis " + (f"{w_['pa']:.0%}" if w_.get('pa') is not None else 'n/a (cup)')
                         + f" · market {w_['pk']:.0%} · SportyBet {w_['price']:.2f} (fair {1 / min(w_['p'], w_['pk']):.2f}) · value {w_['value']:+.0%}")
    txt = '\n'.join(lines)
    open(os.path.join(HERE, 'reports', f"{day}-council{'-tonight' if tonight else ''}.md"), 'w').write('```\n' + txt + '\n```\n')
    P_ = os.path.join(HERE, 'paper', 'mood_picks.csv'); have = list(csv.DictReader(open(P_))); cols = list(have[0].keys())
    seen = {(x['date'], x['match']) for x in have}
    MK = {'Home win': '1X2 home', 'Away win': '1X2 away', 'Home or Draw': 'Double chance 1X', 'Draw or Away': 'Double chance X2', 'GG': 'BTTS Yes',
          '1X & Over 1.5': 'DC 1X & Over 1.5', 'X2 & Over 1.5': 'DC X2 & Over 1.5'}
    with open(P_, 'a', newline='') as f:
        w = csv.DictWriter(f, cols, lineterminator='\n')
        for group, tks, colour, pre in ((legs, tk, 'green', 'C'), (vlegs, vk, 'value', 'V'), (wlegs, wk, 'win', 'W')):
            for i, z in enumerate(group):
                m = f"{z['home']} v {z['away']}"; n = z['win']['name']
                if (day, m) in seen:
                    continue
                mk = MK.get(n) or (n if n.startswith(('Over', 'Under')) else
                      f"{z['home'] if n.startswith('Home') else z['away']} {n.split(' ', 1)[1]}" if n.split(' ', 1)[1].startswith(('Over', 'Under')) else f"COUNCIL {n}")
                real = {'C': tko, 'V': vko, 'W': wko}[pre][tks[i] - 1] >= TR.MIN_ODDS          # Bayo 25 Nov: the record = only what was really sent to play
                w.writerow({**{c: '' for c in cols}, 'date': day, 'match': m, 'market': mk, 'colour': colour if real else 'track',
                            'ticket': f"{pre}{'N' if tonight else ''}{tks[i]}" if real else '', 'ko': z['ko'].strftime('%H:%M')})
    cv = pd.DataFrame(cov)
    cv.to_csv(os.path.join(HERE, 'reports', f"{day}-coverage{'-tonight' if tonight else ''}.csv"), index=False)
    skipped = cv[cv.status.str.startswith('SKIPPED')] if len(cv) else cv
    lost = skipped.groupby('league').size().sort_values(ascending=False).head(8) if len(skipped) else []
    cov_line = (f"🔭 Coverage: {len(cv)} games checked worldwide · {int((cv.status == 'bid').sum()) if len(cv) else 0} had a market at 70%+ · "
                f"{len(skipped)} skipped (no data)" + (" — " + ', '.join(f"{k} {v}" for k, v in lost.items()) if len(lost) else ''))
    print(cov_line)
    tg = telegram_text(day, tonight, legs, tk, tko, vlegs, vk, vko, TR.MIN_ODDS, wlegs, wk, wko) + '\n\n' + cov_line
    open(os.path.join(HERE, 'reports', f"{day}-council{'-tonight' if tonight else ''}-telegram.txt"), 'w').write(tg)
    print(txt); print('\n===== TELEGRAM =====\n' + tg)
    if send:
        for part in split_msg(tg):
            subprocess.run(['python3', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'own_send.py'), part], capture_output=True, cwd='.'); time.sleep(1)


if __name__ == '__main__':
    main(sys.argv[1], '--send' in sys.argv, '--tonight' in sys.argv)
