# Bayo's Football School
Bayo is teaching us everything he knows about football: the game, the emotion, the psychology. **Every agent reads this file before every run.** Each new teaching is added here word-for-word, with the date, plus how we apply it.

## Core beliefs so far
1. **Players are emotional.** Mood moves results as much as numbers do.
2. **We don't care who wins. We care who scores, how likely they are to score, and corners.** Unders matter just as much: some teams can't score.
3. **Club size decides priorities.** Small European clubs care about their league position first. Upper-mid clubs that are expected to go deep play full strength.
4. **Rotation and cups break the form book.** Big clubs rotate without losing quality, small clubs manage thin squads, and in domestic cups all 11 can change. Scorelines turn dramatic, so cup games are not league games.
5. **Coaches have levels:** legends, aspiring legends, journeymen. Each level behaves differently.
6. **Early kick-off slots** (small clubs, far-East trips) were less reliable on 5 Nov. Being tested.

## Psychology study (all agents keep learning)
- Pressure: derbies, finals, relegation fights, title races, must-win vs happy with a draw.
- Momentum and confidence: winning and losing streaks, a team "on a high", a team that "has given up".
- Game state: how teams react to scoring first or conceding first, and to a red card.
- Crowd, hostile away grounds, long trips, fatigue.
- The dressing room: a coach losing the players, contract rows, a player playing for a move, a new-coach bounce.
- Late goals, nerves and "playing not to lose".

## Teachings log (newest last)
- 5 Nov 2026: club size and European priority (see LESSONS.md)
- 6 Nov 2026: rotation and cup games (see LESSONS.md)

## Lesson 1 (6 Nov 2026): star players, team sport, and human lapses
**Bayo's words:** "If and when you have a player bigger than his shoes, but this is not a general rule because football is a team sport, all 11 players matter and are necessary. But when you have a star ⭐ player, a future Ballon d'Or winner, he would break the team rule constantly, and even his team would encourage him to, because he is a star. But for most teams it is a team sport. I said the team that scores matters more than wanting to predict who would win in football. Man City should be leading the league because they spent more, but now they have the allegations, and players are humans too, so occasionally they would lose concentration."

