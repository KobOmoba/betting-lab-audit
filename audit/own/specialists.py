"""Specialist bots (Bayo 25 Nov: "stop thinking in straight jacket way... Each bot will think according to the market it has, winning bot
thinks along winning, goals bot along goals GG along GG line etc"). Each market answers ITS OWN question from ITS OWN evidence:
league results before kick-off; hh = home team's last 10 HOME games, aa = away team's last 10 AWAY games, h/a = last 19, f6 = last 6.
Coefficients: specialists_coefs.json, walk-forward tested by the audit on 85,177 league games (betting-lab-audit/audit/SPECIALISTS.md).
No number for cups (form comes from different leagues) or when a team has < 8 league games, < 4 home or < 4 away."""
import json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(HERE, 'specialists_coefs.json')))['bots']
COUNCIL = {'Home Over 0.5': 'Home to score', 'Away Over 0.5': 'Away to score'}   # council bot name -> specialist name


def _row(gf, ga):
    pts = 3 if gf > ga else 1 if gf == ga else 0
    return (gf, ga, pts, gf > 0, ga > 0, gf + ga > 2, gf + ga > 1, gf > 0 and ga > 0, gf >= ga)


def features(D, league, home, away, before=None):
    g = D[(D.comp == league) & D.hg.notna() & D.ag.notna()]
    if before is not None:
        g = g[g.date < before]
    g = g.sort_values('date')

    def recs(team, side=None):
        x = g[(g.home == team) if side == 'h' else (g.away == team) if side == 'a' else ((g.home == team) | (g.away == team))]
        return [_row(r.hg, r.ag) if r.home == team else _row(r.ag, r.hg) for r in x.itertuples()]

    H, A = recs(home)[-19:], recs(away)[-19:]; HH, AA = recs(home, 'h')[-10:], recs(away, 'a')[-10:]
    if len(H) < 8 or len(A) < 8 or len(HH) < 4 or len(AA) < 4:
        return None
    f = lambda d, i: float(np.mean([x[i] for x in d])); out = {}
    for tag, d in (('h', H), ('a', A), ('hh', HH), ('aa', AA)):
        for i, n in enumerate(('gf', 'ga', 'pts', 'scored', 'conc', 'o25', 'o15', 'gg', 'unb')):
            out[f'{tag}_{n}'] = f(d, i)
    out['h_f6'] = float(np.mean([x[2] for x in H[-6:]])); out['a_f6'] = float(np.mean([x[2] for x in A[-6:]]))
    return out


def chances(D, league, home, away, before=None):
    """{council bot name: specialist chance} for every market that has a specialist, or {} (cups / short history)."""
    F = features(D, league, home, away, before)
    if F is None:
        return {}
    out = {}
    for name, s in C.items():
        z = s['coef'][0] + sum(c * F[n] for n, c in zip(s['features'], s['coef'][1:]))
        out[{v: k for k, v in COUNCIL.items()}.get(name, name)] = float(1 / (1 + np.exp(-z)))
    return out
