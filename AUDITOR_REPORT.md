# Independent auditor's report (given by Bayo, 24 Nov 2026)

Verbatim. This is what the audit bot implements (plan: `AUDIT_PLAN.md`).

---

Analysis of Your Concept

Your framework is genuinely sound in its core logic: two independent estimators (frequentist backward-looking vs. parametric forward-looking) that must agree before a pick is flagged. That's a legitimate ensemble/consensus approach. But a top professional would push hard on several fronts you haven't yet addressed. Let me structure this the way they would.

## 1. What a top professional would ask that you haven't asked

a) "What is your base rate and your edge relative to the market?"
Not "does the model agree with the bot" — but "does either beat the closing line?" A model that agrees with a naive counter is not validated; it's correlated. The professional asks: what is the Brier score / log-loss of the model vs. the closing odds implied probabilities? Without that, agreement between two witnesses proves nothing about accuracy — only about consistency.

b) "How do you handle the bot's selection bias?"
Your bot counts "last 30 matches" — but last 30 in what competition? Cup games vs. top opposition vs. relegation dead rubbers are pooled. A pro asks: is the 30-game window stratified by competition, home/away, and opponent strength band? The bot's known weakness (opponent-blindness) is actually worse than you state, because the 30-game sample is also non-stationary (transfers, managerial changes, squad turnover). The pro asks for a recency-weighted version of the bot, not a flat 30.

c) "What is the correlation between your two witnesses?"
This is the killer question. If the bot and model are 0.85+ correlated in their outputs, "both agree" is nearly redundant and the 85% threshold is not a real filter. A pro demands the joint distribution of (bot%, model%) across history — a scatter plot — to see whether agreement actually adds information. If they're highly correlated, you need a third, decorrelated signal (e.g., a market-implied prior or an injury/lineup adjustment) to get real consensus value.

d) "What is your calibration curve?"
When you say 85%, do 85% of those picks actually win? A pro asks for a reliability diagram (predicted vs. observed frequency, bucketed). The drift alert is a crude version of this; the pro wants full calibration by market type (Over 1.5, BTTS, team Over 0.5, etc.), because calibration is market-specific.

e) "What is your closing-line value (CLV)?"
The single most respected metric in betting. A pro doesn't ask "did it win?" — they ask "did the price move toward your pick after you flagged it, before kickoff?" Positive average CLV is the strongest available evidence of a real edge. You haven't mentioned it.

f) "What's your sample size and statistical power?"
"How many 🟢 picks have you logged, and what's the confidence interval on the hit rate?" A pro wants n, the Wilson interval, and a power calculation — not a single Barcelona example.

g) "How do you define 'drift' and why 8 points?"
The 8-point threshold is arbitrary. A pro asks: is it derived from the historical standard deviation of (model% − realized%)? Is it per-market? Is it a CUSUM or a sequential test rather than a fixed threshold?

## 2. The rarest / most valuable material they'd ask for

- A frozen, timestamped prediction log. Every pick, with the model% and bot%, written before kickoff, immutable (hashed or on a public ledger). This is the rarest asset because most systems can't prove they didn't backfit.
- Out-of-sample, walk-forward results. Not random train/test splits — strict time-ordered walk-forward: train on seasons 1–n, predict season n+1, roll forward. This is the gold standard and rarely produced.
- The raw closing odds for every flagged pick (from a sharp book, e.g., Pinnacle), timestamped at close, to compute CLV and market-implied probability.
- A "shadow" ledger of picks the system didn't take — the ones that failed the 85% filter. This lets you test whether the filter actually adds value (i.e., do rejected picks underperform accepted ones?).
- Lineup/injury deltas at time of pick vs. kickoff — to quantify how much the "check lineups separately" step actually moves the number.
- The Dixon-Coles parameters themselves (attack/defence ratings, home advantage, rho, decay rate) over time — to show stability and to let a third party reproduce.

## 3. Tools a pro would use that you may still need

- Walk-forward backtesting harness (not sklearn cross-validation — time-series-correct).
- Calibration libraries: reliability curves, Brier decomposition, isotonic recalibration.
- CLV tracker with timestamped odds snapshots (e.g., via an odds API with historical closing lines).
- Sequential change-detection (CUSUM / Page-Hinkley) for the drift alert instead of a fixed 8-point rule.
- Bootstrap / block-bootstrap for confidence intervals on hit rates (accounting for serial correlation across matches).
- A correlation/ensemble diagnostic — mutual information or rank correlation between bot% and model% to justify the consensus rule.
- A market-implied prior (closing odds → implied probability, de-vigged) as the benchmark every pick must beat.
- Version control + immutable logging (hash-chained or append-only) so predictions are provably pre-kickoff.

## 4. Independent proof — what shows the result is right, beyond you or me

- The closing line as the referee. If your pick's price shortens between flag and close (positive CLV), the market — a massive, independent, adversarial aggregator — is confirming you. This is the single strongest external check and it doesn't require trusting your model at all.
- Timestamped, pre-kickoff predictions on a public/immutable ledger. A hash of each prediction posted before kickoff (even a tweet, a blockchain anchor, or a signed log) makes backfitting impossible. Independent proof = provable ex-ante commitment.
- Out-of-sample games the system never saw. Hold out entire seasons or leagues; report results only on those. If a pro can rerun your walk-forward and get your numbers, that's independent proof.
- Official records: actual match results from an official source (league site, Opta/StatsBomb feed), not your own database — to rule out data-entry drift.
- Third-party reproduction: publish the methodology + parameter files so an independent party can regenerate the picks. Reproducibility is the rarest and most convincing proof.
- A pre-registered test: state in advance "over the next 500 🟢 picks, hit rate will be X% ± Y" — then report. Pre-registration is the academic gold standard for avoiding p-hacking.
- Market-maker / exchange data: Betfair exchange prices (not just bookmaker odds) give a cleaner, commission-adjusted implied probability and a second independent timestamped witness.

## Bottom line

Your concept is a reasonable consensus heuristic, but "two witnesses agree" is only persuasive if you can show: (1) the witnesses are decorrelated, (2) each is calibrated, (3) the consensus beats the closing line out-of-sample, and (4) the predictions are provably pre-kickoff. The rarest material is a frozen, timestamped, walk-forward prediction log with closing odds attached — that single artifact lets anyone verify calibration, CLV, and out-of-sample performance without trusting you or me. Build that ledger first; everything else (drift thresholds, 85% cutoffs, market-specific calibration) becomes tunable against it.

Deeper, not bigger: the one addition I'd insist on above all is closing-line value tracking with immutable pre-kickoff timestamps. It is the only external, adversarial, independent referee that doesn't depend on your model, your bot, or your honesty.
