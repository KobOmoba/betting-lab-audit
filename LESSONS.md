# Lessons from real result slips (training loop)

Bayo sends photos of settled betting slips. Each one is saved in `slips/<date>/` and every leg is added to `slips/results.csv`.
**Before making picks, the runner MUST read this file and `slips/results.csv`,** and use them to change which markets it picks and how confident it is. After each new batch of slips, re-calculate the numbers below and add a lesson.

## Scoreboard (to 4 Nov 2026)
- Goals: 16 of 20 legs won (80%).
  - Over 0.5/1.5 on strong attacking sides is reliable.
  - Team over 1.5 for an away underdog failed twice (Boro, Bristol).
- Corners: 3 of 6 won (50%). Not good enough yet.
- Unders: 0 of 1 (Slavia not to score). Too little data.

## Lessons
1. A pick the mood check marked 🔴 must NEVER go on a ticket (Bristol O1.5 was flagged 🔴 and lost).
2. Be careful with "weak team won't score" (BTTS-No, team under 0.5) against top sides playing away. Home crowds and the need to chase the game produced a goal (Slavia 1-2).
3. Corners: avoid match-total O8.5 when one side may sit deep and protect a lead (Wrexham 2-0, Leipzig v City). Prefer team-corner lines backed by last-10 averages.
4. Accumulators of 10+ legs: 1 miss killed the 1 Nov ticket. Keep to 3-pick tickets.

5. Mood alone is not enough. Wrexham v Boro (Boro O1.5) was a mood call and missed, and so did Bristol and Slavia. A goals pick needs BOTH: stats that clear the line (venue form over the last 10, xG, head-to-head) AND mood that supports it. If mood is strong but stats are weak, it is 🟡 at best.
6. Corners at these odds need a hit rate of about 75% to profit as singles. 3 of 6 at 1.29-1.65 odds lost about 1.8 units on 1-unit singles. Tighter rules apply (see MOOD_CHECK): team-corner lines, last-10 averages clearing the line, at least 3 strong 🟢 or no corners ticket.
7. Learn from EVERY pick, not just the tickets (Bayo). All 🟢, 🟡 and 🔴 picks are recorded with their colour and reasons (paper/mood_picks.csv). After the matches, the runner settles every one from the real scores (flashscore/fotmob): won or lost, plus the corner count. Each summary then shows the hit rate by colour and market, e.g. "🟢 82% / 🟡 55% / 🔴 30%". If 🟡 keeps winning, the rules are too strict; if 🔴 keeps winning, the mood reading is wrong. Change the rules and write the lesson here. Tickets still use 🟢 only. The others are paper-tracked so the bot can learn.
8. First full settle (4 Nov picks, 29 settled from FotMob):
   - By colour: 🟢 13/17 (76%), 🟡 4/8 (50%), 🔴 1/4 (25%). The colours rank correctly; keep the rules.
   - By market: goals over 14/18 (78%), unders 1/4 (25%), corners 3/7 (43%).
   - **Unders are weak.** Porto–Napoli U2.5 lost 4-1, Bristol–Wolves U2.5 lost 1-2, and Slavia NOT to score lost. Only São Paulo–Corinthians 0-0 won.
   - **New rule:** an under or "not to score" pick is 🟢 only when BOTH teams have low xG (attack about 1.2 or less) AND there is a cagey-game reason. Otherwise it is 🟡.
   - Check every market exactly. Our 🔴 "Bristol–Wolves Over 1.5" was the MATCH total, and it won (1-2). The slip leg that lost was Bristol's TEAM Over 1.5, a different market.
   - Corners 3/7: match O8.5 lost in games where one side sat deep (Leipzig–City 8 corners; Wrexham–Boro 5; Bristol–Wolves 7). Team lines won (Wolves O4.5 with 5). This confirms lesson 3.

