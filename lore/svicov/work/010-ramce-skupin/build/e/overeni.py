"""Kontrola cíleného diffu proti HEAD a výřezy RS=1,2."""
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

base, result, pre010c = map(Path, sys.argv[1:])
assert hashlib.sha256(base.read_bytes()).hexdigest() == "46c15a7ceaf9b15d61cd9d267242e6c28c03a968e597c2f6cd5ac03628376b1e"
assert hashlib.sha256(pre010c.read_bytes()).hexdigest() == "44636bb0e5f9f065fc6bb06b21be3b967a2e91c2871b0f391920d46b97f62771"
docs = [json.loads(p.read_bytes()) for p in (base, result, pre010c)]
arrays = [doc.pop("elements") for doc in docs]
old, new, past = ({e["id"]: e for e in elements} for elements in arrays)
assert docs[0] == docs[1]
assert list(old) == list(new) and len(old) == len(arrays[0]) == len(arrays[1]) == 7110
assert all(old[i]["index"] == new[i]["index"] for i in old)
indices = [e["index"] for e in new.values()]
assert indices == sorted(set(indices))
print("7110 prvků; ID, pořadí i indexy shodné s HEAD")


def vertices(e):
    w, h = e["width"], e["height"]
    pts = e.get("points") or [(0, 0), (w, 0), (w, h), (0, h)]
    c, s = math.cos(e["angle"]), math.sin(e["angle"])
    return [(e["x"] + w/2 + c*(x-w/2) - s*(y-h/2),
             e["y"] + h/2 + s*(x-w/2) + c*(y-h/2)) for x, y in pts]


def bounds(e):
    x, y = zip(*vertices(e))
    return min(x), min(y), max(x), max(y)


court = "e4-pohled-dvur-"
bailey = "e4-pohled-predhradi-"
south = {i for i in old if i.startswith(tuple(bailey + s for s in ("stit-brany", "prujezd", "jih-strazce")))}
d = "e4-rez-D-j-"
moved_text = {d + "t": {"x", "y"}, d + "cislo": {"x", "y"},
              court + "sachta-t": {"x"}, "e3-sklad-t": {"y"}}
changed = {i for i in old if old[i] != new[i]}
expected = (south - {bailey + "stit-brany-t"}) | moved_text.keys()
assert changed == expected, sorted(changed ^ expected)
for i, keys in moved_text.items():
    assert new[i] == old[i] | {k: new[i][k] for k in keys}, i
print(f"Diff proti HEAD: {len(south)-1} geometrických prvků jižního čela a 4 textové boxy; jinak beze změny")

dx = new[bailey + "stit-brany"]["x"] - past[bailey + "stit-brany"]["x"]
for i in south:
    a, b = past[i], new[i]
    # Jeden krok kvantizace geometrie po přepočtu listu činí 0,04 j.
    assert b == a | {k: b[k] for k in ("x", "points", "width", "height") if k in a}, i
    assert len(vertices(a)) == len(vertices(b)), i
    assert all(abs(nx - x - dx) <= .041 and abs(ny - y) <= .021
               for (x, y), (nx, ny) in zip(vertices(a), vertices(b))), i
roof = vertices(new[bailey + "stit-brany-pult"])
assert roof[0][0] < roof[1][0] and roof[0][1] > roof[1][1]
left = bounds(new[bailey + "stit-brany"])[0]
scale = (bounds(new[bailey + "meritko"])[2] - bounds(new[bailey + "meritko"])[0]) / 5
centres = sorted((bounds(new[i])[0] - left) / scale for i in south if i.startswith(bailey + "jih-strazce") and i.endswith("-svisle"))
assert len(centres) == 2 and all(abs(x-y) < .003 for x, y in zip(centres, (1.65, 5.25)))
print(f"4.7: jen posun proti v4 před 010c ({dx:+.2f}, 0) j.; nízký okap vlevo, osy oken {centres[0]:.2f} a {centres[1]:.2f} m")

groups = [bounds(e) for i, e in new.items() if i.startswith("e4-skupina-") and i.endswith("-ramec")]
panels = {i: bounds(e) for i, e in new.items() if (i.endswith("-ramec") and not i.startswith("e4-skupina-")) or i == "e4-t1-frame"}
assert len(panels) == 18

def inside(a, b):
    return a[0] >= b[0] and a[1] >= b[1] and a[2] <= b[2] and a[3] <= b[3]

allowed = [*panels.values(), bounds(new["e4-skupina-m-ramec"])]
for i, e in new.items():
    if i.startswith(("e4-skupina-", "e4-rejstrik-")):
        continue
    b = bounds(e)
    frame = next((p + "ramec" for p in (court, bailey) if i.startswith(p)), None)
    if frame:
        assert inside(b, panels[frame]), i
    assert sum(inside(b, f) for f in groups) == 1, i
    assert sum(inside(b, f) for f in allowed) == 1, i
print("Obsah náhledů a půdorysu uvnitř rámů; nadpisy skupin a rejstřík v nezměněném rozložení")

def shape(i):
    e = new[i]
    if e["type"] == "text":
        return box(*bounds(e))
    return (Polygon if e.get("polygon") else LineString)(vertices(e))

assert vertices(new[d + "cara"])[0] == (600, -880)
for i in (d + "t", d + "cislo"):
    distance = min(shape(i).distance(shape(d + part)) for part in ("cara", "sipka", "hrot"))
    clearance, nearest = min((shape(i).distance(shape(j)), j) for j, e in new.items()
                             if e["type"] == "text" and j not in (d + "t", d + "cislo"))
    assert 0 < distance <= 20 and clearance >= 4, (i, distance, clearance, nearest)
    print(f"D jih ({i}): od značky {distance:.2f} j.; od nejbližšího cizího textu {clearance:.2f} j. ({nearest})")
assert shape(d + "t").distance(shape(d + "cislo")) >= 4

def center(i):
    a, _, b, _ = bounds(new[i])
    return (a+b)/2

assert abs(center(court + "sachta-t") - center(court + "dvere-sachta")) <= .021
gap = shape(court + "sachta-t").distance(shape(court + "sklad-t"))
assert gap >= 4
print(f"4.4: popisek Š1 vystředěný pod dveřmi; odstup od popisku skladu {gap:.2f} j.")

def crop(path, name, xywh, svg):
    subprocess.run([sys.executable, base.parent / "nastroje/render.py", path, svg],
                   check=True, env=dict(os.environ, RS="1.2"))
    x, y, w, h = xywh
    view = f'viewBox="{x} {y} {w} {h}" width="{w*1.2}" height="{h*1.2}"'
    content, count = re.subn(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"', view, svg.read_text(), count=1)
    assert count == 1
    subprocess.run(["rsvg-convert", "-o", result.parent / f"vyrez-{name}.png"],
                   input=content.encode(), check=True)

with tempfile.TemporaryDirectory() as tmp:
    svg = Path(tmp) / "vyrez.svg"
    for name, elements, path in (("47-jih-pred-010c", past, pre010c), ("47-jih-po", new, result)):
        x0, y0, x1, y1 = bounds(elements[bailey + "stit-brany"])
        y1 = bounds(elements[bailey + "stit-brany-t"])[3]
        crop(path, name, (math.floor(x0)-12, math.floor(y0)-12,
                          math.ceil(x1-x0)+30, math.ceil(y1-y0)+28), svg)
    crop(result, "D-jih", (445, -980, 350, 220), svg)
    crop(result, "44-popisky", (4280, 4370, 1070, 240), svg)
