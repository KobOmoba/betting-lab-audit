# TEAM_MENTALITY.md: team-by-team character v the bookmaker (Bayo, 13 Nov 2026)

Script: `team_mentality.py` (builds the table). 173,995 matches, **1,130 teams**, 38 leagues, 2012–2026.
Opponent class from the team's own price: **v big** (team's win chance < 30%), **v equal** (30–55%), **v small** (> 55%).

## 1. Bayo's four theories
| Theory | What the data says | Verdict |
|---|---|---|
| Atlético defensive v big teams | 2.22 goals a game v big teams (La Liga 2.73); Under 2.5 +24% ROI, but only 37 games | ✅ style true; too few games to bet on |
| Atlético attacking v small | Wins 76% v priced 67% (ROI +8.9% / +6.5% in both halves). But low-scoring wins before 2020 (Over −24%); more goals since 2020 (+8%) | ✅ beats small teams more than priced; the goal style changed over time |
| Arsenal's 1-0 wins | 2012–26: only 19% of wins were 1-0 (Everton 28%). **2023–26 (Arteta):** 27% of wins 1-0, **2nd in the EPL** after Everton (32%) | ✅ for the current Arsenal only |
| Barcelona loves small teams | Win 77% v priced 75%; 3.50 goals a game v small (league 3.03) | Style ✅, but priced in (ROI −2.1%) |
| Bayern doesn't care | 3.71 goals a game v small; wins 77% v priced 76%; ROI −3.8% | Style ✅, priced in |

## 2. The proof test: do team traits REPEAT, and does the market miss them?
- **Styles repeat:** a team's goals per game v small teams in 2012–20 predicts 2020–26 (correlation **+0.46**, 140 teams); v big teams **+0.48** (547 teams). **Team mentality is real.**
- **Betting edges do NOT repeat:** team × opponent class × market, 30+ games in each half:
  | Market | Cells | Early v late ROI correlation | Cells that were +10% before 2020 → after 2020 |
  |---|---|---|---|
  | Win | 1,292 | +0.07 | **−11.3%** (all: −8.3%) |
  | Over 2.5 | 809 | +0.04 | −5.8% (all: −6.0%) |
  | Under 2.5 | 809 | −0.00 | −8.9% (all: −6.3%) |
  | Handicap | 809 | −0.08 | −5.4% (all: −4.1%) |
- Picking teams because they paid well before does WORSE than random afterwards. The bookmakers learn each team's character fast.

## 3. The one team-level pattern that holds: big clubs v small teams
Backing a team when it's the big favourite, grouped by how often the club is a big favourite (measured before 2020):
| Club type | 2012–20 won v priced (ROI) | 2020–26 won v priced (ROI) |
|---|---|---|
| Rarely favourite | 61.6% v 60.7% (−5.4%) | 64.4% v 61.8% (−2.6%) |
| Often favourite | 70.9% v 66.6% (**+0.1%**) | 70.1% v 66.0% (**+0.2%**) |
| Dominant | 75.4% v 72.2% (−2.1%) | 75.8% v 71.4% (+0.3%) |
- Big clubs win about **4 points more often than priced**, in both halves. At average odds that's only break-even (the bookmaker's cut eats it), but **break-even legs + SportyBet's multi-bet bonus = positive** (ACCA_STUDY.md). The ingredient: "often favourite" clubs v small teams, odds 1.20+ so each leg qualifies for the bonus.

## Lesson
Mentality is real and history shows it, but **the market prices famous mentalities fast**. What's left: (1) big clubs v small teams as near-fair legs to pair with the bonus, (2) close-game draws in Serie B/China, (3) places the market knows less (Africa, line-up news).

## 4. Bayo: "history misleads; money, recruitment and management change clubs; use actual form" (13 Nov), `form_vs_history.py`
Before every game (no look-ahead): how much each team BEAT ITS OWN ODDS over its last 5 / 10 / 20 / 38 games and the last 3 seasons. Next-game ROI by form fifth (Q1 cold … Q5 hot), average odds:
| Back the team to win (all games) | Q1 cold | Q5 hot | hot minus cold (2012–20 / 2020–26) |
|---|---|---|---|
| last 5 games | −6.1% | −9.5% | −4.5% / −2.2% |
| last 10 | −5.8% | −9.1% | −3.7% / −2.9% |
| last 20 | −6.6% | −8.8% | −2.4% / −2.0% |
| last season (38) | −7.2% | −8.3% | −1.1% / −1.1% |
| **last 3 seasons** | −7.7% | **−6.7%** | **+0.9% / +0.9%** |
- **Hot streaks are OVER-priced:** teams that beat their odds over the last 5–10 games do WORSE next game than cold teams, in both halves. The bookmakers (and the public) overreact to short form.
- **Sustained consistency (2–3 years) is slightly UNDER-priced:** the 3-season window is the only one where "hot" beats "cold" (+0.9% both halves; v small teams +0.5% / +2.7%; Over 2.5 +1.2% / +2.5%).
- **So Bayo is right with a twist:** "consistent over the last couple of years" (good money, recruitment and management that last) carries a little value. "Hot for the last few weeks" is a trap the market sets.
- **Missing data that would test the cause directly:** squad market value, net transfer spend, wage bill, manager tenure and changes (e.g. Transfermarkt). Next to collect.

## 5. Bayo's "small and consistent teams are money makers" (13 Nov), `consistent_teams.py`
**Bayo's own examples, backed to win in EVERY league game 2015–2026 at average odds:**
| Club | Games | Won v priced | ROI |
|---|---|---|---|
| **Porto** | 384 | 75.0% v 68.2% | **+3.3%** |
| **Bodø/Glimt** | 312 | 58.3% v 53.9% | **+3.0%** |
| **PSV** | 378 | 72.2% v 66.9% | **+2.3%** |
| **Galatasaray** | 401 | 63.3% v 56.6% | **+1.1%** |
| Celtic | 423 | 74.2% v 71.7% | −3.3% |
| Como | 243 | 35.8% v 35.9% | −9.2% (mostly lower-league years; the rise is recent) |
- 4 of Bayo's 6 clubs beat the price over 11 years, at ordinary odds. All 6 win MORE often than the bookmaker expects, except Como.
**A mechanical rule** (a club is "consistent" if it was top 3 in 2 of its last 3 seasons; no hindsight), 198 clubs, 29,444 games:
- They win more than priced (54.7% v 53.0%), but backing them all loses −4.1% (v small teams −1.5%; v big teams −16%).
- "Small & consistent" (not a recent multiple champion): −4.6%. Giants: −2.8%.
- **So:** a mechanical "top-3 recently" rule doesn't pay. **Bayo's handpicked clubs do**, which could be real knowledge (club culture, recruitment, stable management: Porto/PSV/Bodø sell well and rebuild) or hindsight. **Q4 referee:** register Bayo's list TODAY (GitHub timestamp) and paper-track it forward.
