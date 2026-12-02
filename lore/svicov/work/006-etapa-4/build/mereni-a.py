"""V3/v4: měření na geometrii přímo při běhu draw.py, bez zápisu do maps/."""
import argparse
from contextlib import redirect_stdout
import hashlib
import io
import math
import os
from pathlib import Path
import runpy
import sys
import tempfile

from shapely.geometry import LineString, Point
from shapely.ops import unary_union

here = Path(__file__).resolve().parent
root = here.parents[2]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--teren", type=Path, default=root / "work/007-hradby-teren/build/teren-c.excalidraw")
parser.add_argument("--v3", action="store_true", help="pouze výchozí měření K1a")
args = parser.parse_args()
terrain = args.teren.resolve()
os.chdir(root / "maps/nastroje")
sys.path.insert(0, str(Path.cwd()))


def plan(phase, version):
    os.environ["ETAPY"] = phase
    with tempfile.TemporaryDirectory(dir=here, prefix=".mereni.") as tmp:
        path = Path(tmp) / "plan.excalidraw"
        sys.argv = ["draw.py", str(terrain), str(path)]
        with redirect_stdout(io.StringIO()):
            env = runpy.run_path("draw.py", run_name="__main__")
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
    print(f"{version}: SHA-256 {actual}")
    if version == "v3":
        expected = next(row.split()[0] for row in (here / "otisky-a.txt").read_text().splitlines()
                        if row.endswith("maps/svicov-plan-v3-etapa3.excalidraw"))
        assert actual == expected, "měří se jiná v3"
    return env


v3 = plan("etapa3.py", "v3")
m = v3["UNIT_M"]
unit, along = v3["_unit"], v3["_along"]
crown, foot = v3["CURTAIN_CROWN"], v3["MAIN"]


def transect(name, a, b, q):
    """Kolmý profil. Uvedená referenční orientace má exteriér napravo."""
    dx, dy = unit(a, b)
    n = (-dy, dx)
    line = LineString([along(q, n, -16), along(q, n, 23)])

    def extent(wall):
        cut = wall.intersection(line)
        segment = min((p for p in getattr(cut, "geoms", (cut,)) if p.geom_type == "LineString"),
                      key=lambda p: p.distance(Point(q)))
        xy = sorted(segment.coords, key=lambda p: line.project(Point(p)))
        return xy[0], xy[-1]

    inner, outer = extent(crown)
    base_inner, base_outer = extent(foot)
    print(f"{name}: q={q}; líc dovnitř {fmt(inner)}; líc koruny ven {fmt(outer)}; "
          f"líc paty ven {fmt(base_outer)}; šířka koruny/paty "
          f"{math.dist(inner, outer)*m:.3f}/{math.dist(base_inner, base_outer)*m:.3f} m")
    assert math.dist(inner, base_inner) < 1e-6


def fmt(xy):
    return f"({xy[0]:.2f}; {xy[1]:.2f}) j."


print(f"Výšková analogie B–B: H_WALL={v3['H_WALL']:+.1f} m (koruna/ochoz), "
      f"H_WALL + 1,0={v3['H_WALL']+1:+.1f} m (cimbuří); Z_REF={v3['HILL']['z_ref']:.4f}")
for item in (
    ("severní K05", (199.39, -293.82), (41.91, -316.93), (150, -301)),
    ("východní K12 za kuchyní", (140.29, -62.64), (182.92, -194.86), (166, -142)),
    ("východní ve skladu / jižní pokračování G2", (178, -197), (176.5, -226), (177, -214)),
    ("SV K04", (242.13, -244.72), (199.39, -293.82), (221, -269)),
    ("G1 / jižní ostění, K13", (182.92, -194.86), (208.94, -215.25), (197, -206)),
    ("G1 / severní ostění, K01", (223.54, -226.82), (241.63, -241.10), (233, -234)),
):
    transect(*item)

for x in (125, 150, 170):
    cut = foot.intersection(LineString([(x, -320), (x, -270)]))
    y_wall = cut.bounds[3]
    lone_cut = crown.intersection(LineString([(x, -240), (x, -220)]))
    y_lone = lone_cut.bounds[1]
    width = (y_lone - y_wall) * m
    print(f"vjezd x={x} j.: líce y={y_wall:.3f}/{y_lone:.3f} j.; šířka {width:.3f} m")
    assert 7.35 - .2 <= width <= 7.47 + .2
store = v3["SK_IN"]
area = store.area * m**2
print(f"sklad v3: {area:.3f} m²")
assert abs(area - 43.5) <= 2

if not args.v3:
    v4 = plan("etapa4.py", "v4")
    road = LineString(v3["ROAD_PTS"]).buffer(1 / m, quad_segs=64)
    for (x, y), pier in zip(v4["E4_PIER_CENTRES"], v4["E4_PIERS"]):
        gap = pier.distance(road) * m
        print(f"pilíř ({x}; {y:.3f}) j.: vůle k okraji 2m cesty {gap:.3f} m")
        assert gap >= .5
    new = unary_union([geom for _, geom in v4["E4_GROUND"]])
    for key in ("_c1", "_c2"):
        overlap = new.intersection(v3[key]).area * m**2
        print(f"{key}: průnik {overlap:.9f} m²")
        assert overlap < 1e-8
    for name, geom in v4["E4_GROUND"]:
        print(f"{name}: {geom.area*m**2:.3f} m²; rozsah {tuple(round(x, 2) for x in geom.bounds)} j.; "
              f"částí {len(getattr(geom, 'geoms', (geom,)))}")
    print(f"sklad v4: {store.difference(new).area*m**2:.3f} m²")
    existing = unary_union([v3["MAIN"], *(geom for _, geom, _ in v3["NEW_BODIES"])])
    overlap = new.intersection(existing).area * m**2
    print(f"průnik se starším zdivem: {overlap:.9f} m²")
    # Konzervativní vnitřní strana: osy K05, východní zdi skladu/G2
    # a K12. Masky vedou ještě uvnitř koruny, před vnějším lícem i patou.
    def keep(geom, a, b, side):
        dx, dy = unit(a, b)
        mask = [(85, -330), (260, -330), (260, -148), (85, -148)]
        return geom.intersection(v3["Polygon"](v3["clip_half"](mask, a, (-dy*side, dx*side))))

    inside = keep(new, (42, -313), (199, -290), 1)
    inside = keep(inside, (183, -197), (139, -61), 1)
    upper = inside.intersection(v3["rect"](85, -330, 260, -228))
    lower = inside.intersection(v3["rect"](85, -228, 260, -148))
    inside = keep(upper, (199, -289), (177, -228), 1).union(
        keep(lower, (177, -228), (178, -197), 1))
    exterior_overlap = new.difference(inside).area * m**2
    print(f"mimo vnitřek jádra a hradbu: {exterior_overlap:.9f} m²")
    assert exterior_overlap < 1e-8
    if "E4_EAST" in v4:
        assert abs(store.difference(new).area*m**2 - 37.6) <= 2
