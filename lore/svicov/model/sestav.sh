#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p .cache nahledy
export PYTHONDONTWRITEBYTECODE=1
py="$HOME/.venvs/svicov/bin/python"
"$py" -B export.py > .cache/export.log
rc=0
blender -b --factory-startup --threads 4 --python-exit-code 1 --python stavba.py -- "$@" > .cache/blender.log 2>&1 || rc=$?
if (( rc )); then tail -20 .cache/blender.log >&2; fi
if [[ " $* " != *" --kontrola "* && " $* " != *" --rychle "* ]]; then
    python3 -B nahledy.py "$@"
fi
"$py" -B teren_do_planu.py
exit "$rc"
