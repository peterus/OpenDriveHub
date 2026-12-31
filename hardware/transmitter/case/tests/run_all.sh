#!/bin/sh
# Every test of case: one build, then the slow parts side by side (seven SolidCraft sessions at a time).
cd "$(dirname "$0")/.." || exit 1
run() { uv run --no-project --with pytest pytest -q -p no:cacheprovider "$@"; }
log=$(mktemp -d) || exit 1
run tests/test_sc.py tests/test_layout.py tests/test_fasteners.py || exit 1
run tests/test_design.py -k builds_clean || exit 1
export PREBUILT=1
run tests/test_design.py -k "not builds_clean and not tilt_follows" >"$log/design" 2>&1 & pids=$!
WALK=low run tests/test_walk.py >"$log/walk_low" 2>&1 & pids="$pids $!"
WALK=high run tests/test_walk.py >"$log/walk_high" 2>&1 & pids="$pids $!"
run tests/test_design.py -k tilt_follows >"$log/tilt" 2>&1 & pids="$pids $!"
run tests/test_pcb_fit.py >"$log/pcb_fit" 2>&1 & pids="$pids $!"
run tests/test_height.py >"$log/height" 2>&1 & pids="$pids $!"
run tests/test_export.py >"$log/export" 2>&1 & pids="$pids $!"
bad=0
for p in $pids; do wait "$p" || bad=1; done
for f in design tilt pcb_fit export height walk_low walk_high; do echo "== $f"; tail -n 40 "$log/$f"; done
rm -r "$log"
exit $bad
