#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p .cache out
export PYTHONDONTWRITEBYTECODE=1
py="$HOME/.venvs/svicov/bin/python"
export SVICOV_TEREN=014
args=()
for arg in "$@"; do
    case "$arg" in
        --teren=008) export SVICOV_TEREN=008 ;;
        *) args+=("$arg") ;;
    esac
done
set -- "${args[@]}"
"$py" -B export.py > .cache/export.log
rc=0
blender -b --factory-startup --threads 4 --python-exit-code 1 --python stavba.py -- "$@" > .cache/blender.log 2>&1 || rc=$?
if (( rc )); then tail -20 .cache/blender.log >&2; fi
if [[ " $* " != *" --kontrola "* && " $* " != *" --rychle "* ]]; then
    python3 -B nahledy.py "$@"
    if [[ "$SVICOV_TEREN" == 014 && $# == 0 && $rc == 0 ]]; then
        python3 -B srovnani.py
    fi
fi
exit "$rc"
