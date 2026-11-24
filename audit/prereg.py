"""Pre-registered test checker (auditor step 8). Rules: PREREGISTRATION.md (do not edit it; edits void the test).
Before 500 settled picks: progress only, no verdicts. At 500: the final verdict for H1–H6, written once.
Usage: python3 audit/prereg.py   -> audit/PREREG_STATUS.md
"""
import glob, hashlib, os, random, statistics as st, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chain as CH, ledger as LG, calibrate as CB, clv as CV, drift as DR
START, N, ENGINE = '2026-11-25', 500, '29f51ac837401c1f3bee98e717986e57446506b185bcec18e06d1a56e271da1e'
OUT = os.path.join(ROOT, 'audit', 'PREREG_STATUS.md')
FINAL = os.path.join(ROOT, 'audit', 'PREREG_RESULT.md')


def engine_hash():
    h = hashlib.sha256()
    for f in sorted(glob.glob(os.path.join(ROOT, '*.py'))):
        h.update(os.path.basename(f).encode()); h.update(open(f, 'rb').read())
    return h.hexdigest()


def boot(xs, reps=2000):
    random.seed(13); b = sorted(st.mean(random.choices(xs, k=len(xs))) for _ in range(reps))
    return b[int(.025 * reps)], b[int(.975 * reps)]


def main():
    now = datetime.now(timezone.utc)
    R = {r['entry']: r for r in CH.read(CB.RESULTS) if r['outcome'] in ('W', 'L')}
    E = [e for e in LG.read() if e['day'] >= START]
    chosen = [e for e in E if e['status'] == 'chosen' and e['hash'] in R][:N]
    same = engine_hash() == ENGINE
    if os.path.exists(FINAL):
        print('final verdict already written: audit/PREREG_RESULT.md'); return
    L = ['# Pre-registered test: status', '', f'_Checked {now:%Y-%m-%d %H:%M} UTC. Rules: PREREGISTRATION.md._', '',
         f'- Settled 🟢 picks in the sample: **{len(chosen)} of {N}**',
         f'- Engine fingerprint: {"unchanged ✅" if same else "**CHANGED — test VOID, re-register**"}',
         '- No verdicts before 500 (pre-registered rule).']
    if len(chosen) < N or not same:
        open(OUT, 'w').write('\n'.join(L) + '\n'); print('\n'.join(L)); return
    # ---- final verdict, once
    said = [min(e['bot'], e['model']) for e in chosen]; won = [R[e['hash']]['outcome'] == 'W' for e in chosen]
    hit, avg = st.mean(won), st.mean(said)
    last = chosen[-1]['day']
    near = [e for e in E if e['day'] <= last and e['status'] not in CV.TRACK and min(e['bot'], e['model']) >= .80 and e['hash'] in R]
    nh = st.mean(R[e['hash']]['outcome'] == 'W' for e in near) if near else float('nan')
    P = CH.read(CV.PRICES); fl = {p['entry']: p['odds'] for p in P if p['phase'] == 'flag' and p['odds']}
    cl = {p['entry']: p['odds'] for p in P if p['phase'] == 'close' and p['odds']}
    clv = [fl[e['hash']] / cl[e['hash']] - 1 for e in chosen if e['hash'] in fl and e['hash'] in cl]
    o15 = [(min(e['bot'], e['model']), R[e['hash']]['outcome'] == 'W') for e in chosen if e['kind'] == 'o15']
    alarms, _ = DR.cusum(said, [float(w) for w in won], 4.25)
    res = []
    res.append(('H1 calibrated (±4 points)', abs(hit - avg) <= .04, f'said {avg:.1%}, won {hit:.1%}'))
    res.append(('H2 hit rate ≥ 87%', hit >= .87, f'won {hit:.1%}'))
    if len(clv) >= 30:
        lo, hi = boot(clv); res.append(('H3 no edge over the price (CLV range includes 0)', lo <= 0 <= hi, f'{len(clv)} priced, average {st.mean(clv):+.2%}, range {lo:+.2%} to {hi:+.2%}'))
    else:
        res.append(('H3 no edge over the price', None, f'only {len(clv)} picks with both prices: not testable'))
    res.append(('H4 chosen beat near-misses by 2+ points', (hit - nh) >= .02 if near else None, f'chosen {hit:.1%} v near-misses {nh:.1%} ({len(near)})'))
    if len(o15) >= 30:
        res.append(('H5 Over 1.5 over-confident', st.mean(w for _, w in o15) < st.mean(s for s, _ in o15), f'{len(o15)} picks, said {st.mean(s for s, _ in o15):.1%}, won {st.mean(w for _, w in o15):.1%}'))
    else:
        res.append(('H5 Over 1.5 over-confident', None, f'only {len(o15)} Over 1.5 picks: not testable'))
    res.append(('H6 no CUSUM alarm', not alarms, f'{len(alarms)} alarm(s)'))
    F = ['# Pre-registered test: FINAL VERDICT', '', f'_Written {now:%Y-%m-%d %H:%M} UTC on the first {N} settled 🟢 picks from {START} to {last}. '
         'Rules: PREREGISTRATION.md. This file is written once and never edited._', '', '| Prediction | Result | Numbers |', '|---|---|---|']
    F += [f'| {n} | {"✅ PASS" if ok else ("❌ FAIL" if ok is False else "– not testable")} | {txt} |' for n, ok, txt in res]
    open(FINAL, 'w').write('\n'.join(F) + '\n'); open(OUT, 'w').write('\n'.join(L + ['', '**Final verdict written: audit/PREREG_RESULT.md**']) + '\n')
    print('\n'.join(F))


if __name__ == '__main__':
    main()
