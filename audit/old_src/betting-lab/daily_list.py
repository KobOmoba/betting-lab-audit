"""Daily A+ / 🟢 / 🟡 list in PLAIN WORDS for every game on a day (RULEBOOK rules 4, 5, 8–10).
Usage: python3 daily_list.py 2026-11-20 [--send] -> reports/<date>-list.md (+ Telegram in parts)
Games and average odds: BetExplorer 'next matches' (free). Hit rates: data/aplus_markets.csv (aplus_scan.py, 169k games, worse of two eras)."""
import os, re, subprocess, sys, html as H, time
from datetime import datetime, timedelta, timezone
import pandas as pd
import bx_odds as X
HERE = os.path.dirname(os.path.abspath(__file__))
WAT = timedelta(hours=1)
# only markets SportyBet offers (rule 5), in plain words (rule 4)
NAME = {'Fav to score': '{f} score at least 1 goal', 'Fav win or draw (DC)': '{f} win or draw', 'Over 0.5 goals': 'At least 1 goal in the match',
        'Over 1.5 goals': 'At least 2 goals in the match', 'Underdog 1 goal or fewer': '{d} score 0 or 1 goal', 'Underdog under 2.5 goals': '{d} score 2 goals or fewer',
        'Under 5.5 goals': '5 goals or fewer in the match', 'Under 4.5 goals': '4 goals or fewer in the match',
        'Fav not to lose by 2+ (dog AH -1.5 no)': '{d} do NOT win by 2+ goals (handicap)', 'Fav to score 2+': '{f} score 2+ goals', 'Fav win': '{f} win',
        'Both halves under 1.5 = No': 'One half has 2+ goals', 'A goal in the 2nd half': 'At least 1 goal in the 2nd half',
        'A goal in the 1st half': 'At least 1 goal in the 1st half', 'Fav leading or level at HT': '{f} win or draw at half-time'}
TRIVIAL = {'Fav not to lose by 2+ (dog AH -1.5 no)', 'Under 5.5 goals', 'Over 0.5 goals'}


CAND = {'{f} win or draw': lambda f, d: f >= d, '{f} score at least 1 goal': lambda f, d: f >= 1, '{d} score 2 goals or fewer': lambda f, d: d <= 2,
        'At least 2 goals in the match': lambda f, d: f + d >= 2, '{f} win': lambda f, d: f > d,
        '{f} score 2+ goals': lambda f, d: f >= 2, '3 goals or fewer in the match': lambda f, d: f + d <= 3}
FB = [1.0, 1.15, 1.30, 1.50, 1.75, 2.10, 3.5, 99]          # favourite price bands
OB = [1.0, 1.50, 1.70, 1.90, 2.15, 99]                       # Over 2.5 price bands (low = bookie expects goals)


def history():
    import sqlite3, numpy as np
    m = pd.read_sql('select date,hg,ag,odds_h,odds_a,odds_o25 from matches where hg is not null', sqlite3.connect(os.path.join(HERE, 'data', 'matches.db')))
    for c in ['hg', 'ag', 'odds_h', 'odds_a', 'odds_o25']:
        m[c] = pd.to_numeric(m[c], errors='coerce')
    m = m.dropna(); fh = m.odds_h <= m.odds_a
    x = pd.DataFrame({'fo': np.where(fh, m.odds_h, m.odds_a), 'oo': m.odds_o25, 'f': np.where(fh, m.hg, m.ag), 'd': np.where(fh, m.ag, m.hg),
                      'old': m.date < '2022-07-01'})
    x['fb'] = pd.cut(x.fo, FB, right=False, labels=False); x['ob'] = pd.cut(x.oo, OB, right=False, labels=False)
    global RAW
    RAW = x
    rows = []
    x2 = x.copy(); x2['ob'] = -1                     # fallback: favourite price only
    for (fb, ob), g in pd.concat([x, x2]).groupby(['fb', 'ob']):
        if g.old.sum() < 100 or (~g.old).sum() < 100:
            continue
        for k, fn in CAND.items():
            v = fn(g.f, g.d)
            rows.append(dict(fb=fb, ob=ob, pick=k, p=min(v[g.old].mean(), v[~g.old].mean()), n=len(g)))
    return pd.DataFrame(rows)


