"""Phase 3 (Levels 4-6): daily model run, odds log, drift alert, and match briefings for the agents. Paper money only.
Usage: python3 daily_model.py            -> paper/model_<date>.csv, reports/<date>-briefings.md, prints drift status
Steps:
 1. Level 4 (MLOps): refit the Dixon-Coles model (model.py) for every league with fixtures today/tomorrow
    and save its probabilities, so every pick starts from a calibrated base number.
 2. Odds log: best prices from odds_feed (cache, no extra credits if already fetched) -> paper/odds_log.csv,
    so future backtests have real odds (lesson 16).
 3. Value: model x odds for O1.5/O2.5/U2.5 where a price exists (value only if > 1.05).
 4. Drift monitor: last 30 settled bot goals picks, actual hit v the model's own average. Alert if > 8 points apart.
 5. Level 5-6: one briefing per match = model numbers + odds + retrieved memory (memory.py) -> the 7 agents start from it."""
import json, csv, os, sys
from datetime import datetime, timezone
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as C
import model as MD
import memory as MEM

TODAY = datetime.now(timezone.utc).strftime('%Y-%m-%d')


def main():
    fx = C.load_fixtures()
    if 'Div' not in fx or fx.empty:
        print('daily_model: no fixtures today/tomorrow'); return
    allm = MD.load()
    div2lg = {**MD_NAMES()}
    odds = {}
    try:
        import odds_feed
        odds = odds_feed.api_odds()
    except Exception as e:
        print(f'daily_model: odds skipped ({type(e).__name__})')
    rows, fits = [], {}
    recent = allm[allm.date >= pd.Timestamp.utcnow().tz_localize(None) - pd.Timedelta(days=730)]

    def ppg(t):  # Phase 4: club size = points per game over 2 years
        h, a = recent[recent.home == t], recent[recent.away == t]
        n = len(h) + len(a)
        return ((3 * (h.hg > h.ag) + (h.hg == h.ag)).sum() + (3 * (a.ag > a.hg) + (a.hg == a.ag)).sum()) / n if n >= 10 else 0
    for f in fx.itertuples():
        lg = div2lg.get(f.Div, f.Div)
        if lg not in fits:
            fits[lg] = MD.fit(allm[allm.league == lg], pd.Timestamp.utcnow().tz_localize(None))
        p = MD.probs(fits[lg], f.HomeTeam, f.AwayTeam)
        if not p:
            continue
        d, mt = str(f.Date.date()), f'{f.HomeTeam} v {f.AwayTeam}'
        o15, o25, u25 = (odds.get((d, mt, k)) for k in ('Over 1.5', 'Over 2.5', 'Under 2.5'))
        flag = 'BIG CLUB AT HOME: model underrates the home win by ~4 pts (FEATURES.md)' if ppg(f.HomeTeam) >= 2.0 else ''
        val = lambda pr, od: round(pr * od, 3) if od else ''
        rows.append(dict(date=d, time=getattr(f, 'Time', ''), league=lg, match=mt, lh=round(p['lh'], 2), la=round(p['la'], 2),
                         p_o15=round(p['o15'], 3), p_o25=round(p['o25'], 3), p_btts=round(p['btts'], 3), p_hs=round(p['hs'], 3),
                         p_as=round(p['as_'], 3), p_h=round(p['h'], 3), p_d=round(p['d'], 3), p_a=round(p['a'], 3),
                         odds_o15=o15 or '', odds_o25=o25 or '', odds_u25=u25 or '',
                         v_o15=val(p['o15'], o15), v_o25=val(p['o25'], o25), v_u25=val(1 - p['o25'], u25), flag=flag))
    out = pd.DataFrame(rows)
    os.makedirs(os.path.join(HERE, 'paper'), exist_ok=True)
    out.to_csv(os.path.join(HERE, 'paper', f'model_{TODAY}.csv'), index=False)
    # odds log (append)
    lp = os.path.join(HERE, 'paper', 'odds_log.csv'); new = not os.path.exists(lp)
    with open(lp, 'a', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n')
        if new: w.writerow(['logged', 'date', 'match', 'market', 'odds'])
        for (d, mt, mk), od in odds.items():
            w.writerow([TODAY, d, mt, mk, od])
    # briefings (Level 5-6)
    B = [f'# Match briefings {TODAY} (model + odds + memory; the 7 agents start here)', '',
         'Model = Dixon-Coles base probability (MODEL_BACKTEST.md). Value = model × odds (>1.05 = value on stats alone).',
         'Remember lesson 16: the market usually beats stats, so only go 🟢 when the agents add information the price lacks.', '']
    top = out.sort_values('p_o15', ascending=False) if len(out) else out
    for r in top.itertuples():
        B += [f'## {r.match} ({r.league}, {r.date} {r.time})',
              f'- Model: home goals {r.lh} / away {r.la} · O1.5 {r.p_o15:.0%} · O2.5 {r.p_o25:.0%} · BTTS {r.p_btts:.0%} · home scores {r.p_hs:.0%} · away scores {r.p_as:.0%} · 1X2 {r.p_h:.0%}/{r.p_d:.0%}/{r.p_a:.0%}',
              f"- Odds: O1.5 {r.odds_o15 or 'n/a'} · O2.5 {r.odds_o25 or 'n/a'} · U2.5 {r.odds_u25 or 'n/a'} · value O1.5 {r.v_o15 or '-'} · O2.5 {r.v_o25 or '-'} · U2.5 {r.v_u25 or '-'}"]
        if r.flag:
            B.append(f'- ⚑ {r.flag}')
        B += ['- Memory: ' + s for s in MEM.retrieve(f'{r.match} {r.league}', k=4)] + ['']
    open(os.path.join(HERE, 'reports', f'{TODAY}-briefings.md'), 'w').write('\n'.join(B) + '\n')
    print(f'daily_model: {len(out)} matches modelled, {sum(1 for v in odds.values())} odds logged, briefings written')
    drift()


def MD_NAMES():
    """common.py league label (e.g. 'England Champ') or new-league label -> matchdb league name."""
    import matchdb
    m = {C.LEAGUE[c]: matchdb.NAMES[c] for c in C.LEAGUE if c in matchdb.NAMES}
    return _Spaces(m)


class _Spaces(dict):
    def get(self, k, default=None):
        k2 = ' '.join(str(k).split())
        return dict.get(self, k2, k2 if default is None else ' '.join(str(default).split()))


def cusum(ps, ys, h=4.25, r=0.5):
    """Risk-adjusted Bernoulli CUSUM (audit decision D; betting-lab-audit/audit/DRIFT.md): each settled pick adds
    y*ln(r) - ln(1 - p + r*p); S = max(0, S + w); alarm when S >= h, then restart. r = 0.5 = odds of winning halved,
    h = 4.25 = about one false alarm per 3,000 picks on calibrated picks. Returns (alarm indices, current S)."""
    import math
    S, out = 0.0, []
    for i, (p, y) in enumerate(zip(ps, ys)):
        p = min(max(p, 1e-4), 1 - 1e-4)
        S = max(0.0, S + (math.log(r) if y else 0.0) - math.log(1 - p + r * p))
        if S >= h:
            out.append(i); S = 0.0
    return out, S


def drift():
    """Level 4 monitor, audit decision D (Bayo 25 Nov): the 8-point rule rang 232 times in 9 seasons, all noise; the CUSUM rang 7 times
    and still catches a real slump (90% -> 82%) in ~95 picks. Watches the last 300 settled bot goals picks against the model's own chance."""
    led = pd.read_csv(os.path.join(HERE, 'paper', 'ledger_goals.csv'))
    led = led[led.result.isin(['W', 'L']) & (led['div'] != 'ACCA')].tail(300)
    if len(led) < 15:
        print('drift: not enough settled picks'); return
    allm = MD.load(); exp = []
    for r in led.itertuples():
        g = allm[allm.league == MD_NAMES().get(r.div, r.div)]
        if g.empty:
            continue
        p = MD.probs(MD.fit(g, pd.Timestamp(r.date)), r.home, r.away)
        key = {0.5: 'o05', 1.5: 'o15', 2.5: 'o25'}.get(float(r.line)) if str(r.line).replace('.', '', 1).isdigit() else None
        if p and key:
            exp.append((p[key], r.result == 'W', f'{r.date} {r.home} v {r.away} {r.line}'))
    exp = [x for x in exp if x[0] is not None]
    if len(exp) < 10:
        print('drift: too few picks with a model match'); return
    alarms, S = cusum([a for a, _, _ in exp], [b for _, b, _ in exp])
    e = sum(a for a, _, _ in exp[-30:]) / len(exp[-30:]); act = sum(b for _, b, _ in exp[-30:]) / len(exp[-30:])
    msg = f'drift (CUSUM): {len(exp)} bot picks watched, level {S:.2f} of 4.25; last 30: model {e:.0%}, actual {act:.0%}'
    print(msg)
    state = os.path.join(HERE, 'paper', 'drift_state.json')
    last = json.load(open(state)).get('last_alarm') if os.path.exists(state) else None
    if alarms and alarms[-1] >= len(exp) - 30 and exp[alarms[-1]][2] != last:   # a NEW, RECENT alarm (each reported once)
        json.dump({'last_alarm': exp[alarms[-1]][2]}, open(state, 'w'))
        print('DRIFT ALERT'); C.telegram(f'⚠️ DRIFT ALERT (paper betting): the CUSUM monitor found a real slump in the bot picks '
                                         f'(at {exp[alarms[-1]][2]}). {msg}. Check the league mix and recent rule changes.')

if __name__ == '__main__':
    main()
