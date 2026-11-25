# Audit plan (from the independent auditor's report, 24 Nov 2026)

One step at a time; each needs Bayo's OK before the next.

| # | Step | Auditor's question | Status |
|---|------|--------------------|--------|
| 1 | **Frozen pre-kickoff ledger + shadow ledger** (`audit/ledger.py`) | Can you prove picks were made before kickoff? Do rejected picks do worse than accepted ones? | ✅ built 24 Nov |
| 2 | **Closing-line value (CLV)** from SportyBet's own prices (`audit/clv.py`) | Does the price move toward our pick before kickoff? | ✅ built 24 Nov, collecting |
| 3 | **Calibration** per market (`audit/calibrate.py`): bands, Brier, Wilson + day-block bootstrap | When we say 85%, do 85% win? | ✅ built 24 Nov |
| 4 | **Bot v model: two witnesses or one?** (`audit/witnesses.py`, `audit/WITNESSES.md`) | Are the two witnesses independent, or one witness twice? | ✅ done 24 Nov |
| 5 | **Walk-forward backtest of the whole 🟢 rule** (`audit/walkforward.py`, `audit/WALKFORWARD.md`) | Out-of-sample proof | ✅ done 24 Nov |
| 6 | **CUSUM drift alarm** v the fixed 8 points (`audit/drift.py`, `audit/DRIFT.md`) | Is the drift alarm more than noise? | ✅ done 24 Nov |
| 7 | **The market as third witness** (`audit/market.py`, `audit/MARKET.md`) | Do we beat the market's own number? | ✅ done 24 Nov |
| 8 | **Pre-registered test** of the next 500 🟢 picks (`PREREGISTRATION.md`, `audit/prereg.py`) | No moving the goalposts | ✅ registered 24 Nov, running |

## Step 1 details
- Every market the engine judges for a game is frozen **before kickoff**: the chosen 🟢, other markets that passed,
  and every near-miss (status `below_bar`, `team_filter`, `price_below_fair`, …) with bot % and model %.
- Each entry holds the SHA-256 of the previous one (hash chain). `python3 audit/ledger.py verify` re-checks all of it.
  Tamper tests: `python3 audit/test_ledger.py` (changed number, re-hash, deletion, after-kickoff all caught).
- Every day's commit puts the chain head on GitHub, whose server time is the outside witness.
- First run 24 Nov (late, many games already started): 180 entries, 4 chosen, 176 shadow.

## Step 2 details (Bayo 24 Nov: "use Playwright directly, read-only, on SportyBet and 1xBet")
- **Flag price:** right after each freeze, SportyBet's public match page is read (Playwright, no login) for every chosen/passing market and every near-miss with bot and model both 80%+.
- **Closing price:** the bot stays on and reads the same market ~20 min before each kick-off.
- **CLV = flag price ÷ closing price − 1.** Same bookmaker, same market, no model in between. Report: `audit/CLV.md` (chosen v shadow, by market, bootstrap 95% range).
- Snapshots are hash-chained in `audit/prices.jsonl` (`python3 audit/clv.py verify`).
- **1xBet:** its public pages load, but prices sit behind a Cloudflare bot check, so a headless browser sees no odds. Not bypassed (their protection). Revisit only with a legitimate route.
- First run 24 Nov: 23 markets tracked on 15 games, 16 priced (the rest not offered / game not listed).

## Step 3 details
- Two samples, never mixed: **A)** the original's sent 🟢 lists (bot % and model % printed before kick-off) joined with
  their results; **B)** every frozen ledger market (chosen and shadow) settled from FotMob into `audit/results.jsonl`
  (hash-chained; the ledger is never touched). Report: `audit/CALIBRATION.md`.
- First result (24 Nov): 71 live 🟢 picks said 89%, won 90% (Wilson 95% 81–95%). Calibrated on average, but the Brier
  score equals the baseline: inside the 85–96% band the exact number does not yet separate winners from losers.

## Step 4 result (112,521 league matches, Jul 2017 – Nov 2026, walk-forward, both eras)
- Overall correlation 0.60 (team to score) to 0.85 (wins), but in the zone where we pick (either 80%+) only 0.10–0.20:
  at the top the two witnesses disagree often, so "both agree" is a real filter, not a repeat.
