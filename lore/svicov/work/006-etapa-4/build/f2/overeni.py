"""Kontrola geometrie, terénu a kolizí briefu f2. Spouštět z kořene projektu."""
from contextlib import redirect_stdout
from itertools import combinations
from pathlib import Path
import io
import json
import math
import os
import runpy
import sys

import numpy as np
from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union

root = Path.cwd()
here = Path(__file__).resolve().parent
os.chdir(root / "maps/nastroje")
sys.path.insert(0, str(Path.cwd()))
os.environ["ETAPY"] = "etapa4.py"
sys.argv = ["draw.py", "../../work/008-teren-sever/build/teren-s.excalidraw", str(here / "po.excalidraw")]
with redirect_stdout(io.StringIO()):
    g = runpy.run_path("draw.py", run_name="__main__")
    p2 = g["_p2build"]()

m = g["UNIT_M"]
a = g["_along"]
area = lambda geom: geom.area * m**2
room = p2["room_s"]
r = 1.25 / m
# Obrys S1 z dd7a0ca: etapa4_jadro.py a ořez room_s z etapa4_jadro_patro.py.
old_s1 = g["circle"](g["_cross"](a(g["K3_NW"], g["GN"], -r), g["GD"],
                               a(g["K3_NW"], g["SN"], -r), g["SU"]), r, 180)
shaft = g["E4_SACHTA_IN"]
print("Stará, hrubá a nová plocha knih, překryv S1 s patrem a přízemím:",
      *(f"{area(q):.5f}" for q in (room.difference(old_s1), room, room.difference(shaft),
                                   room.intersection(old_s1), g["SK_IN"].intersection(old_s1))))
assert math.isclose(area(room.intersection(old_s1)), .316835, abs_tol=1e-6)
assert g["SK_IN"].intersection(old_s1).area == 0

grid = np.load(root / "work/007-hradby-teren/build/mrizka-b-po.npy")
nx, ny, nd, rows = g["HILL"]["north_ground"]
def z(pt):
    x, y = pt
    assert y > ny + nd * (len(rows) - 1)
    u, v = (x + 230) / 2, (y + 460) / 2
    i, j = int(u), int(v)
    r, s = u - i, v - j
    return (1-s)*((1-r)*grid[j,i]+r*grid[j,i+1])+s*((1-r)*grid[j+1,i]+r*grid[j+1,i+1])-g["HILL"]["z_ref"]

p = g["e4_sachta_prah"]
profile = [z(a(p, g["SN"], -d/m)) for d in (.01, .25, .5, 1, 2)]
print("Terén od prahu ven (0,01 / 0,25 / 0,5 / 1 / 2 m):", *(f"{v:.4f}" for v in profile))
outlet_mark = a(g["OUTLET"], g["_fall"], 3.0)
print(f"Terén u OUTLET {z(g['OUTLET']):.4f} m; vzdálenost od prahu k OUTLET / středu značky: "
      f"{Point(p).distance(Point(g['OUTLET']))*m:.3f} / {Point(p).distance(Point(outlet_mark))*m:.3f} m")
A, B = g["e4_zlab_a"], g["e4_zlab_b"]
channel = LineString([A, B])
dist = channel.length * m
zb = z(B)
za = -.31
samples = [z(channel.interpolate(i / 20, normalized=True).coords[0]) for i in range(21)]
print(f"Žlábek: {A} → {B}, délka {dist:.3f} m, terén {z(A):.4f} → {zb:.4f} m, "
      f"navržené dno {za:.3f} → {zb:.3f} m ({(za-zb)/dist:.1%})")
assert profile == sorted(profile) and za > zb and all(
    h + 1e-9 >= za + (zb-za) * i/20 for i, h in enumerate(samples))
assert abs(profile[0] - g["E4_SACHTA_PRAH_Z"]) < .00005
rise = (3.8 - g["E4_SACHTA_PRAH_Z"]) / g["E4_SACHTA_STUPNE"]
store = g["SK_IN"].difference(unary_union([geom for _, geom in g["E4_GROUND"]]))
print(f"Podchod Š1 {12*rise-.20:.3f} m, dveře {g['e4_sachta_dvere']*m:.2f} m, "
      f"šachta {area(shaft):.5f} m², sklad {area(store.difference(g['E4_SACHTA_OUT'])):.5f} m²")
print(f"Kuchyňský otvor {g['E4_KUCH_OTVOR']*m:.2f} × {g['E4_KUCH_SIRKA']*m:.2f} m, "
      f"podchod {3.45 - (3.8 - 1.4*math.tan(math.radians(60))):.3f} m")

def scene(path):
    es = [e for e in json.loads(path.read_text())["elements"] if not e.get("isDeleted")]
    assert len({e["id"] for e in es}) == len(es)
    return {e["id"]: {k:v for k,v in e.items() if k != "index"} for e in es}

before, after = scene(here.parent / "f/po.excalidraw"), scene(here / "po.excalidraw")
print("ID odebrané, přidané, změněné:", sorted(before.keys()-after.keys()),
      sorted(after.keys()-before.keys()), sorted(k for k in before.keys() & after.keys() if before[k]!=after[k]))
assert all(after[k] == v for k,v in before.items() if k.startswith(
    ("e4-sachta-dvere", "e4-p2-sachta-", "e4-p2-schody-otvor", "e4-p2-schody-poklop")) and k != "e4-p2-schody-poklop-t")

def bounds(e):
    x,y = e["x"],e["y"]
    return box(x,y,x+e["width"],y+e["height"])

texts = {k:bounds(e) for k,e in after.items() if e["type"]=="text"}
lines = {k:LineString([(e["x"]+x,e["y"]+y) for x,y in e["points"]]).buffer(e["strokeWidth"]/2)
         for k,e in after.items() if len(e.get("points",[]))>1}
overlaps = [(k,l) for (k,b),(l,c) in combinations(texts.items(),2) if b.intersection(c).area>0]
print("Překryvy textů:", overlaps)
assert not overlaps
for k in ("e4-p2-t-sachta", "e4-p2-schody-poklop-t", "e4-p2-t-sklad", "e4-p2-t-chodba", "e4-p2-t-lozn",
          "e4-sachta-zlab-t", "e4-sachta-t"):
    hits = [l for l,c in lines.items() if texts[k].intersects(c)]
    print(k, "× čáry:", hits)
    assert not hits
for k,c in lines.items():
    if k.startswith("e4-sachta-zlab-"):
        assert not any(b.intersects(c) for b in texts.values()), k
