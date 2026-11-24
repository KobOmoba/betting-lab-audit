# Domestic cup ties vs league games — hard numbers

*Paper-money research note. Built 6 Nov 2026. Seasons 2021/22–2025/26 (Brazil: 2021–2025).*

## Quick read
- **Big-gap ties (2+ tiers):** the favourite wins inside 90 min **64–75%** of the time in the 7 European cups with a usable sample. The lower team goes through only **14–24%** of the time.
- **1-tier-gap ties are much closer:** the favourite wins in 90 min only **49–56%** in the FA Cup, EFL Cup, Copa del Rey, Coupe de France, Taça and DFB-Pokal. The lower team goes through **28–35%** of the time.
- **Goals:** Copa del Rey, Coppa Italia, Coupe de France, KNVB Beker and Taça average **0.3–0.4 more goals** than their top flight. FA Cup and DFB-Pokal are about level. **EFL Cup and Copa do Brasil score fewer goals.**

## Method
**Sources**
- **Cup fixtures and scores:** FotMob JSON from `api/data/leagues?id=<id>&season=<s>`. Cup ids used: FA Cup 132, EFL Cup 133, Copa del Rey 138, Coppa Italia 141, DFB-Pokal 209, Coupe de France 134, KNVB Beker 235, Taça de Portugal 186, Copa do Brasil 9067.
- **90-minute scores for AET or penalty games:** FotMob `api/data/matchDetails`, using the "FT" event at 90'. That was **1,149 match pulls**.
- **Team tiers:** worked out from the team ids in that season's FotMob league fixtures. Ids are used so that name spellings cannot cause mismatches.

| Country | Leagues covered | Tiers |
|---|---|---|
| England | PL, Championship, L1, L2, National League | 1–5 |
| Spain | LaLiga, LaLiga2, Primera Federación | 1–3 |
| Italy | Serie A, B, C | 1–3 |
| Germany | Bundesliga, 2. BL, 3. Liga | 1–3 |
| France | Ligue 1, Ligue 2, National | 1–3 |
| Netherlands | Eredivisie, Eerste Divisie, Tweede Divisie | 1–3 |
| Portugal | Liga, Liga 2, Liga 3 | 1–3 |
| Brazil | Série A, B, C, plus Série D for 2025 only | 1–3 (1–4 in 2025) |

- If a team was in two lists in one season (playoffs), it got the higher tier.
- **League comparison:** the same 5 top-flight seasons from FotMob (regular matches with status FT). I cross-checked against `/home/user/aios/betting-lab/data2`. Those CSVs only hold **2025/26** for Europe, so they cannot cover 5 seasons on their own. The 2025/26 CSV values were:

| League | Avg goals | O2.5 % |
|---|---|---|
| E0 | 2.75 | 55.0 |
| SP1 | 2.69 | 50.0 |
| I1 | 2.43 | 45.8 |
| D1 | 3.24 | 63.7 |
| F1 | 2.82 | 52.6 |
| N1 | 3.18 | 61.8 |
| P1 | 2.68 | 53.9 |

  For Brazil, the `new_BRA.csv` file for 2021–25 gives **2.41 goals and 44.3% O2.5**, exactly matching the FotMob figures.

**Definitions**
- **All goal stats use the 90-minute score.** Extra-time goals and shootouts are excluded.
  - EFL Cup (before the final), Coupe de France (before the final) and Copa do Brasil go straight to penalties after 90'. For those, the listed score is the 90' score.
  - **43 matches had no 90' score available** and were left out of the goal stats: 26 Copa del Rey, 12 Taça, 3 Coppa Italia, 3 DFB, 1 KNVB, 1 CdF. These were all AET or penalty games with extra time but no event data.
- **Favourite** = the team in the higher division. A team below the covered tiers counts as lower.
- **Fav win 90 %:** a match-level result after 90 minutes.
- **Upset %:** the lower-tier team **advanced from the tie**. This counts extra time, penalties, replays and two-leg aggregates. It was checked by seeing which team played a later round; for finals, by the result or the shootout winner.
- **Ties vs matches:** FA Cup replays (60), two-legged semis, and Copa do Brasil two-leg rounds (155 ties) add extra matches. Goal stats are per match.
- **Buckets:**
  - **Big gap** = 2+ tiers apart. This includes a covered team against an uncovered team when the gap is certainly 2 or more.
  - **1-tier gap** = both tiers known and exactly 1 apart.
  - **Same tier** = both teams in the same division. These are reported with home/away instead of favourite/underdog.
  - **Excluded from the splits:** "lower side below coverage with only a 1+ gap" and "both teams below coverage". They are still in the all-ties goal numbers.

