# COMPOUNDING.md: ₦10,000, all leagues open, compound the little wins (13 Nov 2026)

Bayo: "roll with their punches, find where the gap exists, little wins compounded over and over." Script: `compound_sim.py`. Average bookmaker odds, 37 leagues, 1X2 + O/U 2.5.
**Honest method:** the system LEARNS gaps from 2012–2020 only, then bets 2020–2026 without having seen it. Stake = a fixed % of the current bankroll (that IS compounding).

## Scenario A: every "gap" the data showed before 2020 (22 rules)
- 9,551 bets, hit 36.7%, average odds 2.98, **flat ROI −3.45%**.
- ₦10,000 compounded: 0.5% a bet → **₦1,524**; 1% → **₦146**; 2% and 5% → **₦0**.
- Of the 22 "gaps", only 5 stayed positive (Serie B, Greece, China and Spain 1 draws; Ligue 2 draws flat). Underdog rules collapsed (−8% to −26%).
- **No rule passed a strict evidence test (z ≥ 3) using only pre-2020 data.** Most past "gaps" were noise.

## Scenario B: the one real gap, Serie B even-game draws (2020–2026; hindsight)
- 2,138 bets (about 350 a season), hit 34.1%, average odds 3.18, **flat ROI +7.8%**.
| Stake per bet | Final from ₦10,000 | Worst drop on the way |
|---|---|---|
| 1% | ₦41,660 (×4.2) | 25% |
| **2%** | **₦108,589 (×10.9)** | 46% |
| 5% | ₦122,162 (×12.2) | 89% |
| 10% | **₦4 (wiped out)** | 100% |
- Longest losing run: 13 draws in a row.
- Kelly maths: edge 7.8% at odds 3.18 → full Kelly 3.6%; **half Kelly ≈ 1.8%**, about the 2% sweet spot.

## The deep lessons
1. **Compounding is a multiplier, like an acca:** it multiplies a real edge into ×10, and a fake edge into ₦0. Compounding never creates the edge.
2. **Finding gaps by searching lots of data finds mostly noise.** Only a gap with a reason plus evidence that holds in both periods should get money.
3. **Stake size decides survival:** the SAME edge gives ×10.9 at 2% and ₦4 at 10%. Greed kills compounding.
4. Scenario B is hindsight (the edge was confirmed using these same years). The forward paper test from 21 Nov is the real exam.
