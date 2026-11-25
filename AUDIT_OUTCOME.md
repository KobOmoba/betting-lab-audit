# Betting bot audit: outcome and recommendations

**Version 2 · 25 November 2026 · prepared for Bayo · paper money research**
Covers the independent auditor's first report and second review. Full numbers in `AUDIT_PLAN.md` and the `audit/` reports.

---

## 1. Headline strategy

> **The bot's value is not prediction. It is (a) a safety screen and (b) price discovery.**
> The closing market already knows everything our bot and model know. So the bot's future is as a
> **disciplined price-taker with a safety filter**: find the safe legs, then take them only where a bookmaker
> pays more than the sharp closing price says they are worth.

Everything below follows from that.

---

## 2. The verdict in six lines

1. **The 🟢 picks are safe and honest.** 112,521 past games, rebuilt with no hindsight: said 90%, won 92%, every season 2017–2026.
2. **Bot and model are two real witnesses.** In the pick zone their rank correlation is only 0.12–0.21, so agreement carries real information.
3. **But the market already has that information.** At the same closing-market chance, the picks our filter **accepted** won no more often than the ones it **rejected** (−1.1 to +0.4 points).
4. **So the picks are safe, not value.** Money can only come from the **price**.
5. **Better prices do exist, sometimes:** among strong favourites, the best bookmaker price beat Pinnacle's fair closing price on **11–20% of legs** (average +1.2% to +1.9% when it did).
6. **The SportyBet bonus does not cover SportyBet's margin** on our markets: the bonus is worth about 1.4–1.8% per leg; the margin is **3.7–8.3%** per leg.

---

## 3. What was built (the original bot was never touched)

- Private repo **betting-lab-audit**: a copy of the betting lab run by its own **audit bot**, at 12:07 and 18:07 Nigeria time.
- It **never messages Telegram** (all send routes locked) and **never writes to aios**. Original bot: **0 changes**.

---

## 4. The auditor's 8 questions

| # | Question | Answer | Status |
|---|---|---|---|
| 1 | Proof picks were made before kick-off? | Every judged market (picks **and** rejects) frozen before kick-off in a tamper-proof chained log; GitHub's clock is the outside witness | ✅ live |
| 2 | Does the price move our way (CLV)? | SportyBet price read at pick time and ~20 min before kick-off; **plus a second referee**: the multi-bookmaker closing price from football-data | ✅ collecting |
| 3 | Do 85% picks win 85%? | 71 live picks: said 89%, won 90% | ✅ |
| 4 | Two witnesses or one? | Two: pick-zone correlation 0.12–0.21; agreement wins more (team to score 91% v 87% model-only v 80% bot-only) | ✅ |
| 5 | Out-of-sample? | Walk-forward 2017–2026: said 90%, won 92%, every season 91–92%; hold-out bar gives the same | ✅ |
| 6 | Is the drift alarm more than noise? | Old 8-point rule: 232 alarms in 9 years (noise); CUSUM: 7, still catches a real slump in ~5 days | ✅ |
| 7 | Do we beat the market's own number? | **No.** The market is the best-calibrated witness; our numbers add nothing once it is known | ✅ answered |
| 8 | Pre-registered test? | 6 predictions for the next 500 🟢 picks, fixed 24 Nov 18:30 UTC, engine fingerprinted | ✅ running |

---

## 5. The second review: deeper answers

**a) Where does the market beat us?** (🟢 picks, return at the market's no-margin closing price)
- **Over 1.5 at short prices (1.05–1.15): −2.4%**: our worst market is also where we are most wrong.
- Home team to score at 1.15–1.30: −0.4%; away team to score at 1.00–1.05: −1.0%.
- Elsewhere the small "returns" (+0.6% to +3.7%) are inside the conversion error, so they are not an edge.

**b) Bot v model in numbers (Spearman rank correlation)**

| Market | All games | Pick zone (either 80%+) | 🟢 picks |
|---|---|---|---|
| Over 1.5 | 0.75 | 0.21 | 0.19 |
| Home team to score | 0.58 | 0.12 | 0.22 |
| Away team to score | 0.58 | 0.17 | 0.20 |
| Underdog +3 | 0.50 | 0.50 | 0.41 |

Moving the bar from 80% to 92% raises the hit rate (85% → 95%) but not the return (+1.6% to +2.2% at every bar): **the bar sets safety, not edge.**

**c) Full calibration curves per market** (every judged market, not just picks) show what the aggregate hid:
- **Over 1.5:** model and bot both over-confident above 85% (say 87% → win 83%; say 92% → win 85%). Market calibrated (87% → 89%).
- **Away team to score:** the **bot** is badly over-confident at the top (says 91% → wins 80%; says 98% → wins 87%). The model is fine.
- **Home win:** the bot is far under-confident in the middle (says 63% → wins 82%).
- **The market is calibrated in every market and every band.**

**d) Rejected v accepted at the same market chance**

| Market chance | Accepted 🟢 won | Rejected won |
|---|---|---|
| 85–88% | 88% | 88% |
| 88–91% | 90% | 91% |
| 91–94% | 93% | 94% |
| 94–97% | 96% | 96% |

The filter adds nothing the market doesn't already know. It is a good safety screen, not an edge.

