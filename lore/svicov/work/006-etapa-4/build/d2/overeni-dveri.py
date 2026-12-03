"""Kontrola podesty +7 za dveřmi T1 z c1; spouštět z kořene projektu."""
import os
from pathlib import Path
import runpy
import sys
import tempfile

from shapely.geometry import LineString, Point

root = Path(__file__).resolve().parents[4]
os.chdir(root / "maps/nastroje")
sys.path.insert(0, ".")
os.environ.update(ETAPY="etapa4.py", E4_MODULES="jadro,predhradi,jadro_patro,predhradi_patro")
with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent) as tmp:
    sys.argv = ["draw.py", "../../work/007-hradby-teren/build/teren-c.excalidraw", f"{tmp}/v4.excalidraw"]
    g = runpy.run_path("draw.py", run_name="__main__")

crown = g["CURTAIN_CROWN"]
tri = g["_p2build"]()["tri"]
along, unit, m = g["_along"], g["_unit"], g["UNIT_M"]
for label, a, b in (
    ("sever", (199.5, -281.5), (232.5, -243.2)),
    ("jih", (231.1, -242.0), (217.6, -231.2)),
):
    u = unit(a, b)
    c = along(a, u, 9.0)
    n = (u[1], -u[0])
    if Point(along(c, n, 2)).distance(tri) < Point(along(c, n, -2)).distance(tri):
        n = (-n[0], -n[1])
    print(f"{label}: osa ({c[0]:.3f}, {c[1]:.3f}) j., normála ven {n}")
    for w in (-g["P2_DOOR"] / 2, 0, g["P2_DOOR"] / 2):
        v = along(c, u, w)
        ray = LineString([along(v, n, -1), along(v, n, 25)])
        wall = ray.intersection(crown)
        # distance from the outward end of the ray to the outermost crown
        end = Point(along(v, n, 25))
        face = 25 - wall.distance(end)
        leeway = [crown.covers(Point(along(v, n, face + step / m))) for step in (0.3, 0.8)]
        print(f"  offset {w:+.2f} j.: koruna {wall.length * m:.3f} m;"
              f" za vnějším lícem +0,3 / +0,8 m ještě na koruně? {leeway}")
