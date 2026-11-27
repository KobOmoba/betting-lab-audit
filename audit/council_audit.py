"""Council audit (Bayo 25 Nov: "add a separate council audit to the audit copy and always Update"). Paper research only.

The original bot's MARKET COUNCIL (council.py: 24 market bots, value at SportyBet's real price, checked against the market) is the
list Bayo receives. This audits it AS IT IS TODAY: audit/live/ is a read-only mirror of the original's live code, refreshed every
run (audit/sync_council.sh), Telegram locked. Each frozen bid records the council version that made it.

  freeze <day> [--tonight] : run the mirrored council (never sends), freeze EVERY bid before kick-off into
                             audit/council_ledger.jsonl (hash-chained): chosen 🟢, chosen 💎, and every other bid (the shadow)
  close [--until-utc HH:MM]: stay on; ~20 min before kick-off read SportyBet's price again for the chosen legs (closing line)
  settle                   : FotMob final scores -> audit/council_results.jsonl (chained); the ledger is never edited
  report                   : audit/COUNCIL_AUDIT.md — hit rate v what was said, calibration of OUR number v the MARKET's number,
                             realised return at SportyBet's price (the money test for a price-taker), CLV, by council version
Usage (from the repo root): python3 audit/council_audit.py freeze 2026-11-26 | close | settle | report | verify
"""
import csv, json, os, random, re, statistics as st, sys, time
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUD = os.path.join(ROOT, 'audit')
VARIANT = os.environ.get('COUNCIL_VARIANT', '')          # 'old' = the rollback version (aios ca47296), run side by side (IMPROVEMENT_PREREG.md)
LIVE = os.path.join(AUD, {'old': 'live_old', 'own': 'own'}.get(VARIANT, 'live'))   # 'own' = the replica's own council (picks + its own Telegram bot)
TAG = {'old': '_old', 'own': '_own'}.get(VARIANT, '')
sys.path.insert(0, AUD)
import chain as CH
LEDGER, PRICES, RESULTS = (os.path.join(AUD, f) for f in (f'council{TAG}_ledger.jsonl', f'council{TAG}_prices.jsonl', f'council{TAG}_results.jsonl'))
LF = ('seq', 'frozen_utc', 'day', 'ko', 'home', 'away', 'market', 'status', 'ours', 'market_chance', 'sportybet', 'value',
      'sid', 'sb_home', 'sb_away', 'version', 'prev')
PF = ('seq', 'taken_utc', 'entry', 'ko', 'market', 'odds', 'prev')
RF = ('seq', 'settled_utc', 'entry', 'fotmob_id', 'score', 'outcome', 'prev')
CLOSE_BEFORE = timedelta(minutes=20)


def now():
    return datetime.now(timezone.utc)


def live_import():
    if LIVE not in sys.path:
        sys.path.insert(0, LIVE)
    os.chdir(LIVE)
    import council as CO
    return CO


def version():
    p = os.path.join(LIVE, 'VERSION')
    return open(p).read().split()[0] if os.path.exists(p) else 'unknown'


