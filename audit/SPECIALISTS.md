# Specialist bots: each market thinks in its own language

_Built 2026-11-25 15:24 UTC · walk-forward · tested on 85,177 league games Jul 2019 – Nov 2026 · results = final scores · Bayo 25 Nov: "winning bot thinks along winning, goals bot along goals, GG along GG line"._

| Bot | Its own evidence | Brier: specialist | Brier: model | When it says 80%+: games, said → won | When it says 85%+: games, said → won |
|---|---|---|---|---|---|
| **Home win** | hh_pts, aa_pts, h_pts, a_pts, hh_gf, hh_ga, aa_gf, aa_ga, h_f6, a_f6 | 0.2292 | 0.2262 | 335, 83% → 85% | 73, 87% → 89% |
| **Away win** | aa_pts, hh_pts, a_pts, h_pts, aa_gf, aa_ga, hh_gf, hh_ga, a_f6, h_f6 | 0.1979 | 0.1955 | 9, 83% → 78% | 3, 86% → 100% |
| **Home or Draw** | hh_unb, aa_pts, h_unb, a_pts, hh_ga, aa_gf, h_f6, a_f6 | 0.1988 | – | 15,998, 84% → 83% | 4,901, 87% → 88% |
| **Draw or Away** | aa_unb, hh_pts, a_unb, h_pts, aa_ga, hh_gf, a_f6, h_f6 | 0.2305 | – | 1,032, 82% → 84% | 91, 86% → 90% |
| **Over 1.5** | hh_o15, aa_o15, h_o15, a_o15, hh_gf, hh_ga, aa_gf, aa_ga | 0.1857 | 0.1865 | 10,693, 82% → 83% | 904, 86% → 87% |
| **Over 2.5** | hh_o25, aa_o25, h_o25, a_o25, hh_gf, hh_ga, aa_gf, aa_ga | 0.2455 | 0.2467 | – | – |
| **GG** | hh_gg, aa_gg, hh_scored, hh_conc, aa_scored, aa_conc, h_gg, a_gg | 0.2480 | – | – | – |
| **Home to score** | hh_scored, hh_gf, aa_conc, aa_ga, h_scored, a_conc | 0.1741 | 0.1732 | 27,657, 84% → 84% | 9,286, 88% → 89% |
| **Away to score** | aa_scored, aa_gf, hh_conc, hh_ga, a_scored, h_conc | 0.2094 | 0.2081 | 4,219, 83% → 85% | 674, 87% → 89% |

## How to read
- Each bot uses only the evidence that fits its question (e.g. GG uses how often each side scores AND concedes).
- Brier: lower = closer to real results. The model column shows the same market from our goal model, where it has one.
- "said → won" shows whether a bot is honest at the top end, where tickets are built.
- Feature names: hh = home team in its last 10 HOME games, aa = away team in its last 10 AWAY games, h/a = last 19 games; gf/ga = goals for/against per game; scored/conc = share of games it scored / conceded; o15/o25/gg = share of its games with that outcome; unb = share unbeaten; pts = points per game; f6 = points per game in the last 6.
- Limits: league games only; no injuries or money-at-stake yet (cups: see EUROPE_MONEY.md).
