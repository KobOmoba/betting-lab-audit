# Walk-forward backtest of the whole 🟢 rule (auditor step 5)

_Built 2026-11-24 17:54 UTC · 112,521 league matches, Jul 2017 – Nov 2026 · every number rebuilt from games played BEFORE kick-off, price-band rates included (learned from earlier seasons only) · "said" = the 🟢 number (lower of bot and model)._

## 1. Season by season (the live rule, unchanged)

| Season | Picks | Said | Won | Wilson 95% | Gap |
|---|---|---|---|---|---|
| 2017/18 | 8,648 | 90% | 91% | 91%–92% | +0.9% |
| 2018/19 | 8,597 | 90% | 92% | 91%–93% | +1.7% |
| 2019/20 | 6,801 | 90% | 92% | 91%–92% | +1.1% |
| 2020/21 | 9,097 | 90% | 92% | 91%–92% | +1.1% |
| 2021/22 | 9,067 | 90% | 91% | 91%–92% | +0.9% |
| 2022/23 | 9,204 | 90% | 92% | 91%–92% | +1.5% |
| 2023/24 | 9,034 | 90% | 92% | 91%–92% | +1.4% |
| 2024/25 | 9,141 | 90% | 92% | 91%–92% | +1.6% |
| 2025/26 | 8,387 | 90% | 92% | 91%–92% | +1.4% |
| 2026/27 | 2,753 | 90% | 91% | 90%–92% | +1.4% |
| **all** | 80,729 | 90% | 92% | 91%–92% | +1.3% |

**Without the price-band markets** (handicap +3 and win-or-draw & Over 1.5 left out, so every pick rests on bot + model alone):

| Season | Picks | Said | Won | Wilson 95% | Gap |
|---|---|---|---|---|---|
| 2017/18 | 777 | 89% | 89% | 86%–91% | -0.6% |
| 2018/19 | 848 | 89% | 91% | 88%–92% | +1.4% |
| 2019/20 | 692 | 89% | 88% | 86%–90% | -1.1% |
| 2020/21 | 857 | 89% | 91% | 89%–92% | +1.6% |
| 2021/22 | 758 | 89% | 89% | 87%–91% | +0.2% |
| 2022/23 | 839 | 89% | 90% | 88%–92% | +0.8% |
| 2023/24 | 938 | 89% | 90% | 88%–92% | +1.0% |
| 2024/25 | 1,030 | 89% | 90% | 88%–92% | +0.8% |
| 2025/26 | 885 | 89% | 91% | 89%–93% | +1.7% |
| 2026/27 | 323 | 89% | 92% | 89%–95% | +2.9% |
| **all** | 7,947 | 89% | 90% | 89%–91% | +0.8% |

**By market (all seasons):**

| Market | Picks | Said | Won | Wilson 95% | Gap |
|---|---|---|---|---|---|
| home win | 1 | 88% | 100% | 21%–100% | +11.7% |
| Over 2.5 | 1 | 85% | 100% | 21%–100% | +15.0% |
| Over 1.5 | 923 | 90% | 86% | 83%–88% | -3.9% |
| home team to score | 4,229 | 90% | 92% | 91%–93% | +2.2% |
| away team to score | 2,355 | 89% | 90% | 88%–91% | +0.9% |
| underdog +3 | 73,140 | 90% | 92% | 92%–92% | +1.3% |
| fav win-or-draw & Over 1.5 | 80 | 88% | 91% | 83%–96% | +3.2% |

## 2. Strict hold-out: each season's bar is chosen from EARLIER seasons only

Bar = the lowest level (80%–92%) whose picks won 85%+ in all earlier seasons together; then used, untouched, on the new season.

| Season | Bar learned | Picks | Said | Won | Wilson 95% | Gap | Fixed 85% rule won |
|---|---|---|---|---|---|---|---|
| 2019/20 | 80% | 7,471 | 90% | 91% | 91%–92% | +1.5% | 92% |
| 2020/21 | 80% | 10,078 | 90% | 91% | 91%–92% | +1.4% | 92% |
| 2021/22 | 80% | 9,978 | 90% | 91% | 91%–92% | +1.4% | 91% |
| 2022/23 | 80% | 10,151 | 90% | 91% | 91%–92% | +1.8% | 92% |
| 2023/24 | 80% | 10,104 | 89% | 91% | 91%–92% | +1.9% | 92% |
| 2024/25 | 80% | 9,980 | 90% | 92% | 91%–92% | +2.1% | 92% |
| 2025/26 | 80% | 9,218 | 90% | 92% | 91%–92% | +2.0% | 92% |
| 2026/27 | 80% | 3,017 | 89% | 91% | 90%–92% | +1.4% | 91% |
| **all held-out** | | 69,997 | 90% | 91% | 91%–92% | +1.7% | |

## 3. 3.00 tickets (each day's picks in kick-off order, fair legs)

- 6,768 tickets · 11.9 legs on average · combined fair odds 3.81 · should land 33% · **landed 39%** (Wilson 95% 38%–40%)
- 2024: 781 tickets · should 33% · landed 40%
- 2025: 733 tickets · should 33% · landed 36%
- 2026: 598 tickets · should 33% · landed 41%

## Honest limits
- Main European leagues (football-data) only; world leagues and cups are not in this test.
- The price-band tables (handicap +3, win-or-draw & Over 1.5) and the 88% / 60% rules were set with this history in view: report 2 is the out-of-sample check for the bar; the bands are not re-learned here.
- No SportyBet price filter (no historical SportyBet prices); CLV (step 2) covers prices going forward.
