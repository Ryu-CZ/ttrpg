"""Kontrola 010b proti vydané v4, s geometrií rámů z ověření 010a-2."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import math
import os
import re
import subprocess
import sys
import tempfile

build = Path(__file__).resolve().parent
repo = build.parents[3]
before = json.loads((repo / "maps/svicov-plan-v4-etapa4.excalidraw").read_text())
after = json.loads((build / "po.excalidraw").read_text())
old, new = ({e["id"]: e for e in doc["elements"]} for doc in (before, after))


def bounds(e):
    x, y = e["x"], e["y"]
    w, h = e["width"], e["height"]
    pts = e.get("points") or [(0, 0), (w, 0), (w, h), (0, h)]
    if e["angle"]:
        c, s = math.cos(e["angle"]), math.sin(e["angle"])
        pts = [(w/2 + c*(px-w/2) - s*(py-h/2),
                h/2 + s*(px-w/2) + c*(py-h/2)) for px, py in pts]
    return (x + min(p[0] for p in pts), y + min(p[1] for p in pts),
            x + max(p[0] for p in pts), y + max(p[1] for p in pts))


def enclosing(boxes):
    l, t, r, b = zip(*boxes)
    return min(l), min(t), max(r), max(b)


def inset(a, b):
    return min(a[0]-b[0], a[1]-b[1], b[2]-a[2], b[3]-a[3])


def gap(a, b):
    return max(a[0]-b[2], b[0]-a[2], a[1]-b[3], b[1]-a[3])


extras = after["elements"][len(old):]
assert len(before["elements"]) == len(old) == 7026
assert len(after["elements"]) == len(new) == 7110
assert list(new)[:len(old)] == list(old)
indices = [e["index"] for e in after["elements"]]
assert indices == sorted(set(indices))
assert all(not i.endswith("0") for i in indices)
assert [e["index"] for e in extras] == [
    indices[len(old)-1][:-2] + f"Zb{i:03d}V" for i in range(1, 85)]
assert {k: v for k, v in before.items() if k != "elements"} == {
    k: v for k, v in after.items() if k != "elements"}
print("7026 + 84 = 7110 prvků; unikátní ID a přísně vzestupné indexy bez koncové 0")

content = "text originalText width height".split()
edit_text = """
    v-titul c-titul s-titul w-titul y-titul e4-t1-plan-title e4-pohled-dvur-nadpis
    e4c-a-titul e4-pohled-predhradi-nadpis k-a-titul k-b-titul k-c-titul j-titul
    d-k-pruvlak-t d-pole e2-vez-t s-t-zlab c-t-jih s-rez-vezicka-t
    e4-c5-legenda-predpoklad e4-pohled-dvur-roof-t e4c-b-pozarni
