# Auditor's third review: answers

_25 Nov 2026. Scripts: `audit/review3/` (outputs saved beside them). History = main European leagues, football-data, walk-forward (no hindsight)._

## 1. Bonus: a verdict, not a range
**No cell clears the margin.** The bonus gives at most 1.8% per leg (9 legs). SportyBet's price on qualifying legs (1.20–1.50)
is worth −5.0% per leg against the market's fair chance (41 frozen council bids), so even with the bonus a leg is about −3%.
Test kept because the table is "dynamic", now with an **early stop at 30 tickets** (`BONUS_PREREG_ADDENDUM.md`), using frozen
prices only, with no outcomes needed.

## 2. The best-price finding, developed
**Correction first:** the 11–20% figure is the best price among **all world bookmakers** (football-data "Max"), not the
Nigerian ones. Also, a price above the sharp fair price **is** positive expectation at that price: the bookmaker's own margin no
longer matters once you hold the price. The real risks are elsewhere (below).

| Strong favourites, Pinnacle fair 80%+ (1,710 legs, 2012–2026) | Legs | Fair said | Won | Return at best price (95%) |
|---|---|---|---|---|
| Best price beats sharp fair | 324 (18.9%) | 83.6% | 86.1% | **+4.9%** (+0.3% to +9.3%) |
| Best price ≥ fair + 2% | 92 (5.4%) | 83.6% | 89.1% | **+11.5%** (+2.9% to +18.8%) |
| Not beating fair | 1,386 | 84.1% | 86.7% | +1.1% (−1.2% to +3.1%) |
| All strong favourites | 1,710 | 84.0% | 86.6% | +1.8% (−0.2% to +3.7%) |

- **Hit rate:** the "beat" legs won at least at the fair rate, so the edge was **real money**, not an artefact.
- **Not Over 1.5:** it is all 1X2 favourites (85% home), spread over many leagues.
- **Caution 1, a general favourite bias:** ALL strong favourites won about 2.6 points more than Pinnacle's fair price said, so part
  of the "beat" is the de-vig method under-rating favourites (see point 4).
- **Caution 2, it is shrinking:** the share of beating legs fell from about 30% (2012–15) to 10–14% (2024–25).
- **Caution 3, outlier books:** when it beats, the best price is a median **4.6% above the market average**, i.e. one soft book.
  Those are the books that limit winners. Paper cannot measure that.
- **Decision pre-registered** (`LINESHOP_PREREG.md`): after 100 legs or 4 weeks, line-shop if **15%+ of legs** have the best
  Nigerian price ≥ fair + 2%, else SportyBet only. **Expected: SportyBet only** (history: 5.4% even at world-best prices).

## 3. Council: prune, not only grade
Pre-registered per-bot test (`COUNCIL_MEMBERS_PREREG.md`): for each of the market bots, after 200 settled bids, does our number beat
the market's (paired Brier, Holm-corrected), and does the bot make money at SportyBet's price? Per-bot table now in `COUNCIL_AUDIT.md`.

## 4. "No edge" cell by cell
Full matrix in `audit/review3/an_output.txt` (market × fair-price band, 🟢 picks and every judged market). Findings:
- **In all 12 🟢 cells**, the picks' return at fair close sits inside the range of **unfiltered** markets in the same cell: the filter adds
  nothing the price does not already know, cell by cell.
- **New finding:** almost every short-price cell shows **+1% to +3% at fair close for ALL markets**, picked or not. That is the
  favourite–longshot bias of the fair-price method (proportional margin removal), not our edge. It flatters every "value" number at
  short prices by about 2 points, so `consensus.py` value should be read with that in mind.

## 5. Fallback referee
- **Correction:** the second CLV referee is **football-data** (Pinnacle close, else market average), an independent source, not the comparison
  site. The site that is for sale (SureBetAfrica) only feeds the Nigerian best-price comparison.
- **Fallbacks named:** CLV referee: football-data (main leagues, after the fact). Market chance for world leagues: BetExplorer now,
  OddsPortal as fallback (same owner, so not independent). Nigerian prices: **no tested free fallback yet**; candidate Oddspedia (shows
  books by country), to be tested before the site goes.
- **Not possible:** Betfair Exchange does not accept Nigeria (dead end).

## 6. The 24 Nov closing prices
- They were **read on time** (18–19 minutes before kick-off) but saved to GitHub after kick-off, so only our own clock vouches for them.
- **Now excluded** from CLV and reported apart (the 15 legs, −0.5%). They were all shadow legs, so no chosen pick was affected.
- **Fixed:** closing prices are now pushed to GitHub **straight after each read**, so GitHub's clock shows them before kick-off.

## 7. Small samples, both ways
| Finding | Number | 95% range |
|---|---|---|
| Bot v model rank correlation, either 80%+ (Over 1.5 / home / away to score) | 0.21 / 0.13 / 0.17 | 0.20–0.22 / 0.12–0.13 / 0.16–0.18 |
| Same, 🟢 zone (both 85%+) | 0.21 / 0.28 / 0.22 | 0.19–0.24 / 0.26–0.30 / 0.19–0.26 |
| Home to score: both agree v model only | 90.5% v 86.6% | difference +3.9 pts (+2.9 to +4.8) |
| Home to score: both agree v bot only | 90.5% v 79.9% | difference +10.6 pts (+9.5 to +11.8) |
| Away to score: both agree v model only | 88.5% v 83.5% | difference +5.1 pts (+3.2 to +7.0) |

Weekly block bootstrap. These hold **in main European leagues**. World leagues and cups are untested, so the positive findings carry the same "not proven
there" caveat as everything else.

## The headline the evidence now supports
**The system's future is execution, not prediction.** There is no selection edge, the 🟢 filter is a safety device, and the bonus does not
clear the margin. The only documented positive condition is the best price on strong favourites. The remaining tests are safety checks
(500 picks, CUSUM) or confirmations of a likely negative (bonus, CLV), and they run themselves at no extra work.
**Next month's effort goes to execution:** the Nigerian best-price log, the line-shop decision, and a fallback price source.

## Independent proof (Q4) and limits
- **Proof outside us:** Pinnacle closing prices; official results; GitHub commit times (now pushed per closing read); the pre-registrations
  in this repo, all committed before their data exist; and scripts anyone can rerun.
- **Limits:** history is main European leagues; the best-price history uses world bookmakers, not the Nigerian 8; and bookmaker limits on
  winners cannot be measured on paper.
