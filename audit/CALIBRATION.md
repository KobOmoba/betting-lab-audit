# Calibration report (auditor step 3)

_Updated 2026-11-28 16:19 UTC. "Calibrated" = picks we rate at X% win about X% of the time. Brier: lower is better; "baseline" = always saying the overall hit rate._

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

- **all frozen markets, model:** 932 picks · said 61% · won 60% (Wilson 95% 57%–63%; day-block 56%–61%) · gap -1.5% · Brier 0.199 v 0.240 baseline
- **all frozen markets, bot:** 932 picks · said 60% · won 60% (Wilson 95% 57%–63%; day-block 56%–61%) · gap +0.3% · Brier 0.209 v 0.240 baseline
- **chosen 🟢:** 82 picks · said 90% · won 94% (Wilson 95% 87%–97%; day-block 92%–100%) · gap +3.4% · Brier 0.059 v 0.057 baseline
- **near-misses (both 80%+, failed a rule):** 83 picks · said 84% · won 76% (Wilson 95% 66%–84%; day-block 68%–82%) · gap -8.1% · Brier 0.182 v 0.183 baseline

**Bands (model, all frozen markets):**

| Said | Picks | Avg said | Won | Wilson 95% | Gap |
|---|---|---|---|---|---|
| 0%–50% | 299 | 34% | 36% | 31%–41% | +1% |
| 50%–60% | 105 | 55% | 51% | 42%–61% | -4% |
| 60%–70% | 139 | 65% | 61% | 53%–69% | -4% |
| 70%–80% | 172 | 75% | 78% | 71%–83% | +3% |
| 80%–85% | 84 | 82% | 71% | 61%–80% | -11% |
| 85%–90% | 46 | 88% | 83% | 69%–91% | -5% |
| 90%–95% | 52 | 92% | 90% | 79%–96% | -2% |
| 95%–100% | 35 | 98% | 97% | 85%–99% | -1% |

## Honest limits
- Sample A is the original bot's own record (sent before kick-off, but kept by the same system). Sample B is frozen and hash-chained, so it is the cleaner test, but it only started on 24 Nov.
- Scores come from FotMob. Step 5 (walk-forward) gives the large out-of-sample test.
