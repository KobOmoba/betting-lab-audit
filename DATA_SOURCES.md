# DATA_SOURCES.md: where our data comes from (all free; Bayo: "save the site, it has more to give")

| Source | What | How we get it | Notes |
|---|---|---|---|
| **football-data.co.uk** | Results + odds (average, best, Pinnacle open/close, O/U, Asian handicap, corners) for 22 European divisions since 2012 + 16 extra leagues | `matchdb.py --history`, bots refresh data2/ | Use https://football-data.co.uk (NOT www) |
| **Open Transfermarkt dataset** (dcaribou "transfermarkt-datasets"; Kaggle "player-scores") | 31 leagues 2005–2025: games (manager of each side, referee, attendance, formation), club_games, **game_events** (goals, cards, subs), **game_lineups**, appearances (minutes, goals, cards), **player_valuations** (market value history), transfers (fees), players, clubs, competitions, **countries, national_teams** | Free bulk download: `https://pub-e682421888d945d684bcae8890b0ec20.r2.dev/data/<file>.csv.gz` → data_tm/open/ | Updated weekly by the project; GitHub: github.com/dcaribou/transfermarkt-datasets · Kaggle: kaggle.com/datasets/davidcariboo/player-scores |
| **transfermarkt.com** | League pages (squad values, transfers, coach history) | `tm_collect.py` (slow, polite) | The gateway refused it once on 13 Nov; prefer the open dataset |
| **BetExplorer** | Results + average 1X2 odds for leagues WORLDWIDE (South America, Asia, Africa) | `bx_collect.py` (polite) | Key for testing draws/teams outside Europe |
| **Wikidata** (query.wikidata.org) | Owners (P127), chairpersons (P488) with dates, linked by Transfermarkt id (P7223) | `owners_collect.py` | Some labels are wrong (PSG chair); cross-check |
| **Wikipedia** | Current owner, president/chairman, sporting director (infobox) | `owners_collect.py` | |
| **FotMob API** | Fixtures, line-ups, results for almost every league | settle_mood.py, xig.py, league scans | Line-ups confirmed ~60 min before kick-off |
| **the-odds-api.com** | Live odds incl. Pinnacle and 1xBet | `odds_feed.py` (free plan, 500 credits/month) | ALWAYS free check first: `/events` costs 0 credits |
| Blocked from here | Capology (wages), FBref, worldfootball.net, footballtransfers.com, BeSoccer, sofifa | — | 403 from those sites |
