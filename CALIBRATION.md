# CALIBRATION.md: Level 2 report (8-levels Phase 1)

Built by `calibrate.py` from data/matches.db. "Calibrated" means picks we rate at X% win about X% of the time.

## 1. Bot goals picks (live ledger): 119 settled

| Predicted band | Picks | Avg predicted | Actual hit | Gap |
|---|---|---|---|---|
| [0.0, 0.5) | 6 | 43% | 50% | +7% |
| [0.5, 0.6) | 6 | 54% | 67% | +12% |
| [0.6, 0.7) | 13 | 66% | 46% | -19% |
| [0.7, 0.8) | 22 | 74% | 68% | -6% |
| [0.8, 0.9) | 18 | 86% | 83% | -3% |
| [0.9, 1.01) | 54 | 95% | 85% | -10% |

## 1. Bot corners picks (live ledger): 170 settled

| Predicted band | Picks | Avg predicted | Actual hit | Gap |
|---|---|---|---|---|
| [0.0, 0.5) | 8 | 39% | 25% | -14% |
| [0.5, 0.6) | 41 | 53% | 51% | -2% |
| [0.6, 0.7) | 44 | 65% | 55% | -10% |
| [0.7, 0.8) | 35 | 74% | 63% | -11% |
| [0.8, 0.9) | 41 | 84% | 76% | -8% |
| [0.9, 1.01) | 1 | 90% | 100% | +10% |

## 1c. Mood-check colours (live)

| Colour | Picks | Hit |
|---|---|---|
| amber | 62 | 74% |
| green | 88 | 83% |
| red | 8 | 38% |

## 2. Backtest of the bot method: 117,084 league matches since 2016/17 (no look-ahead)

### Match Over 1.5

| Predicted band | Picks | Avg predicted | Actual hit | Gap |
|---|---|---|---|---|
| [0.0, 0.5) | 239 | 46% | 57% | +11% |
| [0.5, 0.6) | 3884 | 56% | 64% | +8% |
| [0.6, 0.7) | 25506 | 65% | 70% | +4% |
| [0.7, 0.8) | 54838 | 74% | 74% | +0% |
| [0.8, 0.9) | 30213 | 83% | 80% | -3% |
| [0.9, 1.01) | 2404 | 91% | 84% | -7% |

### Match Over 2.5

| Predicted band | Picks | Avg predicted | Actual hit | Gap |
|---|---|---|---|---|
| [0.0, 0.5) | 55060 | 42% | 45% | +3% |
| [0.5, 0.6) | 41901 | 54% | 53% | -1% |
| [0.6, 0.7) | 17551 | 63% | 60% | -4% |
| [0.7, 0.8) | 2499 | 72% | 65% | -7% |
| [0.8, 0.9) | 73 | 81% | 73% | -8% |

### Home team to score

| Predicted band | Picks | Avg predicted | Actual hit | Gap |
|---|---|---|---|---|
| [0.0, 0.5) | 2096 | 44% | 66% | +23% |
| [0.5, 0.6) | 10378 | 54% | 69% | +15% |
| [0.6, 0.7) | 29580 | 64% | 73% | +9% |
| [0.7, 0.8) | 40495 | 73% | 77% | +3% |
| [0.8, 0.9) | 28199 | 83% | 81% | -2% |
| [0.9, 1.01) | 8748 | 92% | 87% | -5% |

## 3. Bot method v bookmaker on Over 2.5 (73,046 matches with odds)

- Brier score (lower is better): **bot 0.2476** v **market 0.2420**
- Blend (70% market + 30% bot): 0.2427

| Bot rates it higher than the market by | Bets | Bot avg | Market avg | Actual | ROI at avg odds |
|---|---|---|---|---|---|
| 0%–5% | 20519 | 51% | 49% | 49% | -6.7% |
| 5%–10% | 12041 | 56% | 48% | 48% | -6.0% |
| 10%–15% | 3803 | 59% | 48% | 46% | -9.5% |
| 15%–100% | 901 | 64% | 47% | 45% | -9.9% |

## What it means

- Bands with a big negative gap mean we are over-confident there; trim those picks or raise the bar.
- If the market beats the bot on Brier score, the bot alone does not find value on O2.5. The edge has to come from our extra information (team news, mood, club size, rotation), which Phase 2 will test with a proper model.
- ROI by edge band shows whether disagreeing with the market pays. A negative ROI everywhere means: do not bet O2.5 on stats alone.
