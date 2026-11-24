# FEATURES.md: Phase 4, testing Bayo's ideas as numbers (paper only)

107,497 league matches (2017–2026) with the model's prediction. Built with `features.py`.
For each idea: **Actual** v **Model** (Dixon-Coles) v **Market** (bookmaker, games with odds only).
Edge test: beats the market by 2+ points in BOTH halves (before / after July 2022), with ROI > 0 in both and 150+ priced games each.

## Plain verdict (12 Nov 2026, 107,497 matches, 66,000+ with O/U odds)

- **The bookmaker already prices your ideas.** Rest, club size, form, consistency, bounce-back and late-season pressure all move results, but the odds already include them. None beats the market on its own in both halves of history.
- **Real effects the MODEL was missing** (now flagged in the daily briefings):
  - Big club at home: wins 71%, model said 67% (+4 pts).
  - Late season, home team in the title race: wins 65%, model said 61% (+4 pts).
- **Germany / Bayern check:** Bayern win 78% at home and 67% away, exactly what the odds say (no edge). Other Bundesliga favourites under 1.6 win 70%, about the same as favourites in other leagues (71%). So "only Bayern is steady" is not visible in the win numbers. Bundesliga games go Over 2.5 61% of the time, a little above the market's 59%.
- **Closest thing to an edge:** short home favourites (under 1.6) win 71% v the market's 68%, but at average odds that's still -1.6%. Only the best price (shopping between bookmakers) or bonuses could turn it positive.
- **What this means:** the edge has to come from **match-day information** the price doesn't have yet: line-ups, rotation news, mood and motivation stories. That's the agents' job, and it's where your teachings matter most.

## ✅ Ideas that beat the market in both halves

None. No idea, on its own, beat the bookmaker in both halves.

## Where the MODEL is wrong (actual v model 3+ points, both halves): fix the base number

| Idea | Bet | Games | Actual | Model | Gap |
|---|---|---|---|---|---|
| Big club at home (2.0+ ppg) | Home win | 6,127 | 71% | 67% | +4% |
| Late season: home in title spot | Home win | 3,178 | 65% | 61% | +4% |

## Full table (priced games: actual v market, ROI of backing every game)

