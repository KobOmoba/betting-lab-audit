# MODEL_BACKTEST.md: Phase 2 goals model (Dixon-Coles style), walk-forward backtest

107,497 league matches, 37 leagues, 2017–2026.
The model is refitted at the start of every month using only past games (no look-ahead).

## Calibration (model says X%, actual Y%)

| Market | Band | Games | Model | Actual |
|---|---|---|---|---|
| Match O1.5 | [0.0, 0.5) | 778 | 46% | 59% |
| Match O1.5 | [0.5, 0.6) | 5,830 | 56% | 66% |
| Match O1.5 | [0.6, 0.7) | 24,226 | 66% | 69% |
| Match O1.5 | [0.7, 0.8) | 46,069 | 75% | 75% |
| Match O1.5 | [0.8, 0.9) | 28,371 | 84% | 80% |
| Match O1.5 | [0.9, 1.01) | 2,223 | 92% | 87% |
| Match O2.5 | [0.0, 0.5) | 53,729 | 41% | 45% |
| Match O2.5 | [0.5, 0.6) | 32,229 | 55% | 53% |
| Match O2.5 | [0.6, 0.7) | 16,938 | 64% | 59% |
| Match O2.5 | [0.7, 0.8) | 4,131 | 74% | 66% |
| Match O2.5 | [0.8, 0.9) | 454 | 83% | 72% |
| BTTS | [0.0, 0.5) | 44,746 | 44% | 48% |
| BTTS | [0.5, 0.6) | 43,779 | 55% | 54% |
| BTTS | [0.6, 0.7) | 17,356 | 64% | 59% |
| BTTS | [0.7, 0.8) | 1,604 | 73% | 64% |
| Home to score | [0.0, 0.5) | 835 | 46% | 52% |
| Home to score | [0.5, 0.6) | 5,437 | 56% | 62% |
| Home to score | [0.6, 0.7) | 21,659 | 66% | 69% |
| Home to score | [0.7, 0.8) | 42,046 | 75% | 76% |
| Home to score | [0.8, 0.9) | 31,467 | 84% | 83% |
| Home to score | [0.9, 1.01) | 6,053 | 93% | 92% |
| Away to score | [0.0, 0.5) | 4,869 | 45% | 51% |
| Away to score | [0.5, 0.6) | 18,375 | 56% | 60% |
| Away to score | [0.6, 0.7) | 37,481 | 65% | 66% |
| Away to score | [0.7, 0.8) | 33,145 | 75% | 73% |
| Away to score | [0.8, 0.9) | 12,395 | 84% | 82% |
| Away to score | [0.9, 1.01) | 1,232 | 92% | 92% |
| Home O1.5 | [0.0, 0.5) | 75,605 | 36% | 37% |
| Home O1.5 | [0.5, 0.6) | 18,775 | 54% | 53% |
| Home O1.5 | [0.6, 0.7) | 9,015 | 64% | 62% |
| Home O1.5 | [0.7, 0.8) | 3,224 | 74% | 71% |
| Home O1.5 | [0.8, 0.9) | 818 | 84% | 80% |

## Model v bookmaker (Brier, lower is better)

- **O2.5** (66,266 games): model 0.2478 · market 0.2420 · best blend w=0.0 → 0.2420

| Model above market by | Bets | Model | Market | Actual | ROI |
|---|---|---|---|---|---|
| O2.5 +3%–6% | 9524 | 55% | 51% | 51% | -5.8% |
| U2.5 +3%–6% | 8854 | 55% | 51% | 50% | -7.3% |
| O2.5 +6%–10% | 8114 | 59% | 51% | 52% | -4.7% |
| U2.5 +6%–10% | 7475 | 59% | 51% | 50% | -8.2% |
| O2.5 +10%–100% | 5436 | 64% | 51% | 50% | -8.1% |
| U2.5 +10%–100% | 5016 | 64% | 50% | 49% | -8.2% |
- **Home win** (107,333 games): model Brier 0.2265 · market 0.2190
  - model ≥5% above market: 28018 bets, hit 37%, ROI -10.4%
  - model ≥10% above market: 10426 bets, hit 35%, ROI -10.3%
- **Away win** (107,333 games): model Brier 0.1945 · market 0.1886
  - model ≥5% above market: 23051 bets, hit 26%, ROI -12.1%
  - model ≥10% above market: 6748 bets, hit 26%, ROI -13.3%

## How we use it

- The model replaces the bot's raw averages as the **Stats & Data** number for each pick (calibrated, venue-aware, shrunk).
- **Value rule:** a leg needs model (or blend) × odds > 1.05, AND the agents' news/mood check must not contradict it.
- Where the market beats the model, we follow the market price and only act on information the market lacks.
