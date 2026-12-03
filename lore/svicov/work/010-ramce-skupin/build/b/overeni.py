from collections import defaultdict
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
before = json.loads((repo / "work/009-rozlozeni-nahledu/build/po.excalidraw").read_text())
released = json.loads((repo / "maps/svicov-plan-v4-etapa4.excalidraw").read_text())
after = json.loads((build / "po.excalidraw").read_text())
old, new = ({e["id"]: e for e in doc["elements"]} for doc in (before, after))


def bounds(e, rotate=False):
    x, y = e["x"], e["y"]
    w, h = e["width"], e["height"]
    pts = e.get("points") or [(0, 0), (w, 0), (w, h), (0, h)]
    if rotate and e["angle"]:
        a = e["angle"]
        c, s = math.cos(a), math.sin(a)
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


def absolute_points(e):
    return [(e["x"] + x, e["y"] + y) for x, y in e["points"]]


# Cíle podle tabulky 8.8, počty včetně rámů podle ověření 009.
spec = [
    ("t-ramec", "01", -912, -4408, 1064, 2288, 130, "t-titul", "0.1"),
    ("v-ramec", "2", 440, -4408, 1508, 1080, 204, "v-titul", "2.1"),
    ("r-ramec", "3", 2236, -4408, 1508, 1000, 271, "r-titul", "3.1"),
    ("u-ramec", "3", 2236, -3352, 1508, 1080, 59, "u-titul", "3.2"),
    ("c-ramec", "3", 2236, -2216, 1508, 2296, 765, "c-titul", "3.3"),
    ("g-ramec", "3", 2236, -920, 0, 0, 140, "g-titul", "Detail: jižní štít, svislý řez"),
    ("s-ramec", "3", 3856, -4408, 1508, 1100, 73, "s-titul", "3.4"),
    ("k-ramec", "3", 3856, -3252, 1508, 2696, 117, "k-titul", "3.5"),
    ("j-ramec", "3", 3856, -1476, 0, 0, 46, "j-titul", "D. Řez schodištěm věžičky"),
    ("q-ramec", "3", 5476, -4408, 1508, 1560, 334, "q-titul", "3.6"),
    ("w-ramec", "3", 5476, -2792, 1508, 1360, 981, "w-titul", "3.7"),
    ("x-ramec", "3", 5476, -1320, 1508, 2040, 302, "x-titul", "3.8"),
    ("y-ramec", "3", 5476, 776, 1508, 1160, 454, "y-titul", "3.9"),
    ("e4-p2-ramec", "4", -912, 3812, 936, 1324, 433, "e4-p2-t-title", "4.1"),
    ("e4-c5-ramec", "4", 80, 3812, 1320, 920, 92, "e4-c5-nadpis", "4.2"),
    ("e4-t1-frame", "4", 1456, 3812, 2240, 1440, 199, "e4-t1-plan-title", "4.3"),
    ("e4-pohled-dvur-ramec", "4", 3752, 3812, 1785, 840, 149, "e4-pohled-dvur-nadpis", "4.4"),
    ("e4c-ramec", "4", -912, 5364, 1639, 1063, 504, "e4c-a-titul", "4.5"),
    ("d-ramec", "4", 783, 5364, 1283, 1361, 83, "d-title", "4.6"),
    ("e4-pohled-predhradi-ramec", "4", 2122, 5364, 1420, 804, 115, "e4-pohled-predhradi-nadpis", "4.7"),
]
groups = {
    "01": ("Etapa 0–1", (-992, -4488, 232, -2040)),
    "2": ("Etapa 2", (360, -4488, 2028, -3248)),
    "3": ("Etapa 3", (2156, -4488, 7064, 2016)),
    "4": ("Etapa 4", (-992, 3732, 5617, 6805)),
    "m": ("Půdorys", (-992, -1912, 1800, 3604)),
}
merged = {"g-ramec": "c-ramec", "j-ramec": "k-ramec"}
prefix = "e4-skupina-"
added = {f"{prefix}{key}-ramec" for key in groups} | {f"{prefix}m-t"}
assert len(before["elements"]) == len(old) == 7022
assert len(after["elements"]) == len(new) == 7026
assert new.keys() == (old.keys() - merged.keys()) | added
assert list(new) == [i for i in old if i not in merged] + [
    f"{prefix}m-t", *(f"{prefix}{key}-ramec" for key in groups)]
indices = [e["index"] for e in new.values()]
assert indices == sorted(set(indices))
print("7026 prvků, unikátní ID a přísně vzestupné indexy")

