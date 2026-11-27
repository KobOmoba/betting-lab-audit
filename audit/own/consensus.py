"""Market consensus chance (audit decision B, Bayo 25 Nov: "decisions on A-G is approved go ahead and do them").
The independent audit (betting-lab-audit, step 7) found the bookmakers' market is the best-calibrated witness: our own numbers
add nothing once the market's number is known. So value is judged against the MARKET, not only against us.

For a BetExplorer match id: average 1X2 and Over/Under 2.5 prices across the bookmakers BetExplorer lists (public pages, read-only)
-> remove the margin -> the expected goals (home, away) that reproduce those chances (Poisson grid) -> a full score matrix.
council.py then reads the market's chance for any of its 24 markets from that matrix.
Cached per day in data/consensus_<day>.json (git-ignored). Paper research only.
"""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
G = np.arange(0.05, 4.51, 0.025)
K = np.arange(0, 11)
_F = np.array([math.factorial(k) for k in K], float)
_PK = np.exp(-G[:, None]) * G[:, None] ** K / _F                     # Poisson pmf per grid value
_tables = None


def _grid():
    global _tables
    if _tables is None:
        P = _PK[:, None, :, None] * _PK[None, :, None, :]
        i, j = np.meshgrid(K, K, indexing='ij')
        _tables = np.column_stack([(P * (i > j)).sum((2, 3)).ravel(), (P * (i == j)).sum((2, 3)).ravel(),
                                   (P * (i < j)).sum((2, 3)).ravel(), (P * (i + j >= 3)).sum((2, 3)).ravel()])
    return _tables


def power(odds):
    """Power-method margin removal: p_i = (1/o_i)^k with k (1..3) found so the p_i sum to 1."""
    inv = 1 / np.asarray(odds, float); lo, hi = 1.0, 3.0
    if inv.sum() <= 1:
        return inv / inv.sum()
    for _ in range(60):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if (inv ** k).sum() > 1 else (lo, k)
    p = inv ** ((lo + hi) / 2); return p / p.sum()


def fit(o1, ox, o2, over, under):
    """Margin-free chances from average prices -> score matrix (11x11) of the best-fitting Poisson pair."""
    m3 = power([o1, ox, o2]); po = power([over, under])[0]     # audit REVIEW4 (Bayo approved 25 Nov): proportional removal under-rated strong favourites 2-5 pts
    e = ((_grid() - np.r_[m3, po]) ** 2).sum(1)
    b = int(e.argmin()); lh, la = G[b // len(G)], G[b % len(G)]
    M = np.outer(_PK[b // len(G)], _PK[b % len(G)])
    return M / M.sum(), float(lh), float(la)


def matrix(mid, day):
    """Score matrix from BetExplorer's average prices for this match, or None when the prices are not there."""
    if not mid:
        return None
    path = os.path.join(HERE, 'data', f'consensus_{day}.json')
    cache = json.load(open(path)) if os.path.exists(path) else {}
    if mid not in cache:
        import bx_odds as X
        o = X.odds(mid); ou = X.lines(mid, 'ou').get(2.5)
        cache[mid] = [o[0], o[1], o[2], ou[0], ou[1]] if (o and ou and min(o[:3]) > 1 and min(ou[:2]) > 1) else None
        os.makedirs(os.path.dirname(path), exist_ok=True); json.dump(cache, open(path, 'w'))
    v = cache[mid]
    return fit(*v)[0] if v else None


def chance(M, f):
    k = np.arange(M.shape[0])
    return float(sum(M[i, j] for i in k for j in k if f(i, j)))
