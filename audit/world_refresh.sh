#!/usr/bin/env bash
# World data fix (Bayo 25 Nov: "Apply the world data fix"): the original bot's world files (data_bx/world_*.csv) are git-ignored
# in aios and exist only on its runner, so this copy never had ~65k games of this season's world leagues.
# Builds them here from BetExplorer's public pages (free, polite, resumable) and refreshes this season's results weekly.
# Usage: bash audit/world_refresh.sh [--weekly]
set -e
cd "$(dirname "$0")/.."
[ -f data_bx/world_leagues.csv ] || python3 bx_world.py discover
[ -f data_bx/world_top2.csv ] || python3 bx_world.py collect top 2
if [ "$1" = "--weekly" ] && [ -f data_bx/world_current.csv ] && [ -n "$(find data_bx/world_current.csv -mtime +6)" ]; then
  mv data_bx/world_current.csv data_bx/world_current_prev.csv; rm -f data_bx/world_current_done.txt   # weekly: rebuild this season's results
fi
python3 bx_world.py current
[ -f data_bx/world_current.csv ] && [ -f data_bx/world_current_prev.csv ] && rm -f data_bx/world_current_prev.csv
echo "world data: $(wc -l < data_bx/world_current.csv) rows this season"
