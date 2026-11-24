# WINNING_POWER.md: money + management → winning (Bayo, 13 Nov 2026)

Bayo: "Nobody beats the bookmaker's odds. The odds that matter are the odds of what good finances and good management bring: are you winning?"
So this file measures WINNING (titles, top-3 places, consistency), not betting ROI. Money data (Transfermarkt) is being collected; part 2 links it.

## 1. Who wins, league by league (2012/13–2025/26, final tables built from our results)
| League | Different champions | Titles | Top-3 places taken by the big 3 | Different runners-up |
|---|---|---|---|---|
| Spain | 3 | Barcelona 8, Real Madrid 5, Atlético 1 | **95%** | 3 |
| **Portugal** | 3 | Benfica 6, Porto 5, Sporting 3 | **95%** | 3 |
| Netherlands | 3 | Ajax 6, PSV 6, Feyenoord 2 | 83% | 4 |
| Greece | 3 | Olympiakos 9, AEK 3, PAOK 2 | 81% | 4 |
| Scotland | 2 | Celtic 13, Rangers 1 | 71% | 5 |
| **Germany** | 2 | **Bayern 13**, Leverkusen 1 | 71% | 6 |
| Turkey | 5 | Galatasaray 8, Beşiktaş 3, Fenerbahçe 1 | 71% | 4 |
| **France** | 3 | **PSG 12**, Monaco 1, Lille 1 | 67% | **6** |
| Belgium | 5 | Club Brugge 6, St-Gilloise 3, Anderlecht 2 | 62% | 6 |
| England | 6 | Man City 7, Chelsea 2, Liverpool 2 | 62% | 5 |
| Italy | 4 | Juventus 8, Inter 3, Napoli 2 | 62% | 5 |

## 2. Bayo's examples, confirmed
- **Portugal:** Benfica, Porto and Sporting filled **40 of 42 top-3 places** in 14 seasons (only Paços Ferreira 2013 and Braga 2023 broke in). Their edge is recruitment (buy young, sell high), not owner money.
- **France:** PSG won **12 of 14** titles. Behind them the contenders rotate: **6 different runners-up** (Marseille, Monaco, Lyon, Lille, Lens, PSG) and **9 different 3rd-placed clubs**. Monaco won once (2017) and Lille once (2021), then both were sold off.
- **Germany:** Bayern **13 of 14**. Stable owners (members' club, 50+1) and continuous management are the model of consistency.

## 3. Next (part 2, when the Transfermarkt data finishes)
- Squad value rank v final position, every league and season: how much of winning money explains.
- Clubs that win MORE than their money suggests (good recruitment/management: Portugal's big 3, Brugge, Union SG) v clubs that win LESS (Man United, Chelsea).
- Coach and owner changes v the next seasons' results.

## 4. Part 2: money → winning (England, all 4 EFL tiers, 14 seasons; Transfermarkt squad values, `money_winning.py`)
| Division | Money v final position (1 = money decides all) | Champion was the richest | Champion among top-3 richest | Richest club finished top 3 |
|---|---|---|---|---|
| Premier League | **0.77** | 64% | 86% | 93% |
| Championship | 0.56 | 21% | 64% | 50% |
| League One | 0.48 | 14% | 43% | 43% |
| League Two | 0.24 | 0% | 21% | 29% |
- **The higher the level, the more money decides.** In League Two, money barely predicts the table; management, recruitment and luck matter more.
- **Premier League: winning more or less than their money says** (points per game v what their squad value predicts, 10+ seasons):
  Man City **+0.18**, Liverpool **+0.17**, Arsenal +0.08, Crystal Palace +0.06 · Man United **−0.06** (4th richest on average, finishes 5th), Tottenham −0.07, **Chelsea −0.16** (2nd richest on average, finishes 5th).
- **Lower leagues, over-achievers:** Plymouth, Wycombe, Lincoln, Brentford, Ipswich, Preston, Burnley (well-run clubs). **Under-achievers:** Bolton, Stoke, Wigan, Reading, Oldham (several hit by ownership/financial crises).
- **Does it repeat?** Over-/under-achieving one season predicts the next only weakly (+0.14), so management quality matters but changes. Owner and coach data will show WHEN it changes.
- Remaining leagues: collection paused; the network gateway started refusing Transfermarkt on 13 Nov (it worked earlier the same day).

## 5. Part 3: money + management across Europe (open Transfermarkt dataset, free bulk download, `club_seasons.py` + `management_test.py`)
3,812 club-seasons, 2012–2024. Squad value = market value of the players who actually played that season.

**Money → final table** (14 leagues with full data; 1 = money decides everything):
Italy 0.81 · Netherlands 0.76 · Ukraine 0.73 · England 0.72 · Russia 0.71 · France 0.70 · Spain 0.70 · Greece 0.69 · Belgium 0.65 · Germany 0.63 · Turkey 0.61 · Portugal 0.61 · Scotland 0.57 · Denmark 0.56.
**Richest club won the title:** Germany 92% · France 85% · Greece 77% · Scotland 77% · Italy, Netherlands, Ukraine 62% … England 31% · Belgium 23%.
- England: money buys a top-4 place but the title is a fight between several rich clubs (City, Liverpool, Arsenal, Chelsea, United).

**Management (coach layer); every test predicts the NEXT season (Q4: out-of-sample):**
| Main coach in charge for | Clubs | Points per game above money, NEXT season |
|---|---|---|
| 1 season (new) | 1,525 | −0.01 |
| 2 seasons | 558 | −0.02 |
| 3 seasons | 210 | **+0.04** |
| 4+ seasons | 173 | **+0.04** |
- Coach stability helps a little (about +1.5 points a season), but most of it is clubs keeping coaches who already win.
- Winning above your money repeats only weakly (+0.15): management quality changes.

**⭐ The new-coach bounce is a myth (Q5: deeper):**
| Bad run (last 8 games) | Sacked coach: ppg before → next 10 | Kept coach, SAME bad run: before → next 10 |
|---|---|---|
| under 0.6 ppg | 0.36 → **1.02** (499 sackings) | 0.38 → **1.02** (3,694 cases) |
| 0.6–1.0 | 0.75 → 1.18 (718) | 0.77 → 1.12 (9,048) |
| 1.0–1.4 | 1.16 → 1.30 (567) | 1.19 → 1.24 (17,443) |
Clubs that sack the coach improve, but clubs with the same slump that keep him improve just as much. Bad runs end on their own ("regression to the mean"). The "new manager bounce" in the media is mostly an illusion.

**Bayern's lesson:** 4 coaches since 2019 (Flick, Nagelsmann, Tuchel, Kompany), still champions 6 of 7. Bayern's consistency lives in the **boardroom and recruitment**, not the dugout. Next: the owner/executive layer (Wikipedia/Wikidata) to test that directly.
