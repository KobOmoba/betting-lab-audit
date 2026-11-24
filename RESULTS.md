# Betting Lab: Step 1 Results (run 1 Nov 2026)

**Verdict: NO EDGE.** Do not bet with this model.

- 6,703 matches tested (6 leagues, 3 test seasons) vs **Pinnacle closing** Over/Under 2.5.
- Accuracy (log-loss, lower = better): model **0.685**, market **0.671**. The market is more accurate.
- Bet every model "value" pick: 5,647 bets, ROI **-3.1%**.
- Only bets with 3%+ "edge": 4,603 bets, ROI **-3.6%**.
- The losses roughly equal the bookmaker margin (~3.1%), so the model adds nothing.

## What next (options)
1. Stop here, same as paper-bot (no edge).
2. Try a stronger model (team ratings with xG, lineups). Low odds of beating Pinnacle.
3. Use it only as a learning/content project, no money.

Research only. No real money.

## Step 2: "Teams that always score" test (1 Nov 2026), `teams.py`
Rule: pick teams whose games went Over 2.5 in 65%+ of matches last season, then bet Over 2.5 in all their games this season at Pinnacle closing odds.

| Season | Bets | Over 2.5 hit | ROI |
|---|---|---|---|
| 22/23 | 326 | 59% | -1.1% |
| 23/24 | 334 | 61% | -2.0% |
| 24/25 | 622 | 61% | -2.9% |
| 25/26 | 356 | 63% | -1.5% |
| 26/27 so far | 61 | 82% | +11% (too few bets) |

Result: the teams exist and they do hit often, but the odds are already low enough that you still lose a little over a full season.
Corners: no corner odds in the data, so only frequencies were measured, not profit.
Next: paper-track the picks this season (no money).
