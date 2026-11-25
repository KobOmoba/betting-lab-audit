# Third witness: "our analysis" (form, table, home/away, last 6)

_Built 2026-11-25 14:31 UTC · walk-forward (each year learned only from earlier years) · 83,411 league games Jul 2019 – Nov 2026, 39 leagues · results = final scores._

## Home team wins

| Witness | Brier (lower = better) |
|---|---|
| our analysis | 0.2283 |
| model | 0.2262 |
| bot | 0.2352 |
| market (power) | 0.2186 |

| Analysis says | Games | Said | Won | Wilson 95% | Model said | Market said |
|---|---|---|---|---|---|---|
| 50%–60% | 16,672 | 54% | 53% | 52%–54% | 53% | 54% |
| 60%–70% | 7,189 | 64% | 64% | 63%–65% | 63% | 64% |
| 70%–80% | 2,157 | 74% | 77% | 75%–79% | 74% | 76% |
| 80%–100% | 369 | 83% | 88% | 84%–91% | 85% | 86% |

- **Does it add anything to model + bot + market?** weight -0.07 (± 0.03); likelihood-ratio 4.6 (above 3.8 = adds real information at 95%)

## Away team wins

| Witness | Brier (lower = better) |
|---|---|
| our analysis | 0.1971 |
| model | 0.1954 |
| bot | 0.2030 |
| market (power) | 0.1895 |

| Analysis says | Games | Said | Won | Wilson 95% | Model said | Market said |
|---|---|---|---|---|---|---|
| 50%–60% | 3,684 | 54% | 56% | 55%–58% | 55% | 56% |
| 60%–70% | 1,130 | 64% | 66% | 63%–69% | 64% | 66% |
| 70%–80% | 258 | 73% | 76% | 70%–80% | 73% | 76% |
| 80%–100% | 22 | 83% | 77% | 57%–90% | 83% | 86% |

- **Does it add anything to model + bot + market?** weight -0.07 (± 0.03); likelihood-ratio 5.2 (above 3.8 = adds real information at 95%)

## How to read
- Brier: the lower, the closer the witness is to real results. The market is the bar to beat.
- The likelihood-ratio line asks the key question: once we know the model, the bot AND the market, does our analysis still tell us something?
- Limits: league games only (cups have no league form across leagues); key-player news not in history.
