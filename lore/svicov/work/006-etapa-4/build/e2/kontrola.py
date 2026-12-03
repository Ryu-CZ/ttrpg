"""Kontrola e2 nad exportovanými prvky a výškovou mřížkou 008."""
import json
import math
from pathlib import Path
import re
import runpy

import numpy as np
from shapely.geometry import LineString

here = Path(__file__).resolve().parent
root = here.parents[3]
terrain = root / "work/008-teren-sever/build"


def elements(path):
    rows = json.loads(path.read_text())["elements"]
    assert len(rows) == len({e["id"] for e in rows})
    return {e["id"]: e for e in rows if not e["isDeleted"]}


def points(e):
    return [(e["x"] + x, e["y"] + y) for x, y in e["points"]]


source = here / "po.excalidraw"
plan = elements(source)
base = elements(here / "pred.excalidraw")
v3 = elements(root / "maps/svicov-plan-v3-etapa3.excalidraw")
labels = {k: e["text"] for k, e in plan.items() if e["type"] == "text"}
allowed = {
    "e4-c5-kota-teren-vne-text": "terén po zesílení hradby",
    "e4-c5-hradba": "hradba",
    "e4-pohled-dvur-sachta-t": "Š1 schody do knih",
}
assert all(labels[k] == t for k, t in allowed.items())
assert not any(re.search(r"\b(?:007|008|brief)\b|ramon|(?:zakázaný|zapovězený) archiv", t, re.I)
               for t in labels.values())
assert {k for k, t in labels.items() if "(předpoklad)" in t} == {"e4-sachta-t", "e4-kuch-schody-t"}
assert {k for k, t in labels.items() if "(návrh)" in t} == {"e4-dvur-odtok-t"}
assert "e4-pohled-dvur-cimburi-kota" not in plan
prefix = "e4-pohled-dvur-"
posts = [k for k in plan if k.startswith(prefix + "hrazda-sloupek-")]
windows = [k for k in plan if re.fullmatch(prefix + r"kriz-\d+", k)]
assert len(posts) - 1 == 16 and len(windows) == 11
print(f"{len(plan)} prvků bez duplicit, {len(labels)} popisků; {len(posts)-1} polí, {len(windows)} křížových oken.")

audit = runpy.run_path(str(here.parent / "e/kontrola.py"))["label_audit"]
_, before = audit(here / "pred.excalidraw")
texts, after = audit(source)
assert not (set(plan) - set(base))
print(f"Překryvy e1 → e2: {len(before)} → {len(after)}, nové {len(after-before)}.")
print("Zbývající dvojice s oběma ID z v3:", sum(a in v3 and b in v3 for _, a, b in after))
assert not any(kind == "text" for kind, _, _ in after)
for kind, a, b in sorted(after):
    age = "v3/v3" if a in v3 and b in v3 else "s prvkem v4"
    print(f"{age}: {a} × {b}, popisek ({texts[a].bounds[0]:.2f}; {texts[a].bounds[1]:.2f})"
          + (" [nová dvojice e2]" if (kind, a, b) not in before else ""))

label = texts["e4b-ctitarna-schody-t"]
clearance = min(label.distance(LineString(points(e)).buffer(e["strokeWidth"] / 2))
                for e in plan.values() if e.get("points") and "vrstevnice-teren" in e["groupIds"]) * .03
assert clearance >= .25
print(f"Odstup schody čítárny / vrstevnice včetně tahu: {clearance:.3f} m.")

wall = "e4-pohled-predhradi-pozarni-zed"
plinth = points(plan["e4-pohled-predhradi-podnoz"])
for name, data in (("před", base), ("po", plan)):
    left, right, *_ = points(data[wall])
    print(f"Pata požární zdi {name}: {(10340-left[1])*.03:.3f} / {(10340-right[1])*.03:.3f} m.")
assert all(math.dist(a, b) <= .02 for a, b in zip(points(plan[wall])[:2], plinth[2:4]))

grid = np.load(terrain / "mrizka-008.npy")
z_ref = json.loads((terrain / "teren-s.excalidraw").read_text())["svicov_hill"]["z_ref"]


def z(p):
    u, v = (p[0] / 4 + 230) / 2, (p[1] / 4 + 460) / 2
    i, j = int(u), int(v)
    r, s = u - i, v - j
    return (1-s)*((1-r)*grid[j,i]+r*grid[j,i+1]) + s*((1-r)*grid[j+1,i]+r*grid[j+1,i+1]) - z_ref


key = "e4-dvur-kryty-odtok"
route = points(plan[key])
assert route == points(base[key])
print("Osa kryté části (souřadnice Excalidraw):", route)
horizontal = LineString(route).length * .03
bed_z = [-.49, -.59, -.66, -.71, -.84, -.91, -.93, -.981, -1.06]
bed = sum(math.hypot(math.dist(a, b) * .03, m-n)
          for a, b, m, n in zip(route, route[1:], bed_z, bed_z[1:]))
print(f"Půdorys {horizontal:.6f} m, po dně {bed:.6f} m.")
for step in (.10, .02, .005):
    surface = 0
    for a, b in zip(route, route[1:]):
        h = math.dist(a, b) * .03
        count = math.ceil(h/step)
        zz = [z(tuple(x+(y-x)*i/count for x, y in zip(a, b))) for i in range(count+1)]
        surface += sum(math.hypot(h/count, m-n) for m, n in zip(zz, zz[1:]))
    print(f"Po povrchu mřížky, krok nejvýše {step} m: {surface:.6f} m.")

with (here / "popisky.md").open("w") as out:
    for k, t in labels.items():
        print(f"- `{k}` — {t.replace(chr(10), ' / ')}", file=out)
