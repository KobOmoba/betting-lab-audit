# Two witnesses or one? (auditor step 4)

_Built 2026-11-24 17:48 UTC from 112,521 league matches (football-data, Jul 2017 – Nov 2026). Model refitted monthly on past games only; bot = each team's previous 30 league games. Nothing here was known after kick-off._

### match Over 1.5
- 106,183 games · correlation model v bot: **Pearson 0.77**, Spearman 0.75 · in the high zone (either 80%+): Pearson 0.20 on 40,690 games

| At 85% | Games | Model says | Bot says | Won | Wilson 95% |
|---|---|---|---|---|---|
| both 85%+ (our 🟢 rule) | 5,632 | 88% | 88% | 85% | 84%–86% |
| model only | 5,767 | 87% | 80% | 82% | 81%–83% |
| bot only | 5,828 | 81% | 87% | 79% | 78%–80% |

Does the bot add anything once we know the model? (same model band, split by the bot)

| Model band | Bot 85%+ : games, won | Bot below 85% : games, won |
|---|---|---|
| 80%–85% | 3,946, 80% | 14,967, 79% |
| 85%–90% | 4,166, 85% | 5,085, 81% |
| 90%–95% | 1,375, 86% | 665, 87% |
| 95%–100% | 91, 95% | 17, 94% |

- Logistic test: bot weight +0.15 (± 0.05) next to model weight +0.48; likelihood-ratio 37.3 (above 3.8 = the bot adds real information at 95%)
- Brier (lower is better): model 0.1875 · bot 0.1881 · average 0.1869 · lower of the two 0.1881 → best: **average**
- before Jul 2025: correlation 0.76 · both 85%+ won 85% (4,679) · model only won 82% (4,848)
- from Jul 2025: correlation 0.77 · both 85%+ won 87% (953) · model only won 82% (919)

### match Over 2.5
- 106,183 games · correlation model v bot: **Pearson 0.81**, Spearman 0.80 · in the high zone (either 80%+): Pearson -0.18 on 487 games

| At 85% | Games | Model says | Bot says | Won | Wilson 95% |
|---|---|---|---|---|---|
| both 85%+ (our 🟢 rule) | 1 | 85% | 85% | 100% | 21%–100% |
| model only | 91 | 87% | 71% | 81% | 72%–88% |
| bot only | 1 | 83% | 85% | 100% | 21%–100% |

Does the bot add anything once we know the model? (same model band, split by the bot)

| Model band | Bot 85%+ : games, won | Bot below 85% : games, won |
|---|---|---|
| 80%–85% | 1, 100% | 351, 71% |
| 85%–90% | 1, 100% | 75, 81% |

- Logistic test: bot weight +0.20 (± 0.05) next to model weight +0.47; likelihood-ratio 60.7 (above 3.8 = the bot adds real information at 95%)
- Brier (lower is better): model 0.2467 · bot 0.2469 · average 0.2457 · lower of the two 0.2471 → best: **average**
- before Jul 2025: correlation 0.81 · both 85%+ won – (0) · model only won 79% (72)
- from Jul 2025: correlation 0.82 · both 85%+ won 100% (1) · model only won 89% (19)

### home team to score
- 107,886 games · correlation model v bot: **Pearson 0.60**, Spearman 0.58 · in the high zone (either 80%+): Pearson 0.10 on 50,088 games

| At 85% | Games | Model says | Bot says | Won | Wilson 95% |
|---|---|---|---|---|---|
| both 85%+ (our 🟢 rule) | 8,050 | 90% | 91% | 91% | 90%–91% |
| model only | 10,470 | 88% | 77% | 87% | 86%–87% |
| bot only | 6,557 | 79% | 89% | 80% | 79%–81% |

Does the bot add anything once we know the model? (same model band, split by the bot)

| Model band | Bot 85%+ : games, won | Bot below 85% : games, won |
|---|---|---|
| 80%–85% | 3,270, 84% | 16,071, 81% |
| 85%–90% | 4,131, 88% | 8,289, 85% |
| 90%–95% | 3,139, 92% | 2,078, 91% |
| 95%–100% | 780, 97% | 103, 91% |

- Logistic test: bot weight +0.07 (± 0.03) next to model weight +0.78; likelihood-ratio 26.9 (above 3.8 = the bot adds real information at 95%)
- Brier (lower is better): model 0.1732 · bot 0.1815 · average 0.1749 · lower of the two 0.1803 → best: **model**
- before Jul 2025: correlation 0.59 · both 85%+ won 90% (6,716) · model only won 86% (9,028)
- from Jul 2025: correlation 0.61 · both 85%+ won 92% (1,334) · model only won 87% (1,442)

