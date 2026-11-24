# ACCA_STUDY.md: where the accumulator opportunity really is (13 Nov 2026)

Bayo: "singles can't compound; there is a big opportunity inside accas if deeply understood." Paper money only.

## 1. The core law
- Ticket value = (leg 1 value) × (leg 2 value) × … × (1 + bonus). A leg's value = real chance × odds.
- An accumulator **multiplies** whatever each leg has: a small loss per leg becomes a big loss, and a small edge per leg becomes a big edge.
- So an acca doesn't create an edge, it **magnifies** one. Pick legs that are (nearly) fair, then let the multiplier work.

## 2. Two levers that can make the whole ticket positive
1. **Leg selection by price, not by team.** For each match take the market where the bookmaker is closest to fair, not always "favourite to win".
   - 13 Nov, 1xBet v Pinnacle: the median leg is −5.5%, but the best leg per match is only −0.5% to −2%.
   - Best 3 legs: odds 4.2, chance 24%, value −0.8%. Best 5 legs: odds 10.4, chance 9%, value −2.5%. Best 10 legs: −12%.
2. **The bookmaker's multi-bet bonus.** It is paid on top of the odds, so it can flip a near-fair ticket positive.
   - Break-even rule: each leg may lose at most (1 + bonus)^(1/legs) − 1.
     - 5 legs + 5% bonus → each leg may lose 1.0%
     - 10 legs + 30% → 2.7% per leg
     - 20 legs + 80% → 3.0% per leg
     - 30 legs + 170% → 3.4% per leg
     - 30 legs + 1000% → 8.3% per leg
   - With 13 Nov's best 5 legs (−2.5%), a **5% bonus** → about **+2.4%**. With a **30% bonus at 10 legs**, the best 10 (−12%) → about **+14%**. These are 1xBet prices; the real test needs the SAME bookmaker's prices and bonus.

## 3. Honest risks
- Big tickets win rarely (10 legs ≈ 0.7%). Positive value only pays over many tickets, so stake small and keep a bankroll.
- Bonus tables change, and the published ones disagree (SportyBet "up to 1000%", Bet9ja "5% at 5 legs … 170%"), so **only the table in Bayo's app counts.**
- Bookmakers restrict accounts that win steadily.

## 4. Rare material only Bayo has
- A screenshot of his bookmaker's multi-bet bonus table (legs → %, minimum odds per leg).
- Screenshots of that bookmaker's prices for the legs we consider (they're not in our odds feed).

## 5. Next step (waiting on Bayo)
- An "acca engine": the best near-fair leg per match → the ticket size where the bonus beats the compounded margin → place only if total value > 0, tracked with CLV.

## 6. Verified from Bayo's SportyBet screenshots (13 Nov)
- **3-leg multiple bonus = 2% of the total return.** Proven on two real slips:
  - T001: ₦100 × 2.1442 = ₦214.42, + ₦4.29 bonus (2.0%) = ₦218.71.
  - T002: ₦100 × 2.0765 = ₦207.65, × 1.02 = ₦211.80 potential win.
- **SportyBet v 1xBet prices on the same legs:** Azerbaijan 1.31 v 1.30, Scotland 1.21 v 1.22, Germany 1.31 v 1.30, so about the same.
- **T002's value at SportyBet:** −3.9% before the bonus, **−2.0% after it**. At 3 legs the bonus is too small to flip the ticket; the bonus % for more legs is still unknown.
- **Bet Builder (same match, up to 8 selections):** priced by SportyBet as one bet. If any participant doesn't start, the whole bet is VOID (stake back). No cash-out, Edit Bet, Flexi or 1Cut on Bet Builder. Whether their price allows for correlation is the question to test.
- **Loyalty Streak:** a bet every day → x1.01 (3 days) … x1.2 (90 days). It's added to "Loyalty potential rewards", not proven to be added to the odds. It's a habit hook; only worth it if the boost is paid on winnings.
- **Still needed:** the bonus % for 4–30+ legs (shown on the bet slip as legs are added) and the **1Cut** rules (a ticket that survives one lost leg changes the maths completely).

## 7. Data point: Bayo's 12-leg SportyBet ticket (13 Nov, African qualifiers)
- 12 legs, total odds 15.78, stake ₦100 → gross ₦1,577.87; potential win ₦1,718.08 → **bonus ≈ 8.9% at 12 legs** (8 legs at 1.20+; 4 legs below 1.20 may not count).
- **Cash-out trap:** after 4 legs won, the cash-out offer was ₦148.45, which implies an 8.6% chance. Even SportyBet's own prices (cut included) put the last 8 legs at **14.5%** (value about ₦248). **Cash-out paid about 60% of the ticket's value.** Pro rule: don't cash out unless you need to hedge.
- **African qualifiers aren't in our odds feed** (no Pinnacle price), so we can't value these legs. These markets are less efficient, which is where Bayo's local knowledge could beat the price; we test it with his slips.

