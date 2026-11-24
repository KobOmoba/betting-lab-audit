# EVERYWHERE.md: "go everywhere, do everything; life isn't 0s and 1s" (Bayo, 13 Nov 2026)

Script: `everywhere.py`. 173,995 matches, 38 leagues, 2011–2026, **959,545 priced bet options**:
favourite win, underdog win, draw (each by how even the match is), Over/Under 2.5 (by expected goals),
Asian handicap favourite/underdog (by line). Average bookmaker odds (like SportyBet).

**Method (no hindsight):** every season, the system looks ONLY at earlier seasons, gives each league × market × bucket
a **confidence-weighted edge** (between 0 and full; small samples are shrunk toward zero), bets the ones above a threshold,
stakes by fractional Kelly (bigger edge = bigger stake, max 2% a bet), and compounds from ₦10,000 starting 2015/16.

## Results (every setting tried is shown)
| Strictness (prior k / min edge) | Bets | Flat ROI | ₦10,000 became |
|---|---|---|---|
| loose (400 / 1%) | 56,242 | −4.6% | **₦1** |
| 400 / 3% | 13,899 | −5.4% | ₦250 |
| 400 / 5% | 4,056 | −1.4% | ₦7,826 |
| 1000 / 1% | 35,874 | −4.1% | ₦343 |
| 1000 / 3% | 3,634 | −3.4% | ₦8,045 |
| **1000 / 5%** | **531** | **+8.4%** | **₦12,999** |
| 2000 / 1% | 14,721 | −4.7% | ₦3,127 |
| **2000 / 3%** | **493** | **+7.9%** | **₦11,708** |
| 4000 / 1% | 4,010 | −2.9% | ₦9,285 |
- With the strict filter (1000 / 5%) and bigger stakes: half Kelly (cap 5%) → ₦16,118; full Kelly (cap 5%) → **₦21,551**.

## What survived when we searched EVERYWHERE without hindsight
Only two gaps, both the same kind:
- **China Super League draws, slightly uneven games:** 283 bets, +6.2% (trusted from 2020).
- **Italy Serie B draws, slightly uneven games:** 248 bets, +10.9% (trusted only from 2024; the system needs years of proof).
- **Nothing on goals, handicaps, favourites or underdogs survived.** Over/Under and handicaps are the most heavily bet markets, so bookmakers price them tightest.

## The deep answers to Bayo
1. **"Defensive in one area, goals in another":** yes in real football. But in the PRICES, the goal-heavy leagues are already priced right; the slip is in how bookmakers price draws in a few leagues where close games stay level.
2. **"Numbers between 0 and 1":** that's how this run works: confidence and stake grow with evidence. That's exactly what saved the bankroll: loose confidence → ₦1, strict confidence → ₦13k–₦21k.
3. **Little wins compounded:** real but slow (₦10k → ₦13k–₦21k over 6 years) because true gaps are few and need proof before they're trusted. The fastest way to grow is to find MORE true gaps, not to bet more on fake ones.
4. **Next places to look** (not in this data): African leagues and qualifiers (Bayo's knowledge), corners and cards markets, live betting after line-ups, women's football, and bookmaker-specific slow prices.

## §World lower leagues: first slice (18 Nov 2026, countries A–Brazil, partial)
- **9,817 games**, 92 competitions, 22 countries (BetExplorer average odds). Bookie margin averages **9.9%** (top leagues ≈ 5%).
- Backing everything loses: favourite −4.9%, draw −15.1%, underdog −16.8%, home −9.2%, away −12.5%.
- Even games (favourite 2.0+): 28% are draws, yet backing the draw is −11.2%. **The draw is overpriced here**, unlike Serie B and China.
- 21 competitions had 150+ games. Of their 115 tests, **17 looked good on the older season. Only 1 held in the newest:** AFC Champions League favourites, +3.3% on 226 games. That is too small to trust, so it goes on watch.
- **Underdogs are the most overpriced bet**: −29% to −32% in Armenia, Azerbaijan, Belgium's Challenger Pro League and the CAF and AFC Champions Leagues.
- Collection resumed for the remaining ~1,000 leagues. Full test to follow.

## §Men, 169k games (38 leagues): hidden-season test (18 Nov 2026)
- Older seasons (before Jul 2024) vs the hidden newest seasons (Jul 2024 onwards). 6 bets per league, 216 tests.
- Backing everything: favourite −4.8%, draw −7.3%, underdog −11.8%, home −6.2%, away −10.3%.
- **3 tests were above +2% on older seasons. Only 1 held: Italy Serie B draws in even games, +3.2% older and +11.1% hidden, 3,906 games.**
- The Serie B draw edge is the only one of 216 that survived. It is the strongest result in the lab.

## §World men, top 2 divisions, full collection (19 Nov 2026)
- **72,184 games**, 251 competitions, **151 countries** (BetExplorer average odds, 2 seasons each). Average bookie margin **9.2%**.
- Backing every game of one kind: favourite −5.7%, draw −10.7%, underdog −16.0%, home −9.2%, away −12.5%. Even games: 30% are draws, and the draw returns −7.1%.
- Hidden-season test: 90 competitions, 659 tests. 76 were above +3% on the older season, and 22 were still positive on the newest. **About what luck gives**, except one bet type:
| Bet type | Old winners still positive on the newest | Their average newest ROI |
|---|---|---|
| **Draw in even games** | **9 of 19 (47%)** | **+0.3%** |
| Draw (all games) | 5 of 13 | −4.9% |
| Away | 4 of 11 | −8.0% |
| Favourite | 3 of 9 | −5.3% |
| Home | 1 of 10 | −10.9% |
| Underdog | 0 of 14 | −13.7% |
- **Draw-in-even-games leagues that held** (older → newest ROI, even games): Thailand T1 +36% → +22%, Vietnam V-League +19% → +20%, Iran Azadegan (2nd) +20% → +18%, Mexico Expansión (2nd) +14% → +39%, Egypt PL +3% → +16%, Russia PL +16% → +7%, **Italy Serie B +9% → +7%**, Argentina LPF +7% → +8%, Romania +5% → +2%.
- **Independent confirmation:** Serie B (football-data, 3,906 games) and Thailand (earlier BetExplorer book) show up again. This matches Bayo's view that draw value lives in Asia, Latin America and Africa.
- Caution: 122–499 even games per league, so the small ones (Mexico 2, Vietnam, Iran 2) are watch-only.
- The A+ market route holds worldwide too: favourites ≤1.20 scored **96%** (2,850 games; older 97%, newest 95%).
