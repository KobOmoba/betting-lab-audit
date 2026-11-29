# Calibration report (auditor step 3)

_Updated 2026-11-29 14:09 UTC. "Calibrated" = picks we rate at X% win about X% of the time. Brier: lower is better; "baseline" = always saying the overall hit rate._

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

- **all frozen markets, model:** 1830 picks · said 62% · won 63% (Wilson 95% 61%–65%; day-block 61%–64%) · gap +1.4% · Brier 0.189 v 0.233 baseline
- **all frozen markets, bot:** 1830 picks · said 61% · won 63% (Wilson 95% 61%–65%; day-block 61%–64%) · gap +2.5% · Brier 0.199 v 0.233 baseline
- **chosen 🟢:** 147 picks · said 90% · won 93% (Wilson 95% 88%–96%; day-block 92%–95%) · gap +2.9% · Brier 0.063 v 0.063 baseline
- **near-misses (both 80%+, failed a rule):** 171 picks · said 84% · won 82% (Wilson 95% 75%–87%; day-block 71%–85%) · gap -1.8% · Brier 0.145 v 0.148 baseline

**Bands (model, all frozen markets):**

| Said | Picks | Avg said | Won | Wilson 95% | Gap |
|---|---|---|---|---|---|
| 0%–50% | 558 | 34% | 36% | 32%–40% | +2% |
| 50%–60% | 216 | 55% | 58% | 52%–65% | +3% |
| 60%–70% | 264 | 65% | 67% | 62%–73% | +2% |
| 70%–80% | 361 | 75% | 79% | 74%–83% | +4% |
| 80%–85% | 168 | 82% | 80% | 73%–85% | -3% |
| 85%–90% | 109 | 87% | 84% | 76%–90% | -3% |
| 90%–95% | 101 | 92% | 90% | 83%–95% | -2% |
| 95%–100% | 53 | 97% | 96% | 87%–99% | -1% |

## Honest limits
- Sample A is the original bot's own record (sent before kick-off, but kept by the same system). Sample B is frozen and hash-chained, so it is the cleaner test, but it only started on 24 Nov.
- Scores come from FotMob. Step 5 (walk-forward) gives the large out-of-sample test.
