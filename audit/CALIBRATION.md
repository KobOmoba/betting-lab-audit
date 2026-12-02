# Calibration report (auditor step 3)

_Updated 2026-12-02 13:09 UTC. "Calibrated" = picks we rate at X% win about X% of the time. Brier: lower is better; "baseline" = always saying the overall hit rate._

## A) Live 🟢 picks the original bot sent (bot % and model % printed before kick-off)

- **🟢 number (lower of bot and model):** 71 picks · said 89% · won 90% (Wilson 95% 81%–95%) · gap +0.8% · Brier 0.088 v 0.089 baseline
- **model:** 71 picks · said 91% · won 90% (Wilson 95% 81%–95%) · gap -0.9% · Brier 0.087 v 0.089 baseline
- **bot:** 71 picks · said 90% · won 90% (Wilson 95% 81%–95%) · gap -0.3% · Brier 0.088 v 0.089 baseline

**By market (🟢 number):**
- hcp: 47 picks · said 90% · won 89% (Wilson 95% 77%–95%) · gap -0.6% · Brier 0.095 v 0.095 baseline
- o15: 15 picks · said 88% · won 87% (Wilson 95% 62%–96%) · gap -1.3% · Brier 0.111 v 0.116 baseline
- team: 9 picks · said 88% · won 100% (Wilson 95% 70%–100%) · gap +11.6% · Brier 0.014 v 0.000 baseline

**Bands (🟢 number):**

| Said | Picks | Avg said | Won | Wilson 95% | Gap |
|---|---|---|---|---|---|
| 85%–90% | 37 | 87% | 89% | 75%–96% | +2% |
| 90%–95% | 29 | 91% | 90% | 74%–96% | -2% |
| 95%–100% | 5 | 95% | 100% | 57%–100% | +5% |

**Bands (model alone):**

| Said | Picks | Avg said | Won | Wilson 95% | Gap |
|---|---|---|---|---|---|
| 85%–90% | 20 | 87% | 85% | 64%–95% | -2% |
| 90%–95% | 39 | 92% | 90% | 76%–96% | -2% |
| 95%–100% | 12 | 95% | 100% | 76%–100% | +5% |

## B) Frozen ledger (every judged market, chosen and shadow, settled from FotMob)

- **all frozen markets, model:** 2653 picks · said 62% · won 63% (Wilson 95% 61%–65%; day-block 61%–64%) · gap +1.4% · Brier 0.189 v 0.233 baseline
- **all frozen markets, bot:** 2653 picks · said 61% · won 63% (Wilson 95% 61%–65%; day-block 61%–64%) · gap +2.0% · Brier 0.197 v 0.233 baseline
- **chosen 🟢:** 212 picks · said 90% · won 92% (Wilson 95% 87%–95%; day-block 89%–93%) · gap +1.4% · Brier 0.076 v 0.078 baseline
- **near-misses (both 80%+, failed a rule):** 262 picks · said 83% · won 84% (Wilson 95% 79%–88%; day-block 78%–87%) · gap +0.2% · Brier 0.136 v 0.137 baseline

**Bands (model, all frozen markets):**

| Said | Picks | Avg said | Won | Wilson 95% | Gap |
|---|---|---|---|---|---|
| 0%–50% | 804 | 34% | 35% | 32%–39% | +2% |
| 50%–60% | 315 | 55% | 58% | 53%–64% | +3% |
| 60%–70% | 398 | 65% | 68% | 63%–72% | +3% |
| 70%–80% | 502 | 75% | 78% | 74%–82% | +3% |
| 80%–85% | 248 | 82% | 81% | 76%–86% | -1% |
| 85%–90% | 180 | 87% | 83% | 77%–88% | -4% |
| 90%–95% | 143 | 92% | 90% | 84%–94% | -2% |
| 95%–100% | 63 | 97% | 95% | 87%–98% | -2% |

## Honest limits
- Sample A is the original bot's own record (sent before kick-off, but kept by the same system). Sample B is frozen and hash-chained, so it is the cleaner test, but it only started on 24 Nov.
- Scores come from FotMob. Step 5 (walk-forward) gives the large out-of-sample test.
