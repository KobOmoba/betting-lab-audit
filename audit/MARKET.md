# The market as a third witness (auditor step 7)

_Built 2026-11-24 18:20 UTC · 40,699 walk-forward 🟢 picks with closing prices (88% Pinnacle close, the rest market-average close), Jul 2019 – Nov 2026. Average margin removed: 1X2 4.0%, Over/Under 4.0%._

## 1. Three witnesses side by side (🟢 picks)

| Market | Picks | We said (🟢) | Model | Market said | Won | Wilson 95% |
|---|---|---|---|---|---|---|
| Over 1.5 | 455 | 90% | 91% | 85% | 86% | 82%–89% |
| home team to score | 2,261 | 90% | 91% | 91% | 92% | 91%–93% |
| away team to score | 1,352 | 89% | 89% | 89% | 90% | 88%–92% |
| underdog +3 | 36,567 | 90% | 92% | 91% | 92% | 91%–92% |
| fav win-or-draw & Over 1.5 | 63 | 88% | 90% | 88% | 92% | 83%–97% |
| **all** | 40,699 | 90% | 91% | 91% | 92% | 91%–92% |

## 2. Does our number add anything once the closing market is known?

- Logistic test, market alone v market + model: model weight -0.14 (± 0.10), likelihood-ratio 7.0 (above 3.8 = our model knows something the closing price did not, at 95%).
- Adding the bot as well: bot weight +0.01 (± 0.05), likelihood-ratio 0.1.
- Brier (lower is better): market 0.0759 · model 0.0772 · 🟢 number 0.0769 · model+market average 0.0763

## 3. Would the 🟢 picks have made money at the closing price?

| Market | Picks | Market's fair price (avg) | Return at the fair close | Picks where we rated higher than the market | Their return |
|---|---|---|---|---|---|
| Over 1.5 | 455 | 1.180 | +1.2% | 406 | +1.5% |
| home team to score | 2,261 | 1.107 | +1.9% | 842 | +2.0% |
| away team to score | 1,352 | 1.128 | +1.4% | 644 | +0.9% |
| underdog +3 | 36,567 | 1.101 | +0.8% | 14,911 | +0.4% |
| fav win-or-draw & Over 1.5 | 63 | 1.132 | +4.1% | 24 | +6.2% |
| **all** | 40,699 | 1.103 | +0.9% | 16,828 | +0.6% |

- At Pinnacle's REAL closing price (with margin), win / Over 2.5 picks: 1 picks, return +15.0%.

## 4. Benchmark: just follow the closing market (decisive check)

Every game where the CLOSING market itself says 85%+ (55,033 games with closing prices, no bot, no model):

| Market | Games | Market said | Won | Return at the fair close | Our 🟢 picks' return |
|---|---|---|---|---|---|
| home team to score | 8,342 | 89.4% | 91.2% | +2.1% | +1.9% |
| away team to score | 3,116 | 88.7% | 90.9% | +2.6% | +1.4% |
| Over 1.5 | 2,979 | 87.5% | 89.2% | +1.9% | +1.2% |
| underdog +3 | 41,565 | 91.3% | 91.9% | +0.7% | +0.8% |

- Blindly following the market's own safest outcomes does **as well or better** than our 🟢 picks. The small positive
  "returns" come from the Poisson conversion slightly under-rating very likely outcomes, not from an edge of ours.
- **Verdict: our 🟢 picks are about as good as the closing market's safest outcomes, and no better.** The model's
  disagreements with the market carry no extra information (logistic weight −0.14; picks we rate above the market return less).
- So the picks are *safe* but not *value*. Any profit must come from the PRICE: a bookmaker paying above the fair close
  (step 2 CLV, SportyBet's acca bonus), never from the selection itself.

## How to read this
- **Market said ≈ won**: the closing market is well calibrated (it usually is). **We said < market said**: the market rates our picks even safer than we do.
- **Return at the fair close** is the cleanest edge test: no bookmaker margin at all. Near 0 = no edge over the closing market; below 0 = the market knew better; above 0 = a real edge (then check it survives the margin).
- A real bookmaker adds a margin (here ~4% on 1X2), and SportyBet usually more: an edge must beat that.
- Limits: market chances for Over 1.5 / team to score / handicap / win-or-draw come from a Poisson fit to the 1X2 + Over 2.5 closing prices (no direct closing price for those markets in football-data). Main European leagues only.
