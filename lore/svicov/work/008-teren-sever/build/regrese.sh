#!/usr/bin/env bash
# Stejné historické reference jako overeni.sh (nové hill=1 mapy se kontrolují zvlášť).
set -euo pipefail
b=$(dirname "$(realpath "$0")")
src="$b/../../../maps/svicov-tom-plan.excalidraw"
py=${PY:-$HOME/.venvs/svicov/bin/python}
t=$(mktemp -d "$b/legacy.XXXXXX")
trap 'rm -rf "$t"' EXIT
cd "$b/generator"
unset ETAPY SCALE RS SVICOV_DEBUG
export PYTHONDONTWRITEBYTECODE=1
old=(t=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4)
check() { printf '%s  %s\n' "$1" "$2" | sha256sum --check; }
python3 terrain.py "$src" "$t/noetap-in" t=0.6 gdrop=1.0 >/dev/null
"$py" draw.py "$t/noetap-in" "$t/noetap" >/dev/null
check 62e0f5e0d3625287ed28fa12502a76030669a4b41247d8df48a0387540f86748 "$t/noetap"
for r in old south; do
  a=()
  [[ $r == old ]] || a=(south=1)
  python3 terrain.py "$src" "$t/$r-in" "${old[@]}" "${a[@]}" >/dev/null
  ETAPY=etapa0.py "$py" draw.py "$t/$r-in" "$t/$r-v1" >/dev/null
  ETAPY=etapy_vez.py "$py" draw.py "$t/$r-in" "$t/$r-v2" >/dev/null
done
check 182c17011158b31664fa7d6755b9500d9b2491b465c0f728c9643b5f28d42fbf "$t/old-v1"
check 939a23c73e80e3879dc6145c8c9b661322a9e2d4f730655fedac47f481e5dfea "$t/old-v2"
check 3fe38bcd3720e2870284e018ba052d22286bc83939c1102d0a7baba29c90d606 "$t/south-v1"
check 663aa3f4098c00a3afc5773d4be0fad1fffe7a2969599fa391c55c3b756bfc7e "$t/south-v2"
for opts in "t=0.6 gdrop=1.0 hill=1" "${old[*]} hill=1" "t=0.6 gdrop=1.0 south=1 hill=1"; do
    if python3 terrain.py "$src" "$t/guard" $opts >"$t/err" 2>&1; then
        echo "CHYBA Bez chyby: $opts"; exit 1
    fi
    echo "OK Odmítnuto: $opts"
done