def freeze(day, tonight=False):
    CO = live_import()
    import daily_list as DL
    try:
        import nigeria_books as NB
    except ImportError:                      # the rollback version has no bookmaker step
        NB = None
    got = {}
    orig = NB.annotate if NB else None

    bc = os.path.join(LIVE, 'paper', 'books_compare.csv')
    b0 = sum(1 for _ in open(bc)) if os.path.exists(bc) else 0

    def capture(d, legs):                      # the council passes its chosen legs here (🟢 and 💎)
        got['legs'] = list(legs)
        try:
            return orig(d, legs)
        except Exception:
            return 0
        finally:                               # keep the audit's own best-Nigerian-price log (LINESHOP_PREREG.md); live/ is replaced every sync
            if os.path.exists(bc):
                new = list(csv.reader(open(bc)))[max(b0, 1):]
                if new:
                    out = os.path.join(AUD, 'books_compare.csv'); first = not os.path.exists(out)
                    with open(out, 'a', newline='') as f:
                        w = csv.writer(f, lineterminator='\n')
                        if first:
                            w.writerow(['date', 'match', 'market', 'sportybet', 'best_book', 'best_price', 'books', 'read_utc'])
                        w.writerows(new)
    if NB:
        NB.annotate = capture
    if VARIANT == 'old' or not NB:  # the rollback version has no bookmaker step: capture the chosen legs as they are written
        osay = CO.sbsay

        def say(z, w, *a, **k):
            got.setdefault('legs', [])
            if all(x is not z for x in got['legs']):
                got['legs'].append(z)
            return osay(z, w, *a, **k)
        CO.sbsay = say
    mp = os.path.join(LIVE, 'paper', 'council_market.csv' if VARIANT != 'old' else 'council_bids.csv')
    n0 = sum(1 for _ in open(mp)) if os.path.exists(mp) else 0
    CO.main(day, send=(VARIANT == 'own'), tonight=tonight)    # only the replica sends, and only to its OWN bot (own_send.py); mirrors never send
    rows = list(csv.reader(open(mp)))[max(n0, 1):] if os.path.exists(mp) else []
    legs = got.get('legs', [])
    chosen = {(f"{z['home']} v {z['away']}", z['win']['name']): z for z in legs}
    games = {f"{g['home']} v {g['away']}": g for g in DL.games(day)}
    if tonight:
        nxt = (datetime.fromisoformat(day) + timedelta(days=1)).strftime('%Y-%m-%d')
        games.update({f"{g['home']} v {g['away']}": g for g in DL.games(nxt)})
    led = CH.read(LEDGER); have = {(e['day'], e['home'], e['away'], e['market']) for e in led}
    t = now(); recs = []
    for r in rows:
        if VARIANT == 'old':
            r = r[:4] + [''] + r[4:]                    # old log: date, match, market, chance, sportybet, value (no market check)
        d, match, mk, ours, mkc, sb, val = (r + [''] * 7)[:7]
        h, _, a = match.partition(' v ')
        z = chosen.get((match, mk)); g = games.get(match)
        ko = z['ko'] if z else (g['ko'] if g else None)
        if ko is None or ko <= t or (day, h, a, mk) in have:
            continue
        status = {'green': 'chosen_green', 'win': 'chosen_win'}.get(z['win'].get('tier'), 'chosen_value') if z else 'bid'
        recs.append(dict(frozen_utc=t.isoformat(timespec='seconds'), day=day, ko=ko.isoformat(), home=h, away=a, market=mk, status=status,
                         ours=float(ours) if ours else None, market_chance=float(mkc) if mkc else None, sportybet=float(sb) if sb else None,
                         value=float(val) if val else None, sid=(z or {}).get('sid') or '', sb_home=(z or {}).get('sbh') or '',
                         sb_away=(z or {}).get('sba') or '', version=version()))
        have.add((day, h, a, mk))
    n = CH.append(LEDGER, LF, recs)
    save_leagues({(r['day'], r['home'], r['away']): (games.get(f"{r['home']} v {r['away']}") or {}).get('league', '') for r in recs})
    print(f'council freeze: {n} bids frozen ({sum(r["status"] != "bid" for r in recs)} chosen) · council version {version()}')


CUPS = re.compile(r'champions-league|europa|conference-league|libertadores|sudamericana|cup|copa-(?!de-primera)|coupe|pokal|coppa|afc|caf|concacaf|club-world', re.I)
LEAGUES = os.path.join(AUD, f'council{TAG}_leagues.json')   # entry hash -> competition (side file; the chained ledger is unchanged)


def save_leagues(by_game):
    m = json.load(open(LEAGUES)) if os.path.exists(LEAGUES) else {}
    for e in CH.read(LEDGER):
        lg = by_game.get((e['day'], e['home'], e['away']))
        if lg is not None and e['hash'] not in m:
            m[e['hash']] = lg
    json.dump(m, open(LEAGUES, 'w'), indent=0)


def is_cup(h):
    m = json.load(open(LEAGUES)) if os.path.exists(LEAGUES) else {}
    return None if h not in m or not m[h] else bool(CUPS.search(m[h]))


def close(until_utc=None):
    CO = live_import()
    import price_check as PC
    stop = None
    if until_utc:
        hh, mm = map(int, until_utc.split(':')); stop = now().replace(hour=hh, minute=mm, second=0, microsecond=0)
    while True:
        done = {p['entry'] for p in CH.read(PRICES)}
        wait = [e for e in CH.read(LEDGER) if e['status'] != 'bid' and e['sid'] and e['hash'] not in done
                and datetime.fromisoformat(e['ko']) > now() + timedelta(minutes=5)]
        if stop:
            wait = [e for e in wait if datetime.fromisoformat(e['ko']) - CLOSE_BEFORE <= stop]
        if not wait:
            print('DONE: no chosen council leg left to close in this window'); return
        nxt = min(datetime.fromisoformat(e['ko']) for e in wait); due = nxt - CLOSE_BEFORE
        if due > now():
            if stop and due > stop:
                print('DONE: window over'); return
            time.sleep(min((due - now()).total_seconds(), 1800)); continue
        batch = [e for e in wait if datetime.fromisoformat(e['ko']) <= nxt + timedelta(minutes=15)]
        pages = PC.node('pages', *sorted({e['sid'] for e in batch})) or {}
        recs = []
        for e in batch:
            sbk = next((k for n, _, k, _ in CO.bots(e['home'], e['away']) if n == e['market']), None)
            odds = CO.sb_price(pages.get(e['sid'], ''), sbk[0], sbk[1], e['sb_home'] or None, e['sb_away'] or None) if sbk else None
            recs.append(dict(taken_utc=now().isoformat(timespec='seconds'), entry=e['hash'], ko=e['ko'], market=e['market'], odds=odds))
        CH.append(PRICES, PF, recs)
        CH.witness([f'audit/council{TAG}_prices.jsonl'], f'audit: council closing prices {now():%Y-%m-%d %H:%M} UTC')
        try:                                   # capturability
            if VARIANT == 'old':
                raise ImportError('rollback version: no bookmaker log')   # every NG book again ~20 min before kick-off
            import sporelo as SP
            SP.read(batch, 'close')
        except Exception as x:
            print('sporelo close failed:', x, flush=True)
        print(f'council close: {len(recs)} legs read at {now():%H:%M} UTC', flush=True)


