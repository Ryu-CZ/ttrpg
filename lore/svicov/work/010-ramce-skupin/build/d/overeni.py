"""Kontrola diffu proti vydané v4, geometrie a výřezy RS=1,2."""
from collections import Counter
import hashlib
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from shapely.geometry import LineString, Polygon, box

base, result = map(Path, sys.argv[1:])
assert hashlib.sha256(base.read_bytes()).hexdigest() == "44636bb0e5f9f065fc6bb06b21be3b967a2e91c2871b0f391920d46b97f62771"
docs = [json.loads(p.read_bytes()) for p in (base, result)]
old, new = ({e["id"]: e for e in doc.pop("elements")} for doc in docs)
assert docs[0] == docs[1]
assert list(old) == list(new) and len(old) == 7110
assert all(len(json.loads(p.read_bytes())["elements"]) == 7110 for p in (base, result))
indices = [e["index"] for e in new.values()]
assert indices == sorted(set(indices)) and all(not i.endswith("0") for i in indices)
print("7110 → 7110 prvků; ID unikátní, pořadí stejné, indexy přísně vzestupné")


def vertices(e):
    w, h = e["width"], e["height"]
    pts = e.get("points") or [(0, 0), (w, 0), (w, h), (0, h)]
    c, s = math.cos(e["angle"]), math.sin(e["angle"])
    return [(e["x"] + w/2 + c*(x-w/2) - s*(y-h/2),
             e["y"] + h/2 + s*(x-w/2) + c*(y-h/2)) for x, y in pts]


def bounds(e):
    x, y = zip(*vertices(e))
    return min(x), min(y), max(x), max(y)


court, bailey = ("e4-pohled-" + s + "-" for s in ("dvur", "predhradi"))

def end(side):
    return bounds(old[bailey + "stit-" + side])


origin = bounds(old[bailey + "podnoz"])[0]
before_main_right = bounds(old[bailey + "podnoz"])[2]
north_w = end("citarny")[2] - end("citarny")[0]
before_gap = end("brany")[0] - before_main_right
gable_gap = end("citarny")[0] - end("brany")[2]
after_main_right = before_main_right + north_w + before_gap
south_left = after_main_right + gable_gap
axes = {
    "4.4": bounds(old[court + "teren"])[0] + bounds(old[court + "t1-teleso"])[2],
    "4.7 hlavní": origin + after_main_right,
    "4.7 sever": origin + end("citarny")[2],
    "4.7 jih": south_left + end("brany")[2],
}

moves = {"e3-vetrani-t": (-8, 18)}
for name, delta, parts in (
    ("e4-rez-D-j", (0, -150), "cara sipka hrot"),
    ("e4-rez-D-j", (0, -112), "t cislo"),
    ("e4-pohled-G", (34, 0), "sipka hrot t cislo"),
    ("e4-pohled-M", (12, 0), "sipka hrot t cislo"),
):
    moves.update({name + "-" + part: delta for part in parts.split()})

changed = Counter()
for ident, a in old.items():
    b = new[ident]
    if ident in moves:
        dx, dy = moves[ident]
        assert b == a | {"x": a["x"] + dx, "y": a["y"] + dy}, ident
        changed["mapa"] += a != b
        continue
    pref = next((p for p in (court, bailey) if ident.startswith(p)), "")
    tag = ident[len(pref):]
    if not pref or tag in {"ramec", "nadpis", "urovne"} or tag.startswith("meritko"):
        assert a == b, ident
        continue
    if tag == "podnadpis":
        title = a["text"].replace("Jih vlevo", "Sever vlevo")
        assert b == a | {"text": title, "originalText": title,
                         "width": round(len(title) * a["fontSize"] * .55, 2)}, ident
    else:
        where = "4.4" if pref == court else "4.7 hlavní"
        if pref == bailey and tag.startswith(("stit-brany", "prujezd", "jih-strazce")):
            where = "4.7 jih"
        elif pref == bailey and tag.startswith("stit-citarny"):
            where = "4.7 sever"
        axis = axes[where]
        if a["type"] == "text":
            x = axis - a["x"] - a["width"]
            if tag == "stit-citarny-t":
                x = origin
            elif tag == "stit-brany-t":
                x = south_left
            assert abs(b["x"] - x) <= .05, ident
            assert b == a | {"x": b["x"]}, ident
        else:
            assert len(a["points"]) == len(b["points"])
            for (x, y), (nx, ny) in zip(vertices(a), vertices(b)):
                assert abs(nx - (axis - x)) <= .05 and abs(ny - y) <= .02, (ident, x, nx, axis, y, ny)
            assert all(abs(a[k] - b[k]) <= .041 for k in ("width", "height")), ident
            assert b == a | {k: b[k] for k in ("x", "points", "width", "height")}, ident
    changed[pref] += a != b
