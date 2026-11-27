"""Research only. Walk-forward Poisson O/U 2.5 model vs Pinnacle closing odds.
Usage: python3 backtest.py   (downloads CSVs into data/, prints results)"""
import os, io, requests, numpy as np, pandas as pd
from scipy.stats import poisson

SEASONS = ["2122", "2223", "2324", "2425"]
LEAGUES = ["E0", "E1", "SP1", "I1", "D1", "F1"]
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
DECAY = 0.97          # weight per match back in time (team history)
MIN_GAMES = 6         # team needs this many prior matches before we predict

def load(season, lg):
    p = os.path.join(DATA, f"{lg}_{season}.csv")
    if not os.path.exists(p):
        r = requests.get(f"https://football-data.co.uk/mmz4281/{season}/{lg}.csv", timeout=60, allow_redirects=True)
        r.raise_for_status(); open(p, "wb").write(r.content)
    df = pd.read_csv(p, encoding="latin1", on_bad_lines="skip")
    df["Season"], df["Lg"] = season, lg
    return df

def predict_league(df):
    """Exponentially-weighted attack/defence ratings, updated AFTER each match day (no leakage)."""
    df = df.copy()
    df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)
    df = df.dropna(subset=["FTHG", "FTAG"]).sort_values("Date").reset_index(drop=True)
    hist = {}  # team -> list of (scored, conceded, was_home)
    lg_h, lg_a, n_lg = [], [], 0
    out = np.full(len(df), np.nan)
    for date, g in df.groupby("Date", sort=True):
        # predict all matches on this date using only earlier dates
        if len(lg_h) >= 100:
            mh, ma = np.mean(lg_h[-760:]), np.mean(lg_a[-760:])
            mu = (mh + ma) / 2
            for i, row in g.iterrows():
                h, a = hist.get(row.HomeTeam, []), hist.get(row.AwayTeam, [])
                if len(h) < MIN_GAMES or len(a) < MIN_GAMES: continue
                def rate(lst, idx):
                    w = DECAY ** np.arange(len(lst))[::-1]
                    return np.sum(w * np.array([x[idx] for x in lst])) / w.sum() / mu
                lam_h = mh * rate(h, 0) * rate(a, 1)
                lam_a = ma * rate(a, 0) * rate(h, 1)
                lam = lam_h + lam_a  # total goals ~ Poisson(lam)
                out[i] = 1 - poisson.cdf(2, lam)
        for _, row in g.iterrows():
            hist.setdefault(row.HomeTeam, []).append((row.FTHG, row.FTAG))
            hist.setdefault(row.AwayTeam, []).append((row.FTAG, row.FTHG))
            lg_h.append(row.FTHG); lg_a.append(row.FTAG)
    df["p_model"] = out
    return df

def main():
    os.makedirs(DATA, exist_ok=True)
    frames = []
    for lg in LEAGUES:
        # chain seasons so ratings carry over (promoted teams start fresh)
        df = pd.concat([load(s, lg) for s in SEASONS], ignore_index=True)
        frames.append(predict_league(df))
    df = pd.concat(frames, ignore_index=True)
    total_matches = len(df)
    df = df[df.Season != SEASONS[0]]  # first season = warm-up only
    oc, uc = ("PC>2.5", "PC<2.5")
    src = "Pinnacle closing (PC>2.5 / PC<2.5)"
    if oc not in df.columns:
        oc, uc, src = "AvgC>2.5", "AvgC<2.5", "Market average closing (AvgC)"
    df = df.dropna(subset=["p_model", oc, uc])
    df = df[(df[oc] > 1) & (df[uc] > 1)]
    io_, iu = 1 / df[oc], 1 / df[uc]
    book = io_ + iu
    df["p_mkt"] = io_ / book
    y = ((df.FTHG + df.FTAG) > 2.5).astype(float)
    eps = 1e-9
    ll = lambda p: -np.mean(y * np.log(p + eps) + (1 - y) * np.log(1 - p + eps))
    br = lambda p: np.mean((p - y) ** 2)
    res = {"total_downloaded": total_matches, "n": len(df), "src": src,
           "margin": (book.mean() - 1) * 100,
           "ll_model": ll(df.p_model), "ll_mkt": ll(df.p_mkt), "ll_base": ll(np.full(len(y), y.mean())),
           "br_model": br(df.p_model), "br_mkt": br(df.p_mkt)}
    ev_o = df.p_model * df[oc] - 1
    ev_u = (1 - df.p_model) * df[uc] - 1
    for thr in (0.0, 0.03):
        po = np.where(y == 1, df[oc] - 1, -1.0)
        pu = np.where(y == 0, df[uc] - 1, -1.0)
        bo, bu = ev_o > thr, (ev_u > thr) & ~(ev_o > thr)
        n = int(bo.sum() + bu.sum()); pl = po[bo].sum() + pu[bu].sum()
        res[f"bets_{thr}"] = n; res[f"roi_{thr}"] = pl / n * 100 if n else 0.0
        res[f"bets_over_{thr}"], res[f"bets_under_{thr}"] = int(bo.sum()), int(bu.sum())
    for k, v in res.items(): print(f"{k}: {v:.4f}" if isinstance(v, float) else f"{k}: {v}")
    return res

if __name__ == "__main__":
    main()
