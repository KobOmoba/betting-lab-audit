# Auditor's fifth review: answers

_25 Nov 2026._

## The power method, and the 500-pick test
- **The 500-pick test is unaffected.** It tests the audit copy's frozen root engine, which has no `consensus.py`. A switch in the original bot
  cannot change that fingerprint (option b of the review: the audit copy stays frozen, changes go live only in the original bot).
- **Falsifiable:** keep or revert rules fixed in `POWER_SWITCH_PREREG.md` (paired Brier, and the favourites' calibration gap, both versions on the same bids).
- **Switch date:** recorded automatically. Every frozen council bid carries the council version, which changes the day the code changes.
- **Dry run (26 Nov games):** picks identical, market chance moved −3.6 to +4.0 points (`audit/POWER_DRYRUN.md`).

## Sporelo's gap: neither source has team totals
Correction: **neither** source covers team totals (e.g. "Home Under 2.5") or combinations (e.g. "Home or Under 2.5"). SureBetAfrica covers 1X2,
double chance, Over 1.5/2.5, Under 3.5 and GG; Sporelo covers 1X2, double chance, Over/Under 1.5/2.5/3.5 and GG/NG.
So the line-shop verdict speaks **only for match markets**. Team-total and combination legs (most of today's 🟢 legs) cannot be line-shopped
with free data and do not count.

## Is the best-price edge shrinking?
| Season | Legs | Share beating sharp fair |
|---|---|---|
| 2012–2018 | 16–53 a season | 11%–44% (small samples) |
| 2019 | 213 | 21% |
| 2020 | 204 | 18% |
| 2021 | 243 | 26% |
| 2022 | 264 | 14% |
| 2023 | 249 | 18% |
| 2024 | 216 | 13% |
| 2025 (part) | 61 | 8% |

- **Mostly a measurement break, not a trend:** legs jump from about 40 to about 220 a season in 2019, when football-data's closing-price and
  "best price" columns changed source. The best-v-average spread drops at the same time (6% → 3%). The old "30%" rests on tiny samples from the
  old source.
- **On the consistent source (2019–2024):** 13%–26%, no clear trend. 2025's 8% is a partial season, but it is the lowest yet: a **watch item**.
  The line-shop test may be measuring a narrowing window.
- (The history uses football-data, not the comparison site that is for sale, so that site's coverage plays no part here.)

## The conditional chain
Written: `CHAIN_PREREG.md`. Link 1 is paper line-shopping (frequency + execution return + the price still there). Link 2 is a 20-leg minimum-stake
capturability trial placed by Bayo himself (18/20 accepted, no restriction). Link 3 is Bayo's call. Each link needs Bayo's written OK.
