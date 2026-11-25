# Addendum to the line-shopping decision: capturability and the execution rule (auditor's fourth review)

**Registered 25 Nov 2026, with 1 leg in the logs and no result known. `LINESHOP_PREREG.md` is unchanged except for the one added
condition below, stated openly. Do not edit; edits are visible in git.**

## The question the test now answers
Not only "how often is a better price on offer?", but **is the world best-price edge capturable at the Nigerian bookmakers Bayo can use?**
The +4.9% (`audit/REVIEW3.md`) is a **world** best-price edge; whether Nigerian books offer it is unknown until this test ends.

## Sources (two, in parallel, so the test survives if one disappears)
SureBetAfrica (`audit/books_compare.csv`, 8 books, best price only) and Sporelo (`audit/sporelo_prices.jsonl`, 6 books, **every** book's
price), both read before kick-off. A leg counts once; its best price is the higher of the two sources.

## Capturability: what paper CAN log (all automatic)
1. **Every book's price**, best and second best (the full execution path).
2. **Still there?** Each chosen leg is re-read ~20 min before kick-off: is the best book's price still on offer? (stale or error lines)
3. **Outlier?** A best price more than **5% above the median** of the other books is flagged as a possible error line.

## What paper CANNOT log
**Stake limits and account restrictions.** They exist only inside a real account's bet slip. The audit never logs in or bets, so this
is out of reach. If the line-shop rule passes, the next step would be a **separate, small real-money trial** whose only purpose is to
record the maximum stake accepted and any account restriction per bookmaker. That trial needs Bayo's decision and is not part of this test.

## Execution rule (fixed now, paper)
- **Book:** the highest price at flag time, skipping prices flagged as outliers; on a tie, SportyBet (already funded).
- **Stake:** flat 1 unit per leg (no sizing on paper).
- **Fallback:** if that price is gone ~20 min before kick-off, take the best remaining price then; if no book is at or above the market
  fair price, no bet.
- **Paper return** of this rule is computed on the same legs as SportyBet-only.

## Added condition (stated openly)
Switch to line-shopping only if **both** hold: (a) the original rule (15%+ of legs with edge ≥ +2%), **and** (b) the paper return of the
execution rule above beats SportyBet-only on the same legs. Condition (b) stops a "frequent but not capturable" edge from passing.
