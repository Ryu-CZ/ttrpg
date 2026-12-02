#!/usr/bin/env bash
# z maps/nastroje: bash ../../work/006-etapa-4/build/c2/gen.sh [výstup bez přípony] [crop x y w h]
D=../../work/006-etapa-4/build/c2; out=${1:-$D/probe}
E4_MODULES=jadro,predhradi,predhradi_patro ETAPY=etapa4.py ~/.venvs/svicov/bin/python -B draw.py ../../work/007-hradby-teren/build/teren-c.excalidraw $out.excalidraw 2>&1 | tail -2
RS=1 ~/.venvs/svicov/bin/python -B render.py $out.excalidraw $out.png >/dev/null