## 8. Bayo: "use what the odds already account for, accumulate and compound" (13 Nov), `acca_compound.py`
Legs = clubs that were often big favourites in the 4 previous seasons (walk-forward), playing a small team, average odds 1.20–1.60.
- **9,473 legs (2015–2026): won 71.6% v priced 68.2%**, average odds 1.39 → single ROI **−1.1%** (both halves). The pattern is real, but the bookmaker's cut is slightly bigger.
| Legs per ticket | Tickets | Ticket landed | ROI no bonus | ROI with bonus* | ₦10,000 at 2% a ticket |
|---|---|---|---|---|---|
| 1 | 9,473 | 71.6% | −1.1% | −1.1% | ₦531 |
| 3 | 2,325 | 38.2% | −5.0% | −3.1% | ₦1,126 |
| 5 | 1,070 | 21.5% | −7.2% | −3.9% | ₦2,039 |
| 10 | 247 | 4.0% | −17.7% | −11.6% | ₦2,619 |
| 12 | 117 | 0.0% | −100% | −100% | ₦941 |
*Bonus: 3 legs 2% and 12 legs 8.9% are verified; the sizes between are a straight-line ESTIMATE.
- **Bonus needed to break even** (each leg −1.14%): 3 legs 3.5% · 5 legs 5.9% · 10 legs 12.1% · 12 legs 14.8% · 20 legs 25.8% · 30 legs 41%.
  SportyBet pays about 60% of that at 3 and 12 legs. **If its table at 15–40 legs is much more generous (sites claim "up to 1000%"), the maths flips**, but a 20-leg ticket lands 0.13% of the time (about 1 in 770).
- **Mixing ingredients:** a leg with real value lifts the whole ticket. E.g. 2 Serie B even-game draws (+7.8% each) + 1 big-club leg + 2% bonus ≈ **+17% value**, landing about 8% of the time.
- **Verdict:** accumulating priced-in legs multiplies the bookmaker's small cut. It only compounds UP if the bonus beats the cut or at least one leg has real value. **The full SportyBet bonus table decides it.**

## 9. Bayo's "10 elite clubs, Over 2.5 every week, compound" (13 Nov), `elite_weekly.py`
- **Famous 10** (Barcelona, Bayern, Real Madrid, Man City, PSG, Liverpool, Inter, Ajax, PSV, Dortmund) v small teams, 2015–2026:
  3,098 legs, Over 2.5 landed **67.1% v priced 65.4%**, single ROI **−3.3%**.
  Weekly acca (avg 7.3 legs) **landed 43 of 425 weeks (10%)**. ₦10,000 at 2% a week → **₦1,290**; at 5% → ₦5.
  By club: Dortmund +2.1%, Bayern +1.1%, PSV −0.3%, Inter −0.6% … Real Madrid −7.3%, Liverpool −7.8%.
- **Walk-forward top 10** (best Over 2.5 clubs of the 3 previous seasons): 2,355 legs, 67.6% v 64.4%, ROI −1.2%. Weekly acca landed 79/442 weeks (18%). ₦10,000 at 2% → ₦2,700 (singles ₦4,598).
- **The wall:** a 67% leg is reliable, but 7 of them together land about 7–10% of weeks. For a 10-leg weekly ticket to land most weeks, each leg needs about 93%+, and those legs pay about 1.05.
- **Bright spot:** Bundesliga big clubs (Bayern, Dortmund) go Over 2.5 more often than priced. A watch-list ingredient, not proof (picked with hindsight).

## SportyBet multiple bonus: official rules (19 Nov 2026)
- SportyBet's own page: bonus is **dynamic** (depends on the number of selections, the leagues and the markets). It runs from 3% at 2 legs to up to 1000%. **Each leg must be priced 1.20+** to qualify. There may be a cap, and not every market qualifies. No fixed table is published.
- Data points from Bayo's slips: 3 legs ≈ 2%, 7 Bet-Builder legs ≈ 12% (₦4,507.76 max bonus on a ₦37,565 potential win), 12 legs ≈ 8.9%.
- ⚠️ **A+ legs priced 1.02–1.07 do NOT qualify for the bonus** (under 1.20).
- To fill the 15/20/30/40 table, read the "Max Bonus" on real slips of those sizes (legs ≥1.20).
