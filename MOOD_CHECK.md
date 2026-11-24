# Mood Check + Stats Check (smarter betting bot)

**📘 run_daily.sh now sends the 🟢 lists itself (green_list.py, then world_green.py). Read RULEBOOK.md FIRST (section I, the 20 Nov reset, overrides earlier A+/🟣 rules): every active rule on one page. If anything below clashes with it, the rulebook wins.**

**Step 00: answer Bayo's 5 questions (GLOBAL_CLAUDE.md §9), above all #4 (independent proof: closing price, pre-kick-off timestamps, out-of-sample) and #5 (deeper, not bigger).**

**Step 0b (Bayo, 18 Nov): no straitjacket. When a favourite's win price is under 1.25, scan its other markets (handicap −1.5/−2.5, team goals, Over 2.5/3.5, BTTS No, clean sheet, 1st half, corners, cards) and choose where frequency beats price (ALT_MARKETS.md).**

**Step 0a (Phase 3): start from `reports/<date>-briefings.md` (written by `daily_model.py` in every daily run): model probability + best odds + value + the 4 most relevant memory lines for each match. For more memory on one match run `python3 memory.py "Home v Away League"`. A leg needs model (or market) × odds > 1.05 and no agent contradicting it.**

**Step 0 (training loop): read `BAYO_SCHOOL.md`, `LESSONS.md`, `TEAM.md`, `COACHES.md`, `CUP_RESULTS.md` (for any domestic cup tie, never use league stats alone) and `slips/results.csv` first, and apply them. The Home and Away Mentality agents own and deepen the "Psychology study" list in BAYO_SCHOOL.md. Whenever Bayo teaches something, log it there word for word, with the date. When Bayo's new slips arrive, log every leg, update the scoreboard and add lessons.**

**Sources (Bayo, 7 Nov):** web search + FotMob together. Search the web for news, mood, coaches, transfers and any league or club missing from our data. Never report "no data" without searching first.

**Agent lineup: `TEAM.md` (from 6 Nov 2026).** Every match batch goes through all 7 roles as sub-agents: Coach Scout (uses `COACHES.md`), Tactics A and B, Home and Away Mentality, Stats & Data, and the Validator. The Validator merges their reports and logs every disagreement in the daily mood report. This replaces the "two analysts + validator" setup below.

Paper money only. Run after `run_daily.sh`, on today's **goals** picks AND **corners**
picks (`paper/picks_<today>.csv`, `reports/latest_*`).

**Focus (Bayo):** we do not care who wins or loses. We care **who will score and how
likely they are to score**, plus corners. Markets: Over 0.5/1.5/2.5, team to score
(home/away), both teams to score, team over 0.5/1.5, corners over lines.
**Unders too (Bayo):** some teams can't score even if their life depended on it. Look just as hard
for UNDER 0.5 / 1.5 / 2.5 goals games and 'team NOT to score' / BTTS-No: blunt attacks, low xG,
long scoring droughts, missing strikers, defensive coaches, cagey derbies/finals, must-not-lose games,
bad weather/pitch. Same 🟢/🟡/🔴 + reasons. Tickets may mix overs and unders.
Bayo's rule: **players are emotional.**

## Use several agents (parallel)
Split the matches into batches by league (about 5–8 matches each) and give each batch to
its own subagent. Run one **goals** team and one **corners** team. Each agent does both
checks below for its matches and returns one block per match. Then merge the results.

## A. Stats check (numbers)
For each team: scored %, over 0.5/1.5/2.5 %, BTTS %, home/away split, average corners
for and against, and the odds (from `team_ratings_goals.csv` / `team_ratings_corners.csv`).
"Last 5 games" alone is lazy. Go deeper:
- **Head-to-head**: last 5–10 meetings between these two clubs (goals, BTTS, corners).
- **Form at the venue**: home team's last 10 at home, away team's last 10 away. Compare with the full season.
- **Quality of chances**: xG for and against (FBref, Understat, FotMob, SofaScore). Are they creating chances or just getting lucky?
- **Who scores**: top scorers and their recent form, how many goals come from players who are missing.
- **Opponent strength**: did the recent goals come against weak or strong teams?
- **Goal timing**: first-half vs second-half goals, and late goals.

