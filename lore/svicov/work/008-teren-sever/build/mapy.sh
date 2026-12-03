#!/usr/bin/env bash
set -euo pipefail
b=$(dirname "$(realpath "$0")")
root=$(realpath "$b/../../..")
py=${PY:-$HOME/.venvs/svicov/bin/python}
p=(v1-jadro v2-etapa1-2 v3-etapa3 v4-etapa4)
e=(etapa0 etapy_vez etapa3 etapa4)
in=$b/teren-s.excalidraw
out=$b/odevzdani
case ${1:-po} in
  pred) in=$root/work/007-hradby-teren/build/teren-c.excalidraw; out=$b/pred ;;
  po) ;;
  *) exit 2 ;;
esac
mkdir -p "$out"
cd "$b/generator"
unset E4_MODULES SCALE
declare -a jobs
for i in "${!p[@]}"; do
  (
    f="$out/svicov-plan-${p[i]}"
    ETAPY=${e[i]}.py "$py" -B draw.py "$in" "$f.excalidraw" > "$out/${p[i]}.log"
    if [[ $out == "$b/odevzdani" ]]; then
      python3 "$b/nahled.py" "$f.excalidraw" "$f-nahled.png" plan
      python3 "$b/nahled.py" "$f.excalidraw" "$f-nahled-dark.png" plan --dark
    else
      cmp "$f.excalidraw" "$root/maps/${f##*/}.excalidraw"
    fi
  ) &
  jobs+=($!)
done
rc=0
for job in "${jobs[@]}"; do wait "$job" || rc=1; done
exit "$rc"