## How the scoreboard is kept
- `slips/results.csv` has one row per leg from the slip photos. The `our_colour` column records the mood-check colour.
- `python3 hit_rates.py` recalculates goals, corners, unders and 🟢-only hit-rates.
- The run_daily Telegram summary adds the hit-rates automatically. Copy them into the scoreboard above after each new batch of slips.
- `python3 settle_mood.py` settles EVERY mood pick (🟢/🟡/🔴) in `paper/mood_picks.csv` from FotMob scores and corner counts. It runs inside run_daily.sh, and hit_rates.py then shows the rates by colour and by market.

9. **5 Nov settle (43 mood picks + 20 player legs):**
   - All-time by colour: 🟢 20/28 (71%) · 🟡 28/38 (74%) · 🔴 2/6 (33%). 🟡 is now winning as often as 🟢, so the downgrades are too cautious.
   - **Pre-kickoff XI downgrades: 1 of 5 right.** Bournemouth, Panathinaikos, Benfica O2.5 and Celtic BTTS all won anyway; only Hajduk lost.
     - Rule change: when a striker is rested but a like-for-like striker starts, keep the colour.
     - Downgrade only when the whole front line is rotated, or there is no recognised striker.
   - **xG downgrades: 1 of 5 right.** Only "Marseille NOT to score" was right (it lost). Torreense O2.5, Getafe NOT, Kuching U2.5 and Palace BTTS all won.
     - Rule change: xG alone should move a pick one step at most, and should not override strong recent results.
   - **European away upsets:** Lincoln 1-0 Hajduk, Leverkusen 0-1 Marseille, Trabzonspor 0-1 Freiburg, Lillestrøm 0-1 Plzeň, Milan 0-2 Ferencváros. Five games ended with one goal or a 2-0 away win. "Favourite to score" (Over 0.5) went 0/2 for Leverkusen and Hajduk.
     - In UEL/UECL, BTTS and O2.5 are weaker than they look: our 🟢 BTTS went 0/2 today.
     - Prefer **Match Over 1.5** at about 1.15–1.20 to BTTS. Players' O1.5 legs went 11/14.
   - **1X2:** home favourites and big favourites mostly won (Bournemouth). Hajduk away at Lincoln lost. No 1X2 on minnow-away games in Europe.
   - **Players vs bot:**
     - Players' legs: 14/20 (one unsettled: Copenhagen–Iberia).
     - Bot tickets: B2 (Pana, Twente, USG to score) ✅ and the original B3 (Benfica, Lugano, NEC O2.5) ✅.
     - Lost: B1, B4, the value B3 (Lillestrøm and Trabzonspor O2.5) and the 21:00 ticket (Leverkusen).
   - **Our drop advice: 1 of 3 right.** Atalanta O2.5 lost ✅. Bournemouth to win won ❌. Sint-Truiden O1.5 won ❌.

10. **Kick-off slot (checked 5 Nov across all history; times from FotMob):**
   - Real slips: early 17:00–18:59 UTC (18:00–19:59 Lagos) 6/11 (55%) vs late 19:00–21:30 UTC 16/23 (70%).
   - Players' 5 Nov legs: early 6/12 vs late 7/8.
   - Mood 🟢: early 3/6 (50%) vs late 12/17 (71%). Every early 🟢 loss came on 5 Nov (Lincoln, Milan, Trabzonspor, Lillestrøm).
   - Bayo's point holds so far, but the sample is small (about 11–17 picks per slot), so the rule is **provisional** until there are 30+ early picks.
   - Early UEL/UECL games are often away trips to the East and Nordics, involve smaller clubs, and see heavy rotation.
   - **Rule for now:**
     - An early-slot pick is 🟢 only with a confirmed XI and both stats AND mood in support.
     - Prefer Match O1.5 to BTTS or O2.5.
     - **Max 1 early-slot leg per 3-leg ticket.**

