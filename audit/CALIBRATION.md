# Calibration report (auditor step 3)

_Updated 2026-11-29 18:09 UTC. "Calibrated" = picks we rate at X% win about X% of the time. Brier: lower is better; "baseline" = always saying the overall hit rate._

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

- **all frozen markets, model:** 2151 picks · said 62% · won 62% (Wilson 95% 60%–64%; day-block 58%–64%) · gap +0.2% · Brier 0.194 v 0.236 baseline
- **all frozen markets, bot:** 2151 picks · said 61% · won 62% (Wilson 95% 60%–64%; day-block 58%–64%) · gap +1.1% · Brier 0.202 v 0.236 baseline
- **chosen 🟢:** 168 picks · said 90% · won 93% (Wilson 95% 88%–96%; day-block 92%–94%) · gap +2.5% · Brier 0.066 v 0.066 baseline
- **near-misses (both 80%+, failed a rule):** 212 picks · said 83% · won 82% (Wilson 95% 76%–86%; day-block 75%–84%) · gap -1.9% · Brier 0.147 v 0.150 baseline

**Bands (model, all frozen markets):**

| Said | Picks | Avg said | Won | Wilson 95% | Gap |
|---|---|---|---|---|---|
| 0%–50% | 655 | 34% | 35% | 32%–39% | +1% |
| 50%–60% | 248 | 55% | 56% | 50%–62% | +1% |
| 60%–70% | 315 | 65% | 66% | 61%–71% | +1% |
| 70%–80% | 415 | 75% | 76% | 72%–80% | +1% |
| 80%–85% | 207 | 82% | 79% | 73%–84% | -4% |
| 85%–90% | 138 | 87% | 82% | 75%–87% | -5% |
| 90%–95% | 116 | 92% | 91% | 85%–95% | -1% |
| 95%–100% | 57 | 97% | 96% | 88%–99% | -1% |

## Honest limits
- Sample A is the original bot's own record (sent before kick-off, but kept by the same system). Sample B is frozen and hash-chained, so it is the cleaner test, but it only started on 24 Nov.
- Scores come from FotMob. Step 5 (walk-forward) gives the large out-of-sample test.
