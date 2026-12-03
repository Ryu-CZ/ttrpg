"""Vypíše audit popisků a ověří novou osu proti zdivu a mřížce 008."""
import io
import json
import math
import os
from contextlib import redirect_stdout
from pathlib import Path
import runpy
import sys

import numpy as np
from shapely.affinity import rotate
from shapely.geometry import LineString, box
from shapely.strtree import STRtree

here = Path(__file__).resolve().parent
root = here.parents[3]


def label_audit(file):
    texts, lines = {}, {}
    for e in json.loads(file.read_text())["elements"]:
        if e.get("isDeleted"):
            continue
        x, y = e["x"], e["y"]
        if e["type"] == "text":
            g = box(x, y, x + e["width"], y + e["height"])
            texts[e["id"]] = rotate(g, math.degrees(e.get("angle", 0)))
        if len(e.get("points", [])) > 1:
            g = LineString([(x + a, y + b) for a, b in e["points"]])
            if not g.is_empty:
                lines[e["id"]] = rotate(g, math.degrees(e.get("angle", 0))).buffer(e["strokeWidth"] / 2)
    tl = list(texts)
    ll = list(lines)
    lt = STRtree(list(lines.values()))
    tt = STRtree(list(texts.values()))
    intersections = set()
    for i, (k, g) in enumerate(texts.items()):
        for j in tt.query(g, predicate="intersects"):
            if j > i and g.intersection(texts[tl[j]]).area > 0:
                intersections.add(("text", k, tl[j]))
        for j in lt.query(g, predicate="intersects"):
            intersections.add(("čára", k, ll[j]))
    return texts, intersections


def drainage():
    os.chdir(root / "maps/nastroje")
    sys.path.insert(0, str(Path.cwd()))
    os.environ["ETAPY"] = "etapa4.py"
    sys.argv = ["draw.py", "../../work/008-teren-sever/build/teren-s.excalidraw", os.devnull]
    with redirect_stdout(io.StringIO()):
        g = runpy.run_path("draw.py", run_name="__main__")
    grid = np.load(root / "work/008-teren-sever/build/mrizka-008.npy")
    m = g["UNIT_M"]

    def z(pt):
        x, y = pt
        u, v = (x + 230) / 2, (y + 460) / 2
        i, j = int(u), int(v)
        r, s = u - i, v - j
        return float((1-s)*((1-r)*grid[j,i]+r*grid[j,i+1]) + s*((1-r)*grid[j+1,i]+r*grid[j+1,i+1])
                     - g["HILL"]["z_ref"])

    r = g["e4_odtok_trasa"]
    wall = g["unary_union"]([g["MAIN"], g["SK_WALL"], *(p for _, p in g["E4_GROUND"])])
    print("Odstup u ohybu a začátku od stěn:", LineString(r[2:5]).distance(wall) * m)
    print("Odstup skluzu od líce koruny:", LineString(r[-3:]).distance(g["CURTAIN_CROWN"]) * m)
    assert LineString(r).distance(wall) * m >= .6
    mid = LineString(r[-2:]).interpolate(.5, normalized=True).coords[0]
    bed = [-.49, -.59, -.66, -.71, -.84, -.91, -.93, -.981, -1.06]
    for name, pts, elevations in (
            ("Krytý", r[:-2], bed),
            ("Skluz", r[-3:-1] + [mid, r[-1]], [bed[-1], -1.91, -2.14, z(r[-1])])):
        grades, depths = [], []
        for a,b,h,j in zip(pts, pts[1:], elevations, elevations[1:]):
            seg = LineString([a,b])
            grades.append((h-j)/(seg.length*m))
            for i in range(101):
                f = i/100
                depths.append(z(seg.interpolate(f, normalized=True).coords[0]) - (h+f*(j-h)))
        print(f"{name}: {LineString(pts).length*m:.3f} m · {min(grades):.3%} až {max(grades):.3%} "
              f"· dno {min(depths):.3f} až {max(depths):.3f} m pod povrchem")
        assert min(grades) >= .0195 and min(depths) >= -1e-8


if __name__ == "__main__":
    plan = {e["id"]: e for e in json.loads((here / "po.excalidraw").read_text())["elements"]}
    text = {key: e["text"] for key, e in plan.items() if e["type"] == "text"}
    assert not any(word in t.casefold() for t in text.values()
                   for word in ("ramon", "zakázaný archiv", "zapovězený archiv", "lichova"))
    assert {key for key, t in text.items() if "(předpoklad)" in t} == {"e4-sachta-t", "e4-kuch-schody-t"}
    assert all(key not in plan for key in ("e3-odtok-osa", "e3-odtok-hrot"))

    def levels(id_, zero):
        e = plan[id_]
        return sorted((zero - (e["y"] + dy) / 4) * .12 for _, dy in e["points"])

    court = "e4-pohled-dvur-"
    c = levels("e4-c5-pult", 1890)
    d = levels("d-strecha", 1844)
    profile = levels(court+"strecha", 2658)
    for h in (c[0], c[-1], d[-2]):
        assert min(abs(h - p) for p in profile) <= .05
    t1 = levels("e4-t1-sec-strecha", 2330)
    stan = levels(court+"t1-stan", 2658)
    assert max(abs(t1[0]-stan[0]), abs(t1[-1]-stan[-1])) <= .05
    print(f"Kontrola výšek C–C, D–D, T1 (±0,05 m) a {len(text)} veřejných popisků: OK.")
    texts, after = label_audit(here / "po.excalidraw")
    _, before = label_audit(here / "pred.excalidraw")
    print(f"Překryvy před {len(before)}, po {len(after)}, nové {len(after-before)}.")
    for kind, a, b in sorted(after):
        x, y, *_ = texts[a].bounds
        print(f"{'NOVÝ' if (kind,a,b) not in before else 'zděděný'} {kind}: {a} × {b} ({x/4:.2f}; {y/4:.2f})")
    drainage()
