# Pre-registered test: the market council (the list Bayo receives)

**Registered 25 Nov 2026 (this file's first commit on GitHub is the timestamp). Do not edit; edits are visible in git and void the test.**
Paper only. Audit: `audit/council_audit.py` (report: `audit/COUNCIL_AUDIT.md`).

## What is tested
- **The council as it is sent**, version by version: `audit/live/` mirrors the original bot's live code every run (Bayo: "always
  Update"); every frozen bid records the council version. Code changes do NOT void this test; results are also reported per version.
- **Samples:** the first **300 settled 🟢 legs** (`chosen_green`) and the first **100 settled 💎 legs** (`chosen_value`) in
  `audit/council_ledger.jsonl`, frozen before kick-off, from 25 Nov 2026.
- **"Said"** = the lower of our chance and the market's chance (our chance alone when there is no market check).
- **Return** = paper stake 1 per leg at the SportyBet price frozen before kick-off.

## Predictions
| # | Prediction | Pass if |
|---|---|---|
| C1 | 🟢 legs are calibrated | hit rate within **±4 points** of the average "said" (300 🟢) |
| C2 | 🟢 legs make no reliable profit at SportyBet's price | the 95% bootstrap range of the return **includes 0** (300 🟢) |
| C3 | The 💎 "+5% value" is not real | the 95% range of the 💎 return **includes 0 or is below 0** (100 💎) |
| C4 | A market check matters | 🟢 legs **without** a market check fall short of what was said by more than those **with** one (if 50+ of each) |
| C5 | No closing-line edge | the 95% range of the chosen legs' CLV **includes 0** (100+ legs with both prices) |

If C2 or C3 fail on the positive side (range entirely above 0), that is the first evidence of real money in the council; it would
still need Bayo's approval before anything beyond paper. **Reporting:** progress only until each sample is complete; one verdict each.
