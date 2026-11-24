# 📘 RULEBOOK: every ACTIVE betting rule on one page (built 19 Nov 2026)
Read this FIRST on every run. Details live in the linked files, and nothing working has been removed (Bayo: "don't destroy or over-archive a process that works").
If two rules seem to clash, the one HIGHER on this page wins. Last check of whether I followed each rule: see "Weekly self-check" at the bottom.

## A. Always (every answer, every run)
1. **Bayo's 5 questions**, with **Q4 (independent proof)** and **Q5 (deeper, not bigger)** answered explicitly. Proof = closing price (CLV), pre-kick-off timestamps, out-of-sample / hidden-season tests. (GLOBAL_CLAUDE.md §9)
2. **Paper money first.** Never invent prices, scores or fills. Never print keys or tokens.
3. **Free first.** Search hard for the free version before saying anything costs money.
4. **Plain words.** "Internacional score at most 1 goal in each half", not "not 2 in a half". Mobile-friendly, short.
5. **Only markets SportyBet really offers** (1X2, double chance, O/U, team O/U, half O/U, BTTS, handicap, Bet Builder). Skip silly prices.
6. **Search the web + FotMob** before ever saying "no data". (7 Nov)
7. **Log Bayo's teachings word for word** in BAYO_SCHOOL.md, with the date.

## B. Colours (APLUS_RULES.md)
8. **🟣** = history 93%+ in BOTH eras at this favourite price · price ≥ fair (1 ÷ %) · team picks need a full-strength attack in the confirmed XI · one per game. Or: model 93%+ on Over 1.5 / home team score.
9. **🟢** = the same checks at 85–93%. The bot's 🟢 = bot hit-rate AND model ≥85% on Over 1.5 (MOOD_CHECK.md).
10. **🟡** = 75–85% · **🔴** = the evidence goes against the pick. 🔴 never goes on a ticket.
11. **Never downgrade or drop a 🟢 once issued. Only upgrade it to 🟣.** Worrying news goes in as a note. (19 Nov)
    - Entry gates still apply BEFORE a pick becomes 🟢: the validator must confirm it; Europe-midweek clubs, small clubs and rotating big clubs need the confirmed XI first (MOOD_CHECK "Priority check" and "Ticket hygiene").
12. **"No straitjacket"**: when a favourite is too short (<1.25), look at other markets and choose where frequency beats price (ALT_MARKETS.md).

## C. Line-ups and timing
13. Official XIs come out about 60 min before kick-off. Act only on CONFIRMED XIs; if FotMob shows "predicted" or "last XI", wait.
14. Pre-kickoff runs (16:43 and 18:43 UTC) do `python3 tickets.py close` (CLV) first, then the XI check. Telegram ONLY for an 🟣 upgrade.
15. For games outside those windows, set a one-off XI check about 60 min before kick-off.
16. Ronaldo (Portugal) and Messi (Argentina) are retired from international football. Never count them as "missing".

## D. Tickets and slips
17. Bot paper tickets: 3 picks each, at most 1 shared leg between tickets, goals and corners kept separate, "No bet today" if there's no 🟢.
18. Bayo's own slips/accas: one pick per game. Show the chance that ALL legs land (e.g. 5 × 95% = 77%).
19. **SportyBet bonus:** each leg must be 1.20+. Put 2–3 A+ legs from ONE game into a Bet Builder to reach 1.20+. The bonus is dynamic (no fixed table); log "Max Bonus" from real slips.
20. **Bet Builder test** = how often ALL legs landed together in past games (not the product of the prices). Avoid "2nd half highest-scoring half" (48%).
21. **Cash-out**: compare the offer with the slip's fair value (bookie prices with the margin removed, and our model). Take it only when the offer is fair or better.
22. Corners: team lines only, both averages ≥1.5 clear over the last 10 home/away games, home favourite. Fewer than 3 → no corners ticket.

## E. Books that run daily (paper, `tickets.py draws`)
23. Proven: **Serie B draws in even games** (strongest, confirmed by 2 sources), China, Elo nations, women's internationals (favourite), consistent clubs (Porto, PSV, Galatasaray, Bodø).
24. Watch: Thailand, UAE, Tanzania, Egypt, Nigeria, Vietnam, Iran 2nd div, Mexico 2nd div, Russia, Argentina (draws in even games); women's leagues (favourites ≥1.25).
25. Value singles: 1xBet price beats the Pinnacle fair price by 2%+.

