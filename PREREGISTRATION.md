# Pre-registered test: the next 500 🟢 picks (auditor step 8)

**Registered 24 Nov 2026 (this file's first commit on GitHub is the timestamp). Nothing below may be changed after that
commit. Any later edit is visible in git history and voids the test.** Paper research only.

## What is tested
- **The picks:** every ledger entry with status `chosen` in `audit/ledger.jsonl`, frozen before kick-off by the audit copy,
  with day **2026-11-25 or later**, in ledger order. The **first 500 that settle W or L** (`audit/results.jsonl`) are the sample.
  Voids and unfound games are skipped, not replaced by choice.
- **The engine is frozen:** the root `*.py` files of this repo had SHA-256 fingerprint
  `29f51ac837401c1f3bee98e717986e57446506b185bcec18e06d1a56e271da1e` at registration. If it changes before the 500th pick,
  the test is reported as **VOID (engine changed)** and restarted with a new registration. The original bot in aios may
  change freely; it is not this test.
- **"Said"** = the 🟢 number = the lower of bot and model on each frozen entry.

## Predictions (written before any of these picks exists)
| # | Prediction | Pass if (at 500 picks) | Based on |
|---|---|---|---|
| H1 | The 🟢 picks are calibrated | actual hit rate within **±4 points** of the average "said" | step 5 (+1.3%), step 3 |
| H2 | The 🟢 picks win at least 87% | hit rate **≥ 87%** | step 5 (92% history, 90% live) |
| H3 | No edge over the market price | average SportyBet CLV of chosen picks: its 95% bootstrap range **includes 0** | step 7 (no edge over the closing market) |
| H4 | The 85% bar earns its keep | chosen picks win **≥ 2 points more** than near-misses (both 80%+, failed a rule), same period | step 4 |
| H5 | Over 1.5 is over-confident | Over 1.5 picks win **less** than said (if at least 30 Over 1.5 picks) | steps 4, 5, 7 |
| H6 | No real slump | the CUSUM drift alarm (h = 4.25, R = 0.5) does **not** ring | step 6 |

The ±4 points in H1 is the 95% range for 500 picks at ~90% (±2.7) widened for same-day clustering (×1.5).

## Reporting rule
- `python3 audit/prereg.py` runs on every audit run and writes `audit/PREREG_STATUS.md`: progress only (n of 500),
  **no pass/fail verdicts before 500**, so nobody is tempted to stop early or move the bar.
- At 500 settled picks it writes the final verdict for H1–H6, once, and the result is reported to Bayo as it is,
  passes and failures alike.
