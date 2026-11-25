# Betting bot audit: final report

**25 November 2026 · prepared for Bayo · paper money research**
Covers the independent auditor's five reviews, everything built and found, the changes applied to the original bot, and the proof tests still running. Detailed numbers: `AUDIT_PLAN.md`, `AUDIT_OUTCOME.md` and the `audit/` reports in this repo.

---

## 1. Is the audit finished?

| Part | Status |
|---|---|
| The auditor's 8 steps | ✅ **Finished** (24 Nov) |
| The auditor's second review (deeper cuts, bonus model, cup root cause, second referee) | ✅ **Finished** (25 Nov) |
| Your decisions A–G applied to the original bot | ✅ **Done**, live from the 25 Nov 11:17 run |
| The auditor's third review (verdicts, robustness, execution) | ✅ **Answered** (25 Nov): section 10 |
| The auditor's fourth review (capturability, fair-price bias, fallback) | ✅ **Answered** (25 Nov): section 11 |
| The auditor's fifth review (power switch, decision chain) | ✅ **Answered** (25 Nov): section 12 |
| Owner's tests after review 5 (power dry run, the price question, third witness) | ✅ **Done** (25 Nov): section 13 |
| Council audit (the list you receive) | ✅ **Built** (25 Nov): runs on every audit run |
| World data for the audit copy | ✅ **Finished** (25 Nov): 66,250 games this season |
| Proof tests that need real games | ⏳ **Running**: verdicts in a few weeks (section 6) |

---

## 2. The verdict

> **The 🟢 picks are safe and honest, but they are not value. The bookmakers' market already knows what our bot and model know.
> Money can only come from the PRICE: a bookmaker paying more than a pick is really worth.**

- **Safe and honest:** 112,521 past games rebuilt with no hindsight: the rule said 90% and won 92%, every season 2017–2026.
- **Two real witnesses:** where we pick, the bot and model agree only weakly (rank correlation 0.12–0.21); when both agree, picks win more.
- **No edge over the market:** at the same market chance, the picks our filter accepted won no more often than the ones it rejected.
- **Strategy:** the bot is a **safety screen plus a price-taker**, and it is now judged by price, not by hit rate.
- **Future = execution, not prediction:** the only documented money-making condition is the **best price** on strong favourites.

---

## 3. What was built (the original bot was not touched during the audit)

- **betting-lab-audit**: a private copy of the betting lab, run by its own audit bot at 12:07 and 18:07 Nigeria time.
  It never sends Telegram and never writes to aios.
- **Tamper-proof logs**: every judged market (picks and rejects) frozen before kick-off; SportyBet prices; results; all hash-chained.
- **Reports**: calibration, two-witness test, walk-forward backtest, CUSUM drift alarm, market-as-witness, deeper cuts, bonus model.
- **Council audit** (your request, 25 Nov: "always Update"): on every run the audit copy mirrors the original bot's **current**
  market council (read-only, Telegram locked). Every bid from the 24 market bots is frozen before kick-off with its council version;
  closing prices, results and the return at SportyBet's price are recorded. First run: 172 bids, 6 chosen (4 🟢, 2 💎).

---

## 4. What we found

**The auditor's 8 questions**

| # | Question | Answer |
|---|---|---|
| 1 | Proof picks were made before kick-off? | Yes: frozen, chained logs; GitHub's clock is the outside witness |
| 2 | Does the price move our way (CLV)? | Collecting. First sign (15 legs): −0.5% (range −1.8% to +0.4%), i.e. no edge |
| 3 | Do 85% picks win 85%? | 71 live picks: said 89%, won 90% |
| 4 | Two witnesses or one? | Two: agreement wins more (team to score 91% v 87% model-only v 80% bot-only) |
| 5 | Out-of-sample? | Walk-forward 2017–2026: said 90%, won 92%; every season 91–92% |
| 6 | Is the drift alarm more than noise? | The old 8-point rule: 232 alarms in 9 years, all noise. CUSUM: 7 |
| 7 | Do we beat the market's own number? | No. The market is the best-calibrated witness |
| 8 | Pre-registered test? | Registered 24 Nov 18:30 UTC (section 6) |

**Second review**

