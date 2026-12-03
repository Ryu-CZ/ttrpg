"""Kontrola briefu f na zdrojové geometrii a exportovaných prvcích."""
from contextlib import redirect_stdout
import io
import json
import math
import os
from pathlib import Path
import runpy
import sys
import tempfile

import numpy as np
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

here = Path(__file__).resolve().parent
root = here.parents[3]
terrain = root / "work/008-teren-sever/build/teren-s.excalidraw"
os.chdir(root / "maps/nastroje")
sys.path.insert(0, str(Path.cwd()))

with tempfile.TemporaryDirectory(dir=here) as tmp, redirect_stdout(io.StringIO()):
    os.environ.update(ETAPY="etapa4.py", E4_MODULES="jadro,jadro_patro")
    sys.argv = ["draw.py", str(terrain), str(Path(tmp) / "plan.excalidraw")]
    g = runpy.run_path("draw.py", run_name="__main__")
    p2 = g["_p2build"]()

m = g["UNIT_M"]
s_in, s_out = g["E4_SACHTA_IN"], g["E4_SACHTA_OUT"]
print("Roh, rozměry (j./m):", g["e4_sachta_roh"],
      [round(math.dist(a, b) * m, 4) for a, b in zip(s_in.exterior.coords, list(s_in.exterior.coords)[1:])])
openings = [g["SK_DOOR"].intersection(g["SK_WALL"]), g["K3_DOOR"].intersection(g["KIT3_OUT"])]
print("Vůle ke skutečným otvorům ve zdivu (m):", [round(s_out.distance(o) * m, 4) for o in openings])
assert all(s_out.distance(o) * m >= .25 for o in openings)
for k in ("MAIN", "_c1", "_c2", "E4_KUCH_SCHODY"):
    intersection = s_out.intersection(g[k]).area * m*m
    print(f"Průnik s {k}: {intersection:.9f} m²")
    assert intersection < 1e-8
assert s_out.difference(g["SK_IN"].buffer(1e-8)).area < 1e-8

lines = {k: LineString(pts) for k, pts, *_ in g["EXTRA_LINES"] if len(pts) > 1}
arc = lines["e4-sachta-dvere-oblouk"]
leaf = lines["e4-sachta-dvere-kridlo"]
sector = Polygon([leaf.coords[0], *arc.coords])
well = Point(g["WELL_C"]).buffer(g["WR_O"], quad_segs=128)
print("Dveře, vůle ke klice a obrubě (m):", leaf.length * m,
      sector.distance(lines["e1-rumpal-klika"]) * m, sector.distance(well) * m)
assert math.isclose(leaf.length * m, .8)
assert sector.distance(lines["e1-rumpal-klika"]) * m >= 1.6
assert sector.distance(well) * m >= 1.4
for k in sorted(lines):
    if k.startswith("e3-odtok-"):
        assert not sector.intersects(lines[k]), k

x,y = g["_along"](g["e4_sachta_prah"], g["SN"], -.01 / m)
north_x, north_y, nd, rows = g["HILL"]["north_ground"]
assert y > north_y + nd * (len(rows) - 1)
grid = np.load(root / "work/007-hradby-teren/build/mrizka-b-po.npy")
u,v = (x+230)/2, (y+460)/2
i,j = int(u), int(v)
r,s = u-i, v-j
z = (1-s)*((1-r)*grid[j,i]+r*grid[j,i+1])+s*((1-r)*grid[j+1,i]+r*grid[j+1,i+1])-g["HILL"]["z_ref"]
n = g["E4_SACHTA_STUPNE"]
rise = (3.8-z)/n
print("Odečet prahu (j./m od Z_REF), výšky, podchod nad stupněm při tl. 0,20 m:", (x,y), z, n, rise, 12*rise-.20)
assert abs(z-g["E4_SACHTA_PRAH_Z"]) < .00005 and rise <= .20 and 12*rise-.20 >= 2.0
store = g["SK_IN"].difference(unary_union([geom for _, geom in g["E4_GROUND"]]))
print("Sklad, zábor, sklad po / otvor knih, mimo původní podlahu (m²):",
      *(round(geom.area*m*m, 5) for geom in [store, store.intersection(s_out), store.difference(s_out),
                                               s_in, s_in.difference(p2["room_s"])]))
print("Hrany části mimo podlahu (j.):", s_in.difference(p2["room_s"]).simplify(0.01).wkt)

def scene(name, unique=True):
    elements = json.loads((here / f"{name}.excalidraw").read_text())["elements"]
    d = {e["id"]: e for e in elements}
    if unique:
        assert len(d) == len(elements), name
    return d

prev, post = scene("pred"), scene("po")
scene("jadro")
scene("jadro-patro")
v3 = json.loads((root / "maps/svicov-plan-v3-etapa3.excalidraw").read_text())
for e in v3["elements"]:
    if e["id"] in {"e3-odtok-osa", "e3-odtok-hrot", "e3-odtok-vyusteni", "e3-odtok-t"}:
        assert {k:v for k,v in post[e["id"]].items() if k != "index"} == {k:v for k,v in e.items() if k != "index"}
t = post["e3-odtok-t"]
assert not sector.intersects(box(t["x"]/4, t["y"]/4, (t["x"]+t["width"])/4, (t["y"]+t["height"])/4))

removed = sorted(prev.keys() - post.keys())
added = sorted(post.keys() - prev.keys())
changed = sorted(k for k in prev.keys() & post.keys() if
                 {p:v for p,v in prev[k].items() if p != "index"} !=
                 {p:v for p,v in post[k].items() if p != "index"})
print(f"Prvky před/po: {len(prev)}/{len(post)}")
for title, keys in [("Odebráno", removed), ("Přidáno", added), ("Změněno (bez indexů)", changed)]:
    print(title, len(keys), *keys, sep="\n")
