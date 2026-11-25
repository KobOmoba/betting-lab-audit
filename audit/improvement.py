"""New council (after the 25 Nov changes) v the rollback version, side by side (IMPROVEMENT_PREREG.md). Paper only.
Bayo 25 Nov: "if i don't see any improvement them am rolling back everything we did today. A complete rollback."
Usage: python3 audit/improvement.py -> audit/IMPROVEMENT.md
"""
import os, random, statistics as st, sys
from datetime import datetime, timezone
AUD = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AUD)
import chain as CH
START, VERDICT = '2026-11-26', '2026-12-16'


def side(tag, cup=None):
    import json, re
    lp = os.path.join(AUD, f'council{tag}_leagues.json'); lm = json.load(open(lp)) if os.path.exists(lp) else {}
    C = re.compile(r'champions-league|europa|conference-league|libertadores|sudamericana|cup|copa-(?!de-primera)|coupe|pokal|coppa|afc|caf|concacaf|club-world', re.I)
    E = [e for e in CH.read(os.path.join(AUD, f'council{tag}_ledger.jsonl')) if e['status'] != 'bid' and e['day'] >= START
         and (cup is None or (e['hash'] in lm and bool(C.search(lm[e['hash']] or '')) == cup))]
    R = {r['entry']: r for r in CH.read(os.path.join(AUD, f'council{tag}_results.jsonl'))}
    s = [(e, R[e['hash']]['outcome'] == 'W') for e in E if e['hash'] in R and e['sportybet']]
    prof = [(e['sportybet'] if w else 0) - 1 for e, w in s]
    g = [(e, w) for e, w in s if e['status'] == 'chosen_green']
    said = [min(x for x in (e['ours'], e['market_chance']) if x is not None) for e, _ in g if e['ours'] is not None]
    return dict(sent=len(E), settled=len(s), won=sum(w for _, w in s), profit=sum(prof), per=st.mean(prof) if prof else None,
                g=len(g), gwon=sum(w for _, w in g), gsaid=st.mean(said) if said else None, days=len({e['day'] for e in E}))


def main():
    N, O = side(''), side('_old')
    f = lambda d: (f"{d['sent']} sent · {d['settled']} settled · won {d['won']} · **paper profit {d['profit']:+.2f} units**"
                   + (f" ({d['per']:+.1%} per leg)" if d['per'] is not None else '')
                   + (f" · 🟢 said {d['gsaid']:.0%}, won {d['gwon']}/{d['g']}" if d['g'] and d['gsaid'] else ''))
    today = datetime.now(timezone.utc).strftime('%Y-%m-%d')
    L = ['# Improvement test: new council v rollback version', '',
         f'_Updated {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC · legs sent from {START} · verdict on {VERDICT} · rules: IMPROVEMENT_PREREG.md · '
         'paper stake 1 per leg at the SportyBet price frozen before kick-off._', '',
         f'- **New (after 25 Nov changes):** {f(N)}', f'- **Rollback version (aios ca47296):** {f(O)}', '',
         '_Split asked by the betting chat (cup legs rest on the market alone):_',
         f'- New, league games: {f(side("", False))}', f'- New, cup games: {f(side("", True))}',
         f'- Rollback, league games: {f(side("_old", False))}', f'- Rollback, cup games: {f(side("_old", True))}', '']
    if today < VERDICT:
        L.append(f'_No verdict before {VERDICT}. Progress only._')
    else:
        ok_profit = N['profit'] >= O['profit']
        ok_safe = not (N['g'] and N['gsaid']) or N['gwon'] / N['g'] >= N['gsaid'] - .04
        L.append('## VERDICT: ' + ('✅ IMPROVEMENT: keep the changes' if ok_profit and ok_safe else '❌ NO IMPROVEMENT: roll back to aios ca47296'))
        L.append(f'- profit new {N["profit"]:+.2f} v rollback {O["profit"]:+.2f} · 🟢 safety ' + ('held' if ok_safe else 'FAILED'))
    open(os.path.join(AUD, 'IMPROVEMENT.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


if __name__ == '__main__':
    main()
