# Calibration report (auditor step 3)

_Updated 2026-11-25 11:15 UTC. "Calibrated" = picks we rate at X% win about X% of the time. Brier: lower is better; "baseline" = always saying the overall hit rate._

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

- **all frozen markets, model:** 174 picks · said 61% · won 60% (Wilson 95% 53%–67%) · gap -0.5% · Brier 0.211 v 0.239 baseline
- **all frozen markets, bot:** 174 picks · said 49% · won 60% (Wilson 95% 53%–67%) · gap +11.0% · Brier 0.252 v 0.239 baseline
- **chosen 🟢:** 4 picks · said 91% · won 100% (Wilson 95% 51%–100%) · gap +9.1% · Brier 0.009 v 0.000 baseline
- **near-misses (both 80%+, failed a rule):** 22 picks · said 83% · won 68% (Wilson 95% 47%–84%) · gap -15.2% · Brier 0.232 v 0.217 baseline

**Bands (model, all frozen markets):**

| Said | Picks | Avg said | Won | Wilson 95% | Gap |
|---|---|---|---|---|---|
| 0%–50% | 53 | 34% | 36% | 24%–49% | +2% |
| 50%–60% | 23 | 56% | 61% | 41%–78% | +5% |
| 60%–70% | 26 | 65% | 54% | 35%–71% | -11% |
| 70%–80% | 35 | 75% | 86% | 71%–94% | +10% |
| 80%–85% | 20 | 82% | 70% | 48%–85% | -12% |
| 85%–90% | 11 | 87% | 73% | 43%–90% | -14% |
| 90%–95% | 3 | 90% | 100% | 44%–100% | +10% |
| 95%–100% | 3 | 100% | 100% | 44%–100% | +0% |

## Honest limits
- Sample A is the original bot's own record (sent before kick-off, but kept by the same system). Sample B is frozen and hash-chained, so it is the cleaner test, but it only started on 24 Nov.
- Scores come from FotMob. Step 5 (walk-forward) gives the large out-of-sample test.