source = {row[0]: bounds(old[row[0]]) for row in spec}
owners = defaultdict(list)
for ident, e in old.items():
    hits = [frame for frame, box in source.items() if inset(bounds(e), box) >= -1]
    assert len(hits) <= 1, (ident, hits)
    if hits:
        owners[hits[0]].append(ident)
    elif not ident.startswith(prefix):
        owners["mapa"].append(ident)
        assert e == new[ident], ident
map_box = tuple(round(v, 2) for v in enclosing(bounds(new[i]) for i in owners["mapa"]))
assert len(owners["mapa"]) == 1567 and map_box == (-912, -1832, 1720, 3524), (len(owners["mapa"]), map_box)
print("Mapa s legendou: 1567 prvků beze změny podle ID,", map_box)

panel_boxes = {}
head_boxes = {}
print("| Rám / obsah | Prvků po | Levý horní roh | Rozměr |")
print("|---|---:|---|---|")
for frame, group, x, y, w, h, count, title_id, title in spec:
    ids = owners[frame]
    assert len(ids) == count and title_id in ids and frame in ids, frame
    dx, dy = x-source[frame][0], y-source[frame][1]
    for ident in ids:
        if ident in merged:
            continue
        e = new[ident]
        expected = dict(old[ident], x=round(old[ident]["x"]+dx, 2),
                        y=round(old[ident]["y"]+dy, 2))
        if ident == frame:
            assert bounds(e) == (x, y, x+w, y+h)
            assert absolute_points(e) == [(x, y), (x+w, y), (x+w, y+h), (x, y+h), (x, y)]
            for attr in ("width", "height", "points"):
                expected[attr] = e[attr]
        elif ident == title_id:
            fs = 24 if w else 14.4
            assert e["fontSize"] == fs and e["fontFamily"] == 5
            assert math.isclose(e["width"], len(e["text"])*fs*0.55) and math.isclose(e["height"], fs*1.25)
            assert e["text"] == e["originalText"]
            assert (e["text"].startswith(title + " ") if w else e["text"] == title)
            assert not re.search(r"etap\w*\s+\d", e["text"], re.I)
            for attr in ("text", "originalText", "width", "height", "fontSize", "fontFamily"):
                expected[attr] = e[attr]
        elif ident == "d-staje-title":
            assert e["fontSize"] == 14.4 and e["fontFamily"] == 5
            assert math.isclose(e["width"], len(e["text"])*14.4*0.55) and e["height"] == 18
            for attr in ("width", "height", "fontSize"):
                expected[attr] = e[attr]
        assert e == expected, ident
    if w:
        panel_boxes[frame] = bounds(new[frame])
        assert inset(panel_boxes[frame], groups[group][1]) >= 80, frame
    print(f"| `{frame}` | {count - (not w)} | ({x}, {y}) | {f'{w} × {h}' if w else '— (obsah)'} |")

clearances = {}
for frame in source:
    parent = merged.get(frame, frame)
    box = panel_boxes[parent]
    margins = [(inset(bounds(new[i], rotate=True), box), i)
               for i in owners[frame] if i != frame]
    clearances[frame] = min(margins)
    assert clearances[frame][0] > new[parent]["strokeWidth"]/2, (frame, clearances[frame])
for frame in (*merged, "e4-p2-ramec", "e4-pohled-dvur-ramec", "e4c-ramec", "d-ramec",
              "e4-pohled-predhradi-ramec"):
    margin, ident = clearances[frame]
    print(f"Odstup obsahu od rámu: {frame}: {margin:.2f} ({ident})")

total_panels = sum(len(owners[i]) for i in source) - len(merged)
assert total_panels == 5449 and len(panel_boxes) == 18
print("Náhledy včetně rámů:", total_panels)
for key, (title, box) in groups.items():
    l, t, r, b = box
    frame, head = (new[f"{prefix}{key}-{suffix}"] for suffix in ("ramec", "t"))
    assert bounds(frame) == box
    assert (frame["type"], frame["strokeColor"], frame["strokeWidth"], frame["strokeStyle"],
            frame["roughness"], frame["backgroundColor"], frame["polygon"]) == (
                "line", "#868e96", 2, "solid", 0, "transparent", False)
    assert (head["text"], head["x"], head["y"], head["fontSize"], head["fontFamily"],
            head["strokeColor"], head["height"]) == (title, l+48, t-40, 64, 5, "#1e1e1e", 80)
    pts = [(head["x"]+head["width"]+16, t), (r, t), (r, b), (l, b), (l, t), (head["x"]-16, t)]
    assert all(math.isclose(x, u, abs_tol=0.005) and math.isclose(y, v, abs_tol=0.005)
               for (x, y), (u, v) in zip(absolute_points(frame), pts, strict=True))
    head_boxes[key] = bounds(head)
    print(f"Skupina {key}: ({l}, {t}), {r-l} × {b-t}")
