#!/bin/sh
# Every test of the case: one build, then the slow parts side by side, one for every two processor cores.
cd "$(dirname "$0")/.." || exit 1
run() { uv run --no-project --with pytest pytest -q -p no:cacheprovider "$@"; }
run tests/test_sc.py tests/test_layout.py tests/test_fasteners.py || exit 1
run tests/test_design.py -k builds_clean || exit 1
export PREBUILT=1
python3 -c "import sys; sys.path.insert(0, 'tests'); import conftest; conftest.geometry()" || exit 1
jobs=$(($(nproc) / 2))
[ "$jobs" -ge 1 ] || jobs=1
printf '%s\n' "low tests/test_walk.py" "high tests/test_walk.py" "- tests/test_height.py" \
    "- tests/test_design.py --deselect tests/test_design.py::test_design_builds_clean" \
    "- tests/test_pcb_fit.py" "- tests/test_export.py" |
    xargs -P "$jobs" -I{} sh -c '
        set -- {}
        [ "$1" = - ] || export WALK="$1"
        shift
        out=$(uv run --no-project --with pytest pytest -q -p no:cacheprovider "$@" 2>&1); code=$?
        printf "== %s %s\n%s\n" "$WALK" "$1" "$out"
        exit $code'
