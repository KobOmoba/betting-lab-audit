# Calibration report (auditor step 3)

_Updated 2026-11-27 12:24 UTC. "Calibrated" = picks we rate at X% win about X% of the time. Brier: lower is better; "baseline" = always saying the overall hit rate._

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

- **all frozen markets, model:** 350 picks · said 62% · won 61% (Wilson 95% 56%–66%) · gap -1.1% · Brier 0.199 v 0.238 baseline
- **all frozen markets, bot:** 350 picks · said 56% · won 61% (Wilson 95% 56%–66%) · gap +4.6% · Brier 0.219 v 0.238 baseline
- **chosen 🟢:** 28 picks · said 91% · won 93% (Wilson 95% 77%–98%) · gap +1.7% · Brier 0.064 v 0.066 baseline
- **near-misses (both 80%+, failed a rule):** 35 picks · said 84% · won 71% (Wilson 95% 55%–84%) · gap -12.6% · Brier 0.210 v 0.204 baseline

**Bands (model, all frozen markets):**

| Said | Picks | Avg said | Won | Wilson 95% | Gap |
|---|---|---|---|---|---|
| 0%–50% | 108 | 34% | 34% | 26%–44% | +0% |
| 50%–60% | 39 | 56% | 56% | 41%–71% | +1% |
| 60%–70% | 52 | 65% | 60% | 46%–72% | -6% |
| 70%–80% | 67 | 75% | 82% | 71%–89% | +7% |
| 80%–85% | 34 | 82% | 68% | 51%–81% | -15% |
| 85%–90% | 17 | 87% | 82% | 59%–94% | -5% |
| 90%–95% | 14 | 92% | 93% | 69%–99% | +1% |
| 95%–100% | 19 | 98% | 95% | 75%–99% | -4% |

## Honest limits
- Sample A is the original bot's own record (sent before kick-off, but kept by the same system). Sample B is frozen and hash-chained, so it is the cleaner test, but it only started on 24 Nov.
- Scores come from FotMob. Step 5 (walk-forward) gives the large out-of-sample test.