## Main table (all ties, 90-minute scores)
| Cup | Seasons | Ties (matches) | Fav win 90 % (n) | Draw 90 % | Upset: lower tier advanced % (n ties) | Avg goals | O1.5 % | O2.5 % | BTTS % | League avg goals | League O2.5 % | Cup vs league |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FA Cup | 2021/2022-2025/2026 | 615 (675) | 57.5 (475) | 21.9 | 27.7 (433) | 3.05 | 79.1 | 56.7 | 55.7 | 2.93 | 56.6 | +0.12 goals, +0.2 pts O2.5 |
| EFL Cup | 2021/2022-2025/2026 | 452 (462) | 57.0 (300) | 24.3 | 30.4 (299) | 2.86 | 79.4 | 52.4 | 49.8 | 2.93 | 56.6 | -0.06 goals, -4.2 pts O2.5 |
| Copa del Rey | 2021/2022-2025/2026 | 571 (581) | 63.1 (455) | 18.9 | 23.5 (476) | 2.93 | 75.5 | 53.0 | 47.2 | 2.59 | 47.4 | +0.34 goals, +5.6 pts O2.5 |
| Coppa Italia | 2021/2022-2025/2026 | 215 (225) | 64.9 (111) | 20.7 | 20.2 (114) | 2.93 | 77.5 | 55.9 | 56.3 | 2.61 | 48.9 | +0.32 goals, +6.9 pts O2.5 |
| DFB-Pokal | 2021/2022-2025/2026 | 314 (314) | 67.0 (233) | 18.0 | 19.6 (235) | 3.40 | 84.6 | 61.7 | 48.9 | 3.18 | 61.0 | +0.23 goals, +0.7 pts O2.5 |
| Coupe de France | 2021/2022-2025/2026 | 1750 (1750) | 67.9 (520) | 21.5 | 20.8 (518) | 3.11 | 81.1 | 58.1 | 50.7 | 2.82 | 53.5 | +0.29 goals, +4.6 pts O2.5 |
| KNVB Beker | 2021/2022-2025/2026 | 288 (288) | 67.6 (185) | 14.1 | 22.6 (186) | 3.43 | 86.1 | 67.2 | 58.9 | 3.07 | 59.2 | +0.36 goals, +8.0 pts O2.5 |
| Taca de Portugal | 2021/2022-2025/2026 | 544 (554) | 66.1 (342) | 19.9 | 22.6 (345) | 3.04 | 80.8 | 57.9 | 49.6 | 2.65 | 51.0 | +0.39 goals, +7.0 pts O2.5 |
| Copa do Brasil | 2021-2025 | 455 (610) | 57.9 (418) | 24.4 | 23.0 (335) | 2.36 | 67.7 | 40.5 | 40.3 | 2.41 | 44.3 | -0.05 goals, -3.8 pts O2.5 |

*League = the same country's top flight over the same seasons (FotMob).*

> **Coupe de France caveat:** 1,146 of its 1,750 ties are between two clubs below tier 3 (amateur early rounds). Counting only ties with a tier gap, it averages **3.28 goals with 62.3% O2.5** (520 matches).