""".split()
detail = "e4-t1-sec-title e4c-b-titul d-staje-sub".split()
xs = {"e4c-a-schody-c": -700, "e4c-b-cesta-t": -236, "e4c-b-previs2": -232,
      "e4c-b-strazce": -240, "e4c-b-okna": 234, "e4c-b-pozarni": 28}
ys = {"e4c-a-sub": 5460, "e4c-b-sub": 5460, "e4c-b-titul": 5436, "e4c-b-pozarni": 5868}
e4c_before = bounds(old["e4c-ramec"])
larger = {i for i, e in old.items()
          if e["type"] == "text" and inset(bounds(e), e4c_before) >= 0 and e["fontSize"] < 12.8}
assert len(larger) == 31
counts = Counter()
for i, e in old.items():
    expected = e.copy()
    if any(inset(bounds(e), bounds(old[frame])) >= -1
           for frame in ("d-ramec", "e4-pohled-predhradi-ramec")):
        expected["x"] = round(e["x"] + 97, 2)
        counts["posunuté s 4.6/4.7"] += 1
    if i in xs:
        expected["x"] = xs[i]
    if i in ys:
        expected["y"] = ys[i]
    if i in edit_text or i in detail or i in larger:
        t = new[i]
        size = 14.4 if i in detail else 12.8 if i in larger else e["fontSize"]
        assert t["fontSize"] == size and t["text"] == t["originalText"], i
        if i not in edit_text and i not in {"e4-t1-sec-title", "e4c-b-titul"}:
            assert t["text"] == e["text"], i
        rows = t["text"].splitlines()
        assert math.isclose(t["width"], max(map(len, rows))*size*.55)
        assert math.isclose(t["height"], len(rows)*size*1.25)
        expected.update({k: t[k] for k in content}, fontSize=size)
    if i == "e4c-ramec":
        expected.update(width=1736, points=[[0,0],[1736,0],[1736,1063],[0,1063],[0,0]])
    assert new[i] == expected, (i, {k: (v, new[i][k]) for k, v in expected.items() if new[i][k] != v})
    counts["změněné původní prvky"] += new[i] != e
print("Diff proti v4 dle ID:", dict(counts))
print("Mapa s legendou: všech 1567 původních prvků beze změny")
assert sum(inset(bounds(e), bounds(old["e4-skupina-m-ramec"])) >= 0
           for i, e in old.items() if not i.startswith("e4-skupina-")) == 1567
assert new["e2-vez-t"]["height"] == 40 and old["e2-vez-t"]["height"] == 60
print("TEXT_FIT: e2-vez-t 3 → 2 řádky, výška 60 → 40")

group_boxes = {k: bounds(new[f"e4-skupina-{k}-ramec"]) for k in ("01", "2", "3", "4", "m")}
assert {k: b for k, b in group_boxes.items()} == {
    k: bounds(old[f"e4-skupina-{k}-ramec"]) for k in group_boxes}
assert min(gap(a, b) for a, b in combinations(group_boxes.values(), 2)) == 128
panels = {i: bounds(e) for i, e in new.items()
          if (i.endswith("-ramec") or i == "e4-t1-frame") and not i.startswith("e4-skupina-")}
assert len(panels) == 18
for box in panels.values():
    assert sum(inset(box, group) >= 80 for group in group_boxes.values()) == 1
assert min(gap(a, b) for a, b in combinations(panels.values(), 2)) == 56
subgroups = [
    enclosing(panels[i + "-ramec"] for i in ids)
    for ids in (("r", "u", "c"), ("s", "k"), ("q", "w"), ("x", "y"))
]
assert [gap(a, b) for a, b in zip(subgroups, subgroups[1:])] == [112]*3
row = [panels[i] for i in ("e4c-ramec", "d-ramec", "e4-pohled-predhradi-ramec")]
assert [gap(a, b) for a, b in zip(row, row[1:])] == [56, 56] and row[-1][2] == 3639
assert row[0][1] - panels["e4-t1-frame"][3] == 112
print("Rámy: skupiny min. 128, podskupiny 112, náhledy min. 56; řada 2: 56 / 56")
texts = [e for e in new.values() if e["type"] == "text" and
         inset((e["x"], e["y"], e["x"], e["y"]), row[0]) >= 0]
assert min(e["fontSize"] for e in texts) == 12.8
margin = min(inset(bounds(e), row[0]) for e in texts)
assert margin >= 24
print("4.5: 31 zvětšených textů; minimální okraj textových boxů", margin)

for part, zoom in (("a", 3.0), ("b", 2.6), ("c", 4.5)):
    e = new[f"k-{part}-meritko"]
    assert e["width"] == round(4 * zoom / .12) and e["height"] == 0
assert [new[f"e4-rejstrik-{i:02d}"]["y"] for i in range(1, 19)] == list(range(-3052, -3052 + 18*26, 26))

for e in extras:
    i = e["id"]
    box = bounds(e)
    if i.startswith("e4-rejstrik-"):
        assert all(gap(box, group) >= 128 for group in group_boxes.values())
    else:
        frame = row[0] if i == "e4c-a-cast" else panels["k-ramec"] if i.startswith("k-") else group_boxes["m"]
        assert inset(box, frame) > 0, i
    if e["type"] == "text":
        assert e["fontFamily"] == 5
    elif i.endswith("-hrot"):
        assert e["polygon"] and e["backgroundColor"] == "#1e1e1e"
        assert e["fillStyle"] == "solid" and e["points"][0] == e["points"][-1]
    else:
        assert e["backgroundColor"] == "transparent"


def crop(box, left=20, top=20, right=20, bottom=20):
    l, t, r, b = box
    return l-left, t-top, r+right, b+bottom


crops = {
    "mapa-sever": (-520, -1410, 965, -635),
    "mapa-jih": (-160, -700, 980, 30),
    "vezicka-3-5": crop(panels["k-ramec"]),
    "titulky-4-3": crop((*panels["e4-t1-frame"][:3], 4050)),
    "predhradi-4-5": crop(row[0]),
    "vjezd-4-6": crop(row[1]),
    "rejstrik": (350, -3130, 1080, -2560),
    "odkaz-3-4": crop(panels["s-ramec"]),
    "odkaz-4-2": (65, 4510, 1415, 4745),
    "odkaz-4-4": crop(panels["e4-pohled-dvur-ramec"]),
}

with tempfile.TemporaryDirectory() as tmp:
    svg = Path(tmp) / "vyrez.svg"
    subprocess.run([sys.executable, "-B", repo / "maps/nastroje/render.py", build / "po.excalidraw", svg],
                   check=True, env=dict(os.environ, RS="1.2"))
    whole = svg.read_text()
    for name, (l, t, r, b) in crops.items():
        w, h = r-l, b-t
        view = f'viewBox="{l} {t} {w} {h}" width="{w*1.2}" height="{h*1.2}"'
        svg.write_text(re.sub(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"', view, whole, count=1))
        subprocess.run(["rsvg-convert", svg, "-o", build / f"vyrez-{name}.png"], check=True)
        print(f"Výřez RS=1.2: {name}, {w:g} × {h:g} j.")
