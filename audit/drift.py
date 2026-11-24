"""Drift alarm (auditor step 6): replace the fixed "last 30 picks 8 points off" rule with a sequential test.

Bernoulli CUSUM (Steiner et al. 2000, the risk-adjusted CUSUM used in hospital and factory monitoring):
  each settled pick adds  w = y·ln(R) − ln(1 − p + R·p)   (p = the chance we said, y = 1 if it won)
  S = max(0, S + w); ALARM when S ≥ h, then S restarts at 0.
  R < 1 is the slump we want to catch: R = 0.5 means "the odds of winning have halved" (a 90% pick really ~82%).
  Each pick counts by how sure we were: losing a 95% pick is stronger evidence than losing an 85% pick.
  h is set by simulation on our own mix of chances so a CALIBRATED system raises a false alarm only once per ~3,000 picks.

Tests (on the step-5 walk-forward history, then live):
  - false alarms: how often each alarm rings on 10 seasons of history,
  - does an alarm mean anything: the hit-rate gap in the 300 picks AFTER each alarm,
  - power: a real slump (every pick's odds halved) is inserted into calibrated picks; picks until each alarm rings.
Usage: python3 audit/drift.py   -> audit/DRIFT.md   (live part runs on every audit run: python3 audit/drift.py live)
"""
import os, sys
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
R, ARL0 = 0.5, 3000
OUT = os.path.join(ROOT, 'audit', 'DRIFT.md')


def cusum(p, y, h, r=R):
    p = np.clip(np.asarray(p, float), 1e-4, 1 - 1e-4); y = np.asarray(y, float)
    w = y * np.log(r) - np.log(1 - p + r * p)
    S, alarms, path = 0.0, [], np.empty(len(p))
    for i, x in enumerate(w):
        S = max(0.0, S + x); path[i] = S
        if S >= h:
            alarms.append(i); S = 0.0
    return alarms, path


def old_rule(p, y, days, n=30, gap=0.08):
    """Original rule, checked once per day: the last 30 picks won 8+ points less (or more) than we said."""
    p, y, days = np.asarray(p, float), np.asarray(y, float), np.asarray(days)
    ends = np.r_[np.nonzero(days[1:] != days[:-1])[0], len(days) - 1]
    out, last = [], -10 ** 9
    for e in ends:
        if e + 1 >= n and e - last >= n:                       # count each 30-pick stretch once
            d = y[e + 1 - n:e + 1].mean() - p[e + 1 - n:e + 1].mean()
            if abs(d) > gap:
                out.append(e); last = e
    return out


def calibrate_h(p, reps=40, seed=3):
    """Smallest h whose false-alarm rate on CALIBRATED picks (wins drawn with the stated chance) is <= 1 per ARL0 picks."""
    rng = np.random.default_rng(seed); p = np.asarray(p, float)
    draws = []
    for _ in range(reps):
        q = rng.choice(p, 20000); draws.append((q, (rng.random(20000) < q).astype(float)))
    for h in np.arange(1.0, 12.01, 0.25):
        n_alarm = sum(len(cusum(q, yy, h)[0]) for q, yy in draws)
        if n_alarm / (reps * 20000) <= 1 / ARL0:
            return float(h)
    return 12.0


def power(p, h, reps=200, seed=5):
    """A real slump starts at pick 0 (every pick's odds halved). Picks until each alarm rings (median)."""
    rng = np.random.default_rng(seed); p = np.asarray(p, float); c, o = [], []
    for _ in range(reps):
        q = rng.choice(p, 3000); qs = R * q / (1 - q + R * q)              # same picks, odds halved
        y = (rng.random(3000) < qs).astype(float)
        a = cusum(q, y, h)[0]; c.append(a[0] if a else 3000)
        days = np.arange(3000) // 15                                         # ~15 picks a day
        b = old_rule(q, y, days); o.append(b[0] if b else 3000)
    return int(np.median(c)), int(np.median(o)), float(np.mean(qs)), float(np.mean(q))


def after(p, y, idx, k=300):
    """Hit-rate gap (won − said) in the k picks after each alarm."""
    g = [y[i + 1:i + 1 + k].mean() - p[i + 1:i + 1 + k].mean() for i in idx if i + k < len(p)]
    return (float(np.mean(g)), len(g)) if g else (float('nan'), 0)


def history():
    import walkforward as WF
    m = WF.load(); D = m.join(WF.bot(m)).join(WF.model(m)); D = D[D.date >= '2017-07-01']
    C = WF.candidates(D, WF.wf_bands(m)); C = C.join(D[['date', 'time']], on='g'); C['season'] = WF.season_of(C.date)
    P = WF.apply_rule(C).sort_values(['date', 'time', 'g']).reset_index(drop=True)
    return P


