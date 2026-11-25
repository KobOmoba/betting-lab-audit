# Pre-registered test: which council members add value? (auditor's third review, point 3)

**Registered 25 Nov 2026, before any council bid has settled. Do not edit; edits are visible in git.**
Paper only. Data: every bid in `audit/council_ledger.jsonl` (chosen AND not chosen), settled in `audit/council_results.jsonl`.
Report: "Per council member" in `audit/COUNCIL_AUDIT.md`. Goal: **prune** the council, not only grade it.

## Sample
For each market bot, the first **200 settled bids** with both our chance and the market's chance, from 25 Nov 2026.
Bots that never reach 200 get no verdict.

## Tests (per bot; Holm correction across the bots that reach 200)
| # | Question | Measure | Verdict |
|---|---|---|---|
| K1 | Does our number know more than the market for this bot? | Brier(ours) − Brier(market), paired, 95% bootstrap range | Range above 0: **our number is worse** (use the market's number for this bot). Range below 0: **adds information** (keep). Range includes 0: no difference |
| K2 | Does this bot make money at SportyBet's price? | return of all its bids at the frozen SportyBet price, 95% bootstrap range | Range below 0 and K1 not "adds information": **remove from 💎 value choices** |

## Expected (written now)
From the history (`audit/DEEPER.md`, `audit/MARKET.md`), K1 will show the market as at least as good as us for most bots,
and K2 will be below 0 or include 0 for most bots.

## Limits
Closing prices are read only for chosen legs, so per-bot CLV is reported where there are enough chosen legs but is not a verdict.
Any change to the live council is Bayo's decision.