def games(day):
    y, m, d = day.split('-')
    page = X._get(f'/football/next/?year={y}&month={int(m)}&day={int(d)}')
    out = []
    for tok in re.finditer(r'data-ts="(\d+)"[^>]*>(.*?)(?=data-ts="|$)', page, re.S):
        ts, body = int(tok.group(1)), tok.group(2)
        link = re.search(r'href="(/football/[^"]+/[A-Za-z0-9]{8}/)"', body)
        teams = re.findall(r'table-main__truncate ">([^<]+)</p>', body)
        odds = re.findall(r'data-odd="([\d.]+)"', body)[:3]
        if len(teams) >= 2 and len(odds) == 3 and link:
            ko = datetime.fromtimestamp(ts, timezone.utc)
            out.append(dict(mid=link.group(1).strip('/').split('/')[-1], ko=ko, league='/'.join(link.group(1).split('/')[2:4]), home=H.unescape(teams[0].strip()), away=H.unescape(teams[1].strip()),
                            o1=float(odds[0]), o2=float(odds[2])))
    return out


HT_LEAGUES = {('iran', 'persian-gulf-pro-league'): 'Iran', ('egypt', 'premier-league'): 'Egypt', ('algeria', 'ligue-1'): 'Algeria',
              ('iraq', 'stars-league'): 'Iraq', ('kuwait', 'premier-league'): 'Kuwait'}   # half-time unders that passed (Bayo 20 Nov)


def ht_rates():
    """League -> (pick, worse-era rate) for 1st half U2.5 / 2nd half U2.5 from data_ht (FotMob)."""
    p = os.path.join(HERE, 'data_ht', 'ht_scores.csv')
    if not os.path.exists(p):
        return {}
    d = pd.read_csv(p).drop_duplicates('match_id'); d['h1'] = d.ht_h + d.ht_a; d['h2'] = d.ft_h + d.ft_a - d.h1
    d['new'] = d.season == d.season.max(); out = {}
    for lg, g in d.groupby('league'):
        best = []
        for name, v in (('1st half: 2 goals or fewer (1st half Under 2.5)', g.h1 <= 2), ('2nd half: 2 goals or fewer (2nd half Under 2.5)', g.h2 <= 2)):
            best.append((min(v[~g.new].mean(), v[g.new].mean() if g.new.sum() >= 40 else 1), name))
        out[lg] = max(best)
    return out


RAW = None
LOG = []


def combo(fb, ob, picks):
    """Bet Builder: 2-3 picks from one game whose JOINT hit rate (worse era) is 85%+; pick the one closest to 87% (pays most)."""
    import itertools
    g = RAW[(RAW.fb == fb) & (RAW.ob == ob)] if ob >= 0 else RAW[RAW.fb == fb]
    if g.old.sum() < 100 or (~g.old).sum() < 100:
        g = RAW[RAW.fb == fb]
    V = {k: CAND[k](g.f, g.d) for k in picks}
    best = None
    for n in (2, 3):
        for c in itertools.combinations(V, n):
            m = V[c[0]]
            for k in c[1:]:
                m = m & V[k]
            p = min(m[g.old].mean(), m[~g.old].mean())
            if p >= .87 and (best is None or p < best[0]):
                best = (p, c)
    return best


def verdict(p):
    return '🟣' if p >= .93 else '🟢' if p >= .85 else '🟡' if p >= .75 else None


