# Pre-registered: keep the 25 Nov changes, or roll back completely?

**Registered 25 Nov 2026, before any leg of the test exists. Do not edit; edits are visible in git.**
Bayo, 25 Nov: *"Am ready to give you the go ahead but if i don't see any improvement them am rolling back everything we did today. A complete rollback."*

## What is compared
- **New:** the original bot's live council as it runs from 26 Nov, with today's changes and the ones Bayo approved today (market-checked value,
  third witness "our analysis", the win-and-price question, power margin removal), mirrored read-only every audit run.
- **Rollback:** the original bot's code at **aios `ca47296`** (25 Nov 06:52 UTC, the last commit before today's audit changes), stored in
  `audit/old_src/`, run in the audit copy **on the same days, with the same lists, Telegram locked**.
- Both freeze every chosen leg before kick-off (`audit/council_ledger.jsonl`, `audit/council_old_ledger.jsonl`); results come from FotMob.

## The test
- **Period:** legs sent from **26 Nov to 15 Dec 2026**. **Verdict on 16 Dec 2026** (before the subscription renews on 20 Dec).
- **Main measure:** total **paper profit**, staking 1 unit on every leg each version sends, at the SportyBet price frozen before kick-off.
  A day with no legs is a day with no loss.
- **Keep the changes** if the new version's total profit is **at least** the rollback version's **and** the new 🟢 legs win within 4 points of what
  they said (safety).
- **Otherwise: complete rollback** of `aios/betting-lab` to `ca47296`. Note: this also removes the betting chat's own fixes made after 06:52 that day
  (coverage, cup games, wording).
- Report: `audit/IMPROVEMENT.md`, refreshed every run. Progress only until 16 Dec, then one verdict.

## Honest limit
Three weeks is a small sample; luck can decide it. The verdict is the rule Bayo set, applied as written.
