#!/usr/bin/env bash
# Z libovolného adresáře; bez zápisu do maps/.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
d=$(cd "$(dirname "$0")" && pwd)
repo=$(cd "$d/../../../.." && pwd)
py=~/.venvs/svicov/bin/python
terrain="$repo/work/008-teren-sever/build/teren-s.excalidraw"
base="$repo/maps/svicov-plan-v4-etapa4.excalidraw"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
ln -s "$repo/work" "$tmp/work"
mkdir -p "$tmp/maps/nastroje"
ln -s "$repo"/maps/svicov-plan-v[123]-* "$tmp/maps/"
cp "$repo"/maps/nastroje/*.py "$tmp/maps/nastroje/"
cd "$tmp/maps/nastroje"
ETAPY=etapa4.py "$py" draw.py "$terrain" "$tmp/pred.excalidraw" > "$tmp/pred.log"
cmp "$base" "$tmp/pred.excalidraw"
for modules in jadro jadro,predhradi,jadro_patro,predhradi_patro,rezy_c,rezy_d,t1; do
    ETAPY=etapa4.py E4_MODULES="$modules" "$py" draw.py "$terrain" "$tmp/$modules-pred.excalidraw" > /dev/null
done
cp "$d"/etapa4_{pohledy,rozlozeni}.py .
ETAPY=etapa4.py "$py" draw.py "$terrain" "$d/po.excalidraw" > "$d/generovani-1.log"
ETAPY=etapa4.py "$py" draw.py "$terrain" "$tmp/podruhe.excalidraw" > "$d/generovani-2.log"
cmp "$d/po.excalidraw" "$tmp/podruhe.excalidraw"
sha256sum "$d/po.excalidraw" "$tmp/podruhe.excalidraw" | cut -d' ' -f1 > "$d/otisky.txt"
for modules in jadro jadro,predhradi,jadro_patro,predhradi_patro,rezy_c,rezy_d,t1; do
    ETAPY=etapa4.py E4_MODULES="$modules" "$py" draw.py "$terrain" "$tmp/$modules-po.excalidraw" > /dev/null
    cmp "$tmp/$modules-pred.excalidraw" "$tmp/$modules-po.excalidraw"
    echo "Bajtová shoda E4_MODULES=$modules"
done > "$d/moduly.log"
(cd "$tmp"; bash work/006-etapa-4/build/regrese-a.sh "$terrain") > "$d/regrese.log" 2>&1
for mode in '' '-dark'; do
    args=()
    if [[ -n "$mode" ]]; then args=(--dark); fi
    RS=0.6 "$py" render.py "$d/po.excalidraw" "$tmp/nahled.svg" "${args[@]}"
    rsvg-convert "$tmp/nahled.svg" -o "$d/po-nahled$mode.png"
done
"$py" "$d/overeni.py" "$base" "$d/po.excalidraw" > "$d/overeni.log"
