# Calibration report (auditor step 3)

_Updated 2026-11-25 17:37 UTC. "Calibrated" = picks we rate at X% win about X% of the time. Brier: lower is better; "baseline" = always saying the overall hit rate._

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

- **all frozen markets, model:** 183 picks · said 61% · won 59% (Wilson 95% 52%–66%) · gap -1.9% · Brier 0.208 v 0.242 baseline
- **all frozen markets, bot:** 183 picks · said 50% · won 59% (Wilson 95% 52%–66%) · gap +9.2% · Brier 0.247 v 0.242 baseline
- **chosen 🟢:** 6 picks · said 91% · won 100% (Wilson 95% 61%–100%) · gap +9.4% · Brier 0.010 v 0.000 baseline
- **near-misses (both 80%+, failed a rule):** 23 picks · said 84% · won 70% (Wilson 95% 49%–84%) · gap -14.4% · Brier 0.222 v 0.212 baseline

**Bands (model, all frozen markets):**

| Said | Picks | Avg said | Won | Wilson 95% | Gap |
|---|---|---|---|---|---|
| 0%–50% | 56 | 34% | 34% | 23%–47% | +0% |
| 50%–60% | 25 | 56% | 56% | 37%–73% | +0% |
| 60%–70% | 27 | 65% | 52% | 34%–69% | -13% |
| 70%–80% | 35 | 75% | 86% | 71%–94% | +10% |
| 80%–85% | 20 | 82% | 70% | 48%–85% | -12% |
| 85%–90% | 11 | 87% | 73% | 43%–90% | -14% |
| 90%–95% | 3 | 90% | 100% | 44%–100% | +10% |
| 95%–100% | 6 | 99% | 100% | 61%–100% | +1% |

## Honest limits
- Sample A is the original bot's own record (sent before kick-off, but kept by the same system). Sample B is frozen and hash-chained, so it is the cleaner test, but it only started on 24 Nov.
- Scores come from FotMob. Step 5 (walk-forward) gives the large out-of-sample test.