## F. How the work is done
26. **Bike Method**: one step at a time, and wait for Bayo's go on new phases.
27. Every finished piece of work: commit + push + a journal line (context/sessions/), and Telegram when Bayo should see it.
28. **Agent team** (TEAM.md: Coach Scout, Tactics, Mentality, Stats, Validator): use the full team on big match days and whenever usage allows. Otherwise do a lean check, and SAY in the mood report which one was used.
29. Collectors that run more than 2 hours must be resumable (they stop at the 2-hour background limit).

## G. Retired (kept for history, NOT active)
- A+ drafts "1-0 trap" / "tired favourite" as gates: tested on 169k games, effect only 0–5 points. They're notes only now.
- Downgrading a 🟢 on line-up news (replaced by rule 11).
- Bot automation on SportyBet/1xBet: against their terms. Only exchanges with official APIs (Betfair/Matchbook/Smarkets), if Bayo can open an account.

## Weekly self-check (Mondays)
List each rule above with ✅ followed / ⚠️ partly / ❌ missed in the past week, and report the misses to Bayo.

## H. Added 20 Nov 2026
30. **Multigoals / Multiscores = AVOID.** They look big, but SportyBet's own Multigoals prices on one game (no goal 7.70 · 1-2 1.63 · 3-4 1.70 · 5-6 3.90 · 7+ 18.0) add up to **164%**, a **64% margin** (1X2 is about 5–10%). History agrees: every range lost 4–49% for a 1.20 home favourite (3,429 games). The closest to fair was "2-1/3-1/4-1" (−6%), still negative.
31. Each game in the list shows the **favourite and its price** first, and the picks read from the favourite's side.
32. **ONE VERDICT PER GAME (Bayo, 20 Nov: "make it clearer, not a suggestion... I get emotional").** The list gives exactly one pick per game with its colour (🟣 or 🟢) and a MINIMUM PRICE, or ⛔ NO BET. Below the minimum price = NO BET. No other options are shown. 🟡 is never a PLAY.
33. History is matched on BOTH the favourite's price AND the bookie's Over 2.5 price (how many goals the bookie expects). Picks above 96.5% are skipped (they pay about 1.01).
34. **Colours renamed (Bayo, 20 Nov): 🟣 PURPLE = the old A+ (93%+). 🟢 GREEN = PLAY, our decisive outcome (85–93%). 🟡 YELLOW = at your own risk (75–85%). ⛔ = NO BET.** One game, one outcome, one colour.
35. **Half-time picks (Bayo, 20 Nov):** in Iran, Egypt, Algeria, Iraq and Kuwait, the verdict is "1st half: 2 goals or fewer (1st half Under 2.5)" (91–95%, from 4,096 real FotMob games, `data_ht/`). Qatar, UAE and Saudi score too much: NO half-under there. Marked ⏱️ in the list.

## I. Reset (Bayo, 20 Nov 2026): "we are moving away from the success we experienced before A+ and purple"
36. **🟢 = the ORIGINAL standard, nothing lighter:** bot hit-rate AND model both 85%+ · team news checked · confirmed XI checked · price at or above fair (1 ÷ chance). Only 🟢 is a PLAY. Apply it to EVERY game the bot and model cover worldwide; no cap on how many 🟢s.
37. **🟣 / A+ are RETIRED.** Rules 8, 32–35 that use them are replaced by this section. "Never downgrade a 🟢" (rule 11) stays; strong news goes in as a note.
38. **Tickets: sized by rule 41 (combined odds 3.00+)**, one per game. Replaces "max 3" (rule 17). Bayo: "a small field doesn't prove anything; we are conducting research."
39. **Research picks** (the history-only daily list, half-time unders, Serie B draws) are 🟡 RESEARCH: logged and settled every day in `paper/research_picks.csv`, never mixed with 🟢. A research idea becomes 🟢 only after its own record proves it (100+ settled picks, hit rate and CLV both positive).
40. **Every pick is tracked**: price when sent, closing price (CLV) and result. The morning brief shows the 🟢 and 🟡 research records.

