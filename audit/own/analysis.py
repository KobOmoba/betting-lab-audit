"""Third witness "our analysis" (Bayo 25 Nov: "Keep our own analysis as the 3rd after the model, the bot").
What an analyst reads before a game, from LEAGUE results before kick-off: last 19 league games (points and goal difference per game),
the home team's last 10 HOME games, the away team's last 10 AWAY games, and the last 6 games (form). A logistic formula turns these
into the chance of the home team winning and of the away team winning. Coefficients: analysis_coefs.json, fitted walk-forward by the
audit (betting-lab-audit/audit/ANALYSIS_WITNESS.md, 83,411 test games: calibrated, better than the bot, slightly behind the model).
No number for cups (form comes from different leagues) or when a team has < 8 league games, < 4 home or < 4 away."""
import json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(HERE, 'analysis_coefs.json')))


def _pts(gf, ga):
    return 3 if gf > ga else 1 if gf == ga else 0


def chances(D, league, home, away, before=None):
    """(home win chance, away win chance) or None. D = WG.data() (columns comp, date, home, away, hg, ag)."""
    g = D[(D.comp == league) & D.hg.notna() & D.ag.notna()]
    if before is not None:
        g = g[g.date < before]
    g = g.sort_values('date')

    def games(team, side=None):
        x = g[(g.home == team) if side == 'h' else (g.away == team) if side == 'a' else ((g.home == team) | (g.away == team))]
        return [(_pts(r.hg, r.ag), r.hg - r.ag) if r.home == team else (_pts(r.ag, r.hg), r.ag - r.hg) for r in x.itertuples()]

    A, B = games(home)[-19:], games(away)[-19:]
    H, W = games(home, 'h')[-10:], games(away, 'a')[-10:]
    if len(A) < 8 or len(B) < 8 or len(H) < 4 or len(W) < 4:
        return None
    ppg = lambda d: np.mean([p for p, _ in d]); gd = lambda d: np.mean([x for _, x in d]); l6 = lambda d: ppg(d[-6:])
    f = dict(ppg_d=ppg(A) - ppg(B), gd_d=gd(A) - gd(B), h_home_ppg=ppg(H), a_away_ppg=ppg(W), h_home_gd=gd(H), a_away_gd=gd(W), form6_d=l6(A) - l6(B))
    val = lambda n: -f[n[1:]] if n.startswith('-') else f[n]
    out = []
    for side in ('home_win', 'away_win'):
        o, c = C[side]['order'], C[side]['coef']
        z = c[0] + sum(ci * val(n) for n, ci in zip(o[1:], c[1:]))
        out.append(float(1 / (1 + np.exp(-z))))
    return tuple(out)
