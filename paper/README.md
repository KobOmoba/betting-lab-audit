# Paper betting tracker (no real money)
- Started 1 Nov 2026. Stake ₦1,000 paper per pick.
- `python3 scan.py` rates ~650 teams in 36 leagues (last 30 games each) and writes the week's top 10 Over 1.5 picks to `paper/picks_<date>.csv`.
- Each pick is tracked as a single bet AND all 10 together as one accumulator.
- After the games, results and SportyBet odds get filled in. Judge after ~300 picks.
- Not covered yet (no free data): women's leagues, Champions League, African and Asian leagues outside China/Japan.

## Daily bots (added 1 Nov 2026)
- `bash run_daily.sh` runs `goals_bot.py` + `corners_bot.py`, then sends ONE Telegram summary.
- Ledgers: `paper/ledger_goals.csv`, `paper/ledger_corners.csv` (singles + one acca per market per day).
  The first slip (`picks_2026-11-01.csv`) is in the goals ledger as acca `2026-11-01-slip1`.
- Reports: `reports/YYYY-MM-DD-goals.md` and `-corners.md`.
- **SportyBet odds:** type them into `paper/odds_input.csv` (date,match,market,odds). Market names:
  `Over 1.5`, `Over 2.5`, `Match corners Over 9.5`, `Team corners Over 4.5`, ... Match must be "Home v Away"
  as in the report (team corners: "Home v Away (Team)"). Wins with no odds show as "odds unknown".
- SportyBet API (www.sportybet.com/api/ng/factsCenter/...) is BLOCKED (proxy 403, tested 1 Nov 2026).
  `common.sportybet_odds()` is the place to plug it in once allowed.

## Data sources
| Source | Status | Used for |
|---|---|---|
| football-data.co.uk (no www) | works | 36 leagues results + fixtures; corners only in the 20 main European files |
| raw.githubusercontent.com/martj42/international_results | works | men's national teams (incl. Africa/Asia) |
| raw.githubusercontent.com/martj42/womens-international-results | works | women's national teams |
| raw.githubusercontent.com/openfootball | works, but CL only up to 2025-26, no 2026-27 file | not used (stale) |
| www.football-data.co.uk, sportybet.com, api.football-data.org, thesportsdb.com, site.api.espn.com, api.sofascore.com, fbref.com, fixturedownload.com, api.openligadb.de, clubelo.com, flashscore.com, soccerway.com, understat.com, worldfootball.net, github.com/api.github.com | blocked | — |
Still missing: women's club leagues, Champions League 2026-27, African/Asian club leagues (except China/Japan).
