"""R0: řezy po skutečných osách nad převzatým plánem a výškovým polem b."""
import csv
import json
import os
from pathlib import Path
import sys

from shapely.geometry import LineString, Point

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "mereni"))
import mer

dpath = mer.TOOLS / "draw.py"
terrain = HERE / "teren-b-po.excalidraw"
os.environ["ETAPY"] = str(mer.TOOLS / "etapa3.py")
sys.argv[1:] = [str(terrain), str(HERE / "v3-c.excalidraw")]
source, marker, _ = dpath.read_text().partition("    exec(open(os.environ['ETAPY']).read())")
assert marker
env = {"__file__": str(dpath)}
exec(compile(source + marker, str(dpath), "exec"), env)
P, nwq, along = (env[k] for k in ("P", "_nwq", "_along"))
m = mer.SCALE
plan = HERE / "v3-b.excalidraw"
# Published working plan, including its rounding, not the geometry of the proposed section.
ring = mer.wall_rings(plan, "0557f302cbcfe81f9c83e2cd4d1b04d8cce7352311802f14ad002b8eaa0e38f6")["zdivo-lic-2-0"]
zref = json.loads(terrain.read_text())["svicov_hill"]["z_ref"]

def trace(to_xy, outer, inner, sign):
    axis = LineString([to_xy(outer + sign * 25), to_xy(inner)])
    hits = ring.intersection(axis)
    assert not hits.is_empty, (outer, inner)
    hit = min(getattr(hits, "geoms", (hits,)), key=lambda g: g.distance(Point(to_xy(outer))))
    assert hit.geom_type == "Point", hit
    foot = outer + sign * hit.distance(Point(to_xy(outer)))
    return foot

cuts = [
    ("AA", lambda v: P(env["LS_U"], v), env["_co"], env["_ci"], -1),
    ("BB", lambda n: nwq(env["LQ_S"], n), env["LQ_CO"], env["LQ_CI"], -1),
    ("xx", lambda u: P(u, env["DZ_V"]), env["DZ_UO"], env["DZ_UI"], 1),
    ("lavka", lambda v: P(env["R16_US"], v), env["_r16o"], env["_r16i"], -1),
]
# The curtain seen from the tower is a projection. Measure one actual transverse cut
# normal to the curtain at the middle station of the drawn six-metre fragment.
a, b = (-80.42, -47.30), (-12.05, -5.78)
t = env["_unit"](a, b)
n = (-t[1], t[0])
p = env["TC"]
rd = env["RD"]
s = (-env["RO"] - 3) / m
u = (s - sum((ai - pi) * ri for ai, pi, ri in zip(a, p, rd))) / sum(ti * ri for ti, ri in zip(t, rd))
mid = along(a, t, u)

def tower(v):
    return along(mid, n, v)

wall_hit = env["CURTAIN_CROWN"].intersection(LineString([tower(-15), tower(15)]))
vs = [sum((ci - mi) * ni for ci, mi, ni in zip(c, mid, n)) for c in wall_hit.coords]
cuts.append(("vez", tower, max(vs), min(vs), 1))

def measure(height):
    for name, xy, co, ci, sign in cuts:
        foot = trace(xy, co, ci, sign)
        print(f"{name}: x,y={xy(foot)} tl. koruny={abs(ci-co)*m:.3f} m, tl. paty={abs(ci-foot)*m:.3f} m;"
              f" z při koruně={height(xy(co))-zref:+.3f}, z při patě={height(xy(foot))-zref:+.3f} m", flush=True)
        with (HERE / f"profil-c-{name}.csv").open("w") as out:
            rows = csv.writer(out)
            rows.writerow(("d_od_nove_paty_m", "x_j", "y_j", "z_od_Z_REF_m"))
            ds = sorted(set([-(abs(co-foot)*m), 0.0] + [i / 10 for i in range(-20, 101)]))
            for d in ds:
                pos = xy(foot + sign * d/m)
                rows.writerow((f"{d:.6f}", *(f"{v:.6f}" for v in pos), f"{height(pos)-zref:.6f}"))

if __name__ == "__main__":
    measure(mer.terrain(old=False)["HF"])
