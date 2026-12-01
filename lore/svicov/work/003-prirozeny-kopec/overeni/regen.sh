#!/usr/bin/env bash
# Regenerate delivered v1, v2, previews and copies (hill=1). About 4 min.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")/../../../maps/nastroje"
PY=${PY:-$HOME/.venvs/svicov/bin/python}
T=${T:-$(mktemp -d)}
export PYTHONDONTWRITEBYTECODE=1
unset ETAPY SCALE RS SVICOV_DEBUG
nice python3 terrain.py ../svicov-tom-plan.excalidraw "$T/teren.excalidraw" t=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4 south=1 hill=1 > "$T/teren.log"
grep '^hill' "$T/teren.log"
ETAPY=etapa0.py "$PY" draw.py "$T/teren.excalidraw" ../svicov-plan-v1-jadro.excalidraw >/dev/null
SVICOV_DEBUG=1 ETAPY=etapy_vez.py "$PY" draw.py "$T/teren.excalidraw" ../svicov-plan-v2-etapa1-2.excalidraw
for v in v1-jadro v2-etapa1-2; do
  RS=0.6 python3 render.py ../svicov-plan-$v.excalidraw "$T/$v.png" >/dev/null
  rsvg-convert "$T/$v.svg" -o ../svicov-plan-$v-nahled.png
done
cp ../svicov-plan-v1-jadro.excalidraw ../svicov-tom-plan-teren.excalidraw
cp ../svicov-plan-v2-etapa1-2.excalidraw ../navrhy/svicov-zastavba-etapa1-2.excalidraw
cp ../svicov-plan-v2-etapa1-2-nahled.png ../navrhy/svicov-zastavba-etapa1-2-nahled.png