### away team to score
- 107,903 games · correlation model v bot: **Pearson 0.60**, Spearman 0.58 · in the high zone (either 80%+): Pearson 0.15 on 37,559 games

| At 85% | Games | Model says | Bot says | Won | Wilson 95% |
|---|---|---|---|---|---|
| both 85%+ (our 🟢 rule) | 3,516 | 89% | 92% | 89% | 87%–90% |
| model only | 1,813 | 87% | 79% | 83% | 82%–85% |
| bot only | 11,239 | 75% | 89% | 75% | 75%–76% |

Does the bot add anything once we know the model? (same model band, split by the bot)

| Model band | Bot 85%+ : games, won | Bot below 85% : games, won |
|---|---|---|
| 80%–85% | 3,325, 82% | 5,310, 79% |
| 85%–90% | 2,472, 87% | 1,589, 83% |
| 90%–95% | 960, 92% | 217, 88% |
| 95%–100% | 84, 92% | 7, 100% |

- Logistic test: bot weight +0.05 (± 0.02) next to model weight +0.75; likelihood-ratio 23.7 (above 3.8 = the bot adds real information at 95%)
- Brier (lower is better): model 0.2089 · bot 0.2171 · average 0.2102 · lower of the two 0.2103 → best: **model**
- before Jul 2025: correlation 0.60 · both 85%+ won 88% (2,975) · model only won 84% (1,572)
- from Jul 2025: correlation 0.61 · both 85%+ won 90% (541) · model only won 81% (241)

### home win
- 106,183 games · correlation model v bot: **Pearson 0.85**, Spearman 0.83 · in the high zone (either 80%+): Pearson 0.45 on 1,105 games

| At 85% | Games | Model says | Bot says | Won | Wilson 95% |
|---|---|---|---|---|---|
| both 85%+ (our 🟢 rule) | 1 | 95% | 88% | 100% | 21%–100% |
| model only | 406 | 88% | 65% | 90% | 87%–93% |
| bot only | 0 | – | – | – | ––– |

Does the bot add anything once we know the model? (same model band, split by the bot)

| Model band | Bot 85%+ : games, won | Bot below 85% : games, won |
|---|---|---|
| 80%–85% | 0, – | 698, 83% |
| 85%–90% | 0, – | 318, 90% |
| 90%–95% | 1, 100% | 85, 91% |

- Logistic test: bot weight +0.22 (± 0.05) next to model weight +0.84; likelihood-ratio 65.7 (above 3.8 = the bot adds real information at 95%)
- Brier (lower is better): model 0.2262 · bot 0.2357 · average 0.2281 · lower of the two 0.2354 → best: **model**
- before Jul 2025: correlation 0.85 · both 85%+ won 100% (1) · model only won 90% (376)
- from Jul 2025: correlation 0.84 · both 85%+ won – (0) · model only won 87% (30)

### away win
- 106,183 games · correlation model v bot: **Pearson 0.85**, Spearman 0.83 · in the high zone (either 80%+): Pearson 0.11 on 95 games

| At 85% | Games | Model says | Bot says | Won | Wilson 95% |
|---|---|---|---|---|---|
| both 85%+ (our 🟢 rule) | 0 | – | – | – | ––– |
| model only | 16 | 87% | 70% | 75% | 51%–90% |
| bot only | 0 | – | – | – | ––– |

Does the bot add anything once we know the model? (same model band, split by the bot)

| Model band | Bot 85%+ : games, won | Bot below 85% : games, won |
|---|---|---|
| 80%–85% | 0, – | 78, 79% |

- Logistic test: bot weight +0.29 (± 0.06) next to model weight +0.82; likelihood-ratio 92.3 (above 3.8 = the bot adds real information at 95%)
- Brier (lower is better): model 0.1944 · bot 0.2024 · average 0.1962 · lower of the two 0.1947 → best: **model**
- before Jul 2025: correlation 0.85 · both 85%+ won – (0) · model only won 79% (14)
- from Jul 2025: correlation 0.84 · both 85%+ won – (0) · model only won 50% (2)

## How to read this
- **Correlation near 1** = the two numbers move together: "both agree" adds little.
- **"Model only" winning as often as "both"** = the bot filter mostly throws away good picks.
- **Bot only winning less** = the model is the stronger witness.
- **Logistic test**: the bot's weight next to the model; if its likelihood-ratio is small, the bot repeats the model.
- Live 🟢 uses the LOWER of the two numbers; the Brier line shows whether that beats the model alone.
- Limits: main European leagues only (football-data); world leagues (BetExplorer) and cups are not in this test.