## B. Mood check (people)
Web search (news, X/Twitter, club sites), last 7 days, both teams:
1. **Coach trust**: players not trusting or not wanting to play for the coach, coach
   under pressure, sacking rumours, new-coach bounce.
2. **Contracts**: deals given or refused, disputes, transfer sagas, a player playing for a move.
3. **Injuries and suspensions**: strikers, creators and key defenders. Lineups if out.
4. **Stakes**: derby, relegation, title race, must-win, nothing to play for, rotation
   before a cup or European game.
5. **Fatigue and travel**: midweek game, long trip, just back from an international break.
6. **Off the pitch**: fan protests, unpaid wages, ownership trouble, personal news.

## Verdict: show ALL picks, never hide any
Each pick gets 🟢 / 🟡 / 🔴 and **every reason** behind it, both stats and mood, with sources:
- 🟢 Stats and mood both point to goals or corners.
- 🟡 Mixed signals or no news.
- 🔴 Stats or mood work against it.

Format per match:
`🟢 Team A vs Team B: Over 1.5 (Team A to score)`
`  Stats: …  |  Mood: …  |  Sources: …`

## Tickets
- **Multiple tickets, 3 picks each** (not one or two): build as many 3-pick tickets as
  there are 🟢 picks. Do goals tickets and corners tickets separately.
- Tickets up to 5 picks (more when every leg is 🟢), one per game (RULEBOOK 38). 🔴 picks never go on a ticket.
- If there are no 🟢 picks, write "No bet today" for that market.

## Corners rules (tightened 5 Nov 2026, after the 4 Nov corners went 3/6)
- Use **real data**: each team's corners won AND conceded over the **last 10 games, split home/away**,
  from flashscore.com or fotmob.com (both load now). Bot stats are a starting point only.
- Also weigh **shots, wide play/crossing**, and **game state**: a favourite that may fall behind,
  or an underdog that must chase, pushes and wins corners. A team protecting a lead does not.
- **Prefer team-corner lines** (Team Over 3.5/4.5/5.5) to match totals.
- 🟢 only when **both** the team's corners-for and the opponent's corners-against averages clear the
  line **comfortably** (about +1.5 corners above a team line, +2 above a match line).
- **No corners ticket at all** if there are fewer than 3 strong 🟢 corner picks.
- Log every real ticket result in `slips/results.csv` (one row per leg, kind = goals/corners) and colours in
  `paper/mood_picks.csv`. `python3 hit_rates.py` gives the goals and corners hit-rates; put them in
  every Telegram summary.

## Output
- `reports/<today>-mood.md`: the full list with all colours and reasons, then the tickets.
- Telegram: send the full list in parts if it is long (Telegram has a size limit),
  then the tickets. Keep it phone friendly.
- Log every pick in the ledgers with its colour, so after 2 weeks we can compare the
  results for 🟢, 🟡 and 🔴.

## Independence (Bayo, 4 Nov 2026)
The betting runner may fix bugs in betting-lab itself without asking (paper money only), test, commit, and mention the fix in the Telegram summary. Never touch trading code, keys, or real money.

## Be specific (Bayo, 5 Nov 2026)
"To score" alone is too vague. For every pick, name the exact market and line a player can put on a slip:
Team Over 0.5 / 1.5 / 2.5 goals, Match Over/Under X.5, BTTS Yes/No, and 1X2 (1 / X / 2) or Double Chance only when the stats and mood clearly back it.
Give the likely odds and pick the safest line that still pays.

## Players' slips (5 Nov 2026)
Bayo gave our picks to other players. Their open bets are in `slips/<date>-players.csv`.
Review them, then play the bot's own paper ticket and compare: which legs you agree with, which you'd drop, and why. Settle both after the matches and add lessons.

