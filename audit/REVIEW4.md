# Auditor's fourth review: answers

_25 Nov 2026. Scripts: `audit/review3/devig.py`, `audit/sporelo_fetch.js`, `audit/sporelo.py`._

## 1. Capturability, not only frequency
- **Logged automatically from now on:** every Nigerian book's price (best and second best), re-read ~20 min before kick-off (is it still there?),
  and outlier flags (best > 5% above the other books' median = possible error line). See `LINESHOP_PREREG_ADDENDUM.md`.
- **Cannot be logged on paper:** stake limits and account restrictions. They exist only inside a real account. That needs a separate small
  real-money trial, which is **Bayo's decision**, and only if the line-shop rule passes.
- The +4.9% is a **world** best-price edge. Whether it is capturable at Nigerian books is now **the** open question of the project.

## 2 and 6. The fair-price bias: measured, and what it changes
151,298 matches, Pinnacle closing 1X2:

| Fair chance band | Won | Proportional (used now) | Power method | Shin method |
|---|---|---|---|---|
| 70%–80% | 77.1% | 74.2% | 75.8% | 75.3% |
| 80%–85% | 85.2% | 82.2% | **84.1%** | 83.4% |
| 85%–90% | 88.8% | 87.0% | **89.1%** | 88.3% |
| 90%–100% | 96.3% | 91.5% | 93.9% | 92.9% |

- The method used now **under-rates strong favourites by 2–5 points**. The **power** method is closest (within about 1 point in 80–90%).
- **Value formula (Decision B):** with the market's number too low on short prices, value there is **understated**, so the bot is too cautious,
  not too bold. **Recommendation:** switch `consensus.py` to the power method. That changes the original bot, so it is **Bayo's decision**.
  The audit can dry-run it first.
- **Decision C (Over 1.5, 4 points lower) is NOT affected.** It was derived from our numbers against **real results** (said 87–92%, won 83–86%),
  not against the fair price. If anything, the correction makes the market's number for Over 1.5 higher, so our over-confidence against the
  market looks larger, not smaller. C stands.

## 3. Execution rule and pruning rule
- **Execution rule:** now pre-registered (book order, flat stake, fallback) in `LINESHOP_PREREG_ADDENDUM.md`.
- **Pruning rule:** already fixed in `COUNCIL_MEMBERS_PREREG.md`:
  - our number worse than the market's (95%, Holm) → use the market's number for that bot;
  - money below 0 and no information → remove from 💎.
- **Why not CLV:** closing prices are read only for chosen legs, so most bots would never reach a usable CLV sample.

## 4. Fallback tested, not named
- **Oddspedia:** blocked by a Cloudflare bot check. We do not get around those, so it is ruled out.
- **Sporelo (m.sporelo.com): works.** It is public, with no login and no bot check, about 280 fixtures a day and 6 Nigerian books
  (Bet9ja, BetKing, SportyBet, MSport, 1xBet, Betway). It shows **every book's price** for 1X2, Over/Under 1.5/2.5/3.5, both teams to score
  and double chance.
- It now runs **in parallel from today**. First live read: Pisa v Modena Under 3.5, six books at 1.36–1.40, saved to GitHub before kick-off.
- **Limit:** it has no team totals or combination markets, so some council legs can only be priced by SureBetAfrica.

## 5. Full calibration matrix
Already published, every cell, in `audit/DEEPER.md` section C: 6 markets × 8 bands × 4 witnesses (model, bot, 🟢 number, market).

## The headline
**The project's future hinges on one question: is the world best-price edge capturable at Nigerian books, at usable stakes, without account
limits?** The 4-week log now answers the part paper can answer (frequency, persistence, outliers, execution return). Stakes and limits need a
real-money trial, and only Bayo can approve that.