## Split by tier gap
| Cup | Split | Matches | Fav win 90 % | Draw 90 % | Dog win 90 % | Upset (adv) % | Avg goals | O1.5 % | O2.5 % | BTTS % |
|---|---|---|---|---|---|---|---|---|---|---|
| FA Cup | Big gap (2+ tiers) | 213 | 66.7 | 20.7 | 12.7 | 16.8 | 3.25 | 79.3 | 57.7 | 50.7 |
| FA Cup | 1-tier gap | 241 | 51.0 | 22.8 | 26.1 | 35.2 | 3.15 | 80.9 | 61.4 | 60.2 |
| FA Cup | Same tier | 190 | home 45.8 | 26.3 | away 27.9 | n/a | 2.71 | 76.3 | 50.5 | 55.8 |
| EFL Cup | Big gap (2+ tiers) | 115 | 64.3 | 24.3 | 11.3 | 24.3 | 3.10 | 82.6 | 60.9 | 48.7 |
| EFL Cup | 1-tier gap | 185 | 52.4 | 24.3 | 23.2 | 34.2 | 2.88 | 78.4 | 55.1 | 53.0 |
| EFL Cup | Same tier | 162 | home 40.7 | 22.2 | away 37.0 | n/a | 2.67 | 78.4 | 43.2 | 46.9 |
| Copa del Rey | Big gap (2+ tiers) | 284 | 73.2 | 15.8 | 10.9 | 14.4 | 3.31 | 78.9 | 59.2 | 43.7 |
| Copa del Rey | 1-tier gap | 97 | 51.5 | 17.5 | 30.9 | 34.3 | 2.43 | 70.1 | 44.3 | 45.4 |
| Copa del Rey | Same tier | 97 | home 41.2 | 24.7 | away 34.0 | n/a | 2.76 | 73.2 | 51.5 | 54.6 |
| Coppa Italia | Big gap (2+ tiers) | 6 | 83.3 | 16.7 | 0.0 | 0.0 | 2.83 | 100.0 | 66.7 | 33.3 |
| Coppa Italia | 1-tier gap | 105 | 63.8 | 21.0 | 15.2 | 21.3 | 3.13 | 78.1 | 59.0 | 61.0 |
| Coppa Italia | Same tier | 111 | home 47.7 | 29.7 | away 22.5 | n/a | 2.74 | 75.7 | 52.3 | 53.2 |
| DFB-Pokal | Big gap (2+ tiers) | 137 | 74.5 | 13.9 | 11.7 | 13.8 | 3.93 | 87.6 | 65.7 | 40.9 |
| DFB-Pokal | 1-tier gap | 96 | 56.2 | 24.0 | 19.8 | 27.8 | 2.95 | 80.2 | 58.3 | 52.1 |
| DFB-Pokal | Same tier | 78 | home 42.3 | 28.2 | away 29.5 | n/a | 3.04 | 84.6 | 59.0 | 59.0 |
| Coupe de France | Big gap (2+ tiers) | 290 | 72.1 | 20.0 | 7.9 | 16.6 | 3.30 | 79.3 | 61.4 | 41.7 |
| Coupe de France | 1-tier gap | 74 | 52.7 | 28.4 | 18.9 | 32.4 | 2.80 | 81.1 | 54.1 | 62.2 |
| Coupe de France | Same tier | 84 | home 42.9 | 35.7 | away 21.4 | n/a | 2.65 | 81.0 | 51.2 | 64.3 |
| KNVB Beker | Big gap (2+ tiers) | 92 | 70.7 | 14.1 | 15.2 | 18.5 | 3.88 | 85.9 | 72.8 | 57.6 |
| KNVB Beker | 1-tier gap | 79 | 62.0 | 13.9 | 24.1 | 27.8 | 3.23 | 86.1 | 64.6 | 55.7 |
| KNVB Beker | Same tier | 88 | home 47.7 | 21.6 | away 30.7 | n/a | 3.15 | 87.5 | 64.8 | 67.0 |
| Taca de Portugal | Big gap (2+ tiers) | 193 | 75.1 | 14.0 | 10.9 | 17.5 | 3.08 | 80.8 | 58.0 | 39.4 |
| Taca de Portugal | 1-tier gap | 84 | 48.8 | 31.0 | 20.2 | 33.7 | 2.93 | 89.3 | 59.5 | 60.7 |
| Taca de Portugal | Same tier | 88 | home 42.0 | 23.9 | away 34.1 | n/a | 2.82 | 76.1 | 51.1 | 59.1 |
| Copa do Brasil | Big gap (2+ tiers) | 264 | 58.0 | 25.0 | 17.0 | 20.8 | 2.58 | 72.7 | 45.8 | 40.2 |
| Copa do Brasil | 1-tier gap | 106 | 65.1 | 22.6 | 12.3 | 21.2 | 2.25 | 65.1 | 34.9 | 37.7 |
| Copa do Brasil | Same tier | 162 | home 47.5 | 27.8 | away 24.7 | n/a | 2.14 | 63.6 | 36.4 | 41.4 |

For same-tier rows, the Fav and Dog columns show the home win % and away win % instead.

