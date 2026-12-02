"""Kontrola K1d na téže geometrii, ze které draw.py vytvoří půdorys."""
import contextlib
import io
import json
import math
import os
from pathlib import Path
import runpy
import sys

from shapely.geometry import LineString, Point
from shapely.ops import unary_union

here = Path(__file__).resolve().parent
root = here.parents[3]
os.chdir(root / "maps/nastroje")
sys.path.insert(0, os.getcwd())
os.environ.update(ETAPY="etapa4.py", E4_MODULES="jadro")
path = here / "v4-jadro-kontrola.excalidraw"
sys.argv = ["draw.py", str(root / "work/007-hradby-teren/build/teren-c.excalidraw"), str(path)]
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path("draw.py", run_name="__main__")

m = g["UNIT_M"]
xy = g["E4_S1_C"]
c, r = Point(xy), g["E4_S1_R"]
for face, normal in (("_k3face", "GN"), ("_sface", "SN")):
    dist = c.distance(g[face])
    assert abs(dist - r) * m < 1e-8
    touch = g["_along"](xy, g[normal], r)
    assert g[face].distance(Point(touch)) * m < 1e-8
    print(f"Tečna {face}: {touch[0]:.4f}; {touch[1]:.4f} j. (od středu {dist*m:.3f} m)")
lines = {name: LineString(pts) for name, pts, *_ in g["EXTRA_LINES"]}
crank = (c.distance(lines["e1-rumpal-klika"]) - r) * m
rim = (c.distance(Point(g["WELL_C"])) - r - g["WR_O"]) * m
drawn_rim = g["E4_S1_OUTLINE"].distance(g["WELL"]) * m
assert crank >= 1.6 and rim >= 1.4 and drawn_rim >= 1.4
print(f"Věžička: střed {xy[0]:.4f}; {xy[1]:.4f} j.; klika {crank:.3f} m; "
      f"obruba {rim:.3f} m; kreslená obruba {drawn_rim:.3f} m; "
      f"obrys {g['E4_S1_OUTLINE'].area*m*m:.3f} m²")

stair = g["E4_KUCH_SCHODY"]
assert stair.difference(g["KIT3_IN"]).area * m*m < 1e-8
for door in ("K3_DOOR", "KIT_DOOR_Y"):
    d = stair.distance(g[door]) * m
    assert d > 0
    print(f"Schody – {door}: {d:.3f} m, překryv 0 m²")
old = unary_union([geom for _, geom, _ in g["NEW_BODIES"]])
assert g["E4_S1_WALL"].intersection(old).area*m*m < 1e-8
going = g["E4_KUCH_NASLAP"] * m
run = g["E4_KUCH_RAMENO"] * m
slope = math.degrees(math.atan2(g["E4_KUCH_PREVYSENI"]/g["E4_KUCH_STUPNE"], going))
print(f"Schody: nášlap {going:.4f} m; rameno {run:.4f} m; sklon {slope:.2f}°; "
      f"rameno {run*g['E4_KUCH_SIRKA']*m:.3f} m²; s podestou {stair.area*m*m:.3f} m²")

outlet = g["E4_SVOD_ZNACKA"]
entry = g["E4_S1_ENTRY"].intersection(g["E4_S1_OUTLINE"])
leaf = unary_union([lines["e4-s1-dvere-oblouk"], lines["e4-s1-dvere-kridlo"]])
assert outlet.distance(entry) > 0 and outlet.distance(leaf) > 0
assert outlet.distance(g["E4_S1_OUTLINE"]) > 0
assert outlet.intersection(old).is_empty
print(f"Svod: {g['E4_SVOD']}; přesun {Point(g['E4_SVOD']).distance(Point(g['OUTLET']))*m:.3f} m; "
      f"od obrysu {outlet.distance(g['E4_S1_OUTLINE'])*m:.3f} m; od otvoru {outlet.distance(entry)*m:.3f} m; "
      f"od křídla/oblouku {outlet.distance(leaf)*m:.3f} m")
new = unary_union([g["E4_S1_OUTLINE"], stair, outlet, leaf, lines["e4-svod-odkaz"]])
for gate in ("_c1", "_c2"):
    assert new.disjoint(g[gate])
    print(f"{gate}: překryv 0 m²")
# Vše leží dokonce v přísnější obálce: úsek nádvoří/kuchyně západně od
# vnitřního líce východní hradby (GW_A–GW_B) a jižně/severně od hran K05/K12.
inside = g["Polygon"]([(60, -215), (g["gw_x"](-215), -215), (g["gw_x"](-125), -125), (60, -125)])
assert inside.covers(new)
print("Za vnějším lícem: 0 m² (obálka uvnitř jádra)")
els = json.loads(path.read_text())["elements"]
for old_id in ("e3-odtok-osa", "e3-odtok-hrot", "e3-odtok-vyusteni", "e3-odtok-t"):
    assert not any(e["id"] == old_id for e in els)
assert len({e["id"] for e in els}) == len(els)
indexes = [e["index"] for e in els]
assert indexes == sorted(set(indexes)) and not any(i.endswith("0") for i in indexes)
assert not any("Přijímn" in e.get("text", "") for e in els)
print(f"Excalidraw: {len(els)} jedinečných ID a seřazených indexů, starý svod odstraněn.")