## Upgrades (Bayo: "anything he wants he gets", 5 Nov 2026)
- **Validator:** before any 🟢 pick goes on a ticket, a separate research-validator subagent re-checks the injuries and expected lineup on FotMob. If it disagrees, log the disagreement but KEEP the 🟢 (Bayo, 19 Nov: never downgrade a 🟢; only upgrade to 🟣).
- **Weekly stats check (Mondays):** once there are 100+ settled picks, run statistical-analysis. Is 🟢 calibrated? Which markets and leagues pay? Write the answers into LESSONS.md.
- **CLV snapshot (13 Nov, Bayo "go CLV"):** every pre-kickoff run FIRST does `cd betting-lab && python3 tickets.py close` (Pinnacle price for ticket legs kicking off within 90 min → CLV), then commits `paper/tickets.csv`, `tickets/` and `TICKETS.md`. No Telegram for this alone.
- **Line-ups (Bayo, 12 Nov):** official XIs come out 60 min before kick-off (sometimes leaked earlier). Act only on CONFIRMED XIs; if FotMob still shows "predicted", wait and re-check.
- **Pre-kickoff re-check:** a scheduled wake-up about 60 min before the 17:45 and 20:00 UTC slots. Pull confirmed XIs. **Bayo, 19 Nov: never downgrade or drop a 🟢 on line-up news. Only UPGRADE it to 🟣** when the XI makes it even stronger (full-strength attack, rival's key defender or keeper out). Log any worrying absence as a note under the pick, without changing the colour. Telegram only for an 🟣 upgrade.
- **Value rule (once odds are available):** bet only when hit-rate × odds > 1.

## Two analysts + validator (Bayo approved, 5 Nov 2026)
For **every league batch**, run 3 subagents:
1. **Analyst A, stats:** FotMob xG for/against, last-10 home/away goals and corners, H2H, bot stats.
2. **Analyst B, people:** team news, injuries, suspensions, expected XI, coach pressure, stakes, rotation, travel (web search + FotMob).
   A and B work independently and in parallel. Neither sees the other's output.
3. **Validator:** merges A and B, re-checks every proposed 🟢 against FotMob (`api/data/matchDetails`, `teams`) and the odds feed, and returns the final colour.
   - Use `strategy-consultant:research-validator` (and `analyst-alpha` / `analyst-bravo` for A/B) when those agent types are available. Otherwise use general-purpose agents with these roles.
- **Only validated picks can be 🟢.** If A and B disagree, or the validator can't confirm a key fact, the pick is 🟡 at best.
- **Value rule:** with odds, keep a 🟢 only when the estimated hit-rate × odds > 1.0.
- **Odds feed:** the-odds-api.com, key in the env var `ODDS_API_KEY` (query parameter `apiKey`).

## Priority check (every European 🟢, from 6 Nov 2026; see LESSONS "club size")
For each team in a UCL/UEL/UECL/AFC pick, check before giving 🟢:
- (1) The league table position and what is at stake.
- (2) The next league fixture and how big it is.
- (3) Any coach or press comments on rotation.
- (4) The club tier: big UCL club / upper-mid UEL-UECL contender / small club.
**Upper-mid contenders playing at home are the best legs.** Small clubs and rotating big clubs cap the pick at 🟡 unless the confirmed XI is near full strength.

## Ticket hygiene (from the 6 Nov pipeline review)
- **Overlap:** any two tickets may share at most 1 leg. If there aren't enough 🟢 legs, make fewer tickets plus singles.
- **Odds on every leg:** `python3 odds_feed.py <sport>` gives the best EU price. Value = our hit-rate × odds > 1. Short favourites (about 1.25 or less) need ≥80% evidence.
- **Venue and opponent:** a dominant team's numbers must be split home/away and weighed against the opponent's conceding at that venue.
- **Europe Wed/Thu → weekend:** flag every club that played in Europe midweek. It can only be 🟢 after the confirmed XI.
- **Corners:** team lines only, both averages ≥1.5 clear (last 10 home/away), and the corners team must be the home favourite (game state). Fewer than 3, no ticket.
- **Settling:** settle_mood.py records the kick-off time. hit_rates.py reports by list (goals/wins/corners) and by slot.


## 🟣 (Bayo, 19 Nov): see GREEN_LOSSES.md
- **🟣 (tested on 169k games):** the model says 93%+ on Over 1.5 or home team to score (hit 91–95% in both eras), AND the confirmed XI has a full-strength attack. The 1-0 trap and midweek rest only move the hit rate by 0–5 points; use them as notes only. Each A+ leg must pay ≥1.08.
- For a big-favourite goals 🟢 with a 1-0 risk, also offer "favourite to win" as the cover pick.


## ⭐ The one A+ definition (19 Nov): see APLUS_RULES.md. It overrides earlier A+ drafts in this file.