print("Diff proti v4 (vše ostatní identické):", dict(changed))

groups = [bounds(e) for i, e in new.items() if i.startswith("e4-skupina-") and i.endswith("-ramec")]
panels = {i: bounds(e) for i, e in new.items() if (i.endswith("-ramec") and not i.startswith("e4-skupina-")) or i == "e4-t1-frame"}
assert len(panels) == 18

def inside(a, b):
    return a[0] >= b[0] and a[1] >= b[1] and a[2] <= b[2] and a[3] <= b[3]

for i, e in new.items():
    if i.startswith(("e4-skupina-", "e4-rejstrik-")):
        continue
    b = bounds(e)
    frame = next((p + "ramec" for p in (court, bailey) if i.startswith(p)), None)
    if frame:
        assert inside(b, panels[frame]), i
    assert sum(inside(b, f) for f in groups) == 1, i
    allowed = [*panels.values(), bounds(new["e4-skupina-m-ramec"])]
    assert sum(inside(b, f) for f in allowed) == 1, i
print("18 rámů náhledů a půdorys: každý prvek v právě jednom; výjimky pouze nadpisy skupin a rejstřík")

road = LineString(vertices(new["e-cesta"]))
def shape(e):
    if e["type"] == "text":
        return box(*bounds(e))
    if e.get("polygon"):
        return Polygon(vertices(e))
    return LineString(vertices(e))

m = [road.distance(shape(new["e4-pohled-M-" + s])) for s in ("sipka", "hrot", "t", "cislo")]
g = shape(new["e4-pohled-G-hrot"]).distance(shape(new["e3-odtok-pult-hrot"]))
assert min(m) > new["e-cesta"]["strokeWidth"] / 2 + 1
assert g >= 40
d = [shape(new["e4-rez-D-j-" + s]) for s in ("cara", "sipka", "hrot", "t", "cislo")]
assert vertices(new["e4-rez-D-j-cara"])[0] == (600, -880)
for i in ("e3-vetrani-t", "e3-sklad-t"):
    assert all(not part.intersects(shape(new[i])) for part in d), i
print(f"G: odstup hrotů {g:.2f} j.; M: min. od osy cesty {min(m):.2f} j.; D: konec (600, −880)")
assert (new["k-a-otvor"]["width"], new["k-a-otvor"]["height"], new["k-a-meritko"]["width"]) == (78.8, 205, 100)
print("3.5 a): 78,8 × 205 j. při měřítku 100 j./m; bez změny")

crops = {
    "D": (450, -985, 340, 220), "M": (760, -210, 320, 260), "G": (-10, -905, 290, 240),
    "44": (3732, 3792, 1825, 880), "47": (2199, 5344, 1460, 844),
}
with tempfile.TemporaryDirectory() as tmp:
    svg = Path(tmp) / "vyrez.svg"
    for state, path in (("pred", base), ("po", result)):
        subprocess.run([sys.executable, base.parent / "nastroje/render.py", path, svg],
                       check=True, env=dict(os.environ, RS="1.2"))
        whole = svg.read_text()
        for name, (x, y, w, h) in crops.items():
            view = f'viewBox="{x} {y} {w} {h}" width="{w*1.2}" height="{h*1.2}"'
            crop = re.sub(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"', view, whole, count=1)
            subprocess.run(["rsvg-convert", "-o", result.parent / f"vyrez-{name}-{state}.png"],
                           input=crop.encode(), check=True)
