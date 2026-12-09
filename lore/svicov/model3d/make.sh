#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p .cache out
export PYTHONDONTWRITEBYTECODE=1
py="$HOME/.venvs/svicov/bin/python"
export SVICOV_TEREN=017
args=()
for arg in "$@"; do
    case "$arg" in
        --teren=008) export SVICOV_TEREN=008 ;;
        --teren=014) export SVICOV_TEREN=014 ;;
        --teren=014b) export SVICOV_TEREN=014b ;;
        --teren=015) export SVICOV_TEREN=015 ;;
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
    if [[ $# == 0 && $rc == 0 ]]; then
        case "$SVICOV_TEREN" in
            014) python3 -B srovnani.py ;;
            014b) python3 -B srovnani-skala.py out ;;
        esac
    fi
fi
exit "$rc"
