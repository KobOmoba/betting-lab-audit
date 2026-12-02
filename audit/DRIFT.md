# Drift alarm (auditor step 6): risk-adjusted CUSUM v the old 8-point rule

_Built 2026-11-24 18:14 UTC on the step-5 walk-forward picks (80,729, Jul 2017 – Nov 2026)._

CUSUM watches for a slump where the odds of winning halve (R = 0.5: a 90% pick really ~82%). The alarm level h is set by simulation so a calibrated system rings falsely about once per 3,000 picks.

| Picks watched | h | CUSUM alarms | per 1,000 picks | gap in next 300 after alarm | Old rule alarms | per 1,000 | gap after |
|---|---|---|---|---|---|---|---|
| all 🟢 picks (80,729) | 4.25 | 7 | 0.09 | +1.1% (7) | 232 | 2.87 | +1.3% (232) |
| underdog +3 (73,140) | 4.00 | 7 | 0.10 | +1.5% (7) | 235 | 3.21 | +1.3% (235) |
| team to score (6,584) | 4.25 | 0 | 0.00 | +nan% (0) | 60 | 9.11 | +1.4% (56) |
| Over 1.5 (923) | 4.25 | 1 | 1.08 | -5.0% (1) | 14 | 15.17 | -3.5% (10) |

**Power test:** a real slump is started on purpose (same picks, odds of winning halved). Median picks until the alarm rings:

| Picks | Real hit rate during the slump | CUSUM rings after | Old rule rings after |
|---|---|---|---|
| all 🟢 picks | 82% instead of 90% | 99 picks | 44 picks |
| underdog +3 | 82% instead of 90% | 95 picks | 44 picks |
| team to score | 81% instead of 89% | 92 picks | 29 picks |
| Over 1.5 | 81% instead of 90% | 94 picks | 44 picks |

## How to read this
- **Fewer alarms on history = fewer false scares** (the rule never changed across these seasons, so most alarms there are noise).
- **Gap after alarm near 0** = the alarm was noise: the next 300 picks were fine.
- **Power**: how fast a REAL slump is caught. The CUSUM should catch it fast while ringing far less on noise.
- Live: `python3 audit/drift.py live` runs the CUSUM on the live 🟢 picks and the frozen ledger every audit run.

## Live CUSUM (h = 4.25), 2026-12-02 18:10 UTC
- live sent 🟢 picks: 71 picks · CUSUM now 0.27 of 4.25 · no alarm
- frozen ledger, chosen: 212 picks · CUSUM now 1.09 of 4.25 · no alarm
