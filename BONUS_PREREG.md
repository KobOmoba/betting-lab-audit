# Pre-registered test: can the SportyBet multiple-bet bonus beat the margin? (auditor's second review, point 4)

**Registered 25 Nov 2026 (this file's first commit on GitHub is the timestamp). Do not edit; edits are visible in git and void the test.**
Paper only: nothing is ever placed. Calculator: `audit/bonus.py`. Bonus table read from SportyBet's own betslip on 25 Nov (see the script).

## The calculation (fixed now)
- **EV of a ticket** = Π(q × SportyBet price) × (1 + bonus for n legs) − 1, every leg priced 1.20+.
- **Ticket rule:** each day, every frozen ledger market with status chosen / candidate / other_market_chosen and a SportyBet
  flag price of 1.20+, one per game (highest 🟢 number), kick-off order, at most 12; a ticket only if 4+ legs.
- **q, three ways:** our 🟢 number · SportyBet's own no-margin chance · the sharp closing chance (football-data, main leagues).
- **Sample:** the first **100 such tickets** that settle, from 25 Nov 2026.

## Predictions
| # | Prediction | Pass if (at 100 tickets) |
|---|---|---|
| B1 | With SportyBet's own view of the chances, the bonus never beats the margin | EV (SportyBet's view) < 0 on **every** ticket |
| B2 | Our numbers say "profit" more often than the sharp close agrees | share of tickets with EV(ours) > 0 is **higher** than share with EV(sharp) > 0 |
| B3 | The truth is the sharp close, not us | average realised paper return is **closer** to the average EV(sharp) than to the average EV(ours) |
| B4 | No real edge from the bonus | realised paper return on the 100 tickets: its 95% bootstrap range **includes 0 or is below 0** |

If B4 fails on the positive side (range entirely above 0), the bonus route is worth a careful real-money trial **only after** Bayo approves it.
**Reporting:** progress only until 100 tickets (`audit/BONUS.md`); one verdict at 100.
