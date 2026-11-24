# The 8 Levels of Operation: betting-lab roadmap (Bayo, 12 Nov 2026)
Paper money only. Built one step at a time (Bike Method); Bayo approves each phase.
Scorecard at the start: 🟢 picks 73/88 (83%), but most wins have no recorded odds, so profit is unproven.

| Level | Role | What we already have | Gap → next step |
|---|---|---|---|
| 1 | Data Engineer | football-data CSVs (37 leagues), FotMob scan (155 leagues), intl results, odds API, slips | One clean **match database** (SQLite): every match, odds, corners, xG, lineups, our picks and results, with one team-name map |
| 2 | Data Scientist | LEAGUE_PROFILES, NATION_PROFILES, CUP_RESULTS, hit_rates by colour/list/slot | **Calibration**: do "80% picks" really hit 80%? Which features predict wins? |
| 3 | ML Engineer | rules + averages only (no trained model) | **Train a model** (Poisson/Dixon-Coles for goals, gradient boosting for O1.5, team-score, corners) on 2+ seasons; test on held-out games |
| 4 | MLOps Engineer | cron routines, Telegram, settle script | **Model registry + daily retrain + drift monitor**: alert if live hit-rate drops below the backtest |
| 5 | AI Engineer | 7 agents, web search, LESSONS/BAYO_SCHOOL text | **RAG over our own memory**: agents retrieve the relevant lessons, coach and club notes per match instead of reading everything |
| 6 | Agent Engineer | TEAM.md roles, validator, pre-kickoff checks | **Planner agent**: model shortlist → agents check → validator → value check → tickets, with memory routing per league |
| 7 | Research Engineer | — | **Implement proven papers**: Dixon-Coles (1997), Kelly staking, closing-line-value tracking |
| 8 | AI Researcher | Bayo's insights (mood, club size, Germany, cups) | **Novel signals**: turn Bayo's psychology into measurable features (rotation index, priority index, derby/pressure flags) and test them against the model |

## Phase plan (Bike Method)
- **Phase 1 (Levels 1–2):** build the match database, then a calibration report. *Ready to start; waiting for Bayo's go.*
- Phase 2 (Levels 3 and 7): train a Dixon-Coles goals model, backtest it, and compare it with our agents.
- Phase 3 (Levels 4–6): run the model daily with a drift alert, and have agents use RAG memory, with the model feeding the agents.
- Phase 4 (Level 8): turn Bayo's ideas into features and measure which ones add edge. **Done 12 Nov:** `features.py` → FEATURES.md (lesson 18). History extended to 2012–2026 for all 20 main leagues (data_hist/).