## Lesson (Bayo, 5 Nov 2026): club size decides how much Europe matters
- **Big clubs in the Champions League** (title contenders): coaches rotate in the group stage and save the stars for the league and the knockouts. Expect calmer, controlled games, especially once qualification is nearly safe.
- **Small clubs in Europe** (Lincoln, Lillestrøm, Kairat, Iberia…): Europe is a bonus. **The league position is the real target** (avoiding relegation, a domestic title, a cup spot). They rest players before big league games, so line-ups and motivation are unpredictable. **Fewer 🟢 legs on these games.**
- **Upper-mid clubs in the UEL/UECL** (e.g. Benfica, Lugano, Copenhagen, Panathinaikos): they are expected to go deep, to the semis or the final, so they play their strong XIs and push for goals. **These are the best legs.**
- How to use it: before a 🟢 pick, ask "Is this European game a priority for this club?" Check the league table, the next league fixture, and what the coach says about rotation. If the answer is no, downgrade to 🟡.
- Evidence from 5 Nov: Lincoln 1-0 Hajduk, and losses in Lillestrøm, Trabzonspor and the early-slot games, while upper-mid home favourites went 3/3.
- **Back-test (runner, 5 Nov, all 4–5 Nov European mood picks, settled from FotMob):**
  - Upper-mid club as the scoring side: **8/8**. Benfica O2.5, Lugano O2.5, Panathinaikos, Twente, Union SG, Brugge, Como and NEC all won.
  - Big clubs: **3/5**. City to score and City O2.5 won, and Arsenal scored. Leverkusen blanked v Marseille, and Milan did not score v Ferencváros.
  - Games built on a small club: **1/5**. Viking–Sabah O2.5 won. Hajduk at Lincoln, Lillestrøm–Plzeň O2.5, Slavia NOT to score and Trabzonspor–Freiburg BTTS all lost.
  - The lesson holds on this (small) sample. Keep checking it.

## Lesson (Bayo, 6 Nov 2026): rotation and cup games break the form book
- **Big clubs (UCL)** can rotate freely: their squad players are hungry for a permanent shirt, so quality barely drops.
- **Small clubs (UEL/UECL)** must still play at the weekend and have no quality depth. They "manage what they have": tired legs, or a weaker XI.
- **Domestic cups (FA Cup, Carabao, Copa del Rey, Coppa Italia, DFB-Pokal, KNVB…)** are the worst case: a team can change all 11 from the weekend.
- **Result:** when you expect a high-scoring game, you often don't get one, and the scorelines become **dramatic and unpredictable** (upsets, 0-1s, shock 1-0s, or wild 4-3s).
- **Rules:**
  1. **Cup games are not league games.** Never use league stats alone for a cup tie. Use cup-only history: the club's last cup ties, how this coach treats cups, and the club's results with a rotated XI.
  2. In domestic cups and UEL/UECL group games, **Over 2.5 and big-favourite wins need confirmed XIs** (pre-kickoff re-check). If the XI is heavily rotated, downgrade to 🟡/🔴.
  3. Prefer safer lines (Over 1.5, Double Chance) or skip these games, unless both XIs are near full strength.
- **Study task (all agents):** build `CUP_RESULTS.md`: FA Cup and other cup results from the last 3–5 seasons vs pre-match expectations (favourite win %, O2.5 %, upset %, effect of rotation). Compare with league numbers. Update it after each cup round.

11. **Fri 6 Nov slip (dominant-team 1X2):** 3/4 won. Pyunik, Polissya and Bnei Yehuda all won as away/home favourites at 1.16–1.36. Alashkert lost 4-1 at BKMA. We had marked Alashkert 🟡 because they score only 6 goals in 6 away games, and that warning was right.
   - Dominant-team WINS work when the venue split agrees.
   - Never ignore a weak away split, however good the overall record.