| Question | Answer |
|---|---|
| Where does the market beat us? | Over 1.5 at short prices (−2.4% at the fair close); elsewhere it is about even |
| Where should the 85% bar sit? | Raising it lifts the hit rate (85% → 95%) but not the return: the bar sets safety, not edge |
| Full calibration per market | Over 1.5 over-confident (says 87–92%, wins 83–86%); bot over-confident on away team to score (says 91%, wins 80%); the market is calibrated everywhere |
| Do better prices exist? | Across all bookmakers, the best price beat the sharp fair price on 11–20% of strong-favourite legs |
| The SportyBet bonus | 4.8% (4 legs) to 22.2% (12 legs) ≈ 1.2–1.8% per leg, against a SportyBet margin of 3.7–8.3% per leg; legs must be 1.20+ |
| Cup "100%" | Not a model problem: cups have no model; the "100%" was a team's raw 30-of-30 record, and the cap was skipped for cups |

---

## 5. What was changed in the original bot (your approval, 25 Nov)

| # | Decision | What it does now |
|---|---|---|
| A | Safety screen + price-taker | The list says so; the system is judged by price |
| B | Value against the market | The market's own chance (average of many bookmakers) is read for every pick; value = lower of (ours, market's) × SportyBet price − 1; 🟢 needs both at 85%+; 💎 needs a market check |
| C | Over 1.5 and away team to score | Over 1.5 counts 4 points lower; away team to score uses the model's number |
| D | Drift alarm | CUSUM replaces the 8-point rule; it alerts only on a new, recent alarm. Now: 0.70 of 4.25 |
| E | Cups | Raw records pulled toward an average (30/30 → 94%); capped at 96.5% like leagues |
| F | More bookmakers | 8 Nigerian bookmakers compared through a public comparison site (Bet9ja, BetKing, MSport, MelBet, Mozzart, NairaBet, 1xBet, SportyBet); the list shows "💰 <bookmaker> pays <price>" when one beats SportyBet; logged, selection unchanged |
| G | SportyBet bonus | No tickets built around the bonus until its test passes |

- Every change was dry-run tested on a scratch copy with Telegram off, merged with the other chat's work, and written into the
  RULEBOOK (section L, rules 64–70).
- **Not usable:** Bangbet (routes our server to its Kenya/India book), MSport direct (hides prices), 1xBet direct (bot check;
  not bypassed), Bet9ja / BetKing / NairaBet / Betano direct (block automated visitors).

---

## 6. Proof tests still running (live numbers, 25 Nov)

| Test | Now | Verdict when |
|---|---|---|
| **Pre-registered 500 🟢 picks** (6 predictions: calibrated ±4, 87%+, no edge over price, beats near-misses by 2+, Over 1.5 over-confident, no CUSUM alarm) | 0 of 500 (sample starts with 25 Nov picks); engine fingerprint unchanged | ≈ 3–5 weeks |
| **Pre-registered bonus test** (100 paper tickets, 4 predictions; early stop at 30) | No qualifying ticket yet. Verdict on current numbers: **no cell clears the margin** | Early stop at 30 tickets |
| **CLV at SportyBet + second referee** (multi-bookmaker closing price) | 15 legs: −0.5% average | Hundreds of legs: a few weeks |
| **Best Nigerian price v SportyBet** | Logging starts with today's list | Your decision in ~2 weeks |
| **Calibration of the frozen log** | 4 settled | Grows daily |
| **CUSUM alarm** | No alarm | Ongoing |
| **Line-shopping decision** (15%+ of legs with best Nigerian price ≥ fair + 2% → shop; else SportyBet only) | Log starts with today's chosen legs | 100 legs or 4 weeks |
| **Council members** (per bot, 200 bids each: does our number beat the market's? money at SportyBet's price?) | Table live in COUNCIL_AUDIT.md | Per bot, at 200 bids |
| **Council test** (5 predictions C1–C5: 🟢 calibrated ±4, no reliable profit, 💎 value not real, legs without a market check fall shorter, no closing-line edge) | First freeze: 4 🟢, 2 💎; 3 of the 4 🟢 had no market check | After 300 🟢 and 100 💎 legs |

---

## 7. Problems and risks to know

- **The audit copy covered fewer games than the original** (13 of the 19 legs on your 24 Nov ticket were not in its data).
  **Fixed:** the copy built its own world data (66,250 games this season) and refreshes it every Sunday night.
- **🟢 legs without a market check:** where BetExplorer has no prices (e.g. Kenya, Egypt, Russia), the council sends 🟢 on our number
  alone. The council audit reports these separately (prediction C4).
