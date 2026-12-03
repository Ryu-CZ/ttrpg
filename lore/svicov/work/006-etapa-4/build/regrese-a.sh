#!/usr/bin/env bash
# Z kořene projektu: bash work/006-etapa-4/build/regrese-a.sh [ověřený terén]
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
py=~/.venvs/svicov/bin/python
build=$PWD/work/006-etapa-4/build
terrain=$(realpath "${1:-work/008-teren-sever/build/teren-s.excalidraw}")
d=$(mktemp -d "$build/.test.XXXXXX")
trap 'rm -rf "$d"' EXIT
(
  cd maps/nastroje
  for pair in etapa0.py:svicov-plan-v1-jadro etapy_vez.py:svicov-plan-v2-etapa1-2 etapa3.py:svicov-plan-v3-etapa3; do
    b=${pair#*:}
    ETAPY=${pair%:*} "$py" draw.py "$terrain" "$d/$b.excalidraw" > "$d/$b.log"
    RS=0.6 "$py" render.py "$d/$b.excalidraw" "$d/$b-nahled.png"
    rsvg-convert "$d/$b-nahled.svg" -o "$d/$b-nahled.png"
    RS=0.6 "$py" render.py "$d/$b.excalidraw" "$d/$b-nahled-dark.png" --dark
    rsvg-convert "$d/$b-nahled-dark.svg" -o "$d/$b-nahled-dark.png"
    for f in "$b.excalidraw" "$b-nahled.png" "$b-nahled-dark.png"; do
      cmp "$d/$f" "../$f"
    done
  done
)
# Dodatek může nahradit starší otisk stejného souboru.
(cd "$d"; awk 'NF==2 && $2 ~ /^maps\/svicov-plan-v[123]-/ {sub(/^maps\//,"",$2); h[$2]=$1}
  END {for (f in h) print h[f] "  " f}' "$build/otisky-a.txt" | sha256sum --strict -c)
