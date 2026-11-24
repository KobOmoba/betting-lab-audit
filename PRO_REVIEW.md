# PRO_REVIEW.md: what a top professional would ask (13 Nov 2026)

Bayo's 5 questions; answered from our own data. Paper money only.

## The key fact
- Bayo's real slips: 59 legs, **76% won**, average odds **1.315**.
- At 1.315 you must win **78%** just to break even, so as flat singles that is **−5.4%**.
- **A high hit rate is not profit.** The only judge is price × chance.

## 1. Questions a pro asks that we haven't
- **Did we beat the closing price (CLV)?** It's the fastest honest proof of skill: it shows within about 50 bets, while profit needs more than 1,000.
- **What is the edge before placing?** chance × odds − 1 must be > 0. T001 was about −4% (46% v 48% needed) and still won: luck, not skill.
- **Why accumulators?** The bookmaker's margin multiplies on every leg (3 legs ≈ 3× the margin). Pros bet singles.
- **How much per bet?** A fixed % of the bankroll (fractional Kelly), only when the edge is > 0.
- **How many bets until we know?** About 1,300 legs at odds of about 1.3 to prove a +3% edge. 4 tickets prove nothing.
- **Where are the bookmakers weakest?** Not the Premier League. Local bookmakers that are slow to update, lower leagues, women's games, and the hour after line-ups come out.
- **Will a winning account be limited?** Soft bookmakers limit winners, so plan for it.
- **Were the rules written BEFORE the results?** If not, it's hindsight.

## 2. Rarest material
- **Already have, unused:** Pinnacle CLOSING odds (PSCH/PSCA, PC>2.5) and best-price (Max) odds for 13 seasons in data_hist/.
- **Bayo's unique asset:** his local bookmaker's prices (screenshots) v Pinnacle at the same moment. Nobody else has that dataset; it's where a local mispricing would show.
- **Line movement:** opening → closing prices with timestamps (paid: odds-API historical, Betfair historical data).
- **Player level:** who starts, minutes, xG per player (FBref, StatsBomb open data). We have xG for only 2,007 games.
- **Context:** referees, weather, travel, fixture congestion including cups and Europe.

## 3. Tools still needed
- **CLV tracker:** record the price at placement and Pinnacle's price at kick-off. Can build now; costs odds credits.
- **A bigger odds plan** (500 credits a month is too few for snapshots), or historical odds.
- **Line-up and injury feed with an alert at KO −60 min** (FotMob works; API-Football is a paid option).
- **Significance check:** bootstrap confidence ranges on ROI and CLV.
- **Exchange-quality prices** (Pinnacle via the feed; Betfair where legal) as the "true" price.

## 4. Proof that isn't from Claude or Bayo
- **The market:** beating Pinnacle's closing line, consistently.
- **Timestamps:** picks committed to GitHub BEFORE kick-off; the time stamp can't be edited later.
- **Independent trackers:** e.g. Pyckio (accepts Pinnacle odds only), Blogabet.
- **Baselines:** must beat "back every favourite under 1.6" and random picks over the same games.
- **The bank statement:** the bookmaker's own transaction history, the final judge.

## Step 1 built (13 Nov, "go CLV")
- **Proof CLV is the right referee** (97,522 games, Pinnacle open v close): bets 2%+ better than the close made **+6 to +7%**; bets 2%+ worse lost **8–14%**.
- `tickets.py close` records Pinnacle's price about 1 hour before kick-off → CLV per leg, shown on the cards and the TICKETS.md board.
- `tickets.py scan` places **value singles only** (1xBet odds × Pinnacle fair chance ≥ 1.02, odds 1.25–4.0, max 5 a day, ₦1,000). It runs in the daily job, so picks hit GitHub before kick-off.
- **First scan (13 Nov): nothing qualified.** Of 114 1xBet prices, the median is **−5.5%**. The only positive ones are underdogs: Wales 12.6 (+7%), Denmark 6.11 (+4.5%), Sweden–Bosnia draw 4.6 (+4.4%), Gibraltar 6.82 (+3.7%). 1xBet's favourites carry the cut; its long shots are sometimes generous.
- Credits: about 14 a day for the scan plus 2 per closing snapshot. ~385 left on the free plan.