| Idea | Bet | Priced games | Actual | Market | ROI | ROI early | ROI late |
|---|---|---|---|---|---|---|---|
| Home team short rest (≤3 days) | Home win | 13,024 | 44% | 44% | -6.0% | -5.8% | -6.2% |
| Home team short rest (≤3 days) | Away win | 13,024 | 29% | 30% | -11.8% | -9.9% | -14.5% |
| Home team short rest (≤3 days) | Over 2.5 | 9,039 | 49% | 49% | -6.8% | -8.1% | -4.9% |
| Home team short rest (≤3 days) | Under 2.5 | 9,039 | 51% | 51% | -5.1% | -3.2% | -7.8% |
| Away team short rest (≤3 days) | Home win | 12,882 | 42% | 43% | -8.2% | -7.6% | -9.1% |
| Away team short rest (≤3 days) | Away win | 12,882 | 31% | 31% | -8.8% | -8.9% | -8.7% |
| Away team short rest (≤3 days) | Over 2.5 | 8,980 | 49% | 49% | -7.1% | -8.0% | -5.7% |
| Away team short rest (≤3 days) | Under 2.5 | 8,980 | 51% | 51% | -4.9% | -3.6% | -7.0% |
| Home rested 7+ days more than away | Home win | 2,051 | 43% | 43% | -5.4% | -0.8% | -11.0% |
| Home rested 7+ days more than away | Away win | 2,051 | 30% | 31% | -7.7% | -11.1% | -3.8% |
| Home rested 7+ days more than away | Over 2.5 | 1,147 | 50% | 50% | -6.6% | -4.6% | -9.0% |
| Home rested 7+ days more than away | Under 2.5 | 1,147 | 50% | 50% | -6.4% | -6.3% | -6.5% |
| Big club at home (2.0+ ppg) | Home win | 6,116 | 71% | 67% | -0.9% | -1.1% | -0.6% |
| Big club at home (2.0+ ppg) | Away win | 6,116 | 12% | 14% | -26.3% | -21.9% | -31.3% |
| Big club at home (2.0+ ppg) | Over 2.5 | 4,107 | 63% | 61% | -3.0% | -6.6% | +0.7% |
| Big club at home (2.0+ ppg) | Under 2.5 | 4,107 | 37% | 39% | -11.0% | -5.4% | -16.6% |
| Big club away (2.0+ ppg) | Home win | 6,191 | 22% | 23% | -13.9% | -13.2% | -14.7% |
| Big club away (2.0+ ppg) | Away win | 6,191 | 55% | 54% | -4.5% | -4.4% | -4.7% |
| Big club away (2.0+ ppg) | Over 2.5 | 4,159 | 58% | 56% | -3.1% | -4.7% | -1.4% |
| Big club away (2.0+ ppg) | Under 2.5 | 4,159 | 42% | 44% | -9.0% | -6.6% | -11.4% |
| Home hot streak (form +0.8) | Home win | 7,735 | 47% | 47% | -7.6% | -8.3% | -6.8% |
| Home hot streak (form +0.8) | Away win | 7,735 | 27% | 27% | -10.4% | -5.9% | -15.4% |
| Home hot streak (form +0.8) | Over 2.5 | 4,949 | 50% | 50% | -5.7% | -5.7% | -5.7% |
| Home hot streak (form +0.8) | Under 2.5 | 4,949 | 50% | 50% | -6.2% | -5.6% | -6.9% |
| Home cold streak (form -0.8) | Home win | 9,059 | 41% | 40% | -5.0% | -3.2% | -6.9% |
| Home cold streak (form -0.8) | Away win | 9,059 | 34% | 33% | -8.2% | -8.1% | -8.4% |
| Home cold streak (form -0.8) | Over 2.5 | 5,763 | 50% | 50% | -6.8% | -7.0% | -6.6% |
| Home cold streak (form -0.8) | Under 2.5 | 5,763 | 50% | 50% | -5.7% | -4.9% | -6.7% |
| Away hot streak (form +0.8) | Home win | 8,753 | 40% | 40% | -7.1% | -6.4% | -7.9% |
| Away hot streak (form +0.8) | Away win | 8,753 | 32% | 33% | -13.6% | -14.0% | -13.1% |
| Away hot streak (form +0.8) | Over 2.5 | 5,624 | 49% | 50% | -8.3% | -9.2% | -7.3% |
| Away hot streak (form +0.8) | Under 2.5 | 5,624 | 51% | 50% | -4.6% | -3.2% | -6.2% |
| Away cold streak (form -0.8) | Home win | 8,037 | 47% | 46% | -5.7% | -4.3% | -7.1% |
| Away cold streak (form -0.8) | Away win | 8,037 | 27% | 28% | -13.2% | -9.5% | -17.1% |
| Away cold streak (form -0.8) | Over 2.5 | 5,082 | 51% | 51% | -5.1% | -5.2% | -5.0% |
| Away cold streak (form -0.8) | Under 2.5 | 5,082 | 49% | 49% | -6.5% | -5.8% | -7.3% |
| Home team volatile (top 20%) | Home win | 21,511 | 44% | 44% | -8.9% | -8.9% | -9.0% |
| Home team volatile (top 20%) | Away win | 21,511 | 31% | 31% | -7.7% | -5.8% | -9.6% |
| Home team volatile (top 20%) | Over 2.5 | 13,384 | 54% | 53% | -5.1% | -5.1% | -5.0% |
| Home team volatile (top 20%) | Under 2.5 | 13,384 | 46% | 47% | -7.4% | -7.2% | -7.5% |
| Home team steady (bottom 20%) | Home win | 21,820 | 43% | 43% | -5.7% | -5.3% | -6.1% |
| Home team steady (bottom 20%) | Away win | 21,821 | 29% | 30% | -11.4% | -10.6% | -12.2% |
| Home team steady (bottom 20%) | Over 2.5 | 13,393 | 48% | 48% | -5.8% | -6.2% | -5.2% |
| Home team steady (bottom 20%) | Under 2.5 | 13,393 | 52% | 52% | -6.4% | -5.2% | -7.8% |
| Both teams steady | Home win | 11,123 | 43% | 43% | -7.3% | -8.5% | -6.0% |
| Both teams steady | Away win | 11,123 | 29% | 30% | -9.0% | -6.5% | -11.7% |
| Both teams steady | Over 2.5 | 6,762 | 46% | 46% | -6.2% | -7.1% | -5.2% |
| Both teams steady | Under 2.5 | 6,762 | 54% | 54% | -6.2% | -4.8% | -7.9% |
| Home bounce-back (lost by 3+ last game) | Home win | 8,603 | 38% | 38% | -8.0% | -10.1% | -5.8% |
| Home bounce-back (lost by 3+ last game) | Away win | 8,603 | 36% | 35% | -6.7% | -5.0% | -8.5% |
| Home bounce-back (lost by 3+ last game) | Over 2.5 | 5,405 | 50% | 50% | -7.2% | -8.0% | -6.4% |
| Home bounce-back (lost by 3+ last game) | Under 2.5 | 5,405 | 50% | 50% | -5.0% | -3.8% | -6.3% |
| Away bounce-back (lost by 3+ last game) | Home win | 5,861 | 50% | 49% | -6.0% | -6.5% | -5.5% |
| Away bounce-back (lost by 3+ last game) | Away win | 5,861 | 25% | 25% | -12.7% | -9.2% | -16.5% |
| Away bounce-back (lost by 3+ last game) | Over 2.5 | 3,717 | 50% | 51% | -8.3% | -9.8% | -6.7% |
| Away bounce-back (lost by 3+ last game) | Under 2.5 | 3,717 | 50% | 49% | -3.7% | -1.8% | -5.8% |
| Late season: home in title spot | Home win | 3,174 | 65% | 61% | -0.8% | -0.6% | -1.1% |
| Late season: home in title spot | Away win | 3,174 | 16% | 17% | -18.5% | -17.3% | -19.9% |
| Late season: home in title spot | Over 2.5 | 1,689 | 57% | 57% | -5.7% | -10.8% | +0.0% |
| Late season: home in title spot | Under 2.5 | 1,689 | 43% | 43% | -7.9% | -1.0% | -15.7% |
| Late season: away in title spot | Home win | 3,220 | 27% | 27% | -10.7% | -9.1% | -12.5% |
| Late season: away in title spot | Away win | 3,220 | 47% | 47% | -7.4% | -6.8% | -8.1% |
| Late season: away in title spot | Over 2.5 | 1,735 | 55% | 53% | -3.4% | -5.4% | -1.1% |
| Late season: away in title spot | Under 2.5 | 1,735 | 45% | 47% | -10.3% | -8.3% | -12.6% |
| Late season: home in relegation spot | Home win | 7,005 | 34% | 34% | -6.0% | -3.8% | -8.6% |
| Late season: home in relegation spot | Away win | 7,005 | 40% | 40% | -7.1% | -5.0% | -9.4% |
| Late season: home in relegation spot | Over 2.5 | 3,869 | 50% | 49% | -4.7% | -4.3% | -5.2% |
| Late season: home in relegation spot | Under 2.5 | 3,869 | 50% | 51% | -7.0% | -7.2% | -6.7% |
| Late season: away in relegation spot | Home win | 6,865 | 53% | 52% | -6.1% | -6.9% | -5.3% |
| Late season: away in relegation spot | Away win | 6,865 | 23% | 23% | -10.5% | -7.1% | -14.4% |
| Late season: away in relegation spot | Over 2.5 | 3,801 | 53% | 51% | -2.3% | -2.8% | -1.8% |
| Late season: away in relegation spot | Under 2.5 | 3,801 | 47% | 49% | -9.8% | -8.0% | -11.8% |
| Late season: home in mid spot | Home win | 17,430 | 44% | 44% | -6.6% | -5.2% | -8.1% |
| Late season: home in mid spot | Away win | 17,430 | 30% | 30% | -8.7% | -9.0% | -8.4% |
| Late season: home in mid spot | Over 2.5 | 11,200 | 52% | 50% | -3.5% | -3.8% | -3.2% |
| Late season: home in mid spot | Under 2.5 | 11,200 | 48% | 50% | -9.1% | -8.5% | -9.8% |
| Late season: away in mid spot | Home win | 17,521 | 43% | 42% | -4.6% | -3.0% | -6.5% |
| Late season: away in mid spot | Away win | 17,521 | 31% | 31% | -9.5% | -9.7% | -9.2% |
| Late season: away in mid spot | Over 2.5 | 11,230 | 51% | 50% | -4.9% | -5.3% | -4.5% |
| Late season: away in mid spot | Under 2.5 | 11,230 | 49% | 50% | -7.7% | -7.1% | -8.4% |
| Late season: home fighting, away mid-table | Home win | 6,433 | 44% | 42% | -2.1% | +0.6% | -5.2% |
| Late season: home fighting, away mid-table | Away win | 6,433 | 33% | 33% | -10.1% | -9.8% | -10.5% |
| Late season: home fighting, away mid-table | Over 2.5 | 3,736 | 52% | 51% | -4.8% | -6.4% | -3.2% |
| Late season: home fighting, away mid-table | Under 2.5 | 3,736 | 48% | 49% | -7.7% | -5.6% | -10.0% |
| Late season: away fighting, home mid-table | Home win | 6,322 | 45% | 45% | -7.1% | -6.7% | -7.4% |
| Late season: away fighting, home mid-table | Away win | 6,322 | 30% | 30% | -8.4% | -7.6% | -9.4% |
| Late season: away fighting, home mid-table | Over 2.5 | 3,694 | 54% | 51% | -1.5% | -3.0% | +0.1% |
| Late season: away fighting, home mid-table | Under 2.5 | 3,694 | 46% | 49% | -11.6% | -9.4% | -14.0% |
| Bundesliga (Bayo: only Bayern steady) | Home win | 2,806 | 44% | 44% | -5.7% | -2.2% | -9.8% |
| Bundesliga (Bayo: only Bayern steady) | Away win | 2,806 | 31% | 32% | -9.4% | -9.0% | -10.0% |
| Bundesliga (Bayo: only Bayern steady) | Over 2.5 | 2,806 | 61% | 59% | -2.5% | -3.4% | -1.5% |
| Bundesliga (Bayo: only Bayern steady) | Under 2.5 | 2,806 | 39% | 41% | -10.5% | -9.4% | -11.9% |