- **Usage limit:** on 24 Nov the audit bot hit the account's 5-hour usage limit, so 15 closing prices (read on time) reached GitHub after
  kick-off. They are now **excluded** from CLV, and closing prices are pushed to GitHub straight after each read.
  Long "stay on" runs, now including the council audit, share the same limit as everything else.
- **The comparison site is for sale** and may disappear; it covers only the top 5 European leagues and match markets. It feeds only the
  Nigerian price comparison (the CLV referee is football-data). Backup **tested and running**: Sporelo (6 Nigerian books, every book's price).
- **Small samples:** every live number above is too small to judge yet. That is why the tests are pre-registered.

---

## 8. What is next

1. **Nothing to decide today.** The tests run themselves; the audit bot settles, prices and reports on every run.
2. **Within 4 weeks:** the line-shopping verdict (rule fixed in LINESHOP_PREREG.md). This is where the next month's effort goes.
3. **At 500 picks:** the pre-registered verdict, reported as it is, passes and failures alike.
4. **After 300 🟢 and 100 💎 council legs:** the council verdict (C1–C5).

---

## 9. Independent proof, and limits

- **Proof beyond the bot and Claude:** the market's closing price (Pinnacle; multi-bookmaker average where Pinnacle is missing),
  official results (football-data, FotMob), hash-chained timestamps before kick-off, out-of-sample tests, pre-registration, and
  scripts anyone can rerun for the same numbers.
- **Limits:** the large history tests cover the main European leagues; markets other than 1X2 / Over 2.5 use a fit to closing prices;
  the SportyBet bonus table was read on one slip and SportyBet calls it "dynamic".

---

## 10. The auditor's third review (25 Nov), in short

| # | Ask | Answer |
|---|---|---|
| 1 | Bonus as a verdict | **No cell clears the margin:** bonus ≤ 1.8% per leg; SportyBet's qualifying legs are −5.0% per leg v the market's fair chance. Early stop at 30 tickets added |
| 2 | Develop the best-price finding | Strong favourites whose **best world price** beat sharp fair won at the fair rate: **+4.9%** at that price (95% +0.3% to +9.3%); at fair + 2%: +11.5%. All 1X2 favourites, not Over 1.5. It is shrinking (30% of legs → 10–14%) and sits at outlier soft books. Line-shop rule pre-registered |
| 3 | Prune the council | Per-bot test pre-registered (200 bids per bot; our number v the market's; money at SportyBet's price) |
| 4 | "No edge", cell by cell | In all 12 🟢 cells the picks equal unfiltered markets. New: the fair-price method flatters short prices by about 2 points everywhere |
| 5 | Fallback referee | The CLV referee is football-data (independent). Nigerian prices: no tested free fallback yet (candidate Oddspedia) |
| 6 | Late 24 Nov prices | Read on time, saved late: 15 shadow legs now excluded; closing prices are pushed at once from now on |
| 7 | Same caveat for good news | Correlations 0.13–0.28 and the two-witness gains (+3.9 to +10.6 points) have tight ranges in main leagues; untested in world leagues and cups |

**Corrections we made to the review:** the 11–20% figure is world bookmakers, not the Nigerian ones; a price above the sharp fair price is already positive expectation (the bookmaker's own margin no longer matters); the 24 Nov prices were read on time. Details: `audit/REVIEW3.md`.

---

## 11. The auditor's fourth review (25 Nov), in short

> **The project's future hinges on one question: is the world best-price edge capturable at Nigerian books, at usable stakes,
> without account limits?**

| # | Ask | Answer |
|---|---|---|
| 1 | Capturability | Now logged: every Nigerian book's price, re-read ~20 min before kick-off (still there?), outlier flags. **Stake limits and account limits cannot be logged on paper**; that needs a small real-money trial, Bayo's decision, only if line-shopping passes |
| 2 | Fair-price bias v Decision C | Measured on 151,298 matches: the method used now under-rates strong favourites by 2–5 points; the power method is within ~1 point. **C stands** (derived from real results, not fair price). Switching the bot's value formula to the power method is **for Bayo to approve** |
| 3 | Execution and pruning rules | Execution rule pre-registered (best non-outlier book, flat stake, fallback at close). Pruning rule was already fixed (per-bot Brier v market, Holm) |
| 4 | Test the fallback now | Oddspedia blocks automated reading (ruled out). **Sporelo works** (public, 6 books, all markets we need except team totals) and runs in parallel from today |
| 5 | Full calibration matrix | Already published: `audit/DEEPER.md` section C (6 markets × 8 bands × 4 witnesses) |

**One decision for Bayo (no rush):** switch the bot's market number to the power method, which is better calibrated on short prices.
Details: `audit/REVIEW4.md`, `LINESHOP_PREREG_ADDENDUM.md`.

---

## 12. The auditor's fifth review (25 Nov), in short

| # | Ask | Answer |
|---|---|---|
| 1 | Power switch v the 500-pick test | **Unaffected:** the 500-pick test uses the audit copy's frozen engine (no consensus.py). Changes go live only in the original bot |
| 2 | Make the switch falsifiable | Keep/revert rules fixed (POWER_SWITCH_PREREG.md): both methods on the same bids for 4 weeks; revert if power's Brier is clearly worse or favourites are less calibrated |
| 3 | Sporelo's gap | **Neither** free source has team totals or combinations. Line-shop verdict covers match markets only. Most 🟢 legs are team totals, so its sample will be small |
| 4 | Is the edge shrinking? | Mostly a data-source break in 2019, not a trend; 13–26% a season since 2019. 2025 (part season): 8%, the lowest yet. Watch item |
| 5 | Conditional chain | Written (CHAIN_PREREG.md): paper line-shop → 20-leg minimum-stake capturability trial placed by Bayo himself → Bayo decides. Each link needs Bayo's written OK |

**Decision waiting for Bayo:** switch the original bot to the power method (the auditor recommends yes), with the side-by-side check running in the audit copy.

---

## 13. After the fifth review: tests asked for by the owner (25 Nov)

**A. Power method dry run** (`audit/POWER_DRYRUN.md`): two copies of the live council, games of 26 Nov, same prices; only the margin removal differs. Market chance moved −3.6 to +4.0 points (favourites up, long shots down); **picks identical**; no bid crossed the 🟢 or 💎 line. One day cannot show better prediction; the keep/revert rule (`POWER_SWITCH_PREREG.md`) needs 4 weeks side by side. **Found:** a present-bot 🟢 leg (Barcelona SC v Ind. del Valle, Ecuador) was matched to SportyBet's "Barcelona v Celta" at 3.00, a different match. Reported to the original bot's chat.

**B. "No ticket" on 25 Nov evening is the council working, not broken.** 166 bids across 28 games; 22 legs reached 85%, but SportyBet paid 1.02–1.13 on them, below fair (e.g. Inter to score: chance 88–92%, paid 1.05, fair about 1.09). Only 1 leg was fairly priced. The pre-audit value formula gives the same single leg, so the audit's changes did not cause it.

**C. The owner's question: "is Team A to win at this price a good deal?"** The council bids only at 85%+, so a 60–70% favourite is never asked. On 25 Nov, from 6 Nigerian bookmakers: **Inter to win 1.47** (chance 68%, fair 1.48, SportyBet best price) and **Bayern to win at Lille 1.65** (chance 60%, fair 1.66). Both fair; with the favourite bias of the fair-price method, both slightly better than fair.

**D. "Am I letting my opponent tell me the value?"** No: the market's number is accepted only because it was checked against 112,521 final scores (said 87% → won 88–89%; 92% → 94%), and where it is wrong (strong favourites, 2–5 points too low) is exactly where the audit hunts.

**E. Third witness, "our analysis"** (owner: "Keep our own analysis as the 3rd after the model, the bot"), `audit/ANALYSIS_WITNESS.md`. Form (last 19), home team's last 10 home games, away team's last 10 away games, last 6; walk-forward on 83,411 league games, 2019–2026:

| Witness | Brier, home win | Brier, away win |
|---|---|---|
| Market (power) | **0.2186** | **0.1895** |
| Model | 0.2262 | 0.1954 |
| Our analysis | 0.2283 | 0.1971 |
| Bot | 0.2352 | 0.2030 |

- Calibrated (said 64% → won 64%; 74% → 77%). Better than the bot, slightly behind the model; the market stays best.
- Once model, bot and market are known it still adds a little (likelihood-ratio 4.6 home, 5.2 away), with a **negative** weight: the market **over-reacts to form**. Small and borderline; it needs live confirmation before anything is built on it.
- **Next (owner's OK pending):** add it to the live council as the third witness, starting with the "Team A beats Team B, at what price?" question.

**Questions for the auditor:**
- **Q1.** Is a small contrarian form signal (market over-reacts to form) worth a pre-registered live test?
- **Q2.** Should win markets at 60–85% be judged only on price (market fair v SportyBet), with our three witnesses as a safety screen?