**e) How often is a better-than-sharp price on offer?** Strong 1X2 favourites, best price across all bookmakers v Pinnacle's fair close:
80–85% chance: **20.4%** of legs (+1.9% when it does) · 85–90%: **17.1%** (+1.7%) · 90%+: **11.5%** (+1.2%).
That needs **many bookmakers**. With SportyBet alone it will be far rarer; the live second referee now measures exactly that.

**f) First sign from SportyBet (24 Nov, 16 legs):** on lower-league team-to-score legs, SportyBet's own chance after its margin was **76–88%**, lower than our 85–90%. If the sharp close agrees with us on those games, SportyBet was paying **above** true value there. The second referee will tell (football-data publishes closing prices a few days after the games).

**g) The SportyBet bonus, with real numbers** (read from SportyBet's own betslip, logged out, nothing placed):

| Legs | 4 | 5 | 6 | 7 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| Bonus (% of winnings) | 4.8% | 7.2% | 9.6% | 12% | 15% | 19.8% | 22.2% |
| Most each leg may be below fair to break even | 1.2% | 1.4% | 1.5% | 1.6% | 1.7% | 1.8% | 1.7% |

- SportyBet's margin on our markets: **3.7–8.3% per leg**, so the bonus gives back only a quarter to a half of it.
- **Only legs priced 1.20+ qualify**, and most 🟢 legs are 1.05–1.18.
- The bonus can only pay where the TRUE chance is clearly above SportyBet's own. A pre-registered test (`BONUS_PREREG.md`, 4 predictions, 100 paper tickets) now measures it.

**h) Cup picks showing "100%": the real cause**
- Cup games have **no model at all** (no league table to fit one on).
- The "model" slot is the team's **raw record**: Al Nassr scored in 30 of its last 30, so it reads 100%.
- The "bot" slot is the price-band table, which is really the market's view.
- The 96.5% cap is skipped for cups on purpose. The cap would hide the symptom; the real fix is to pull the raw record toward an average (about 10 "average" games added) **and** cap cups like leagues.

---

## 6. Problems found

| Problem | Evidence | Size |
|---|---|---|
| No edge in the selection | Accepted = rejected at the same market chance; following the market does as well | Big: decides where money can come from |
| SportyBet margin > bonus | Margin 3.7–8.3% per leg; bonus ≈ 1.4–1.8% per leg; 1.20 minimum | Big |
| Over 1.5 over-confident | Says 87–92%, wins 83–86%; market right; −2.4% at short prices | Medium |
| Bot over-confident on away team to score | Says 91–98%, wins 80–87% | Medium |
| Drift alarm cries wolf | 232 false alarms in 9 years | Medium |
| Cup "100%" | Raw record, no model, cap skipped | Small, but wrong |
| 1xBet unreadable | Cloudflare bot check | Small: second referee covers CLV |

---

## 7. Recommendations (in order)

1. **Adopt the headline strategy:** the bot is a safety screen plus a price-taker. Judge it by price (CLV, beat-the-close), not by hit rate.
2. **Price-aware play:** take a leg only when SportyBet pays more than the **sharp** fair price (the market's number when it is higher than ours). Expect few legs; those are the only ones with a chance.
3. **Line-shop:** the edge in (5e) needs several bookmakers. Find which bookmakers open to Nigeria can be read legitimately (public pages, no bot-check bypass) and add them.
4. **Over 1.5:** use the market's number (about 86%), fair price ~1.16; drop it at short prices.
5. **Away team to score:** use the model's number, not the bot's.
6. **Cups:** shrink the raw record toward an average and cap at 96.5%.
7. **Replace the 8-point drift alarm with CUSUM.**
8. **The bonus:** do **not** build tickets around it until the pre-registered test (100 paper tickets) says it beats the margin.
9. **Leave both pre-registered tests alone** until their verdicts (500 picks; 100 bonus tickets).

---

## 8. Independent proof

- **The market's closing price** (Pinnacle; multi-bookmaker average where Pinnacle is missing): the adversarial referee.
- **Official results:** football-data and FotMob, not our own logs.
- **Timestamps before kick-off:** hash-chained logs; daily heads on GitHub.
- **Out-of-sample:** every past number rebuilt from earlier games only.
- **Pre-registration:** two tests fixed before their data exist (500 🟢 picks; 100 bonus tickets).
- **Reproducible:** `audit/witnesses.py`, `walkforward.py`, `drift.py`, `market.py`, `deepen.py`.

## 9. Honest limits

- The big history tests cover the main European leagues; world leagues and cups only appear in the live logs.
- The market's chances for Over 1.5 / team to score / handicap come from a fit to the 1X2 + Over 2.5 closing prices.
- The bonus table was read on one slip; SportyBet says it is "dynamic" (it may change with leagues and markets).
- Live CLV, the second referee and both pre-registered tests need weeks before they mean anything.

---

## 10. Decisions for Bayo (nothing changed on the original bot until you say so)

| # | Decision | My recommendation |
|---|---|---|
| A | Adopt "safety screen + price-taker" as the bot's strategy | **Yes** |
| B | Price-aware play against the sharp fair price | **Yes** |
| C | Over 1.5 at the market's number; away team to score from the model only | **Yes** |
| D | CUSUM drift alarm instead of the 8-point rule | **Yes** |
| E | Cup fix: shrink the raw record and cap at 96.5% | **Yes** |
| F | Research legitimate multi-bookmaker prices (line-shopping) | **Yes** |
| G | No bonus-built tickets until the bonus test passes | **Yes** |