assert inset(map_box, groups["m"][1]) == 80
for a, b in combinations(groups, 2):
    dist = gap(groups[a][1], groups[b][1])
    ha, hb = gap(head_boxes[a], groups[b][1]), gap(head_boxes[b], groups[a][1])
    assert dist >= 128 and min(ha, hb) >= 80
    print(f"Mezery {a}/{b}: rámy {dist:g}; nadpisy k cizímu rámu {ha:g}/{hb:g}")
assert min(gap(a, b) for a, b in combinations(panel_boxes.values(), 2)) == 56
subgroups = [
    enclosing(panel_boxes[i + "-ramec"] for i in ids)
    for ids in (("r", "u", "c"), ("s", "k"), ("q", "w"), ("x", "y"))
]
assert [gap(a, b) for a, b in zip(subgroups, subgroups[1:])] == [112, 112, 112]
assert panel_boxes["e4c-ramec"][1] - panel_boxes["e4-t1-frame"][3] == 112
print("Mezery náhledů: min. 56; Knihovna/Věžička/SZ křídlo/Rychta a mezi řadami etapy 4: 112")
for child, parent in merged.items():
    boxes = [enclosing(bounds(new[i], rotate=True) for i in owners[frame] if i != frame)
             for frame in (child, parent)]
    dist = gap(*boxes)
    assert dist > 0, (child, boxes)
    print(f"Mezera mezi kresbami {child[0]} → {parent[0]}: {dist:.2f}")
assert min(inset(bounds(new[ident], rotate=True), groups["m"][1])
           for ident in owners["mapa"]) > 1
canvas = enclosing(bounds(e) for e in new.values())
assert canvas == (-992, -4528, 7064, 6805)
print("Plátno:", canvas, "8056 × 11333")

# Proti vydané v4 se smějí lišit jen zadané posuny, oba titulky a rám 3.
v4 = {e["id"]: e for e in released["elements"]}
assert list(v4) == list(new)
assert {k: v for k, v in released.items() if k != "elements"} == {
    k: v for k, v in after.items() if k != "elements"
}
shift = {i: dx for frames, dx in ((("s", "k", "j"), 56), (("q", "w", "x", "y"), 112))
         for f in frames for i in owners[f + "-ramec"] if i in new}
allowed = {
    "j-titul": ("text", "originalText"),
    "d-staje-title": ("fontSize", "width", "height"),
    "e4-skupina-3-ramec": ("width", "points"),
}
for ident, e in new.items():
    expected = v4[ident] | {attr: e[attr] for attr in allowed.get(ident, ())}
    if ident in shift:
        expected["x"] = round(expected["x"] + shift[ident], 2)
    assert e == expected, ident
print("Proti vydané v4 souhlasí všechny prvky mimo zadané úpravy.")

# Ořízni viewport plného renderu, aby zůstalo stejné pořadí kresby i styl.
with tempfile.TemporaryDirectory() as tmp:
    svg = Path(tmp) / "vyrez.svg"
    subprocess.run([sys.executable, "-B", repo / "maps/nastroje/render.py", build / "po.excalidraw", svg],
                   check=True, env=dict(os.environ, RS="1.2"))
    whole = svg.read_text()
    x, y, r, _ = head_boxes["3"]
    crops = {"nadpis-3": (x-68, y-20, r+96, y+168)}
    for name, frame, title in (("k-cast-d", "k-ramec", "j-titul"),
                               ("d-detail-staji", "d-ramec", "d-staje-title")):
        l, _, r, b = panel_boxes[frame]
        crops[name] = (l-20, new[title]["y"]-32, r+20, b+20)
    for name, (l, t, r, b) in crops.items():
        w, h = r-l, b-t
        view = f'viewBox="{l} {t} {w} {h}" width="{w*1.2}" height="{h*1.2}"'
        svg.write_text(re.sub(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"', view, whole, count=1))
        subprocess.run(["rsvg-convert", svg, "-o", build / f"vyrez-{name}.png"], check=True)
        print(f"Výřez RS=1.2: {name}, {w:g} × {h:g} j.")
