# Pre-registered check: the "power" margin removal (auditor's fifth review, point 4)

**Registered 25 Nov 2026, before any switch and before any side-by-side result. Do not edit; edits are visible in git.**
The switch itself (`consensus.py` in the original bot) is **Bayo's decision**. This file fixes in advance how to tell if it was right.

## How it is measured (with or without the switch)
Every audit run computes the market's chance for every council bid **both ways** (present = proportional, test = power) on the same prices.
The results come from FotMob. Sample: the first **4 weeks** of settled bids after Bayo's go-ahead.

## Keep or revert
| Check | Keep the power method if |
|---|---|
| P1 Overall | Brier(power) − Brier(proportional), paired 95% bootstrap range, is **not entirely above 0** |
| P2 Favourites (market chance 80%+) | the calibration gap \|said − won\| is **smaller** with power than with proportional |
**Revert** if P1 fails (power clearly worse) or P2 fails. Small samples: if fewer than 300 favourite bids settle, extend by 2 weeks once.

## What the switch does NOT touch
- **The 500-pick pre-registered test is unaffected.** It tests the audit copy's frozen root engine (fingerprint in `audit/PREREG_STATUS.md`),
  which has no `consensus.py`. A switch in the original bot never changes that fingerprint.
- **Decision C** (Over 1.5, 4 points lower) stays: it was derived from real results, not from the fair price.
- The switch date is logged in `audit/council_ledger.jsonl` through the council version stamp (`version` changes the day the code changes).
