# VALIDATORS.md: who, besides Claude and Bayo, can prove us right or wrong (13 Nov 2026)
Bayo's question 4, made permanent. Every claim needs at least one referee that neither of us controls.

## The 7 independent referees
1. **The market's closing price (Pinnacle):** the sharpest money in the world sets it. Beating it (CLV) proves a betting edge faster than profit. Live in `tickets.py`.
2. **Time (forward tests):** picks fixed BEFORE kick-off, judged by results we can't change. Timestamps from GitHub's servers and Telegram's servers (not our clocks) prove the pick came first.
3. **Other data sources:** the same fact checked in 2+ sources (football-data.co.uk, FotMob, the open Transfermarkt dataset, official league tables).
4. **Published research (academics with no stake in us):** peer-reviewed studies on the same questions.
5. **The bookmaker's behaviour:** prices moving our way after we bet = CLV; an account being limited after winning = the strongest (and most expensive) proof of an edge.
6. **Anyone who reruns our code:** every script and dataset is in GitHub. A statistician, another AI or a stranger can rerun them and must get the same numbers.
7. **Bayo's real bookmaker history:** SportyBet's own transaction record is the final, unarguable judge.

## Our claims v the referees
| Claim | Referee | Status |
|---|---|---|
| The new-coach bounce is a myth | Research: van Ours & van Tuijl (Dutch league, CEPR DP10191) and a Premier League replication found the same: dismissals don't improve results v a control group; it's regression to the mean | ✅ **Confirmed independently** |
| Money explains most of the table | Research: Szymanski & Kuypers, *Winners and Losers* (1999); Szymanski (IMF 2014): wage spending strongly drives position in England, Spain, Italy, France | ✅ **Confirmed** (they used wages; we used squad value) |
| Favourites win more than priced; long shots worse | Research: Cain, Law & Peel (2000), favourite-longshot bias in UK football fixed odds | ✅ **Confirmed** (matches lessons 18, 21, 22) |
| Draws are sometimes under-priced (Serie B, China, Greece) | Research is mixed: one English study (2002–06) finds a reverse bias on draws (draws better value), others find draws roughly efficient. **Real referees: forward test + CLV from 20 Nov** | ⏳ **Pending**; literature neither confirms nor refutes |
| Our stats model loses to the market | The market itself (Pinnacle closing, 66k games) + research on efficient betting markets | ✅ Confirmed |
| Hot streaks are over-priced; 2–3-year consistency slightly under-priced | Research on overreaction in betting markets (to check) + forward test | ⏳ Pending |
| Portugal big 3 = 40/42 top-3 places; PSG 12/14; Bayern 13/14 | Official league tables (anyone can check) | ✅ Verifiable by anyone |
| Arsenal 1-0 wins since 2023 (27% of wins, 2nd in PL) | Official results / any stats site | ✅ Verifiable by anyone |
| SportyBet bonus 2% at 3 legs, ~8.9% at 12 | Bayo's own slips (SportyBet's numbers) | ✅ Confirmed by the bookmaker's own receipt |

## Sources
- van Ours & van Tuijl: https://causalclaims.trfetzer.com/paper/DP10191.html · Springer: https://link.springer.com/article/10.1007/s10645-016-9277-0
- Szymanski (IMF, 2014): https://www.imf.org/external/pubs/ft/fandd/2014/03/pdf/szymanski.pdf
- Cain, Law & Peel (2000): https://ideas.repec.org/a/bla/scotjp/v47y2000i1p25-36.html
- Draw "reverse bias" study (English odds 2002–06): https://core.ac.uk/download/228131007.pdf (one of the results; author to confirm)