- Agreement wins more: Over 1.5 both 85% won 85% v model-only 82% v bot-only 79%; home to score 91% v 87% v 80%;
  away to score 89% v 83% v 75%. Same pattern before and after Jul 2025.
- The model is the stronger witness (bot-only is clearly worst); the bot still adds a little (likelihood-ratio 24–93).
- Over 1.5 "both 85%+" says 88% but wins 85%: 3 points too confident on this sample (main leagues).
- For a fair-price number, the average of the two (Over 1.5 / 2.5) or the model alone (team to score, wins) scores best on Brier;
  the "lower of the two" is a good filter but not the best probability.

## Step 5 result (112,521 league matches, Jul 2017 – Nov 2026; every number, price bands included, from earlier games only)
- Live rule, unchanged: 80,729 picks, said 90%, won 92% (91–92%), every season 91–92%. Stable, slightly under-confident.
- 91% of those picks are underdog +3; without the price-band markets: 7,947 picks, said 89%, won 90% (89–91%), every season 88–92%.
- Strict hold-out (bar learned from earlier seasons only): 69,997 picks won 91% — no hindsight effect.
- Over 1.5 is the one weak market: said 90%, won 86% (83–88%), 4 points over-confident (step 4 found the same).
- 3.00 tickets (fair legs, kick-off order): should land 33%, landed 39% (38–40%).
- Hit rate is not profit: SportyBet already prices underdog +3 at 93–98% (price checks, 23 Nov). The money question is steps 2 and 7.

## Step 6 result (80,729 walk-forward picks, Jul 2017 – Nov 2026)
- Old rule (last 30 picks 8+ points off): 232 alarms in 9 years (2.9 per 1,000 picks); the 300 picks after each were
  fine (+1.3%) = noise. At ~20 live picks a day that is a false scare about every 17 days.
- Risk-adjusted CUSUM (R = 0.5, h = 4.25 set by simulation): 7 alarms in 9 years (0.09 per 1,000); also followed by normal
  results, i.e. no real slump in this history. The one Over 1.5 alarm was real (next 300: −5%).
- Power on a real slump (odds halved: 90% → 82%): CUSUM catches it in ~95 picks (~5 live days), the old rule in ~44
  (~2 days) but at 30× the false alarms.
- Live CUSUM runs every audit run (`audit/drift.py live`, bottom of DRIFT.md). Suggestion for Bayo: replace the 8-point rule.

## Step 7 result (40,699 walk-forward 🟢 picks with closing prices, 2019–2026; 88% Pinnacle close)
- The closing market is the best-calibrated witness (Brier: market 0.0759 · 🟢 number 0.0769 · model 0.0772).
- Once the closing price is known, our model adds nothing useful (weight −0.14: when we rate higher than the market we are
  slightly over-confident) and the bot adds nothing (likelihood-ratio 0.1).
- Over 1.5: we say 90%, the market says 85%, it wins 86% — the market is right.
- Just following the market's own 85%+ outcomes returns as much as our picks at the fair close. Verdict: the 🟢 picks are
  SAFE but carry no edge over the closing price; profit can only come from prices above fair (CLV, acca bonus).

## Step 8
- Six predictions (H1–H6) written before any of the picks exist; sample = the first 500 settled chosen ledger picks from
  25 Nov; engine fingerprint frozen. Progress only in `audit/PREREG_STATUS.md`; one final verdict at 500 (`audit/PREREG_RESULT.md`).

## Council audit (Bayo 25 Nov: "add a separate council audit to the audit copy and always Update")
- The live list is now the MARKET COUNCIL (aios council.py), built after this copy's 24 Nov snapshot, so step 8 does not test it.
- `audit/sync_council.sh` mirrors the original's live code (read-only aios clone) into `audit/live/` every run, Telegram locked
  (sync refuses to finish if any send route is open). `audit/council_audit.py` freezes EVERY council bid before kick-off
  (hash-chained, council version on each), reads closing prices for chosen legs, settles from FotMob, reports `audit/COUNCIL_AUDIT.md`.
- Pre-registered: `COUNCIL_PREREG.md` (C1–C5: 300 🟢, 100 💎).
- First freeze 25 Nov: 172 bids, 6 chosen (4 🟢 — 3 of them without a market check — and 2 💎), version 4a2f64c6b5b2.
