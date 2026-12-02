#!/usr/bin/env bash
# Task 003: regression of the old modes, determinism of hill=1, delivered files and copies, flag guard.
# Run from anywhere (about 4 min); writes only to a new temp dir.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")/../../../maps/nastroje"
PY=${PY:-$HOME/.venvs/svicov/bin/python}
T=$(mktemp -d)
SRC=../svicov-tom-plan.excalidraw
OLD="t=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4"
export PYTHONDONTWRITEBYTECODE=1
unset ETAPY SCALE RS SVICOV_DEBUG
draw() { # terrain prefix
  ETAPY=etapa0.py "$PY" draw.py "$1" "$2-v1.excalidraw" >/dev/null
  ETAPY=etapy_vez.py "$PY" draw.py "$1" "$2-v2.excalidraw" >/dev/null
}
( python3 terrain.py $SRC "$T/t-noetap.excalidraw" t=0.6 gdrop=1.0 >/dev/null
  "$PY" draw.py "$T/t-noetap.excalidraw" "$T/noetap.excalidraw" >/dev/null ) & p1=$!
( python3 terrain.py $SRC "$T/t-old.excalidraw" $OLD >/dev/null; draw "$T/t-old.excalidraw" "$T/old" ) & p2=$!
( python3 terrain.py $SRC "$T/t-south.excalidraw" $OLD south=1 >/dev/null; draw "$T/t-south.excalidraw" "$T/south" ) & p3=$!
pids=("$p1" "$p2" "$p3")
for run in 1 2; do
  mkdir "$T/new$run"
  ( python3 terrain.py $SRC "$T/new$run/teren.excalidraw" $OLD south=1 hill=1 >"$T/new$run/teren.log"
    draw "$T/new$run/teren.excalidraw" "$T/new$run/hill"
    for v in v1-jadro v2-etapa1-2; do
      RS=0.6 python3 render.py "$T/new$run/hill-${v%%-*}.excalidraw" "$T/new$run/$v.png"
      rsvg-convert "$T/new$run/$v.svg" -o "$T/new$run/$v.png"
    done ) & pids+=($!)
done
for p in "${pids[@]}"; do wait "$p"; done
fail=0
check() { # label expected file
  got=$(sha256sum "$3" | cut -d' ' -f1)
  if [ "$got" = "$2" ]; then echo "OK    $1 $got"; else echo "CHYBA $1 čekáno $2, vyšlo $got"; fail=1; fi
}
sum() { sha256sum "$1" | cut -d' ' -f1; }
echo "## režimy bez hill=1 proti referenčním hashům"
check "bez ETAPY (t=0.6 gdrop=1.0)" 62e0f5e0d3625287ed28fa12502a76030669a4b41247d8df48a0387540f86748 "$T/noetap.excalidraw"
# OLD s ETAPY: výchozí stav 007 podle build/pred/legacy.log a rozhodnutí mastera.
check "v1 bez south" 182c17011158b31664fa7d6755b9500d9b2491b465c0f728c9643b5f28d42fbf "$T/old-v1.excalidraw"
check "v2 bez south" 939a23c73e80e3879dc6145c8c9b661322a9e2d4f730655fedac47f481e5dfea "$T/old-v2.excalidraw"
check "v1 south bez hill (001)" 3fe38bcd3720e2870284e018ba052d22286bc83939c1102d0a7baba29c90d606 "$T/south-v1.excalidraw"
check "v2 south bez hill (001)" 663aa3f4098c00a3afc5773d4be0fad1fffe7a2969599fa391c55c3b756bfc7e "$T/south-v2.excalidraw"
echo "## hill=1: dvě nezávislá generování proti sobě a proti odevzdaným souborům"
for v in v1 v2; do check "$v běh 2 = běh 1" "$(sum "$T/new1/hill-$v.excalidraw")" "$T/new2/hill-$v.excalidraw"; done
check "odevzdaná v1" "$(sum "$T/new1/hill-v1.excalidraw")" ../svicov-plan-v1-jadro.excalidraw
check "odevzdaná v2" "$(sum "$T/new1/hill-v2.excalidraw")" ../svicov-plan-v2-etapa1-2.excalidraw
for v in v1-jadro v2-etapa1-2; do
  check "náhled $v běh 2 = běh 1" "$(sum "$T/new1/$v.png")" "$T/new2/$v.png"
  check "odevzdaný náhled $v" "$(sum "$T/new1/$v.png")" ../svicov-plan-$v-nahled.png
done
check "kopie v1" "$(sum ../svicov-plan-v1-jadro.excalidraw)" ../svicov-tom-plan-teren.excalidraw
check "kopie v2" "$(sum ../svicov-plan-v2-etapa1-2.excalidraw)" ../navrhy/svicov-zastavba-etapa1-2.excalidraw
check "kopie náhledu v2" "$(sum ../svicov-plan-v2-etapa1-2-nahled.png)" ../navrhy/svicov-zastavba-etapa1-2-nahled.png
echo "## hill=1 bez south=1 / river=1 musí skončit chybou"
for opts in "t=0.6 gdrop=1.0 hill=1" "$OLD hill=1" "t=0.6 gdrop=1.0 south=1 hill=1"; do
  if out=$(python3 terrain.py $SRC "$T/guard.excalidraw" $opts 2>&1); then echo "CHYBA bez chyby: $opts"; fail=1
  else echo "OK    '$opts' -> $(echo "$out" | tail -1)"; fi
done
echo "## výpis generátoru"
cat "$T/new1/teren.log"
rm -rf "$T"
exit $fail