def main(day, send=False):
    import bisect
    H = history(); HT = ht_rates()
    seen, g = set(), []
    for r in sorted(games(day), key=lambda r: r['ko']):
        if (r['home'], r['away']) not in seen:
            seen.add((r['home'], r['away'])); g.append(r)
    blocks, play = [], 0
    global LOG
    LOG = []
    for r in g:
        fo = min(r['o1'], r['o2']); f, dg = (r['home'], r['away']) if r['o1'] <= r['o2'] else (r['away'], r['home'])
        OU = X.lines(r['mid'], 'ou'); ou = OU.get(2.5)
        oo = ou[0] if ou else None
        price = {'5 goals or fewer in the match': (OU.get(5.5) or (0, 0))[1], '4 goals or fewer in the match': (OU.get(4.5) or (0, 0))[1],
                 '3 goals or fewer in the match': (OU.get(3.5) or (0, 0))[1], 'At least 2 goals in the match': (OU.get(1.5) or (0, 0))[0]}
        side = 'home' if r['o1'] <= r['o2'] else 'away'
        head = f"⏰ {(r['ko'] + WAT).strftime('%H:%M')} {r['home']} v {r['away']}  [{r['league'].split('/')[0]}]"
        info = f"\n Favourite: {f} @{fo:.2f} ({side})" + (f" · Over 2.5 @{oo:.2f}" if oo else '')
        fb = bisect.bisect_right(FB, fo) - 1; ob = bisect.bisect_right(OB, oo) - 1 if oo else -9
        c = H[(H.fb == fb) & (H.ob == ob)].sort_values('p', ascending=False)
        if c.empty:
            c = H[(H.fb == fb) & (H.ob == -1)].sort_values('p', ascending=False)
        lg = HT_LEAGUES.get(tuple(r['league'].split('/')[:2]))
        single = c[(c.p >= .85) & (c.p <= .965)]
        if lg in HT and HT[lg][0] >= .85:                  # league-tested half-time under
            p, k = HT[lg]; k = k + ' ⏱️'
        elif not single.empty:
            k, p = single.pick.iloc[0], single.p.iloc[0]
        else:
            k = None
        strong = [x for x in c[c.p >= .90].pick if x != k]
        b = combo(fb, ob, strong) if len(strong) >= 2 else None
        line = head + info
        if k:
            play += 1
            line += f"\n 🟡 RESEARCH: {k.format(f=f, d=dg)}  ({p:.0%}) · fair price {1 / p + 0.005:.2f}"
            LOG.append(dict(date=day, ko_utc=r['ko'].strftime('%Y-%m-%d %H:%M'), league=r['league'], home=r['home'], away=r['away'],
                            fav=side, fav_odds=fo, o25=oo or '', key=k.replace(' ⏱️', ''), pick=k.format(f=f, d=dg), p=round(p, 3), result='', score=''))
        else:
            line += "\n ⛔ no research pick"
        blocks.append(line)
        time.sleep(0.5)
    top = (f"📋 {day}: ONE VERDICT PER GAME (Nigeria time)\n{play} games to PLAY · {len(blocks) - play} NO BET\n"
           "🟡 RESEARCH list (history only: no model, no news). NOT 🟢. Logged and settled daily to build the record.\n"
           "🟢 PLAYS come only from the MOOD CHECK (bot + model 85%+, news, line-ups).\n"
           "% = how often it happened in past games with the SAME favourite price AND goals price.\n"
           "One game = one outcome.\n")
    pp = os.path.join(HERE, 'paper', 'research_picks.csv')
    old = pd.read_csv(pp) if os.path.exists(pp) else pd.DataFrame()
    if len(old):
        old = old[old.date != day]
    pd.concat([old, pd.DataFrame(LOG)]).to_csv(pp, index=False)
    open(os.path.join(HERE, 'reports', f'{day}-list.md'), 'w').write(top + '\n```\n' + '\n\n'.join(blocks) + '\n```\n')
    print(len(blocks), 'games,', play, 'research picks logged')
    if send:
        msgs, cur = [], top
        for blk in blocks:
            if len(cur) + len(blk) > 3600:
                msgs.append(cur); cur = ''
            cur += '\n' + blk + '\n'
        msgs.append(cur)
        for i, m in enumerate(msgs, 1):
            subprocess.run(['python3', 'scripts/telegram.py', f'({i}/{len(msgs)})\n' + m], check=True, capture_output=True, cwd='/home/user/my-new-trade')
            time.sleep(1)
        print('sent', len(msgs))
    return blocks


if __name__ == '__main__':
    main(sys.argv[1], '--send' in sys.argv)
