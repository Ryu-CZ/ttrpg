"""Kontrola K2a/K2b přímo na geometrii generátoru a mřížce 007."""
from contextlib import redirect_stdout
import io
import math
import os
from pathlib import Path
import runpy
import sys

import numpy as np
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

here = Path(__file__).resolve().parent
root = here.parents[3]
data = root / "work/007-hradby-teren/build"
os.chdir(root / "maps/nastroje")
sys.path.insert(0, str(Path.cwd()))
os.environ.update(ETAPY="etapa4.py", E4_MODULES="predhradi")
sys.argv = ["draw.py", str(data / "teren-c.excalidraw"), str(here / "probe.excalidraw")]
with redirect_stdout(io.StringIO()):
    g = runpy.run_path("draw.py", run_name="__main__")

m = g["UNIT_M"]
box = g["e4b_box"]
guard, reading = g["E4B_GUARD_XY"], g["E4B_READ_XY"]
road = LineString(g["ROAD"]).buffer(1.25 / m)
existing = unary_union([g[k] for k in ("STAB", "RET", "MAIN", "ENTR", "GATEB")])
wall = existing.union(g["E4B_WEST"]).union(g["E4B_FIRE"])
chimney = g["E4B_GUARD_CHIM"]
new = {k: g["E4B_" + k] for k in (
    "WEST", "FIRE", "DOOR_SWINGS", "READ_STAIR", "READ_LANDING", "HEARTH",
    "GUARD_STAIR", "GUARD_LANDING", "READ_CHIM", "GUARD_CHIM",
)}


def area(z):
    return z.area * m**2


# Zachované východní zdivo: bezpečnější hranice už na ose východní stěny.
# Na jihu záměrně ponechána výjimka pro stávající východní pilíř.
sx = lambda y: 296.5 + (265 - 296.5) * (y + 70) / 160
envelope = Polygon([(180, -81), (sx(-81), -81), (sx(76), 76), (180, 76)])
for k, z in new.items():
    overlaps = [area(z.intersection(r)) for r in (g["_c1"], g["_c2"], g["_gcut"], road)]
    beyond = area(z.difference(envelope))
    print(f"{k}: G1 G2 vnější brána cesta {overlaps}; mimo obálku {beyond:.8f} m²; "
          f"vůle od cesty {z.distance(road)*m:.3f} m")
    assert max(overlaps + [beyond]) < 1e-8

for k in ("READ_STAIR", "READ_LANDING", "GUARD_STAIR"):
    collision = area(new[k].intersection(wall.union(new["READ_CHIM"]).union(chimney)))
    print(f"{k}: kolize {collision:.8f} m²")
    assert collision < 1e-8
landing = new["GUARD_LANDING"]
pier = g["GATEB"]
assert area(landing.intersection(wall.difference(pier).union(chimney))) < 1e-8
landing_exit = LineString([guard(g["E4B_GUARD_UP"], t) for t in (.39, 1.29)])
print(f"Horní podesta strážce: v půdorysu nad pilířem {area(landing.intersection(pier)):.3f} m²; "
      f"konec nad pilířem v délce {landing_exit.intersection(pier).length*m:.3f} m.")
assert landing_exit.difference(pier).length < 1e-8

assert area(chimney.difference(pier)) < 1e-8
flue_wall = g["E4B_GUARD_FLUE"].distance(chimney.boundary) * m
pier_margin = chimney.distance(g["_gcut"]) * m
assert flue_wall >= .3 - 1e-8 and pier_margin >= .5
print(f"Pilíř: zdivo komína {flue_wall:.3f} m; zbytek k průjezdu {pier_margin:.3f} m; "
      f"nejmenší zbytek k obvodu pilíře {chimney.distance(pier.boundary)*m:.3f} m.")
opened = [box(guard, *g[k], -.39, .39) for k in ("E4B_GUARD_DOOR", "E4B_STABLE_DOOR")]
rooms = unary_union([wall, *opened, box(reading, -2.2, .35, -.28, .39)])
holes = [Polygon(ring) for p in getattr(rooms, "geoms", (rooms,)) for ring in p.interiors]
stables = next(h for h in holes if h.contains(Point(247, 40)))
library = next(h for h in holes if h.contains(Point(268, -54)))
print(f"Čítárna {area(library):.3f} m²; stáje {area(stables):.3f} m² bez odečtů za schody.")

# Model 007b odpovídá terénu c: viz kontrola np.testing.assert_array_equal v teren-c.py.
grid = np.load(data / "mrizka-b-po.npy")


def ground(x, y):
    x, y = (x + 230) / 2, (y + 460) / 2
    i, j = int(x), int(y)
    r, s = x-i, y-j
    return (1-s) * ((1-r)*grid[j, i] + r*grid[j, i+1]) + s * (
        (1-r)*grid[j+1, i] + r*grid[j+1, i+1]) - g["HILL"]["z_ref"]


def stair_clearance(s, t):
    start, end = g["E4B_GUARD_START"], g["E4B_GUARD_HEAD"]
    going = (end - start) / (g["E4B_GUARD_STEPS"] - 1)
    rises = min(math.floor((s - start) / going + 1e-9) + 1, g["E4B_GUARD_STEPS"])
    # Konzervativně pod předchozím stupněm, ne těsně pod hranou nášlapu.
    underside = g["E4B_GUARD_Z"] + (rises - 1) * g["E4B_RISE"] - g["E4B_STRINGER"]
    return underside - ground(*guard(s, t))


s0, s1 = g["E4B_STABLE_DOOR"]
min_clear = min(stair_clearance(s, t)
                for s in np.linspace(s0, s1, 150) for t in np.linspace(.39, 1.29, 20))
assert min_clear >= 2.4
print(f"Stájové dveře: nejmenší výška pod schody a horní podestou {min_clear:.3f} m "
      f"(mřížka 150 × 20).")
accessible_from = next(s for s in np.linspace(g["E4B_GUARD_START"], s0, 1000)
                       if min(stair_clearance(s, t) for t in (.39, 1.29)) >= 2.4)
usable = stables.difference(box(guard, g["E4B_GUARD_DOOR"][0], accessible_from, .39, 1.29))
print(f"Stáje po odečtu nástupu a nízké části schodů {area(usable):.3f} m².")
assert 40 <= area(usable) <= 50 and 25 <= area(library) <= 35
