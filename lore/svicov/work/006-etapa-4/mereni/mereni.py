"""Měření v3 v souřadnicích náčrtu. Spouštět z maps/nastroje."""
import hashlib
import math
import os
from pathlib import Path
import runpy
import sys

from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union

here = Path(__file__).resolve().parent
os.environ["ETAPY"] = "etapa3.py"
terrain = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else here / "teren.excalidraw"
only = sys.argv[2] if len(sys.argv) > 2 else None
out = here / "v3.excalidraw"
sys.argv = ["draw.py", str(terrain), str(out)]
g = runpy.run_path("draw.py", run_name="__main__")
for f in (terrain, out, Path("../svicov-plan-v3-etapa3.excalidraw")):
    print(f.name, hashlib.sha256(f.read_bytes()).hexdigest())

m = g["UNIT_M"]
add, sub, mul, dot = (g[k] for k in ("add", "sub", "mul", "dot"))
unit, cross, left = (g[k] for k in ("_unit", "_cross", "lnorm"))
main, nw = g["MAIN"], g["K3_NW"]
wall_a, wall_b = (117, -233), (175, -226)
direction = unit(wall_a, wall_b)
normal = left(direction)
north = add(wall_a, mul(normal, -1.5))
south = add(wall_a, mul(normal, 1.5))


def y_at(x, origin, axis):
    return cross(origin, axis, (x, 0), (0, 1))[1]


def section(x):
    return LineString([(x, -320), (x, -210)])


if only in (None, "vjezd"):
    for x in (125, 150, 170):
        cut = main.intersection(section(x))
        curtain_y = max(line.bounds[3] for line in cut.geoms if line.bounds[3] < -270)
        print(f"vjezd x={x}: {(y_at(x, north, direction) - curtain_y)*m:.6f} m")

if only is None:
    road = LineString(g["ROAD_PTS"])
    road_band = road.buffer(1 / m, quad_segs=64)
    projected_front = LineString([nw, add(nw, mul(g["SU"], 120))])
    x_dvur = road.intersection(projected_front).x
    x_gate = wall_b[0]
    for name, curve in (("osa", road), ("severní okraj", road_band.boundary)):
        xs = {x_dvur, x_gate} | {x for x, _ in curve.coords if x_dvur < x < x_gate}
        gaps = [(y_at(x, north, direction) - curve.intersection(section(x)).bounds[1]) * m for x in xs]
        print(f"cesta, {name}, x={x_dvur:.6f} až {x_gate}: {min(gaps):.6f} až {max(gaps):.6f} m")
    for x in (121, 125, 150, 170, 175):
        wall_y = y_at(x, north, direction)
        axis_y = road.intersection(section(x)).y
        edge_y = road_band.intersection(section(x)).bounds[1]
        print(f"cesta x={x}: osa {(wall_y - axis_y)*m:.6f}; severní okraj {(wall_y - edge_y)*m:.6f} m od zdi")
        if x in (121, 150):
            y, half = wall_y - 4.6 / m, 0.30 / m
            pillar = box(x - half, y - half, x + half, y + half)
            print(f"pilíř x={x}, y={y:.6f}: vůle {pillar.distance(road_band)*m:.6f} m")

    # Obě nosné zdi podél východního okraje skladu, bez otvoru G2 a kreslicího zdrsnění.
    center, pair, soften, run = (g[k] for k in ("center", "pair", "soften", "run"))
    curtain = unary_union(
        run([soften(pair((139, -61), (183, -197), (134, -66), (176, -195)), g["C2"])],
            (139, -61), (183, -197), ext=2)
        + run([center((178, -197), (176.5, -226), 6.0), center((177, -228), (199, -289), 6.0)],
              (178, -197), (199, -289), ext=2)
    )
    support = curtain.buffer(.5 / m, join_style=2)
    new_south = add(south, mul(normal, .4 / m))
    store = g["SK_IN"]
    store_net = g["clip_half"](list(store.exterior.coords)[:-1], new_south, normal)
    area = g["Polygon"](store_net).difference(support).area * m ** 2
    print(f"sklad: před {store.area*m**2:.6f}, po {area:.6f} m²")

    gn, sn = g["GN"], g["SN"]
    r = 1.6 / m
    tower_c = cross(add(nw, mul(gn, -r)), g["GD"], add(nw, mul(sn, -r)), g["SU"])
    assert all(abs(dot(sub(tower_c, nw), n) + r) < 1e-8 for n in (gn, sn))
    for n, face in ((gn, g["_k3face"]), (sn, g["_sface"])):
        assert face.distance(Point(add(tower_c, mul(n, r)))) < 1e-8
    crank = LineString(next(line[1] for line in g["EXTRA_LINES"] if line[0] == "e1-rumpal-klika"))
    tc = Point(tower_c)
    print(f"S1 střed {tower_c}: klika {(tc.distance(crank)-r)*m:.6f}; obruba {(tc.distance(Point(g['WELL_C']))-r-g['WR_O'])*m:.6f} m")

    # Řezy kolmé na čelo. Pult končí na líci zadní zdi směrem do místnosti.
    # Pro kuchyni mají čelo i líc vyzdívky lomený průběh. Na koncích se prodlouží
    # první a poslední přímý úsek, aby se od šířky neodečítal šikmý štít.
    back = list(g["KWL"].coords)
    back = LineString([add(back[0], mul(unit(back[1], back[0]), 8)),
                       *back, add(back[-1], mul(g["GD"], 60))])
    front = list(g["_cw"].coords) + [nw]
    widths = []
    for a, b in zip(front, front[1:]):
        d = unit(a, b)
        n = left(d)
        # Extrémy jsou na krajích úseku a v průmětech zlomů zadního líce.
        length = math.dist(a, b)
        stations = [0, length] + [dot(sub(p, a), d) for p in back.coords]
        for s in stations:
            if 0 <= s <= length:
                p = add(a, mul(d, s))
                hit = back.intersection(LineString([p, add(p, mul(n, 100))]))
                if not hit.is_empty:
                    widths.append((Point(p).distance(hit) * m, p))

    # Sklad: v řezu bereme největší rozpětí. Maxima lomených zadních líců
    # leží v průnicích s hranami řezu nebo ve vrcholech uvnitř pásu.
    face = LineString([nw, g["_s1"]])
    strip = face.buffer(100, single_sided=True)
    rear = support.boundary.intersection(strip).intersection(
        LineString([nw, g["_s1"]]).buffer(70, cap_style=2))
    hits = []
    for line in rear.geoms if hasattr(rear, "geoms") else [rear]:
        for q in line.coords:
            s = dot(sub(q, nw), g["SU"])
            p = add(nw, mul(g["SU"], s))
            # Jen první průnik směrem od dvora: nikoli zadní strana hradby.
            ray = LineString([p, add(p, mul(sn, 100))])
            if -1e-8 <= s <= face.length + 1e-8 and abs(Point(p).distance(support.intersection(ray)) - math.dist(p, q)) < 1e-7:
                hits.append((math.dist(p, q) * m, p))

    for name, (width, p) in (("kuchyně min", min(widths)), ("kuchyně max", max(widths)), ("sklad max", max(hits))):
        rise = math.tan(math.radians(30))
        height = 6.8 + (width + .45 + .40) * rise
        print(f"{name} u {p}: rozpětí {width:.6f}, horní hrana +{height:.6f} m (u druhého líce +{height+.5*rise:.6f})")
