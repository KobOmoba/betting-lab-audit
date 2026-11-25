"""🤖 MARKET COUNCIL (Bayo, 24 Nov: "creat sub-bots. Each would defend an option... a ticket is a variety of different options at the best odd, value and price").
One bot per SportyBet market. For every game each bot states:
  chance  = the LOWER of (a) the Dixon-Coles model's full score grid and (b) both teams' last-30 history read in the same roles
  price   = SportyBet's REAL price for that exact market (public match page, read-only)
  value   = chance x price - 1   (above 0 = SportyBet pays more than it's worth)
A bot may only bid if chance is 85%+ (our 🟢 bar, max 96.5%) and value >= 0. The game goes to the bot with the BEST value;
ties go to the market type used least on the ticket so far (variety). Handicap +3 stays retired (rule 61).
Usage: python3 council.py 2026-11-25 [--send] [--tonight]"""
import csv, json, os, re, subprocess, sys, time
from datetime import datetime, timedelta, timezone
import numpy as np, pandas as pd
import model as MD, world_green as WG, daily_list as DL, settle_mood as S, green_list as GL, one_list as OL
HERE = os.path.dirname(os.path.abspath(__file__))
BAR, CAP = .85, .965
VBAR, VEDGE = .70, .05   # 💎 value tier (Bayo 24 Nov "Yes"): 70-85% chance AND SportyBet pays 5%+ more than it's worth; kept apart from 🟢, tracked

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
    pool = DL.games(day) + ([g for g in DL.games(nxt) if g['ko'] < datetime.fromisoformat(nxt + 'T04:00:00+00:00')] if tonight else [])
    cand, done = [], set()
    for r in pool:
        if r['ko'] < now + timedelta(minutes=15) or (r['home'], r['away']) in done or (tonight and r['ko'] < datetime.fromisoformat(day + 'T17:00:00+00:00')):
            continue
        done.add((r['home'], r['away']))
        tok = lambda n: [w for w in n.replace('.', ' ').split() if len(w) >= 4]
        if any(any(w in ln for w in tok(r['home'])) and (any(w in ln for w in tok(r['away'])) or not tok(r['away'])) for ln in sent.splitlines()):
            continue
        g = D[D.comp == r['league']]
        if OL.CUPS.search(r['league']) or len(g) < 120:
            M = None
        else:
            if r['league'] not in fits:
                fits[r['league']] = MD.fit(g, ref)
            M = fits[r['league']]
        P = MD.matrix(M, r['home'], r['away']) if M else None
        Hh, Ha = history(D, r['home'], True), history(D, r['away'], False)
        if P is None or not (Hh and Ha):
            continue                                            # v1: league games with a model (cups next)
        k = np.arange(P.shape[0])
        bids = []
        for name, f, sbk, say in bots(r['home'], r['away']):
            pm = sum(P[i, j] for i in k for j in k if f(i, j))
            pb = (np.mean([f(x, y) for x, y in Hh]) + np.mean([f(x, y) for x, y in Ha])) / 2
            p = min(pm, pb)
            if name.endswith('Over 0.5') and GL.TWO_MIN > (np.mean([x >= 2 for x, _ in Hh]) if name.startswith('Home') else np.mean([y >= 2 for _, y in Ha])):
                continue                                         # rule 42: team picks must score 2+ often
            if VBAR <= p and pm <= CAP:                          # 🟢 bids (85%+) and 💎 value bids (70-85%) both go to the price round
                bids.append(dict(name=name, p=p, pm=pm, pb=pb, sbk=sbk, say=say, tier='green' if p >= BAR else 'value'))
        if bids:
            cand.append(dict(ko=r['ko'], league=r['league'], home=r['home'], away=r['away'], bids=bids))
    # read SportyBet once for every candidate game
    import price_check as PC
    L = PC.node('list') or []
    for c in cand:
        b = max(L, key=lambda g: S.sim(g['home'], c['home']) + S.sim(g['away'], c['away']), default=None)
        ok_ = b and S.sim(b['home'], c['home']) >= .6 and S.sim(b['away'], c['away']) >= .6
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
    legs, vlegs, used, log = [], [], {}, []
    for c in sorted(cand, key=lambda z: z['ko']):
        t = pages.get(c['sid'], '') if c['sid'] else ''
        for b in c['bids']:
            b['price'] = sb_price(t, b['sbk'][0], b['sbk'][1], c['sbh'], c['sba'])
            b['value'] = b['p'] * b['price'] - 1 if b['price'] else None
            log.append([day, f"{c['home']} v {c['away']}", b['name'], round(b['p'], 3), b['price'] or '', '' if b['value'] is None else round(b['value'], 3)])
        good = [b for b in c['bids'] if b['tier'] == 'green' and b['value'] is not None and b['value'] >= 0]
        val = [b for b in c['bids'] if b['tier'] == 'value' and b['value'] is not None and b['value'] >= VEDGE]
        if good:
            top = max(b['value'] for b in good)
            best = min([b for b in good if b['value'] >= top - .01], key=lambda b: (used.get(b['name'].split()[0], 0), -b['value']))
            used[best['name'].split()[0]] = used.get(best['name'].split()[0], 0) + 1
            legs.append({**c, 'win': best, 'rivals': sorted([b for b in good + val if b is not best], key=lambda b: -b['value'])[:2]})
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
    import ticket_rule as TR
    tk, tko = TR.tickets([z['win']['price'] for z in legs])
    head = ("🌙 TONIGHT · " if tonight else '') + f"🤖 MARKET COUNCIL {day} (Nigeria time) · {len(legs)} legs · each leg = the market with the best VALUE at SportyBet's real price, chance 85%+"
    lines = [head, f"{len(cand)} games had a bot bid · {sum(1 for c in cand if c['sid'])} found on SportyBet · value = chance × price − 1", '']
    for i, z in enumerate(legs):
        if i == 0 or tk[i] != tk[i - 1]:
            o = tko[tk[i] - 1]
            lines.append(f"🎫 TICKET {tk[i]} · SportyBet odds {o:.2f} · {tk.count(tk[i])} legs" if o >= TR.MIN_ODDS else f"⛔ NO 3.00 TICKET · these {tk.count(tk[i])} legs reach {o:.2f}")
        w_ = z['win']
        riv = '; '.join(f"{b['name']} {b['price']:.2f} ({b['value']:+.0%})" for b in z['rivals'])
        lines.append(f"{(z['ko'] + timedelta(hours=1)).strftime('%H:%M')} {z['home']} v {z['away']} [{z['league'].split('/')[0]}]\n"
                     f"   🟢 PLAY: {sbsay(z, w_)}\n   chance {w_['p']:.0%} · SportyBet {w_['price']:.2f} · value {w_['value']:+.0%}" + (f"\n   beat: {riv}" if riv else ''))
    vk, vko = TR.tickets([z['win']['price'] for z in vlegs]) if vlegs else ([], [])
    if vlegs:
        lines += ['', f"💎 VALUE TIER · {len(vlegs)} legs · chance 70–85% but SportyBet pays 5%+ MORE than they're worth · separate from 🟢, tracked until proven"]
        for i, z in enumerate(vlegs):
            if i == 0 or vk[i] != vk[i - 1]:
                lines.append(f"💎 VALUE TICKET {vk[i]} · SportyBet odds {vko[vk[i] - 1]:.2f} · {vk.count(vk[i])} legs")
            w_ = z['win']
            lines.append(f"{(z['ko'] + timedelta(hours=1)).strftime('%H:%M')} {z['home']} v {z['away']} [{z['league'].split('/')[0]}]\n"
                         f"   💎 VALUE: {sbsay(z, w_)}\n   chance {w_['p']:.0%} · SportyBet {w_['price']:.2f} · value {w_['value']:+.0%}")
    txt = '\n'.join(lines)
    open(os.path.join(HERE, 'reports', f"{day}-council{'-tonight' if tonight else ''}.md"), 'w').write('```\n' + txt + '\n```\n')
    P_ = os.path.join(HERE, 'paper', 'mood_picks.csv'); have = list(csv.DictReader(open(P_))); cols = list(have[0].keys())
    seen = {(x['date'], x['match']) for x in have}
    MK = {'Home win': '1X2 home', 'Away win': '1X2 away', 'Home or Draw': 'Double chance 1X', 'Draw or Away': 'Double chance X2', 'GG': 'BTTS Yes',
          '1X & Over 1.5': 'DC 1X & Over 1.5', 'X2 & Over 1.5': 'DC X2 & Over 1.5'}
    with open(P_, 'a', newline='') as f:
        w = csv.DictWriter(f, cols, lineterminator='\n')
        for group, tks, colour, pre in ((legs, tk, 'green', 'C'), (vlegs, vk, 'value', 'V')):
            for i, z in enumerate(group):
                m = f"{z['home']} v {z['away']}"; n = z['win']['name']
                if (day, m) in seen:
                    continue
                mk = MK.get(n) or (n if n.startswith(('Over', 'Under')) else
                      f"{z['home'] if n.startswith('Home') else z['away']} {n.split(' ', 1)[1]}" if n.split(' ', 1)[1].startswith(('Over', 'Under')) else f"COUNCIL {n}")
                w.writerow({**{c: '' for c in cols}, 'date': day, 'match': m, 'market': mk, 'colour': colour, 'ticket': f'{pre}{tks[i]}', 'ko': z['ko'].strftime('%H:%M')})
    print(txt)
    if send and (legs or vlegs):
        for part in [txt[i:i + 3800] for i in range(0, len(txt), 3800)]:
            subprocess.run(['python3', 'scripts/telegram.py', part], capture_output=True, cwd='/home/user/my-new-trade'); time.sleep(1)


if __name__ == '__main__':
    main(sys.argv[1], '--send' in sys.argv, '--tonight' in sys.argv)
