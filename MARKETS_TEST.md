# MARKETS_TEST.md: handicap, GG/NG and combined markets (22 Nov 2026, Bayo: "run all the relevant tests")
Data: worldwide results with average 1X2 odds (101,870 games). Hit rate = the WORSE of old seasons and new (since Jul 2025). Script: `markets_test.py`.

| Market | Fav ≤1.15 | 1.15–1.25 | 1.25–1.40 | 1.40–1.60 | 1.60–2.00 | 2.00–3.00 |
|---|---|---|---|---|---|---|
| GG (both score) | 42% | 45% | 49% | 52% | 52% | 51% |
| NG (not both score) | 58% | 53% | 51% | 48% | 47% | 47% |
| Fav wins by 2+ | 69% | 57% | 47% | 36% | 25% | 17% |
| Underdog doesn't lose by 2+ | 29% | 43% | 53% | 64% | 74% | 82% |
| **Underdog doesn't lose by 3+** | 49% | 64% | 74% | 82% | **89%** | **93%** |
| Fav win & Over 1.5 | 80% | 70% | 62% | 51% | 39% | 29% |
| Fav win & Under 4.5 | 55% | 59% | 56% | 50% | 42% | 34% |
| Fav win & Under 5.5 | 66% | 70% | 65% | 59% | 49% | 38% |
| Fav win & NG | 54% | 47% | 42% | 35% | 29% | 22% |
| **Fav win-or-draw & Over 1.5** | **86%** | 79% | 74% | 67% | 58% | 49% |
| Fav win-or-draw & Under 4.5 | 61% | 70% | 72% | 71% | 67% | 63% |

Games per band: 2,406 · 3,491 · 7,649 · 13,667 · 31,625 · 43,032.

Verdict (85% bar):
- Passes: underdog doesn't lose by 3+ when the favourite is 1.60 or bigger (89–93%; fair price 1.08–1.12); favourite win-or-draw & Over 1.5 when the favourite is 1.15 or shorter (86%; fair 1.16).
- Never 🟢: GG, NG, fav wins by 2+, fav win & anything (a combined pick can't beat the chance of its weakest part).
- Each passing market still needs SportyBet's price at or above fair.
- A bot-only filter (last 30 games) over-rated "underdog doesn't lose by 2+" (said 85%, landed 80%); the price band is the honest guide here.

## 22 Nov: SportyBet check (Bayo's screenshots, Racing Santander 3.31 v Real Sociedad 2.10)
- SportyBet "Handicap" (European) writes the head start as home:away. "3:0" = home starts +3; picking Home = home doesn't lose by 3+.
- Racing (underdog) doesn't lose by 3+: SportyBet 1.11. Our band (favourite 2.00–3.00): 93% → fair 1.08. **1.11 is above fair ✅ — first real 🟢 handicap price.**
- Racing doesn't lose by 2+ ("2:0" Home): SportyBet 1.32, fair 1.22 at 82%. Price is good but 82% is under the 85% bar → not 🟢.
- Also on SportyBet: Asian Handicap (+1.5, +2.0), Double Chance & Over/Under 1.5–4.5, Double Chance & GG/NG, 1X2-1UP/2UP.