def settle():
    CO = live_import()
    import settle_mood as S
    done = {r['entry'] for r in CH.read(RESULTS)}
    cut = now() - timedelta(hours=2, minutes=30)
    todo = [e for e in CH.read(LEDGER) if e['hash'] not in done and datetime.fromisoformat(e['ko']) < cut]
    games, recs = {}, []
    for e in todo:
        k = (e['day'], e['home'], e['away'])
        if k not in games:
            try:
                m = S.find_match(e['ko'][:10], e['home'], e['away']); games[k] = (m, S.details(m['id']) if m else None)
            except Exception:
                games[k] = (None, None)
        m, res = games[k]
        if not (m and res):
            continue
        h, a, _ = res
        f = next((fn for n, fn, _, _ in CO.bots(e['home'], e['away']) if n == e['market']), None)
        if f is None:
            continue
        recs.append(dict(settled_utc=now().isoformat(timespec='seconds'), entry=e['hash'], fotmob_id=str(m['id']), score=f'{h}-{a}',
                         outcome='W' if f(h, a) else 'L'))
    n = CH.append(RESULTS, RF, recs)
    print(f'council settle: {n} bids settled')


def wilson(w, n, z=1.96):
    if not n:
        return float('nan'), float('nan')
    p = w / n; d = 1 + z * z / n; c = p + z * z / (2 * n); s = z * (p * (1 - p) / n + z * z / (4 * n * n)) ** .5
    return (c - s) / d, (c + s) / d


