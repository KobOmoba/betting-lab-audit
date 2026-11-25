# Addendum to the bonus test: verdict now, early stop (auditor's third review, point 1)

**Registered 25 Nov 2026, before any qualifying ticket existed** (`audit/BONUS.md`: "no day yet with 4+ qualifying legs").
`BONUS_PREREG.md` is unchanged; this file only adds an early stop. Do not edit; edits are visible in git.

## The verdict on current numbers
**No cell clears the margin.** The bonus is worth at most **1.8% per leg** (9 legs); every other leg count gives less.
SportyBet's price on the qualifying legs (1.20–1.50) is worth **−5.0% per leg** against the market's fair chance
(41 frozen council bids, 25 Nov), and −3.3% across all 78 bids that had both prices. Adding the bonus still leaves
about **−3% per leg**. Even the favourite bias in the fair-price method (about +2% on short prices, see `audit/REVIEW3.md`) does not close the gap.

## What the test still asks
SportyBet calls its bonus table "dynamic". The open question is therefore: **does the table, or SportyBet's pricing,
ever clear the margin?** That is an empirical question, so the test keeps running, with this early stop:

## Early stop (futility)
- At **30 qualifying tickets**, compute each leg's frozen value: SportyBet price × market fair chance × (1 + bonus)^(1/legs) − 1.
- If the **upper end of the 95% bootstrap range** of that per-leg value is **below 0**, stop. The verdict is "the bonus does not beat
  the margin" (B4 recorded as passed by futility), and no outcomes are needed.
- Otherwise continue to 100 tickets exactly as `BONUS_PREREG.md` says.
- If SportyBet's bonus table is seen to change, recompute the grid; the test continues.
