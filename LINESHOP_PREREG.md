# Pre-registered decision: line-shopping across Nigerian bookmakers (auditor's third review, point 2)

**Registered 25 Nov 2026, before the audit's own best-price log has any rows. Do not edit; edits are visible in git.**
Paper only. Data: `audit/books_compare.csv` (best price among 8 Nigerian bookmakers for every chosen council leg, read before
kick-off) joined to `audit/council_ledger.jsonl` (the market's fair chance, frozen before kick-off).

## Why
It is the only positive-expectation condition the audit has documented (`audit/REVIEW3.md`, point 2): in 14 seasons of main
European leagues, strong favourites whose **best price among all bookmakers** beat the sharp fair price won at the fair rate,
so they returned **+4.9%** at that best price (95% range +0.3% to +9.3%). At fair + 2% the return was +11.5%. But that was the
best price among **all world bookmakers**. The question here is whether the **8 Nigerian bookmakers Bayo can use** offer it.

## The rule (fixed now)
- **Leg counts** if its market fair chance is known. **Edge** = best Nigerian price × market fair chance − 1.
- **Sample:** the first **100 such legs**, or **4 weeks** from 25 Nov 2026, whichever comes first.
- **Switch to line-shopping** (judge value and place at the best Nigerian price) **if at least 15% of legs have edge ≥ +2%**,
  with the Wilson 95% range reported. **Otherwise: SportyBet only**, as now.
- **Expectation, written now:** history says only **5.4%** of strong favourites reach fair + 2% even at the best world price,
  so the expected verdict is **SportyBet only**.

## What paper cannot test
Soft bookmakers often limit or void accounts that win. That **payout risk** can only be learned with real accounts, which is
outside this audit. Any real-money step needs Bayo's approval.
