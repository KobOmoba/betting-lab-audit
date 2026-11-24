# REPRODUCE.md: check our numbers yourself (for a statistician, another AI, anyone)

Bayo's rule: "A statistician or another AI must get the same numbers." Everything here uses FREE public data and the code in this folder.
**Run:** `bash reproduce.sh` (Python 3.11+, pandas, numpy, requests). Data sources: DATA_SOURCES.md.

## Headline numbers you should get (13 Nov 2026 data)
| Claim | Script | Expected |
|---|---|---|
| Stats model loses to the market on O2.5 | model.py backtest → MODEL_BACKTEST.md | Brier model 0.2478 v market 0.2420 (66,266 games) |
| Draws overall priced right | (CLOSE_GAMES.md method) | actual 26.5% v Pinnacle-fair 26.4%, 98,317 games |
| Serie B even-game draws | CLOSE_GAMES.md | 33.9% v 30.8% fair; ROI at average odds +2.3% (2012–20), +10.1% (2020–26) |
| Everywhere search, strict (k=1000, edge>5%) | everywhere.py 1000 0.25 | 531 bets, +8.4%, ₦10,000 → ₦12,999; only Serie B + China draws survive |
| Loose everywhere search | everywhere.py 400 0.25 | ₦10,000 → ₦1 |
| 22 mined gaps out-of-sample | compound_sim.py | 9,551 bets, ROI −3.45% |
| Team betting edges don't repeat | team_mentality.py (+ TEAM_MENTALITY.md) | early-v-late ROI correlation ≈ 0 (win +0.07) |
| Short hot streaks overpriced | form_vs_history.py | last-5 hot minus cold −4.5% / −2.2% |
| Big-club v small legs | acca_compound.py | 9,473 legs, 71.6% v 68.2% priced, −1.1% each |
| Elite-10 Over 2.5 weekly acca | elite_weekly.py | 43 of 425 weeks landed; ₦10,000 → ₦1,290 at 2% |
| Money → table | management_test.py | rank correlation 0.56–0.81 (14 leagues) |
| New-coach bounce | management_test.py | sacked 0.36 → 1.02 ppg; same slump kept coach 0.38 → 1.02 |

## How to try to prove us WRONG (please do)
- Use a different odds source (e.g. BetExplorer, OddsPortal) for the same matches.
- Change the cut-offs (even game = 35% gap; prior k; min edge) and see if conclusions flip.
- Test on seasons after 13 Nov 2026 (true out-of-sample): our forward paper books (TICKETS.md, draw books) are timestamped in GitHub before kick-off.
- Independent research that agrees/disagrees: VALIDATORS.md.