12. **Germany (Bayo's teaching, 7 Nov; data in BAYO_SCHOOL):** Bayern is the only consistent side. The others have big home/away gaps or are upside-down (Mainz, Wolfsburg). Bundesliga goals are reliable (O2.5 65%), but results are not, except Bayern.
   - In the 2. Bundesliga, favourites win only 65%.
   - Rule: German picks use goals markets and home splits. No away 1X2 except Bayern. No 2. Bundesliga 1X2 favourites.

13. **Every league profiled (Bayo, 7 Nov: "same analysis on all leagues")**, in LEAGUE_PROFILES.md (37 leagues, last 2 seasons; re-run `league_profiles.py` weekly). Headlines:
   - **Goals leagues** (O2.5 ≥58%): Switzerland 69%, Bundesliga 65%, Eredivisie 64%, Norway 63%, China 60%, Denmark 59%, National League 58%.
   - **Unders leagues:** Argentina 35%, Scotland Championship 42%.
   - **Reliable favourites** (priced <1.6, win ≥78%): Serie B 83%, Japan 81%, La Liga 80%, Portugal 79%, Norway 78%.
   - **Avoid 1X2 favourites** (≤68%): Ligue 2 55%, League Two 57%, Poland 57%, Denmark 59%, Scotland Championship 62%, Championship 63%, Ireland 63%, Argentina 64%, 2. Bundesliga 65%, Sweden 65%, Switzerland 67%, Finland 67%.
   - **Steady clubs (any market, home and away):** Bayern, Dortmund, Barcelona, Inter, PSG, Arsenal, Brugge, Rangers, Feyenoord, PSV, Benfica, Porto, Sporting, Bodø/Glimt, Viking, Zenit, Krasnodar, Trabzonspor, Shanghai Port, Boreham Wood, Rochdale, York.
   - Everyone else: use their home/away split, and check the "home-only" and "upside-down" lists before any away pick.

14. **Weekend 7–8 Nov settled (paper):** 🟢 picks went 44/49 (90%).
   - By list: goals 22/26, wins 10/10, corners 12/13. The home-favourite corners rule works.
   - **Tickets:**
     - Won: Sat goals T2 (Linz, DAC, Ross), Sat corners C1 (Arsenal, Dortmund, QPR), Sun goals T1 (Atlético–Barça, Benfica, Lech), Sun wins (Porto, Union SG, Lech) and Sun corners C2 (Celtic, AZ, Real Sociedad).
     - Lost: Sat T1 (PSG and Sporting both won only 1-0), Sun T2 and T3 (Bolívar 1-0).
   - **The 4 goals misses were all 1-0 home wins by heavy favourites** (PSG, Sporting, Union SG, Bolívar). The favourites won, but the game died after one goal.
   - **Rule:** for very short home favourites (win odds ≤1.30), prefer the WIN or Team Over 0.5 to Team/Match Over 1.5. Over 1.5 needs the opponent to score too, or the favourite to keep pushing.

15. **Phase 1 calibration (12 Nov; CALIBRATION.md, built on a 73,609-match database):**
   - **The bot is over-confident at the top.** Its "95%" picks hit 85% live. In the 50k-match backtest, "91%" Over 1.5 hit 84% and "72%" Over 2.5 hit 65%. Its corners picks run about 10 points too high.
   - **Averaging two teams' rates exaggerates.** Ratings come out too high at the top and too low at the bottom.
     - Fix: shrink every rating toward the league average.
   - **"Home team to score" is under-rated by 4–21 points.** The bot ignores home advantage.
     - Fix: always use venue splits.
   - **The bookmaker beats the stats-only bot on O2.5** (Brier 0.2428 v 0.2486). Betting where the bot disagrees with the market lost 4–16%.
     - Rule: never bet on stats alone against the market.
     - Our edge must come from information the market under-weights: team news, rotation, club size, mood. Mood 🟢 picks hit 83%.
   - **Phase 2 goals model:** venue splits, shrinkage to league mean, a market blend, then the agents' adjustments on top.

16. **Phase 2 goals model (12 Nov; MODEL_BACKTEST.md, model.py):** Dixon-Coles style, refitted monthly with no look-ahead, tested on 40,921 matches in 39 leagues.
   - **More honest than the old bot.** "Home to score" is now on target, for example 84% predicted v 83% actual, where the bot was 4–21 points out.
   - **Still a little too confident at the extremes.** Totals rated 90% hit 87%; O2.5 rated 73% hit 68%.
   - **The bookmaker still wins.** On 1X2 (40,831 games) and O2.5 (1,035 games with odds), backing the model where it disagrees with the market lost 5–15%.
   - **Conclusion:** stats alone (bot or model) do not beat the market. The model is our calibrated base probability.
     - The edge must come from what the market under-weights: confirmed XIs, rotation after Europe, club priority, mood, cups, the women's game, lower leagues and corners.
     - That is exactly the agents' job.
   - Only 1,035 matches had O2.5 odds in our files, so the O2.5 value test is thin. Collect odds daily from now on.

17. **(12 Nov, drift monitor)** On the last 30 settled bot goals picks the model expected about 80% to land; only 63% did. Small sample, but the bot is picking games the numbers like and still missing. Keep checking news/mood on every leg; don't trust the base number alone.

18. **(12 Nov, Phase 4: Bayo's ideas as numbers; FEATURES.md, 107k matches)** Rest, club size, form, consistency, bounce-back and late-season pressure are all real, but the bookmaker already prices them. None beats the market alone. The model was missing two things, now flagged in the briefings: **big club at home** (+4 pts on the home win) and **home team in the late-season title race** (+4 pts). Bayern are priced right (no edge). Short home favourites under 1.6 win 3 pts more often than the odds say, but still lose 1.6% at average odds, so price-shopping matters. The edge must come from match-day news the price doesn't have yet.

19. **(13 Nov, close games; CLOSE_GAMES.md, 98k matches with Pinnacle closing odds)** Bayo's "65% end level or by one goal" gap is real in one place: **Italy Serie B draws in even games** (gap < 35%) land 33–35% v the market's 31%. That's +2% (2012–20) and +10% (2020–26) at ordinary prices, the first edge we've found at normal bookmaker odds. Never back draws in mismatches (−19%). Forward paper test from 21 Nov before any real stake.
    - Follow-up (all 37 leagues): lower leagues as a group are priced right (draws 28.8% v 28.6%, −5.8%), and underdogs don't upset more than priced. Only Serie B is solid; China Super League (z≈3.0) and Greece Super League (z≈2.4) are on the watch list.

20. **(13 Nov, everywhere search; EVERYWHERE.md)** 959,545 priced options across 38 leagues and 7 markets, learned season by season with confidence-weighted stakes. Loose trust → ₦10k to ₦1. Strict trust → ₦13k–₦21k. The ONLY gaps that survive without hindsight: **draws in close games in Serie B and the China Super League.** Goals, handicaps, favourites and underdogs are priced tight at average odds. More true gaps beat bigger stakes.

21. **(13 Nov, team mentality; TEAM_MENTALITY.md, 1,130 teams)** Team styles are real and repeat (goals-per-game correlation +0.46/+0.48 between 2012–20 and 2020–26), and Bayo's reads were right (Atlético low-scoring v big teams and beating small teams; Arsenal 1-0 wins since 2023). But team BETTING edges don't repeat (correlation about 0; past 'hot' teams did worse). The surviving pattern: clubs that are often big favourites win ~4 pts more than priced v small teams → about break-even at average odds → a candidate for bonus-boosted accas.

22. **(13 Nov, acca compounding of priced-in legs; ACCA_STUDY §8)** Big clubs v small teams: 9,473 legs win 71.6% v priced 68.2%, but −1.1% each at average odds. Stacked into accas with SportyBet's bonus: −3% to −12% per ticket; ₦10k shrinks at any stake. The bonus covers about 60% of the compounded cut (3 legs need 3.5%, 12 need 14.8%). It flips only with a bigger bonus at many legs, or by mixing in true-value legs (Serie B draws): 2 draws + 1 big club ≈ +17%.

23. **(13 Nov, elite-10 Over 2.5 weekly acca; ACCA_STUDY §9)** 10 famous clubs v small teams: Over 2.5 lands 67% (priced 65%), single ROI −3.3%. The weekly 7-leg acca landed only 43 of 425 weeks; ₦10k → ₦1,290 at 2%. Reliable legs multiplied become unreliable tickets (0.67^7 ≈ 6%). Watch: Bayern/Dortmund overs slightly beat the price.

24. **(13 Nov, form v history; TEAM_MENTALITY §4)** Short hot streaks (beating the odds over the last 5–10 games) are OVER-priced: those teams do 2–4.5 pts worse next game than cold teams, in both halves. Sustained 3-season consistency is slightly UNDER-priced (+0.9% hot-minus-cold; +2.7% v small teams since 2020). Back clubs that have been consistent for years (lasting recruitment/management); fade short hype. Next data: squad values, transfer spend, manager tenure.

25. **(13 Nov, money + management; WINNING_POWER §5, open Transfermarkt data)** Money explains most of the table (rank correlation 0.56–0.81 across 14 leagues; the richest club wins the Bundesliga 92% of the time, the PL only 31%). Coach stability adds a little next season (+0.04 ppg for 3+ seasons). The new-coach bounce is a MYTH: sacked-coach clubs and clubs with the same slump that kept their coach both go from 0.36 to 1.02 ppg. Don't back a team because it changed coach; Bayern's consistency is board + recruitment, not coaches.

26. **(13 Nov, consistent clubs; TEAM_MENTALITY §5)** Bayo's picks Porto (+3.3%), Bodø/Glimt (+3.0%), PSV (+2.3%) and Galatasaray (+1.1%) beat the average price over 2015–26; Celtic −3.3%, Como −9.2%. A mechanical 'top 3 in 2 of the last 3 seasons' rule (198 clubs) loses −4.1%. Expert selection > mechanical rule, but it must be proven forward (registered list + timestamps).

27. **(13 Nov, consistent clubs worldwide; CONSISTENT_CLUBS.md)** Found by data, not by name: the most consistent winners (worst of the last 3 seasons) are PSV and Sporting 74%, Galatasaray 71%, then Barcelona, Real Madrid, Celtic, Benfica, Bayern 68%. Persistence test: winning (r +0.60), scoring 2+ (+0.56) and corners (+0.50/+0.54) are REAL traits; Over 2.5 (+0.40, top clubs fall to near average) and BTTS (+0.25) are mostly luck. Argentina dominates Under 2.5; Rangers, PSV and Olympiakos corners.

28. **(13 Nov, draws outside Europe; CLOSE_GAMES §7, BetExplorer)** South America, Asia and Africa as regions: draws priced right, and the bookmaker's cut is BIGGER there (−8% to −10%). Africa draws most (29.6%), priced in. Even-game pockets: Thailand +17.8%, China +10.5%, UAE +7.4%, Tanzania, Egypt, Nigeria small positives. China's draw edge is now confirmed in two independent sources (Q4). Thailand joins the watch list.

29. **(13 Nov, national teams; NATIONS_CONSISTENT.md, 49,940 internationals + Elo)** Nation traits are far less stable than club traits (win r +0.35 v +0.60; draws +0.06 = luck). Friendlies: favourites win 59% v 67% in competitive games, more draws. Home advantage is huge (49% home / 37% neutral / 24% away v a similar opponent). Most consistent: Argentina (win 75%, clean sheets 62%), Spain (unbeaten 90%, 2+ goals 70%), Senegal, Morocco, Algeria. Top Elo: Spain, Argentina, England, France, Portugal.

30. **(13 Nov, national teams v odds; NATIONS_CONSISTENT §7, BetExplorer 3,532 games 2019–25)** Internationals are the opposite of clubs: draws are OVER-priced (competitive 20% v 24% → −23%), favourites win more than priced (61% v 57%), and **our Elo beats the market**: where Elo rates the home side much stronger than the odds, +8.8% over 657 games, positive in both periods and both friendlies/competitive, bigger with bigger gaps (+13.5% at ≥ .15). z 1.6 → forward test. National-team markets are thinner.

31. **(13 Nov, women + youth; WOMEN_YOUTH.md, 5,343 priced games)** Draws are badly over-priced in all women's and youth football (19.0% v 21.6% → −23%; women's internationals −38%, every year): never back them. Women's international favourites win more than priced every year 2022–25 (+3.3% overall, friendlies and competitive alike). Our Elo does NOT beat the market for women (unlike men). Dominant women's clubs: Bayern W, Barcelona W, Lyon, Real Madrid W, Kansas City. Youth leagues: high-scoring; favourites a trap.