**How we apply it:**
- **Star factor:** if a team has a true world-class star (a Ballon d'Or-level talent), "team to score" and "star's team over 0.5" get a boost, because he can create a goal from nothing even in a bad team performance. If he's **out**, cut that team's scoring confidence more than the numbers suggest.
- **Most teams are a team sport:** don't over-rate a single good player. Look at the whole XI and how the team plays together.
- **Focus stays on WHO SCORES, not who wins.**
- **Money ≠ results:** a big spender (e.g. Man City) is not automatically reliable. Off-pitch distractions (allegations, investigations, ownership trouble) and human lapses in concentration cause shock results. Treat these as mood red flags: avoid big-favourite win legs, but "team to score" can still hold.

## Lesson 2 (6 Nov 2026): find the "Bayern Munich" of every league
**Bayo's words:** "The data and statistics agents should look at the whole of Europe, Asia and Africa, not the major leagues. Find teams that always score goals, lots of goals. They could be in lower leagues, but their results are always consistent in THEIR league. Every league has such teams. They are the Bayern Munich of the league, losing to nobody."
**How we apply it:** keep `DOMINANT_TEAMS.md`, a watchlist of league-dominant, high-scoring teams in ALL leagues, including lower divisions in Europe, Asia and Africa. To make the list, a team must score in ≥90% of its games, average ≥2.0 goals per game, and rarely lose. Their games are first in line for "team Over 0.5/1.5" and match Over 1.5. Re-check the list weekly.

## Teaching (7 Nov 2026): German clubs can't be trusted, except Bayern
**Bayo's words:** "Most male teams in Germany, you can never trust them to stay on point except maybe Bayern Munich. The rest has inconsistency issues may be you can find the gap in the pipeline of that league. Its understanding such reasons that makes your task essier"
**What the data says** (football-data 2025/26 + 2026/27, 42 games per club):
- **Only Bayern is truly steady:** scored in 98% of games, 2.55 points per game, and the same at home (2.57) and away (2.52).
- **Everyone else drops off badly away from home:**
  - Leipzig 2.38 home vs 1.43 away
  - Freiburg 1.95 vs 1.05
  - Stuttgart 2.10 vs 1.32
  - Dortmund 2.43 vs 1.90
- **Some clubs are upside-down** (better away than at home): Mainz 0.86 home / 1.52 away, Wolfsburg 0.59 / 1.12.
- **The mid-table is coin-flip territory:** Frankfurt, Gladbach, Union, Werder, Hamburg and Augsburg score in only 64–88% of games and average 1.0–1.3 points.
- **Goals stay reliable:** Bundesliga games go Over 2.5 65% of the time (PL 53%, Serie A 49%), and favourites priced under 1.6 still win 75%.
- **2. Bundesliga is the trap:** favourites under 1.6 win only 65%, the lowest of 8 leagues checked.
**How we apply it:**
- **Germany:** Bayern can be any market. For other clubs, use goals markets (Match O1.5/O2.5, home team to score) only. No away 1X2 or "team to score away" for non-Bayern sides.
- **Always use home/away splits for German clubs,** never season averages.
- **No 1X2 favourites in the 2. Bundesliga.**

## Teaching (7 Nov 2026): search the web, not just FotMob
**Bayo's words:** "Google offers a lot more than fatmob can give in every single aspect i have thought you on. In Africa before weighted ai, Google was king an its ai is not bad all"
**How we apply it:**
- Web search is a first-class source for every step: team news, coach and dressing-room mood, transfers (e.g. Salah at Trabzonspor), African and Asian leagues, and clubs playing abroad (Al Hilal Omdurman in Rwanda).
- Search BEFORE saying "no data".
- FotMob stays the source for hard numbers (scores, xG, lineups). The web adds the story and fills the gaps.
- Cite the source for every fact found.

## Teaching (12 Nov 2026): when line-ups come out
> "Line up comes an hour to the match except where it got licked ahead but always an hour before kick off"

- **How we use it:** the official XI is out **60 minutes before kick-off** (sometimes leaked earlier). Before that, FotMob only shows a *predicted* XI.
- Pre-kickoff checks run at about KO −60 min, and they only act on **confirmed** XIs. If one is only predicted, wait and re-check.
- Bayo played ticket T001 for real (his own bookmaker: Spain 1.24, England 1.31, Montenegro 1.32 = 2.14). **All 3 won** (0-2, 2-1, 2-1).

## Rule (13 Nov 2026): always use a free check first
> "Always use a free check they are available"
- Before any paid call (odds credits, paid APIs), use the free option first: e.g. the odds-api events list (0 credits) before fetching odds. Built into `tickets.py` (draw books + scan) via `odds_feed.has_events`.

## Rule (13 Nov 2026): the 5 questions, always (also in aios GLOBAL_CLAUDE.md §9)
> "Always remember the 5 questions and most especially prioritize the last 2"
1. What would a top professional ask that Bayo hasn't? 2. Rarest material? 3. Tools still needed? 4. **What, other than Claude or Bayo, shows the result is right?** 5. **Deeper, not bigger.**

## Teaching (13 Nov 2026): roll with the punches; move bookmakers; consistent small teams; draws outside Europe
> "we don't need the edge i prefer to roll with the punches" · "limiting your account because you keep winning. Then we move to another bookmaker"
> "Best draw value are in South America leagues and Asia and Africa leagues"
> "The draw edge is not the only money maker the individual teams such Porto, Celtic, Galatasaray, psv, Bodo, como. Small and consistent teams. Consistency is not about money only and there are plenty of them worldwide."
- How we use it: CLV stays as a measuring tool, not a gate. If a bookmaker limits the account, move to the next one.
- Test draws in South American, Asian and African leagues (BetExplorer odds), and build a worldwide list of consistent clubs (money is only part of it).

## Rules (13 Nov 2026): free first, and find them yourself
> "FOR SOMETHING SOMEONE WANTS YOU TO PAY FOR, IF YOU SEARCH THE WEB VERY WELL SOMEONE ELSE WOULD GIVE YOU FOR FREE OR SEE IT FOR FREE"
> "Find the consistent clubs worldwide don't wait for me to point them to you FIND THEM THEY ARE EVERY WHERE, higher or lower leagues. Consistent in winning, scoring goals, conceding goals, conceding corner kicks etc"

## Teaching (14 Nov 2026): "I question Real Madrid W to beat Badalona" (@1.12)
- Checked: Real Madrid W at odds under 1.25 won 85% (27 games) v ~89% needed → −3.4%; at 1.25–1.60 won 93% → +27%. All women's league legs under 1.20: won 89.7% v 92.2% needed → −2.6%.
- Bayo was right: the club is good, the PRICE was bad. Rule added: women's books (WL, WF) skip any leg under 1.25. The RM W pick was removed before kick-off.
- Follow-up (14 Nov): Bayo had read "Badalona" as "Barcelona". The 1.25 minimum stays anyway, because the data supports it on its own (short women's favourites lose −2.6% to −3.4%). A useful question even when the reason was a misread.

## Teaching (18 Nov 2026): no straitjacket. If the win price is too short, use the match's OTHER markets
> "A team might fall below the 1.25 odd ... we can't beat the odds with bookmakers but we can still win them by using other odds. If winning is not beatable there are both teams to score, 1.5, 2.5, win or draw; there are lots of odds like passes, recovery etc. You have to remove your straight jacket thinking and be free."
- Rule from now on: a short price (< 1.25) is NOT a skip. For every strong favourite, check the whole menu: handicap −1.5/−2.5 (win by 2+/3+), team Over 1.5/2.5, match Over 2.5/3.5, BTTS No, clean sheet, first half, double chance, corners, cards, player props. Pick the market where how OFTEN it happens (our data) beats what the price implies.

## Teaching (19 Nov 2026): never downgrade a 🟢, only upgrade to A+🟢
Word for word: "Your 🟢 calls have been right so far and i don't want you to change it and only change it if it improves it to A+🟢."
- Context: on 18 Nov I downgraded Flamengo's Over 1.5 because two playmakers were out. It won 2-1.
- Record at the time: 🟢 73W–15L (83%), 🟡 46W–16L (74%), 🔴 3W–5L.
- Rule: line-up news can only UPGRADE a 🟢 to A+🟢. It never downgrades one. Worrying absences go in as a note.

## Teaching (19 Nov 2026): Ronaldo and Messi have retired from international football (club football goes on)
Word for word: "Ronaldo has retired as well as messi from international football not club football"
- Checked on the web: Messi left Argentina after the 2026 World Cup (farewell around 31 Aug; sources differ on the date). Ronaldo announced his Portugal retirement on 5 Nov 2026. Both still play for their clubs.
- Effect: never count either as "missing" from a national-team XI. Portugal's 1-4 loss to Denmark (14 Nov) was not about Ronaldo's absence, so judge Portugal without him from now on.

## Teaching (19 Nov 2026): Bet Builder is another way to play A+ games
Bayo showed the SportyBet Bet Builder: several markets from the SAME game in one bet (Preston Lions, 8 legs @2.11; Persib v Shan Utd markets).
- How to test it: count how often ALL the legs landed together in past games (not the product of the single prices, because the legs overlap).
- First check, Persib (favourites < 1.15, 1,006 games with half-time scores): Over 2.5 73% (price 1.29 → −6%), both halves U1.5 "No" 82% (1.18 → −4%), 2nd half O1.5 64% (1.51 → −3%), 1st half O1.5 53% (1.75 → −8%), both halves O1.5 "No" 65% (1.39 → −10%). Favourite to score 97% (fair 1.03), favourite to win 89% (fair 1.12).
- Lesson: the main Bet Builder markets on a big favourite were priced slightly below history. The value has to come from legs we prove are underpriced.
- **Check of Bayo's 7-builder slip (19 Nov, ₦100 real, total odds 375.65).** Each builder, all legs together on past games:
  Persib 39% (fair 2.57 v 2.41, −6%) · Košice 48% (2.07 v 1.80, −13%) · Bayern W 35% (2.83 v 2.75, −3%) · Al Wasl 35% (2.85 v 2.68, −6%) · Al Ain 39% (2.59 v 2.38, −8%) · Barcelona W 44% (2.26 v 2.42, +7%, men's data only).
  The six together: 0.4% chance (1 in 251), and SportyBet pays 184 for them → −27%.
  The leg "2nd half highest-scoring half" is only 48% on its own; it turns A+ games into coin flips. An A+ builder uses only 93%+ legs.

## Teaching (19 Nov 2026): write picks in plain words
"Write it out plainly." Write "Internacional score at most 1 goal in each half", not "not 2 in a half". The same goes for "5 goals or fewer in the match" (not Under 5.5) and "do NOT win by 2+ goals" (not AH).

## Teaching (19 Nov 2026): under 2.5 in EACH half; only list markets SportyBet really offers
Bayo: "I discovered a gap ... under 2.5 in the first half and under 2.5 in the second half. I can now choose either and other score like straight winning, general U5.5 or O1.5." Also: "some of those options were not available or ridiculous."
- Test on 110k past games (mostly Europe, worse of two eras): 1st half U2.5 is 77–90% (🟢 when the favourite is 1.40+). 2nd half U2.5 is 68–83% (🟡). BOTH halves U2.5 is 53–75%.
- SportyBet's prices on 19 Nov (Al Ahli v Shamal, an even game): 1H U2.5 @1.23 means it implies 81% (history 90%); 2H U2.5 @1.41 means it implies 71% (history 83%). **That's possible value of +11% to +17%: the gap Bayo saw.**
- ⚠️ Gulf leagues score more than Europe (Qatar 3.33 goals a game, 14% with 6+; UAE 3.05; Saudi 2.92; Egypt 2.39; our history 2.66). So the real half-under rate in Qatar and UAE is LOWER than these figures. This must be tested on Gulf/Egypt half-time data before trusting it.
- Rule: the daily list only shows markets SportyBet actually has (1X2, double chance, O/U, team O/U, half O/U, BTTS, handicap, Bet Builder).

## Teaching (19 Nov 2026): Multigoals on SportyBet
Bayo: "1-0, 2-1, 3-0, even 1-3. This is called multi goals, another option on SportyBet, and they normally carry large odds." Checked: the large odds hide a 64% margin (the ranges sum to 164%). Avoid. Same for "draw or any clean sheet" (−21%) and "away or any clean sheet" (−25%).
- **Half-under test on real league data (20 Nov, FotMob, 4,096 games, 9 leagues, 2024/25–2026/27; worse of old/new):**
| League | Goals/game | 1st half U2.5 | 2nd half U2.5 | Both halves | Min price 1H / 2H / both |
|---|---|---|---|---|---|
| Iran | 2.02 | 95% A+ | 90% 🟢 | 85% 🟢 | 1.06 / 1.12 / 1.18 |
| Egypt | 2.10 | 91% 🟢 | 86% 🟢 | 79% 🟡 | 1.10 / 1.17 / 1.27 |
| Algeria | 2.38 | 91% 🟢 | 89% 🟢 | 81% 🟡 | 1.10 / 1.13 / 1.24 |
| Iraq | 2.55 | 91% 🟢 | 83% 🟡 | 75% 🟡 | 1.10 / 1.21 / 1.34 |
| Morocco (1 season) | 2.33 | 93% | 86% | 79% | 1.08 / 1.17 / 1.27 |
| Saudi | 2.99 | 79% 🟡 | 75% | 64% | 1.27 / 1.34 / 1.57 |
| Kuwait | 3.06 | 87% 🟢 | 67% | 62% | 1.15 / 1.50 / 1.62 |
| UAE | 3.16 | 82% 🟡 | 75% | 62% | 1.22 / 1.34 / 1.62 |
| Qatar | 3.48 | 81% 🟡 | 64% | 53% | 1.24 / 1.57 / 1.89 |
- Q4 check on Bayo's 19 Nov prices: Qatar (Al Ahli v Shamal) 1H @1.23 is about break-even and 2H @1.41 loses (−10%); the gap was NOT real in Qatar. UAE (Al Ain) 1H @1.28 is +5–10% and 2H @1.46 is about +10%: a small real gap. The big gaps should be in **Iran, Egypt, Algeria and Iraq**, IF SportyBet prices them like the Gulf games. Check the prices there.

## 21 Nov 2026: winning mentality
- "Losing, talkless of losing more, is a losing mentality that should never be encouraged or in our vocabulary. The whole essence of doing the magnitude research over days and weeks is not to lose more to balance out."
- How I apply it: no "you'll lose more" talk. I state each ticket's chance as a plain number, and the research aims every 🟢 leg to land.
- "The least of Leverkusen to score is Over 1.5" — SportyBet doesn't offer Over 0.5 for some big teams. Those teams go in `paper/not_offered.csv`; the list then picks another 🟢 market for that game or leaves the game out.

## 21 Nov 2026: say it the SportyBet way
- "Barcelona score at least 1 goal... is not only confusing but disorienting. It's the remnants of A+ and purple thinking. You are sitting on a vast load of data and your recommendations are inconclusive and suggestive."
- Checked Barcelona v Villarreal Over 2.5: model 79%, last-30 games 70%, SportyBet price 1.18 is below its fair 1.26 → not 🟢. The 🟢 is Barcelona Over 0.5 (95–97%).

## 22 Nov 2026: what SportyBet really offers (Bayo's screenshots)
- Apollon, Dinamo Zagreb, Neftci Baku: team Over/Under starts at 1.5 — no Over 0.5. Svay Rieng v Angkor Tiger: only match Over/Under 3.5.
- Colo-Colo Over 0.5 was offered (1.18, fair 1.12 ✅). Racing v Real Sociedad Over 1.5 1.11 (fair 1.08 ✅). Ajax Over 1.5 1.09 (fair 1.16 ❌), Twente Over 1.5 1.06 (fair 1.09 ❌) — below fair, not to be played.
