#!/usr/bin/env bash
# Daily run: refresh data, settle old paper picks, make new picks, write reports, send ONE Telegram summary.
# Paper money only. Usage: bash betting-lab/run_daily.sh   (add --no-send to skip Telegram)
set -e
cd "$(dirname "$0")"
python3 goals_bot.py
python3 corners_bot.py --no-download   # goals_bot already downloaded everything
python3 settle_mood.py || echo "settle_mood failed (see above)"
python3 settle_research.py || echo "settle_research failed (see above)"
python3 daily_model.py || echo "daily_model failed (see above)"
python3 tickets.py settle || echo "tickets settle failed (see above)"
python3 tickets.py scan || echo "tickets scan failed (see above)"
python3 tickets.py draws || echo "draw books failed (see above)"
# Original 🟢 standard (RULEBOOK section I): db leagues first, then worldwide (skips games already listed)
TODAY=$(date -u +%F); SEND=$([ "$1" != "--no-send" ] && echo --send)
if [ -f "reports/$TODAY-green.md" ]; then echo "🟢 lists for $TODAY already sent; not resending"; else
python3 one_list.py "$TODAY" $SEND || echo "one_list failed (see above)"; fi   # ONE list: both data sources, every market competes (rule 55)
if [ "$1" != "--no-send" ]; then
  python3 -c "import common as C; print(C.telegram(open('reports/latest_goals_tg.txt').read()+'\n\n'+open('reports/latest_corners_tg.txt').read()+'\n\n'+__import__('subprocess').run(['python3','hit_rates.py'],capture_output=True,text=True).stdout))"
fi
# Aari brain sends stopped (Bayo, 23 Nov) — kept off through the rollback.  python3 brain.py "Daily paper betting run. $(cat reports/latest_goals_tg.txt reports/latest_corners_tg.txt | tr '\n' ' ') $(python3 hit_rates.py 2>/dev/null | tr '\n' ' ')" picks results || true
echo ""
echo "NEXT STEP FOR CLAUDE (required): follow betting-lab/MOOD_CHECK.md on today's goals picks,"
echo "then send ONE short Telegram 'MOOD CHECK' shortlist (Green only, max 3 per ticket) and commit reports/*-mood.md."
