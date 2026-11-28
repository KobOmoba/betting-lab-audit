# Calibration report (auditor step 3)

_Updated 2026-11-28 19:49 UTC. "Calibrated" = picks we rate at X% win about X% of the time. Brier: lower is better; "baseline" = always saying the overall hit rate._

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

- **all frozen markets, model:** 1446 picks · said 62% · won 62% (Wilson 95% 60%–65%; day-block 61%–63%) · gap +0.6% · Brier 0.195 v 0.235 baseline
- **all frozen markets, bot:** 1446 picks · said 60% · won 62% (Wilson 95% 60%–65%; day-block 61%–63%) · gap +2.1% · Brier 0.205 v 0.235 baseline
- **chosen 🟢:** 112 picks · said 90% · won 93% (Wilson 95% 87%–96%; day-block 92%–94%) · gap +2.5% · Brier 0.067 v 0.066 baseline
- **near-misses (both 80%+, failed a rule):** 134 picks · said 84% · won 81% (Wilson 95% 74%–87%; day-block 71%–85%) · gap -2.5% · Brier 0.149 v 0.152 baseline

**Bands (model, all frozen markets):**

| Said | Picks | Avg said | Won | Wilson 95% | Gap |
|---|---|---|---|---|---|
| 0%–50% | 452 | 34% | 37% | 32%–41% | +2% |
| 50%–60% | 168 | 55% | 58% | 51%–66% | +3% |
| 60%–70% | 207 | 65% | 63% | 57%–70% | -2% |
| 70%–80% | 286 | 75% | 78% | 73%–82% | +3% |
| 80%–85% | 133 | 82% | 78% | 70%–84% | -4% |
| 85%–90% | 79 | 87% | 84% | 74%–90% | -4% |
| 90%–95% | 76 | 92% | 89% | 81%–95% | -3% |
| 95%–100% | 45 | 97% | 96% | 85%–99% | -2% |

## Honest limits
- Sample A is the original bot's own record (sent before kick-off, but kept by the same system). Sample B is frozen and hash-chained, so it is the cleaner test, but it only started on 24 Nov.
- Scores come from FotMob. Step 5 (walk-forward) gives the large out-of-sample test.
