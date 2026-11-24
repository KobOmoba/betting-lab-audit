# NATIONS_CONSISTENT.md: national teams, consistency found by data (13 Nov 2026)

49,940 men's internationals 1872–2026; analysis on 322 nations since 2000. Elo strength computed from all results. `nations.py`.

## 1. Friendlies v competitive games (since 2000)

| | Games | Favourite (Elo +100) wins | Draws | Goals/game | Under 2.5 |
|---|---|---|---|---|---|
| Competitive | 17,473 | 67% | 22% | 2.85 | 49% |
| Friendly | 8,406 | 59% | 27% | 2.56 | 54% |

## 2. Home advantage by venue (competitive, since 2000)

| Venue | Win % v similar-strength opponent |
|---|---|
| home | 49% (3,256 games) |
| neutral | 37% (3,902 games) |
| away | 24% (3,256 games) |

## 3. Q4: is the trait real? (one year predicts the next, all nations since 2000)

| Trait | Year-to-year correlation | Top 10% this year | Same nations next year | Average |
|---|---|---|---|---|
| win % | +0.35 | 73% | 49% | 38% |
| unbeaten % | +0.40 | 93% | 73% | 62% |
| scored % | +0.31 | 94% | 73% | 67% |
| scored 2+ % | +0.32 | 68% | 45% | 36% |
| clean sheet % | +0.23 | 65% | 38% | 34% |
| under 2.5 % | +0.15 | 84% | 56% | 52% |
| over 2.5 % | +0.15 | 79% | 53% | 48% |
| BTTS % | +0.09 | 72% | 44% | 43% |
| draw % | +0.06 | 49% | 24% | 24% |

## 4. Most consistent nations, worst of 2023, 2024, 2025 (174 nations with 5+ games each year)

**win %:** Argentina 75% · Ivory Coast 61% · Spain 60% · Algeria 60% · Austria 57% · Portugal 56% · Senegal 56% · England 53% · Morocco 50% · Greece 50% · France 50% · Australia 50%

**unbeaten %:** Spain 90% · Senegal 89% · Argentina 88% · Morocco 88% · Algeria 87% · Egypt 86% · South Africa 83% · Uzbekistan 83% · Mali 82% · France 80% · South Korea 80% · Portugal 80%

**scored 2+ %:** Spain 70% · Germany 60% · Japan 60% · Netherlands 60% · Portugal 56% · England 53% · Iran 50% · Italy 50% · Algeria 50% · Austria 50% · Colombia 50% · Norway 50%

**clean sheet %:** Argentina 62% · Morocco 60% · France 50% · Tunisia 47% · DR Congo 47% · Mali 45% · Mexico 45% · Dominican Republic 44% · Iran 44% · Senegal 44% · Cape Verde 44% · Slovakia 43%

**under 2.5 %:** Tanzania 79% · DR Congo 69% · Guinea-Bissau 67% · Luxembourg 64% · India 64% · Bangladesh 62% · Sudan 62% · Mali 62% · Rwanda 62% · Northern Ireland 60% · Mauritius 57% · Equatorial Guinea 57%

**over 2.5 %:** Taiwan 75% · Netherlands 70% · Norway 70% · Costa Rica 60% · Dominica 60% · Cyprus 60% · Qatar 60% · Portugal 60% · Spain 60% · Haiti 58% · Iceland 58% · Thailand 58%

**draw %:** Angola 35% · Cameroon 33% · Nigeria 31% · Switzerland 30% · South Korea 30% · Peru 30% · Togo 30% · Palestine 29% · India 29% · Tanzania 29% · Canada 27% · Eswatini 27%

## 5. Strongest nations now (Elo, computed from results)

1. Spain 2361 · 2. Argentina 2258 · 3. England 2223 · 4. France 2180 · 5. Portugal 2126 · 6. Brazil 2090 · 7. Colombia 2080 · 8. Switzerland 2054 · 9. Netherlands 2053 · 10. Belgium 2037 · 11. Morocco 2031 · 12. Japan 1982 · 13. Italy 1978 · 14. Germany 1977 · 15. Norway 1973 · 16. Mexico 1970 · 17. Uruguay 1949 · 18. Ecuador 1946 · 19. Paraguay 1929 · 20. Croatia 1928


