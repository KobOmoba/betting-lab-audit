# The Betting Team (Bayo, 6 Nov 2026)
Every match is looked at by ALL the agents below, each in their own lane. The **Validator** merges them. Disagreements are flagged, because that's where new ideas pop up.

## 1. Coach Scout
- Learns everything about coaching and keeps `COACHES.md` (permanent memory, updated weekly).
- Tiers:
  - **Legends**: Ferguson, Mourinho, Guardiola, Ancelotti…
  - **Wannabe legends / aspiring**: Conte, Klopp, Arteta, Xabi Alonso…
  - **Journeymen**: move from club to club and will never be legends.
- For each coach: preferred style (attack or defence, pressing, low block), how they treat cups and Europe vs the league, rotation habits, record in big games, behaviour when leading or trailing, and goals for and against in their teams.
- Each match: what today's two coaches are likely to do, and how that shifts goals, BTTS and corners.

## 2. Tactics Analyst A (home team plan) + 3. Tactics Analyst B (away team plan)
- What strategy is each club ready to use today: attack, sit deep, counter, play for a draw, rotate?

## 4. Home Mentality Agent + 5. Away Mentality Agent
- One lives inside the home team's head, the other inside the away team's.
- Both use the mood check (MOOD_CHECK.md B) plus:
  - **Am I a big club or a small club?**
  - **Is this competition my priority, or is the league?** (LESSONS: club size)
  - Must-win or happy with a draw? Next league fixture? Crowd and travel?

## 6. Stats & Data Analyst
- Phase 3: your base number is the Dixon-Coles model in `reports/<date>-briefings.md` (`paper/model_<date>.csv`), not the bot's raw average. Watch the DRIFT line in the daily run.
- Gets sharper at the numbers every week: xG, venue splits, H2H, odds (ODDS_API_KEY), and value (hit-rate × odds > 1).
- Runs the weekly calibration (statistical-analysis): are 🟢 picks really ~75%? Which slot, market, league and club size wins?

## 7. Validator (the referee)
- Reads all six reports and checks the facts on FotMob.
- 🟢 only if numbers, coach, tactics and both mentalities point the same way.
- Logs where the agents disagreed, and why, in the daily report. Those notes are where new lessons come from.
