# Audit plan (from the independent auditor's report, 24 Nov 2026)

One step at a time; each needs Bayo's OK before the next.

| # | Step | Auditor's question | Status |
|---|------|--------------------|--------|
| 1 | **Frozen pre-kickoff ledger + shadow ledger** (`audit/ledger.py`) | Can you prove picks were made before kickoff? Do rejected picks do worse than accepted ones? | ✅ built 24 Nov |
| 2 | **Closing-line value (CLV)** from SportyBet's own prices (`audit/clv.py`) | Does the price move toward our pick before kickoff? | ✅ built 24 Nov, collecting |
| 3 | **Calibration** per market (`audit/calibrate.py`): bands, Brier, Wilson + day-block bootstrap | When we say 85%, do 85% win? | ✅ built 24 Nov |
| 4 | Bot v model correlation (rank correlation, scatter) | Are the two witnesses independent, or one witness twice? | |
| 5 | Walk-forward backtest (train seasons 1..n, predict n+1) | Out-of-sample proof | |
| 6 | CUSUM / Page-Hinkley drift alarm instead of the fixed 8 points | Is the drift alarm more than noise? | |
| 7 | Market-implied third witness (de-vigged closing odds) | Do we beat the market's own number? | |
| 8 | Pre-registered test: next 500 🟢 picks, hit rate X% ± Y | No moving the goalposts | |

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