## 7. Add odds (BetExplorer average 1X2, 2019–2025), `nations_odds.py`

| Group | Games | Favourite won v priced | Back favourite | Draws v priced | Back draw | Back underdog |
|---|---|---|---|---|---|---|
| ALL internationals | 3,526 | 61% v 57% | -2.3% | 22% v 24% | -17.5% | -20.3% |
| Friendlies | 1,661 | 59% v 56% | -4.9% | 24% v 24% | -11.2% | -26.4% |
| Competitive | 1,865 | 62% v 59% | +0.1% | 20% v 24% | -23.1% | -14.9% |
| fav <50% (all) | 1,364 | 45% v 42% | -0.8% | 27% v 29% | -16.5% | -10.6% |
| fav 50-65% (all) | 1,074 | 60% v 57% | -4.1% | 25% v 25% | -7.0% | -19.3% |
| fav 65-80% (all) | 717 | 76% v 72% | -2.7% | 15% v 18% | -24.5% | -17.5% |
| fav 80%+ (all) | 371 | 91% v 87% | -1.2% | 7% v 9% | -37.9% | -64.2% |
| fav <50% (friendlies) | 682 | 43% v 42% | -7.4% | 28% v 29% | -10.6% | -10.2% |
| fav 50-65% (friendlies) | 526 | 60% v 57% | -4.3% | 26% v 25% | -0.6% | -33.4% |
| fav 65-80% (friendlies) | 316 | 77% v 72% | -1.7% | 16% v 18% | -22.1% | -41.6% |
| fav 80%+ (friendlies) | 137 | 91% v 87% | -2.5% | 7% v 9% | -29.2% | -46.0% |
| Home side, not neutral (back home win col = favourite col only) | 1,402 | 60% v 58% | -3.6% | 23% v 24% | -11.2% | -26.5% |
| Neutral venue | 541 | 61% v 57% | -0.2% | 23% v 24% | -14.5% | -27.8% |

**Our Elo v the market** (Elo expected score minus market expected score for the HOME side):

| Elo says home is… | Games | Home won | Back home | Back away |
|---|---|---|---|---|
| much weaker than priced | 258 | 36% | -17.7% | -2.1% |
| a bit weaker | 251 | 42% | -17.0% | -18.8% |
| same | 360 | 51% | -13.3% | -22.0% |
| a bit stronger | 417 | 55% | -14.3% | -27.7% |
| much stronger than priced | 657 | 54% | +8.8% | -28.8% |

**Top-15 consistent winning nations (2023–25 list), backed to win in every priced game:** 704 games, won 62% v priced 54%, ROI +12.5% (friendlies +11.9%, competitive +12.8%). Note: the list was made from 2023–25 results, which overlap these games (hindsight).

**Q4 checks on "Elo says home much stronger than priced" (657 games):** 2019–22 +12.5% · 2023–25 +4.4% · friendlies +12.2% · competitive +4.7% · neutral venue +22.8% (107). Stricter thresholds pay more (Elo gap ≥ .05: +2.6% / ≥ .10: +7.8% / ≥ .15: +13.5%), a dose-response pattern that luck rarely produces. But z = 1.6 on its own: promising, not proven → forward paper test.

**What it means**
- **Internationals behave unlike clubs:** favourites win more than priced (61% v 57%); competitive favourites break even (+0.1%) at average odds. **Draws are badly over-priced** in internationals (competitive draws 20% v 24% priced → backing draws −23%). Underdogs lose −20%.
- **Our own Elo beats the market in national-team games** (it didn't in club football). National-team markets are thinner: fewer games, less money, more guesswork. That's the "gap" Bayo talks about.
- Consistent nations backed to win: +12.5% (hindsight list; to be tested forward).

- **19 Nov 2026:** Messi (Argentina, after the 2026 World Cup) and Ronaldo (Portugal, 5 Nov 2026) have retired from international football. Club football goes on.
