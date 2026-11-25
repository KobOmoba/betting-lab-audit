#!/usr/bin/env bash
# Council audit, step 0 (Bayo 25 Nov: "add a separate council audit to the audit copy and always Update").
# Mirrors the ORIGINAL bot's live code (aios/betting-lab, read-only) into audit/live/ so the market council can be audited as it
# is sent today. The root engine of this repo is NOT touched (the step-8 pre-registered test stays valid).
# Safety: the mirror can never message Telegram (common.telegram locked; every scripts/telegram.py route pointed at /dev/null);
# the sync refuses to finish if any send route is left. aios is only ever READ: never commit or push to it.
# Usage: bash audit/sync_council.sh [path to an aios checkout, default /home/user/aios-ro]
set -e
cd "$(dirname "$0")/.."
SRC="${1:-/home/user/aios-ro}/betting-lab"
[ -d "$SRC" ] || { echo "SYNC FAILED: no aios checkout at $SRC (attach KobOmoba/aios read-only and clone it there)"; exit 1; }
LIVE="${LIVE:-audit/live}"                                            # LIVE=audit/live_old for the rollback version
mkdir -p "$LIVE/reports" "$LIVE/paper"
cp "$SRC"/*.py "$SRC"/*.js "$LIVE"/
cp "$SRC"/*.json "$LIVE"/ 2>/dev/null || true                           # e.g. analysis_coefs.json (3rd witness)
cp "${PAPER_SRC:-$SRC}"/paper/*.csv "$LIVE"/paper/ 2>/dev/null || true   # same current lists for both versions          # the live bot's lists (not-offered, key players, etc.)
for d in data data2 data_bx data_intl data_tm; do                    # shared data: this repo's copies
  [ -e "$LIVE/$d" ] || ln -s "$(pwd)/$d" "$LIVE/$d"
done
python3 - "$LIVE" <<'EOF'
import glob, os, re, sys
live = sys.argv[1]
for f in glob.glob(os.path.join(live, '*.py')):
    s = open(f).read(); t = s
    t = t.replace("'scripts/telegram.py'", "'/dev/null'").replace("cwd='/home/user/my-new-trade'", "cwd='.'")
    if os.path.basename(f) == 'common.py' and 'COUNCIL AUDIT MIRROR' not in t:
        t = t.replace("def telegram(text):\n", "def telegram(text):\n    return 'held (COUNCIL AUDIT MIRROR: Telegram locked)'\n", 1)
    if t != s:
        open(f, 'w').write(t)
bad = [f for f in glob.glob(os.path.join(live, '*.py')) if 'scripts/telegram' in open(f).read()
       or ('api.telegram.org' in open(f).read() and not f.endswith('common.py'))]
c = open(os.path.join(live, 'common.py')).read() if os.path.exists(os.path.join(live, 'common.py')) else ''
if bad or 'COUNCIL AUDIT MIRROR' not in c:
    sys.exit('SYNC FAILED: a Telegram route is still open in ' + ', '.join(bad or ['common.py']))
EOF
VER=$(cat "$LIVE"/*.py "$LIVE"/*.js | sha256sum | cut -c1-12)
SRCREV=$(git -C "$SRC/.." rev-parse --short HEAD 2>/dev/null || cat "$SRC/../ROLLBACK_POINT.txt" 2>/dev/null | cut -d" " -f2 || echo unknown)
echo "$VER $SRCREV $(date -u +%FT%TZ)" > "$LIVE/VERSION"
echo "council mirror synced: version $VER (aios $SRCREV)"