def main():
    P = history()
    L = ['# Drift alarm (auditor step 6): risk-adjusted CUSUM v the old 8-point rule', '',
         f'_Built {pd.Timestamp.utcnow():%Y-%m-%d %H:%M} UTC on the step-5 walk-forward picks ({len(P):,}, Jul 2017 – {P.date.max():%b %Y})._', '',
         f'CUSUM watches for a slump where the odds of winning halve (R = {R}: a 90% pick really ~82%). '
         f'The alarm level h is set by simulation so a calibrated system rings falsely about once per {ARL0:,} picks.', '',
         '| Picks watched | h | CUSUM alarms | per 1,000 picks | gap in next 300 after alarm | Old rule alarms | per 1,000 | gap after |',
         '|---|---|---|---|---|---|---|---|']
    groups = [('all 🟢 picks', P), ('underdog +3', P[P.kind == 'hcp']), ('team to score', P[P.kind.isin(['hsc', 'asc'])]),
              ('Over 1.5', P[P.kind == 'o15'])]
    res = {}
    for name, g in groups:
        if len(g) < 300:
            continue
        p, y = g.said.values, g.won.values.astype(float); days = g.date.values
        h = calibrate_h(p); a, _ = cusum(p, y, h); o = old_rule(p, y, days)
        ga, na = after(p, y, a); go, no = after(p, y, o)
        res[name] = (p, h)
        L.append(f'| {name} ({len(g):,}) | {h:.2f} | {len(a)} | {1000 * len(a) / len(g):.2f} | {ga:+.1%} ({na}) | {len(o)} | '
                 f'{1000 * len(o) / len(g):.2f} | {go:+.1%} ({no}) |')
    L += ['', '**Power test:** a real slump is started on purpose (same picks, odds of winning halved). Median picks until the alarm rings:', '',
          '| Picks | Real hit rate during the slump | CUSUM rings after | Old rule rings after |', '|---|---|---|---|']
    for name, (p, h) in res.items():
        c, o, qs, q = power(p, h)
        L.append(f'| {name} | {qs:.0%} instead of {q:.0%} | {c} picks | {o} picks |')
    L += ['', '## How to read this',
          '- **Fewer alarms on history = fewer false scares** (the rule never changed across these seasons, so most alarms there are noise).',
          '- **Gap after alarm near 0** = the alarm was noise: the next 300 picks were fine.',
          '- **Power**: how fast a REAL slump is caught. The CUSUM should catch it fast while ringing far less on noise.',
          '- Live: `python3 audit/drift.py live` runs the CUSUM on the live 🟢 picks and the frozen ledger every audit run.']
    open(OUT, 'w').write('\n'.join(L) + '\n')
    json_h = {k: v[1] for k, v in res.items()}
    pd.Series(json_h).to_json(os.path.join(ROOT, 'audit', 'drift_h.json'))
    print('\n'.join(L))


def live():
    """Run the CUSUM on the live samples (calibrate.py): sent 🟢 picks and settled frozen chosen picks."""
    import json, calibrate as CB
    hp = os.path.join(ROOT, 'audit', 'drift_h.json')
    h = json.load(open(hp)).get('all 🟢 picks', 4.0) if os.path.exists(hp) else 4.0
    lines = [f'## Live CUSUM (h = {h:.2f}), {pd.Timestamp.utcnow():%Y-%m-%d %H:%M} UTC']
    for name, rows in (('live sent 🟢 picks', CB.live_sample()), ('frozen ledger, chosen', [r for r in CB.ledger_sample() if r['status'] == 'chosen'])):
        if not rows:
            lines.append(f'- {name}: no settled picks yet'); continue
        rows = sorted(rows, key=lambda r: r['day'])
        p = [min(r['bot'], r['model']) for r in rows]; y = [r['won'] for r in rows]
        a, path = cusum(p, y, h)
        lines.append(f'- {name}: {len(rows)} picks · CUSUM now {path[-1]:.2f} of {h:.2f} · '
                     + (f'**ALARM** at pick {a[-1] + 1} ({rows[a[-1]]["day"]})' if a else 'no alarm'))
    t = open(OUT).read() if os.path.exists(OUT) else ''
    t = t.split('\n## Live CUSUM')[0].rstrip() + '\n\n' + '\n'.join(lines) + '\n'
    open(OUT, 'w').write(t); print('\n'.join(lines))


if __name__ == '__main__':
    live() if 'live' in sys.argv else main()
