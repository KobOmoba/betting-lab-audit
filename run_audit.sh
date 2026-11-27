#!/usr/bin/env bash
# AUDIT BOT daily run. Refresh data (no Telegram: the copy's sender is locked), freeze today's judgements, verify,
# then read SportyBet's price for every tracked market (step 2, CLV flag prices). Closing prices: audit/clv.py close.
# Step 3: settle frozen markets from FotMob and write audit/CALIBRATION.md.
# Usage: bash run_audit.sh [--tonight]
set -e
cd "$(dirname "$0")"
DAY=$(date -u +%F)
if [ "$1" != "--tonight" ]; then
  python3 goals_bot.py || echo "goals_bot failed (see above)"
  python3 daily_model.py || echo "daily_model failed (see above)"
fi
python3 matchdb.py >/dev/null 2>&1 || echo "match database rebuild failed"   # fresh results every run (Bayo 25 Nov: "the statistics are available if you find it")
python3 audit/ledger.py freeze "$DAY" $1
# Council audit (Bayo 25 Nov: "add a separate council audit ... and always Update"): mirror the live council, freeze every bid
bash audit/sync_council.sh && (cd audit/live && python3 bx_recent.py >/dev/null 2>&1 || echo "fresh results (bx_recent) failed"); python3 audit/council_audit.py freeze "$DAY" $1 || echo "council audit failed (see above)"
python3 audit/sporelo.py flag "$DAY" || echo "sporelo backup failed (see above)"
# The replica (Bayo 27 Nov: "Let it pick matches... Let it have its own council"): its own council picks and sends to ITS OWN Telegram bot
(cd audit/own && python3 bx_recent.py >/dev/null 2>&1 || echo "replica fresh results failed"); COUNCIL_VARIANT=own python3 audit/council_audit.py freeze "$DAY" $1 || echo "replica council failed (see above)"
# Rollback version side by side (Bayo 25 Nov: "if i don't see any improvement then am rolling back everything we did today"; IMPROVEMENT_PREREG.md)
LIVE=audit/live_old PAPER_SRC=/home/user/aios-ro/betting-lab bash audit/sync_council.sh audit/old_src && COUNCIL_VARIANT=old python3 audit/council_audit.py freeze "$DAY" $1 || echo "rollback-version freeze failed (see above)"
python3 audit/ledger.py verify
python3 audit/ledger.py summary "$DAY"
python3 audit/clv.py flag "$DAY" || echo "SportyBet flag prices failed (see above)"
python3 audit/clv.py verify
python3 audit/clv.py report || true
python3 audit/calibrate.py settle || echo "settling from FotMob failed (see above)"
python3 audit/calibrate.py verify
python3 audit/calibrate.py report || true
python3 audit/drift.py live || true        # step 6: CUSUM drift alarm on live picks
python3 audit/prereg.py || true            # step 8: pre-registered test, progress only until 500 picks
python3 audit/sharp_close.py 2>/dev/null || true   # 2nd review: SportyBet flag price v multi-book sharp close
python3 audit/bonus.py >/dev/null 2>&1 || true      # 2nd review: pre-registered bonus break-even (BONUS_PREREG.md)
# World data fix (Bayo 25 Nov): rebuild this season's world results every Sunday night, after the day's work
if [ "$1" = "--tonight" ] && [ "$(date -u +%u)" = "7" ]; then bash audit/world_refresh.sh --weekly || echo "world refresh failed (see above)"; fi
python3 audit/council_audit.py settle || true
python3 audit/council_audit.py verify
python3 audit/council_audit.py report >/dev/null || true
COUNCIL_VARIANT=old python3 audit/council_audit.py settle || true
COUNCIL_VARIANT=old python3 audit/council_audit.py verify
COUNCIL_VARIANT=old python3 audit/council_audit.py report >/dev/null || true
COUNCIL_VARIANT=own python3 audit/council_audit.py settle || true
COUNCIL_VARIANT=own python3 audit/council_audit.py verify
COUNCIL_VARIANT=own python3 audit/council_audit.py report >/dev/null || true
python3 audit/improvement.py || true
