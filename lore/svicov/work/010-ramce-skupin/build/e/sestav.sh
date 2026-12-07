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
cp "$d"/etapa4_{pohledy,rozlozeni}.py .
ETAPY=etapa4.py "$py" draw.py "$terrain" "$d/po.excalidraw" > "$d/generovani-1.log"
ETAPY=etapa4.py "$py" draw.py "$terrain" "$tmp/podruhe.excalidraw" > "$d/generovani-2.log"
cmp "$d/po.excalidraw" "$tmp/podruhe.excalidraw"
sha256sum "$d/po.excalidraw" "$tmp/podruhe.excalidraw" | cut -d' ' -f1 > "$d/otisky.txt"

(cd "$tmp"; bash work/006-etapa-4/build/regrese-a.sh "$terrain") > "$d/regrese.log" 2>&1
echo "regrese-a.sh: rc 0" >> "$d/regrese.log"
for mode in '' '-dark'; do
    args=()
    if [[ -n "$mode" ]]; then args=(--dark); fi
    RS=0.6 "$py" render.py "$d/po.excalidraw" "$tmp/nahled.svg" "${args[@]}"
    rsvg-convert "$tmp/nahled.svg" -o "$d/po-nahled$mode.png"
done
git -C "$repo" show a07e8a2:./maps/svicov-plan-v4-etapa4.excalidraw > "$tmp/pred-010c.excalidraw"
"$py" "$d/overeni.py" "$base" "$d/po.excalidraw" "$tmp/pred-010c.excalidraw" > "$d/overeni.log"