def report():
    R = {r['entry']: r for r in CH.read(RESULTS)}
    import clv as CV
    seen = CV.witnessed(f'audit/council{TAG}_prices.jsonl')        # only closing prices GitHub holds from before kick-off
    P = {p['entry']: p['odds'] for p in CH.read(PRICES) if p['odds'] and seen.get(p['hash'], False)}
    E = CH.read(LEDGER)
    pct = lambda x: '–' if x != x else f'{x:.0%}'

    def boot(xs):
        if len(xs) < 2:
            return ''
        random.seed(5); b = sorted(st.mean(random.choices(xs, k=len(xs))) for _ in range(2000))
        return f' (95% range {b[50]:+.1%} to {b[1949]:+.1%})'

    def bri(xs):
        if not xs:
            return '–'
        if len(xs) < 2:
            return f'{st.mean(xs):+.4f}'
        random.seed(5); b = sorted(st.mean(random.choices(xs, k=len(xs))) for _ in range(2000))
        return f'{st.mean(xs):+.4f} ({b[50]:+.4f} to {b[1949]:+.4f})'

    def line(name, es):
        s = [e for e in es if e['hash'] in R]
        if not s:
            return f'- **{name}:** {len(es)} frozen, none settled yet'
        won = [R[e['hash']]['outcome'] == 'W' for e in s]; w = sum(won); lo, hi = wilson(w, len(s))
        said = [min(x for x in (e['ours'], e['market_chance']) if x is not None) for e in s if e['ours'] is not None]
        mk = [e['market_chance'] for e in s if e['market_chance'] is not None]
        ret = [(e['sportybet'] if o else 0) - 1 for e, o in zip(s, won) if e['sportybet']]
        money = f' · return at SportyBet price {st.mean(ret):+.1%}{boot(ret)}' if ret else ''
        return (f'- **{name}:** {len(s)} settled of {len(es)} · said {pct(st.mean(said)) if said else "–"} · market said {pct(st.mean(mk)) if mk else "–"} · '
                f'won {pct(w / len(s))} (Wilson 95% {pct(lo)}–{pct(hi)}){money}')

    g = [e for e in E if e['status'] == 'chosen_green']; v = [e for e in E if e['status'] == 'chosen_value']; b = [e for e in E if e['status'] == 'bid']
    clv = [e['sportybet'] / P[e['hash']] - 1 for e in E if e['status'] != 'bid' and e['hash'] in P and e['sportybet']]
    L = ['# Council audit (the list Bayo receives)' + (' · ROLLBACK VERSION (aios ca47296), run side by side' if VARIANT == 'old' else ''), '',
         f'_Updated {now():%Y-%m-%d %H:%M} UTC · mirror of the original bot\'s live council, refreshed every run · Telegram locked._', '',
         line('🟢 chosen legs', g), line('   🟢 with a market check', [e for e in g if e['market_chance'] is not None]),
         line('   🟢 WITHOUT a market check (our number only)', [e for e in g if e['market_chance'] is None]),
         line('💎 chosen value legs', v), line('🏆 chosen WIN VALUE legs', [e for e in E if e['status'] == 'chosen_win']),
         line('   chosen legs in LEAGUE games', [e for e in E if e['status'] != 'bid' and is_cup(e['hash']) is False]),
         line('   chosen legs in CUP games (market only, no independent witness)', [e for e in E if e['status'] != 'bid' and is_cup(e['hash'])]), line('every other bid (shadow)', b), '',
         f'- **CLV, chosen legs** (SportyBet price when frozen ÷ price ~20 min before kick-off − 1): '
         + (f'{len(clv)} legs, average {st.mean(clv):+.2%}{boot(clv)}' if clv else 'none yet'), '',
         '## By council version', '']
    for ver in sorted({e['version'] for e in E}):
        L.append(line(f'version {ver}', [e for e in E if e['version'] == ver and e['status'] != 'bid']))
    try:
        if VARIANT in ('old', 'own'):
            raise ImportError
        import sporelo as SP
        L += ['', '## Every Nigerian bookmaker (Sporelo backup; LINESHOP_PREREG.md)', ''] + SP.report()
    except Exception:
        pass
    L += ['', '## Per council member (each market bot, every settled bid; rules: COUNCIL_MEMBERS_PREREG.md)', '',
          '| Market bot | Settled bids | We said | Market said | Won | Brier ours − market (95%) | Return at SportyBet price (95%) |',
          '|---|---|---|---|---|---|---|']
    for mk in sorted({e['market'] for e in E}):
        s = [e for e in E if e['market'] == mk and e['hash'] in R]
        if not s:
            continue
        won = [R[e['hash']]['outcome'] == 'W' for e in s]
        pr = [(e['ours'], e['market_chance'], o) for e, o in zip(s, won) if e['ours'] is not None and e['market_chance'] is not None]
        bd = [(a - o) ** 2 - (b - o) ** 2 for a, b, o in pr]
        ret = [(e['sportybet'] if o else 0) - 1 for e, o in zip(s, won) if e['sportybet']]
        ours = [e['ours'] for e in s if e['ours'] is not None]
        L.append(f"| {mk} | {len(s)} | {pct(st.mean(ours)) if ours else '–'} | {pct(st.mean([b for _, b, _ in pr])) if pr else '–'} | "
                 f"{pct(sum(won) / len(s))} | {bri(bd)} | "
                 f"{(f'{st.mean(ret):+.1%}' + boot(ret)) if ret else '–'} |")
    L += ['', '_Brier ours − market below 0 = our number beat the market\'s for that bot. Small samples mean nothing._']
    L += ['', '_Return at SportyBet price = paper stake 1 on every leg at the price frozen before kick-off. This is the money test for a '
          'price-taker: the hit rate alone says nothing about profit. Small samples mean nothing; see COUNCIL_PREREG.md._']
    open(os.path.join(AUD, f'COUNCIL_AUDIT{TAG.upper()}.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[:8]))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'freeze':
        freeze(sys.argv[2], '--tonight' in sys.argv)
    elif cmd == 'close':
        close(sys.argv[sys.argv.index('--until-utc') + 1] if '--until-utc' in sys.argv else None)
    elif cmd == 'settle':
        settle()
    elif cmd == 'report':
        report()
    elif cmd == 'verify':
        out = [(f, CH.verify(p, fl)) for f, p, fl in (('ledger', LEDGER, LF), ('prices', PRICES, PF), ('results', RESULTS, RF))]
        for f, (ok, msg) in out:
            print(('OK ' if ok else 'BROKEN ') + f + ': ' + msg)
        sys.exit(0 if all(ok for _, (ok, _) in out) else 1)
    else:
        print(__doc__)