## J. Added 21 Nov 2026
41. **Every 🟢 ticket must have combined odds of 3.00 or more (Bayo, 21 Nov: "each ticket combination has to be above at least 3.0, that's where the fair rule is fair").** Legs go in kick-off order until the fair prices multiply to 3.00+ (`ticket_rule.py`); leftovers join the last ticket. Replaces the "up to 5 picks" size in rule 38. Each leg still needs its own fair price or better. A 3.00 ticket of fair legs wins about 1 time in 3, so expect more losing tickets than before, with bigger wins.
42. **Every team pick must be capable of scoring 2+ (Bayo, 21 Nov: "every team pick must be capable of scoring more than one goal").** A "team to score" 🟢 needs the team to have scored 2+ in **60%+ of its last 30 games** (`TWO_MIN` in green_list.py). Proof (17,999 bot-qualified games worldwide): teams scoring 2+ in 60–70% of games scored 86%, 70%+ scored 90%, under 50% only 77–79%. Same in old and new seasons. Teams whose Over 0.5 SportyBet doesn't offer go in `paper/not_offered.csv`. Still to build: drop a team for the week when its key scorers/creators are out.
43. **Key players (Bayo, 21 Nov, ON):** a pick is dropped when the team it relies on is missing its #1 scorer or #1 creator (FotMob injury list, or left out of a confirmed XI). That team is out for 7 days (`paper/key_out.csv`). Dropped picks are logged in `paper/key_dropped.csv` to prove later whether dropping was right.
44. **Straight wins and Over 2.5 come first (Bayo, 21 Nov: "find only straight wins and over 2.5")** — but only at the SAME 🟢 standard (bot and model 85%+). Order: win → Over 2.5 → Over 1.5 → team to score. Test (worldwide, all seasons): a straight win at 85%+ happens about once a month (odds ~1.05); Over 2.5 at 85%+ about 3 times a month (hit 82–86%). Favourites at 1.15–1.25 win 82% but still lose slightly to the bookie, so they are never 🟢.
45. **Women's leagues (21 Nov test, 3,028 games, 18 leagues):** "team to score" passed (86–87% with the 2+ rule); Over 1.5 did not (84%). Next: collect this season's women's results, then add women's "to score" picks.
46. **Write every pick as SportyBet shows it (Bayo, 21 Nov: "confusing... disorienting... remnants of A+").** "🟢 PLAY: Barcelona Over 0.5 · SportyBet market: Barcelona Over/Under". Only the relied-on team's status is shown ("key players fit"); no lists of the other side's absences.
47. ~~Under 4.5 fallback~~ **RETIRED 22 Nov (Bayo: "Under 4.5, 5.5 are not relevant markets... individually they are useless"). A game whose 🟢 market isn't offered is simply skipped.** Old text: When SportyBet doesn't offer a game's 🟢 market (Bayo, 22 Nov: "so what's the solution?"):** the game may use **Under 4.5** instead, but only at the same 🟢 standard (bot and model 85%+, at most 96.5%, fair price or better). Otherwise the game is skipped. Not-offered markets live in `paper/not_offered.csv` (from Bayo's screenshots).
48. **🟡 research → 🟢 (Bayo: "94% success should not be ignored"):** at 100 settled research picks, each market whose hit rate is at or above its expected rate joins the 🟢 lists, priced at fair or better. 22 Nov: 65 settled, 61 won (94% v 94% expected). Under 5.5 27/28, team Under 2.5 13/14, Under 4.5 10/11, 1st-half Under 2.5 6/6, +1.5 handicap 5/6.
49. **Not on SportyBet / not useful alone (Bayo, 22 Nov):** the +1.5 handicap ("doesn't lose by 2+") is NOT on SportyBet. Under 4.5 and Under 5.5 are useless as single legs; they may only matter inside a combined market (e.g. win & Under). Removed from the research list. Rule 48 now covers: team scores 2 or fewer, 1st-half Under 2.5, Under 3.5, favourite win/draw.
50. **Handicap +3 (Bayo, 22 Nov: "finish the handicap and 1X o/u market"):** the UNDERDOG doesn't lose by 3+ goals, when the favourite is 1.60–3.00. History (worse era): 1.60–1.80 87% · 1.80–2.00 90% · 2.00–2.40 93% · 2.40–3.00 95%, steady every year 2022–2026. Needs model 85%+ too. SportyBet: Handicap line **3:0 pick Home** (underdog at home) or **0:3 pick Away**. Fair price = 1 ÷ the lower of history and model.
51. **Favourite win-or-draw & Over 1.5** (SportyBet: Double Chance & Over/Under 1.5): only when the favourite is **1.12 or shorter** (≤1.08: 90%, 1.08–1.12: 85%; 1.12–1.15 only 81% → no). Needs model 85%+ too.
52. Order per game: win → Over 2.5 → Over 1.5 → team Over 0.5 → then (only if none of those pass) 1X & Over 1.5 → handicap +3. Both new markets are settled automatically (`settle_mood.py`) and kept in the 🟢 record.
53. **Combination, not one-dimensional (Bayo, 23 Nov):** win / Over 2.5 first when they pass (rule 44); otherwise every passing market competes and the pick is the one with the HIGHEST proven chance (lower of history and model): team Over 0.5, Over 1.5, 1X & Over 1.5, handicap +3.
54. **Over 1.5 needs bot AND model 88%+.** Proof: 20–22 Nov all 5 Over 1.5 losses were at 85–87% (19 such picks: 14W–5L); worldwide history shows Over 1.5 is the weakest market (bot 85–93% → only 80–85% landed). With this bar the 20–22 Nov 🟢 record would have been 46W–2L. Watch it on new games before trusting it (small sample).
55. **ONE list (Bayo, 23 Nov: "merge both lists... wholesome and complete"):** `one_list.py` replaces green_list + world_green in the daily run. Every game from both data sources (main leagues + worldwide) goes through one engine; when a game is in both, each market keeps the LOWER bot and LOWER model (both must agree). Then rules 41–54 as before. `--tonight` builds an evening list (6pm Nigeria to 4am UTC).
56. **Cups count too (Bayo, 23 Nov: Asian Champions League "is part of the pro-activeness I'm telling you about"):** continental and domestic cup games (no league table to fit a model) use two independent checks: worldwide history at the favourite's price (favourite scores: ≤1.15 96% · 1.15–1.25 94% · 1.25–1.40 91% · 1.40–1.60 87%; handicap +3; 1X & Over 1.5) AND the team's own last 30 games in any competition. Both 85%+.
57. **First graduate from 🟡 research (rule 48, 23 Nov):** "underdog scores 2 or fewer" (team Under 2.5) — 46 research picks, 96% landed v 95% expected. In the one list it needs bot (underdog's own 2-or-fewer rate + favourite's conceded 2-or-fewer rate) AND model 85%+ (max 96.5%), fair price or better, and it is used ONLY when no other market passes for that game (it pays little). SportyBet: "<Team> Over/Under", pick Under 2.5.
58. **Research is a waiting room, not a home (Bayo, 23 Nov: "Are the games in research to permanently remain there?"):** every research market is reviewed at 100 settled picks and every 100 after: at/above expected → joins 🟢 (rule 48); below → dropped to dead_ends. Today: underdog Under 2.5 → 🟢 (rule 57); "favourite doesn't lose by 2+" 92% v 94% expected → kept waiting; Under 4.5/5.5 singles → retired (Bayo); 1st-half Under 2.5 6/6 → too few yet.
59. **No more sends to the Aari brain** (Bayo, 23 Nov). Memory lives in `aios/brain/`.
60. **Price-aware list (curiosity loop, 24 Nov):** before a game goes on the list, its SportyBet page is read (public, read-only) and every 🟢 market that passes is priced. The list keeps the best market SportyBet pays at FAIR OR BETTER (✅). If SportyBet has the game but no 🟢 market at fair → the game is left out. If the game isn't on SportyBet's list → kept, marked "price not checked" (check it yourself).
   First run (24 Nov): 53 🟢 games → 36 had no fair price on SportyBet (handicap +3 1.02–1.11 v fair 1.05–1.15; team Under 2.5 1.02–1.13 v 1.05–1.16; Rangers/Leipzig/Bodø Over 0.5 1.04–1.06 v 1.07–1.15), 4 ✅, 13 not checked.

## K. ROLLBACK (Bayo, 24 Nov: "suspend anything new... after 11:22am 23rd November. Do a roll back to that time and retest")
- Code rolled back to commit a310169 (23 Nov 10:22 UTC = 11:22 Nigeria). **Rules 57 (underdog Under 2.5 in 🟢), 60 (price-aware list), the --early list and price_check are SUSPENDED** (scripts parked in `suspended/`; early-games task paused). Aari brain sends stay off (Bayo's own instruction).
- Found while checking: a 22 Nov change (goals_bot LINES += 4.5) made the goals bot pick "Over 4.5" (29 picks, 5W–14L). Removed; picks moved to `paper/ledger_goals_over45_mistake.csv`.
- Drift retest after the fix: last 30 bot picks expected 75%, actual 83% — the bot is landing MORE often than the model says (not a disruption).
