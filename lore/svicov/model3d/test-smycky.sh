#!/usr/bin/env bash
# Rozbíjí jen pomocné kopie skriptů. Sdílené zdrojové mapy se pouze čtou.
set -euo pipefail
cd "$(dirname "$0")"
root="$(cd .. && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
ln -s "$root/maps" "$tmp/maps"
ln -s "$root/work" "$tmp/work"
mkdir "$tmp/model3d"
cp ./*.py make.sh "$tmp/model3d/"
cd "$tmp/model3d"
cp export.py export.original
cp budovy.py budovy.original
test_case() {
    local case="$1" expected="$2" rc=0
    cp export.original export.py
    cp budovy.original budovy.py
    python3 -B - "$case" <<'PY'
from pathlib import Path
import sys
p=Path("export.py")
src=p.read_text()
case=sys.argv[1]
mutations={
    "kóty": """
    KOTY['hradba']=(5,'test')
    KOTY['věž špice']=(40,'test')
    """,
    "Rychta +3 m": """
    meshes[:]=[(g,n,k,[(x+3,y,z) for x,y,z in v] if g=='Rychta' else v,f) for g,n,k,v,f in meshes]
    """,
    "chybějící stavby + kvádr": """
    meshes[:]=[m for m in meshes if m[0] not in ('Knihovna','Rychta','Stáje')]
    solid('Test','Kvádr ve vzduchu',box(0,0,40,40),50,55)
    """,
    "malé střechy": """
    roofs=[m[1] for m in meshes if m[1].startswith('Pult') and m[2]=='střecha']
    for i,(group,n,k,vs,fs) in enumerate(meshes):
        if n in roofs:
            x,y,z=vs[0]
            meshes[i]=(group,n,k,[(x+a,y+b,z+c) for a,b,c in [(0,0,0),(.2,0,0),(.2,.2,0),(0,.2,0),(0,0,.2),(.2,0,.2),(.2,.2,.2),(0,.2,.2)]],
                       [[3,2,1,0],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]])
    """,
    "otevřená síť": """
    next(m for m in meshes if m[1]=='Románský plášť')[4].pop()
    """
}
if case=="díra v zadní zdi":
    q=Path("budovy.py")
    old="solid(G,'Zadní zeď patra',back,"
    code=q.read_text()
    assert code.count(old)==1
    # Plášť zůstane uzavřenou sítí, ale skrz zeď vede příčná štěrbina.
    q.write_text(code.replace(old,"solid(G,'Zadní zeď patra',back.difference(box(0,-138,300,-134)),"))
elif case=="kóty":
    src=src.replace('ROOT = Path',mutations[case].strip().replace('\n    ','\n')+'\nROOT = Path')
else:
    src=src.replace("    exec(Path('prekryvy.py')",mutations[case]+"\n    exec(Path('prekryvy.py')")
p.write_text(src)
PY
    rm -f out/kontroly.txt
    ./make.sh --kontrola > test.log 2>&1 || rc=$?
    if (( rc == 0 )) || ! grep -Eq "$expected" out/kontroly.txt; then
        printf 'SELHAL test %s (rc %s)\n' "$case" "$rc" >&2
        tail -20 test.log >&2
        exit 1
    fi
    printf 'OK %s (rc %s)\n' "$case" "$rc"
    grep -m1 -E "$expected" out/kontroly.txt
    if [[ "$case" == "kóty" ]]; then grep -q '^CHYBA kóta špice věže:' out/kontroly.txt; fi
    if [[ "$case" == "chybějící stavby + kvádr" ]]; then grep -q '^CHYBA ukotvení:.*Kvádr ve vzduchu' out/kontroly.txt; fi
}
test_case 'kóty' '^CHYBA kóta koruna hradby:'
test_case 'Rychta +3 m' '^CHYBA půdorys Rychta:'
test_case 'chybějící stavby + kvádr' '^CHYBA povinný objekt Plášť sálu$'
test_case 'malé střechy' '^CHYBA pokrytí Pult kuchyně a vjezdu:'
test_case 'otevřená síť' '^Manifold .*CHYBA$'
test_case 'díra v zadní zdi' '^CHYBA paprsky – zadní zeď východního patra:'