## Rotation effect (from news; qualitative only)
- **FA Cup 3rd round, Jan 2020:** top-flight sides averaged **7.2 changes** to their starting XI ([FourFourTwo](https://fourfourtwo.com/news/top-flight-teams-make-average-72-changes-fa-cup-third-round-ties)). Sports Mole reported "over six changes" on average in a 4th round ([Sports Mole](https://www.sportsmole.co.uk/football/bournemouth/fa-cup/news/premier-league-sides-averaged-over-six-changes-in-fa-cup-fourth-round_387749.html)).
- **Sky Sports, against each team's previous PL game:** the 13 remaining top-flight clubs averaged **5.8 changes** in one FA Cup round ([Sky Sports](https://www.skysports.com/football/news/34651/11619908/fa-cup-who-made-the-most-changes-this-weekend)).
- **EFL Cup 2nd round:** a PA report counted **95 combined changes by 11 PL managers**, about 8.6 each. The season is not confirmed ([Offaly Express/PA](https://www.offalyexpress.ie/news/sport/1880561/all-change-premier-league-managers-shuffle-their-pack-for-carabao-cup-action.html)). I found **no league-wide EFL Cup average** for recent seasons.
- **Rotation does not clearly decide results:** one small FA Cup sample found winners changed 4.5 players and losers 4.3 ([BreakingNews.ie](https://www.breakingnews.ie/sport/other/premier-league-teams-looking-to-rest-players-end-up-with-extra-fixture-in-fa-cup-821554.html)).
- **No source** gave rotation figures for the Spanish, Italian, German, French, Dutch, Portuguese or Brazilian cups.

## Coverage gaps and caveats
- **Coppa Italia** has only **6** big-gap matches, because Serie C clubs are barely in it. Its big-gap row is not usable.
- **Copa do Brasil:**
  - Série D is not on FotMob for 2021–24, so every club below Série C counts as one "below coverage" group. That group includes regional state-league clubs.
  - In the early single-match rounds, the higher-ranked away side goes through on a draw. This inflates draws and lowers the "fav win 90" number.
- **England:** tiers 6 and below were not tiered. In the other European countries, tiers 4 and below were not tiered.
- **No cup odds are in this data.** These percentages show how often outcomes happen. They do not prove value. Each rule below needs a price check (break-even odds = 100 / %).
- **Year to year the numbers swing a lot.** For example, KNVB average goals ranged 2.97–4.04 and EFL Cup upset % ranged 23–42%. Treat single-cup splits with n < 100 as weak.
- **Not tested:** home advantage, round-by-round effects, and actual line-ups.

## Betting rules for cup ties (from these numbers only)
- **Back the favourite only in big-gap ties, and only at odds above about 1.40.**
  - Big-gap favourites win in 90' 72–75% of the time in the Copa del Rey, DFB-Pokal, Coupe de France and Taça (break-even 1.33–1.39).
  - In the FA Cup (66.7%) and EFL Cup (64.3%) the break-even price is about **1.50–1.55**.
  - Do **not** apply this to Copa do Brasil (58.0%).
- **In 1-tier-gap ties, fade the short-priced favourite.**
  - The favourite wins in 90' only 49–56% in the FA Cup, EFL Cup, Copa del Rey, Coupe de France, Taça and DFB.
  - The lower side **qualifies** 28–35% of the time. "Underdog to qualify" only pays at odds above about **2.9–3.6**.
- **Big-gap ties: lean BTTS No plus goals, not BTTS Yes.**
  - BTTS is only 39–44% in the Taça, DFB, Coupe de France and Copa del Rey.
  - O2.5 is still 58–66% there (DFB big gap averages **3.93 goals**).
  - The exception is the KNVB Beker, where big-gap BTTS is 57.6% and O2.5 is 72.8%.
- **Lean overs, compared with the league, in the KNVB Beker, Taça, Copa del Rey, Coppa Italia and Coupe de France.**
  - These cups run **+4.6 to +8.0 points of O2.5** and **+0.29 to +0.39 goals** above their top flight.
  - Treat the FA Cup and DFB like their leagues: within +0.7 points of league O2.5.
- **Lean unders in the EFL Cup same-tier ties and the Copa do Brasil.**
  - EFL Cup same-tier O2.5 is **43.2%**, against 56.6% in the PL.
  - Copa do Brasil O2.5 is **40.5%** overall and **34.9–36.4%** in 1-tier and same-tier ties.
- **Same-tier ties: do not assume the home team wins, and price the draw.**
  - The 90' draw rate is 22–36% (Coupe de France **35.7%**, Coppa Italia 29.7%, DFB 28.2%).
  - In EFL Cup same-tier ties, the away team won 37.0% against the home team's 40.7%.

## Files
- `/tmp/claude-0/-home-user/d079fd23-72ce-57d1-a534-38ee01bd16aa/scratchpad/cups/cup_matches.json` — every match with tiers, bucket and 90' score
- `/tmp/claude-0/-home-user/d079fd23-72ce-57d1-a534-38ee01bd16aa/scratchpad/cups/summary.json` — totals and per-season figures
- `/tmp/claude-0/-home-user/d079fd23-72ce-57d1-a534-38ee01bd16aa/scratchpad/cups/scripts/` — the fetch and analysis scripts
- `/tmp/claude-0/-home-user/d079fd23-72ce-57d1-a534-38ee01bd16aa/scratchpad/cups/raw/` — raw FotMob JSON
