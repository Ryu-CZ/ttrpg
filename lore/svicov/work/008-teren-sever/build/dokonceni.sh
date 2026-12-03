#!/usr/bin/env bash
set -euo pipefail
b=$(dirname "$(realpath "$0")")
root=$(realpath "$b/../../..")
cd "$root"
p=${PY:-$HOME/.venvs/svicov/bin/python}
o=$b/odevzdani
bash "$b/mapy.sh" po
for mode in sever hradby; do
  for theme in "" -dark; do
    flags=()
    [[ -z "$theme" ]] || flags+=(--dark)
    python3 "$b/nahled.py" "$o/svicov-plan-v3-etapa3.excalidraw" "$b/po-$mode$theme.png" "$mode" "${flags[@]}"
  done
done
"$p" -B "$b/kontrola-v4.py" po > "$b/kontrola-po.log"
"$p" -B "$b/mereni.py" > "$b/mereni.txt"
python3 "$b/porovnej.py" > "$b/porovnani-map.txt"
( cd "$o"; sha256sum *.excalidraw *.png ) > "$b/otisky-po.txt"
tmp=$(mktemp -d "$b/opakovani.XXXXXX")
trap 'rm -rf "$tmp"' EXIT
(
  cd "$b/generator"
  names=(v1-jadro v2-etapa1-2 v3-etapa3 v4-etapa4)
  phases=(etapa0 etapy_vez etapa3 etapa4)
  unset E4_MODULES SCALE
  for i in "${!names[@]}"; do
    f=svicov-plan-${names[i]}
    ETAPY=${phases[i]}.py "$p" -B draw.py "$b/teren-s.excalidraw" "$tmp/$f.excalidraw" >/dev/null
    cmp "$tmp/$f.excalidraw" "$o/$f.excalidraw"
    echo "$f.excalidraw: shodný"
    for theme in "" -dark; do
      flags=()
      [[ -z "$theme" ]] || flags+=(--dark)
      image=$f-nahled$theme.png
      python3 "$b/nahled.py" "$tmp/$f.excalidraw" "$tmp/$image" plan "${flags[@]}"
      cmp "$tmp/$image" "$o/$image"
      echo "$image: shodný"
    done
  done
) > "$b/opakovani-po.txt"
sha256sum -c <(tail -n +3 "$b/otisky-008.txt") > "$b/otisky-pred-koncem.log"
for plan in "$o"/*.excalidraw; do
  tag=${plan##*/svicov-plan-}
  tag=${tag%%-*}
  node "$b/native.mjs" /opt/google/chrome/chrome "$plan" "po-$tag" >"$b/native-po-$tag.log" 2>&1 || echo "Chyba importu $tag"
done
