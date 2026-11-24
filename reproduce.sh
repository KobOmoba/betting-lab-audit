#!/usr/bin/env bash
# Rerun the betting-lab research from scratch with FREE public data. Paper research only.
# Usage: bash reproduce.sh            (about 30-60 min; downloads ~250 MB)
# Expected headline numbers are in REPRODUCE.md: compare yours with them.
set -e
cd "$(dirname "$0")"
pip install -q -r requirements.txt
echo "1) football-data.co.uk history (22 European divisions, 2012-2025) + match database"
python3 matchdb.py --history
echo "2) Dixon-Coles model, walk-forward backtest -> MODEL_BACKTEST.md"
python3 model.py backtest > /dev/null
echo "3) Everywhere search (959k priced options, walk-forward) -> prints results"
python3 everywhere.py 1000 0.25 | tail -20
echo "4) Compounding from NGN 10,000 (learn 2012-20, bet 2020-26)"
python3 compound_sim.py | tail -25
echo "5) Team table, team mentality, form v history"
python3 team_mentality.py && python3 form_vs_history.py
echo "6) Big-club accas with bonus; elite-10 Over 2.5 weekly"
python3 acca_compound.py && python3 elite_weekly.py
echo "7) Open Transfermarkt dataset (free bulk) -> money + management tests"
mkdir -p data_tm/open
for f in competitions clubs games club_games transfers player_valuations players appearances; do
  curl -s -o data_tm/open/$f.csv.gz "https://pub-e682421888d945d684bcae8890b0ec20.r2.dev/data/$f.csv.gz"; done
python3 club_seasons.py && python3 management_test.py
echo "Done. Compare with REPRODUCE.md."
