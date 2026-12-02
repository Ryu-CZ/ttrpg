"""Diagnostika Z0: tloušťky po normálách K1 a kontrolní bod u G1; nic nezapisuje."""
import csv
import json
import sys
from pathlib import Path

from shapely.geometry import LineString, Point, Polygon

HERE = Path(__file__).resolve().parent
TASK = HERE.parents[1]
sys.path.insert(0, str(TASK / "mereni"))
from mer import plus, unit, walls

doc = json.loads((TASK.parents[1] / "maps/svicov-plan-v1-jadro.excalidraw").read_text())
lines = {e["id"]: LineString([((e["x"] + x) / 4, (e["y"] + y) / 4) for x, y in e["points"]])
         for e in doc["elements"] if len(e.get("points", ())) >= 2}
core = Polygon(lines["zdivo-lic-2-0"], [lines["zdivo-lic-2-1"]])
with (HERE / "stanice.csv").open() as f:
    rows = list(csv.DictReader(f))

M = 0.12
BAND = 8.3 * M  # ROAD_BAND[0] z kopec.py, nikoliv kóta kreslené cesty
for name, _, a, b in walls()[0]:
    if not name.startswith("K"):
        continue
    dx, dy = unit(a, b)
    n = (-dy, dx)
    widths = []
    for row in rows:
        if row["usek"] != name:
            continue
        p = float(row["x_j"]), float(row["y_j"])
        ray = LineString([plus(p, n, 0.02), plus(p, n, -25)])
        pieces = core.intersection(ray)
        for seg in getattr(pieces, "geoms", (pieces,)):
            if seg.geom_type != "LineString" or seg.distance(Point(p)) > 0.005:
                continue
            inner = list(seg.coords)[-1]
            w = ((p[0] - inner[0]) * n[0] + (p[1] - inner[1]) * n[1]) * M
            widths.append(w)
            if name == "K13" and row["st_m"] == "3.471":
                for target in (1.8, 1.9):
                    q = Point(plus(p, n, (target - w) / M))
                    axis = q.distance(lines["e-cesta"]) * M
                    print(f"K13 st. {row['st_m']} m, tl. {target:.2f} m: bod ({q.x:.3f}; {q.y:.3f}) j,"
                          f" k ose {axis:.3f} m, k plnému pásu {axis - BAND:.3f} m")
            break
    print(name, f"{min(widths):.3f} až {max(widths):.3f} m", f"({len(widths)} stanic)")
