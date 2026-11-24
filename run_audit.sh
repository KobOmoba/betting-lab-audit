#!/usr/bin/env bash
# AUDIT BOT daily run. Refresh data (no Telegram: the copy's sender is locked), freeze today's judgements, verify,
# then read SportyBet's price for every tracked market (step 2, CLV flag prices). Closing prices: audit/clv.py close.
# Usage: bash run_audit.sh [--tonight]
set -e
cd "$(dirname "$0")"
DAY=$(date -u +%F)
if [ "$1" != "--tonight" ]; then
  python3 goals_bot.py || echo "goals_bot failed (see above)"
  python3 daily_model.py || echo "daily_model failed (see above)"
fi
python3 audit/ledger.py freeze "$DAY" $1
python3 audit/ledger.py verify
python3 audit/ledger.py summary "$DAY"
python3 audit/clv.py flag "$DAY" || echo "SportyBet flag prices failed (see above)"
python3 audit/clv.py verify
python3 audit/clv.py report || true
