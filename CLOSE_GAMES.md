# CLOSE_GAMES.md: testing Bayo's gap ("65% end level or by one goal", 13 Nov 2026)

98,317 matches (20 main leagues, 2012–2026) with Pinnacle CLOSING odds = the market's fair price.
"Avg" = the average bookmaker price (like SportyBet/1xBet). "Max" = the best price on the market.

## 1. Draws overall: priced right
- Draws happen 26.5%; the market says 26.4%. Backing every draw: −6.8% at average odds, −1.0% at the best price.

## 2. Draws by how even the match is (favourite's fair chance minus underdog's)
| Gap | Games | Actual draws | Market fair | ROI avg odds | ROI best odds |
|---|---|---|---|---|---|
| 0–10% (very even) | 23,450 | 30.0% | 29.5% | −3.3% | +2.1% |
| 10–20% | 22,130 | 29.2% | 28.9% | −4.3% | +1.1% |
| 20–35% | 24,622 | 28.0% | 27.4% | −4.2% | +1.4% |
| 35–50% | 15,171 | 23.8% | 24.2% | −9.5% | −3.5% |
| 50%+ (mismatch) | 12,944 | 15.7% | 17.2% | **−19.4%** | −11.6% |
- **Even games:** draws are slightly UNDER-priced (positive only at the best price).
- **Mismatches:** draws are OVER-priced. Never back the draw when one team is far stronger.

## 3. ⭐ The real gap: Italy Serie B, even games
| Serie B, gap < 35% | Games | Actual draws | Market fair | ROI avg odds | ROI best odds |
|---|---|---|---|---|---|
| 2012–2020 | 2,811 | 33.3% | 31.0% | **+2.3%** | +8.2% |
| 2020–2026 | 1,736 | 35.0% | 30.6% | **+10.2%** | +16.2% |
- Positive at ORDINARY bookmaker prices in BOTH halves of history. About 4.6 standard errors above the market: very unlikely to be luck, even after testing ~25 groups.
- Serie B mismatches (gap ≥ 35%) are the opposite: −10% to −24%.
- Others worth watching (positive at best price, both halves): Netherlands (+3.3% / +7.6%), Germany 1 (+0.6% / +7.9%).
- Why (theory to test): tactical, defensive second division, many equal teams, relegation fear, and a market that anchors draws at about 30%.

## 4. "Lose by one" = the underdog on the Asian handicap
| Underdog line | Games | ROI avg | ROI best | early / late (best) |
|---|---|---|---|---|
| +0.5 | 9,027 | −3.6% | +0.4% | +2.9% / +0.1% |
| +1.5 | 1,579 | −1.7% | +3.1% | +7.9% / +2.4% |
| +2.0 | 652 | +2.2% | +6.3% | +9.3% / +5.9% |
- Big underdogs at +1.5 / +2.0 hold up a little better than priced, but only at the best price. Small samples.

## 5. How this fits Bayo's compounding idea
- Accas multiply per-leg value. **Serie B even-game draws are among the few legs with POSITIVE value at normal prices.** 2–3 such draws (odds about 3.0–3.4 each) multiply the edge: +5% per leg → about +16% for 3 legs. But a 3-draw ticket lands only about 4% of the time, so stakes must be tiny.
- Serie B returns after the international break (21–23 Nov). Plan: forward paper test, every even Serie B game's draw logged with the 1xBet price and CLV, before any real money.

## 6. Bayo's follow-up: "lower leagues lack quality players" (13 Nov): all 37 leagues tested
Even games only (gap < 35%), average bookmaker odds, Pinnacle closing = fair.
- **Lower leagues as a group:** draws 28.8% v fair 28.6%, ROI −5.8%. **The market already prices low quality.** Lower leagues do have fewer goals (Spain 2: 2.32, Ligue 2: 2.40, Serie B: 2.44) and more draws (30–32%), but the odds include it.
- **Underdog WINS lose everywhere** (about −10% in both tiers): weak teams don't upset more often than priced, even in lower leagues.
- **Worst draws:** English League One (−11%), Scottish League One/Two (−15 to −16%: high-scoring).
- **Draw edges at ORDINARY prices in BOTH halves (only 3 of 37):**
  | League | Even games | Draws v fair | ROI early / late | Strength |
  |---|---|---|---|---|
  | Italy Serie B | 4,539 | 33.9% v 30.8% | +2.3% / +10.1% | z ≈ 4.7 (strong) |
  | China Super League | 1,542 | 30.9% v 27.5% | +1.9% / +5.7% | z ≈ 3.0 (borderline after 37 tests) |
  | Greece Super League | 1,734 | 33.7% v 31.0% | +1.4% / +9.8% | z ≈ 2.4 (weak; could be chance) |
- Lesson: "low quality" alone isn't the edge. The edge is where the MARKET misjudges how a league behaves. Serie B is the one solid case; China and Greece go on a watch list.

## 7. Bayo: "best draw value is in South America, Asia and Africa" (13 Nov), BetExplorer average odds, `bx_collect.py`
11,585 games with odds, 28 countries, recent seasons (some seasons partial).
| Region | Games | Draws v priced | ROI all draws | ROI even games |
|---|---|---|---|---|
| South America | 3,319 | 25.9% v 26.2% | −9.7% | −5.6% |
| Asia | 5,410 | 25.5% v 25.2% | −7.9% | −2.3% |
| Africa | 2,855 | **29.6%** v 28.9% | −9.1% | −4.5% |
- **As whole regions: no.** Draws land about as often as priced, and bookmakers take a BIGGER cut in these leagues (−8% to −10% backing every draw, v about −7% in Europe).
- **Africa has the most draws** (29.6%), but the odds know it.
- **Inside the regions, even games where draws beat the price:** Thailand +17.8% (313 games; draws 27.7% v 23.6% priced), **China +10.5%** (557), UAE +7.4% (217), Tanzania +6.5% (129), Egypt +6.4% (115), Nigeria +4.3% (69), Argentina +1.5% (863).
- **⭐ Q4 cross-check: China's draw edge now shows in TWO independent data sources** (football-data.co.uk earlier: +1.9% / +5.7%; BetExplorer now: +10.5% in even games). The strongest validation of any edge so far.
- Caution: 25 countries tested → about 1 looks good by luck; Thailand (z +2.1) is borderline; small African samples need more seasons.
