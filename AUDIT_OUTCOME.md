# Betting bot audit: outcome and recommendations

**24 November 2026 · prepared for Bayo · paper money research**
Based on the independent auditor's report (`AUDITOR_REPORT.md`). Full numbers in `AUDIT_PLAN.md` and the `audit/` reports.

---

## 1. The verdict in five lines

1. **The 🟢 picks are safe and honest.** On 112,521 past games, rebuilt with no hindsight, they said 90% and won 92%, every season from 2017 to 2026.
2. **The two witnesses (bot and model) are real.** When both agree at 85%+, picks win more than when only one does.
3. **But the picks have no edge over the bookmakers' closing price.** Simply following the market's own safest outcomes does just as well.
4. **So the picks are *safe*, not *value*.** Money can only come from **the price** (a bookie paying above fair, or the SportyBet acca bonus), never from the selection itself.
5. **Two weak spots:** Over 1.5 is over-confident (says 90%, wins 86%), and the old drift alarm mostly cries wolf.

---

## 2. What was built (the original bot was never touched)

- **New private repo `betting-lab-audit`**: a copy of the betting lab, run by its own **audit bot** in its own session.
- Runs at **12:07 and 18:07** Nigeria time, apart from the original's 11:17 run.
- **Sends nothing to Telegram** (all 5 send routes locked) and **never writes to aios**.
- The original bot's files, schedule and messages: **0 changes**.

---

## 3. The auditor's 8 questions, answered

| # | Auditor asked | What we found | Status |
|---|---|---|---|
| 1 | Can you prove picks were made before kick-off? | Every judged market (picks **and** near-misses) is now frozen before kick-off in a tamper-proof chained log; GitHub's clock is the outside witness. Tamper tests 5/5. | ✅ live |
| 2 | Does the price move your way (CLV)? | Reads SportyBet's own price when we pick and ~20 min before kick-off. First numbers after tonight's games. 1xBet is blocked by a Cloudflare bot check (not bypassed). | ✅ collecting |
| 3 | When you say 85%, do 85% win? | 71 live 🟢 picks: said 89%, won 90%. Honest on average. | ✅ |
| 4 | Two witnesses or one? | 112,521 games: at the top they often disagree, and agreement wins more (team to score 91% v 87% model-only v 80% bot-only). Model is the stronger witness. | ✅ |
| 5 | Out-of-sample proof? | Walk-forward 2017–2026: 80,729 picks said 90%, won 92%; every season 91–92%; a bar learned only from earlier seasons gives the same result. 3.00 tickets landed 39% v 33% expected. | ✅ |
| 6 | Is the drift alarm more than noise? | Old 8-point rule: 232 alarms in 9 years, all noise. New CUSUM alarm: 7, and it still catches a real slump in ~5 days. | ✅ |
| 7 | Do you beat the market's own number? | **No.** Against Pinnacle's closing prices (40,699 picks), the market is the best-calibrated witness; our numbers add nothing once it is known. | ✅ answered |
| 8 | Pre-registered test? | Six predictions for the next 500 🟢 picks written down 24 Nov 18:30 UTC, engine frozen. Verdict only at 500. | ✅ running |

---

## 4. Problems found

| Problem | Evidence | Size |
|---|---|---|
| **No edge in the selection** | Following the closing market's own 85%+ outcomes returns as much as our 🟢 picks; our disagreements with the market carry no information | Big: this decides where money can come from |
| **Over 1.5 over-confident** | Says 90%, wins 86% (steps 4, 5, 7 agree; the market says 85%) | Medium: its fair price is too short (1.11 instead of ~1.16) |
| **Drift alarm cries wolf** | 8-point rule = a false scare about every 17 live days | Medium: false alarms push needless rule changes |
| **Bookie already charges for our safety** | SportyBet prices underdog +3 at 93–98%, above our 92% | Big: most legs are below fair at SportyBet |
| **Cup picks with "model 100%"** | Seen on 24 Nov (e.g. Al Nassr to score, fair price 1.00) | Small but wrong: no model is ever 100% sure |
| **1xBet prices unreadable** | Cloudflare bot check | Small: SportyBet covers the CLV test |

---

## 5. Recommendations (in order)

1. **Treat 🟢 as a safety list, not a money list.** Keep sending it; it is accurate. Stop expecting the selection itself to beat the bookie.
2. **Play a leg only when SportyBet pays at or above fair, with the fair price taken from the market's own number when it is higher than ours.** This is the price-aware rule 60 (suspended in the 24 Nov rollback), made stricter. Expect far fewer legs; those are the only ones with a chance of profit.
3. **Over 1.5: use 86% as its chance**, so its fair price is ~1.16. Play it only at that price or better; otherwise drop it from 🟢.
4. **Replace the 8-point drift alarm with the CUSUM alarm.** Same protection, about 30 times fewer false scares.
5. **Cap cup picks like league picks** (model at most 96.5%), so no pick ever shows a 1.00 fair price.
6. **Next research for real money: the SportyBet acca bonus.** If the bonus on 3.00+ tickets is larger than the margin we lose per leg, that is where an edge can come from. Test it with real bonus percentages.
7. **Leave the pre-registered test alone until 500 picks.** No rule changes inside the audit copy; changes to the original bot are fine and are tested separately.

---

## 6. Independent proof (what shows this is right, beyond the bot and Claude)

- **The market's closing price** (Pinnacle, 88% of step-7 picks): the adversarial referee.
- **Official results**: football-data and FotMob scores, not our own logs.
- **Timestamps before kick-off**: hash-chained logs, each day's head committed to GitHub.
- **Out-of-sample tests**: every past number rebuilt only from earlier games; bars and price tables learned walk-forward.
- **Pre-registration**: predictions fixed before the test picks exist.
- **Reproducible**: anyone with the repo can rerun `audit/witnesses.py`, `walkforward.py`, `drift.py`, `market.py` and get the same numbers.

## 7. Honest limits

- The big history tests cover the main European leagues; world leagues and cups are only in the live logs.
- The market's chances for Over 1.5 / team to score / handicap come from a fit to the 1X2 + Over 2.5 closing prices.
- Live CLV and the frozen-log calibration started on 24 Nov: they need weeks before they mean anything.

---

## 8. Decisions for Bayo (nothing changed until you say so)

| # | Decision | My recommendation |
|---|---|---|
| A | Price-aware play (rule 60, stricter) | **Yes** |
| B | Over 1.5 at 86% / fair 1.16 | **Yes** |
| C | CUSUM instead of the 8-point alarm | **Yes** |
| D | Cap cup picks at 96.5% | **Yes** |
| E | Research the SportyBet acca bonus next | **Yes** |
