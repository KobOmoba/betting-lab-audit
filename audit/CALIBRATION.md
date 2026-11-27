# Calibration report (auditor step 3)

_Updated 2026-11-27 20:30 UTC. "Calibrated" = picks we rate at X% win about X% of the time. Brier: lower is better; "baseline" = always saying the overall hit rate._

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

- **all frozen markets, model:** 570 picks · said 62% · won 61% (Wilson 95% 57%–65%; day-block 60%–61%) · gap -0.8% · Brier 0.194 v 0.238 baseline
- **all frozen markets, bot:** 570 picks · said 58% · won 61% (Wilson 95% 57%–65%; day-block 60%–61%) · gap +2.6% · Brier 0.207 v 0.238 baseline
- **chosen 🟢:** 50 picks · said 90% · won 94% (Wilson 95% 84%–98%; day-block 92%–100%) · gap +3.6% · Brier 0.058 v 0.056 baseline
- **near-misses (both 80%+, failed a rule):** 57 picks · said 84% · won 77% (Wilson 95% 65%–86%; day-block 68%–86%) · gap -7.0% · Brier 0.173 v 0.176 baseline

**Bands (model, all frozen markets):**

| Said | Picks | Avg said | Won | Wilson 95% | Gap |
|---|---|---|---|---|---|
| 0%–50% | 181 | 35% | 35% | 28%–42% | +0% |
| 50%–60% | 58 | 55% | 55% | 42%–67% | +0% |
| 60%–70% | 88 | 65% | 60% | 50%–70% | -5% |
| 70%–80% | 103 | 75% | 82% | 73%–88% | +6% |
| 80%–85% | 57 | 82% | 74% | 61%–83% | -9% |
| 85%–90% | 28 | 88% | 82% | 64%–92% | -6% |
| 90%–95% | 29 | 92% | 90% | 74%–96% | -2% |
| 95%–100% | 26 | 98% | 96% | 81%–99% | -2% |

## Honest limits
- Sample A is the original bot's own record (sent before kick-off, but kept by the same system). Sample B is frozen and hash-chained, so it is the cleaner test, but it only started on 24 Nov.
- Scores come from FotMob. Step 5 (walk-forward) gives the large out-of-sample test.
