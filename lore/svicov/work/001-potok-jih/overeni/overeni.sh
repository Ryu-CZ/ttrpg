#!/usr/bin/env bash
# Regression and determinism of the generator (task 001). Run from anywhere; writes only to a new temp dir.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")/../../../maps/nastroje"
PY=${PY:-$HOME/.venvs/svicov/bin/python}
T=$(mktemp -d)
SRC=../svicov-tom-plan.excalidraw
OLD="t=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4"
export PYTHONDONTWRITEBYTECODE=1
unset ETAPY SCALE RS SVICOV_DEBUG
python3 terrain.py $SRC "$T/t-noetap.excalidraw" t=0.6 gdrop=1.0 >/dev/null
python3 terrain.py $SRC "$T/t-old.excalidraw" $OLD >/dev/null
"$PY" draw.py "$T/t-noetap.excalidraw" "$T/noetap.excalidraw" >/dev/null
ETAPY=etapa0.py "$PY" draw.py "$T/t-old.excalidraw" "$T/old-v1.excalidraw" >/dev/null
ETAPY=etapy_vez.py "$PY" draw.py "$T/t-old.excalidraw" "$T/old-v2.excalidraw" >/dev/null
for run in 1 2; do
  mkdir "$T/new$run"
  python3 terrain.py $SRC "$T/new$run/teren.excalidraw" $OLD south=1 >"$T/new$run/teren.log"
  ETAPY=etapa0.py "$PY" draw.py "$T/new$run/teren.excalidraw" "$T/new$run/v1.excalidraw" >/dev/null
  ETAPY=etapy_vez.py "$PY" draw.py "$T/new$run/teren.excalidraw" "$T/new$run/v2.excalidraw" >/dev/null
done
fail=0
check() { # label expected file
  got=$(sha256sum "$3" | cut -d' ' -f1)
  if [ "$got" = "$2" ]; then echo "OK    $1 $got"; else echo "CHYBA $1 čekáno $2, vyšlo $got"; fail=1; fi
}
echo "## režimy bez south=1 proti baseline"
check "bez ETAPY (t=0.6 gdrop=1.0)" 62e0f5e0d3625287ed28fa12502a76030669a4b41247d8df48a0387540f86748 "$T/noetap.excalidraw"
check "v1 bez south" 5fa2cb8d463c62f68bcc9c0a0f839f1636c56763a2bc5fe6fe1d4370bcc6b5dc "$T/old-v1.excalidraw"
check "v2 bez south" cbf448f3ccbc8948d0381ec2379ad9c999994d05a66a907902ad6a0e591b728a "$T/old-v2.excalidraw"
echo "## south=1: dvě nezávislá generování a odevzdané soubory"
for v in v1 v2; do
  h=$(sha256sum "$T/new1/$v.excalidraw" | cut -d' ' -f1)
  check "$v běh 2 = běh 1" "$h" "$T/new2/$v.excalidraw"
done
check "odevzdaná v1" "$(sha256sum "$T/new1/v1.excalidraw" | cut -d' ' -f1)" ../svicov-plan-v1-jadro.excalidraw
check "odevzdaná v2" "$(sha256sum "$T/new1/v2.excalidraw" | cut -d' ' -f1)" ../svicov-plan-v2-etapa1-2.excalidraw
check "kopie v1" "$(sha256sum ../svicov-plan-v1-jadro.excalidraw | cut -d' ' -f1)" ../svicov-tom-plan-teren.excalidraw
check "kopie v2" "$(sha256sum ../svicov-plan-v2-etapa1-2.excalidraw | cut -d' ' -f1)" ../navrhy/svicov-zastavba-etapa1-2.excalidraw
check "kopie náhledu v2" "$(sha256sum ../svicov-plan-v2-etapa1-2-nahled.png | cut -d' ' -f1)" ../navrhy/svicov-zastavba-etapa1-2-nahled.png
cat "$T/new1/teren.log"
rm -rf "$T"
exit $fail
