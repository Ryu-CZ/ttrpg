"""Profil terénu z vrstevnic teren-c (po úkolu 007): z [m od ±0] podél paprsku. 1 krok vrstevnice = 1 m (pracovní odhad z README)."""
import json, math
from shapely.geometry import LineString
T = "/home/tomt/sandbox/ttrpg/lore/svicov/work/007-hradby-teren/build/teren-c.excalidraw"
_d = json.load(open(T)); ZREF = _d["svicov_hill"]["z_ref"]
CONT = []
for e in _d["elements"]:
    if e["id"].startswith("vrst-"):
        lvl = float(e["id"].split("-")[1] if not e["id"].startswith("vrst--") else "-" + e["id"].split("-")[2])
        pts = [(e["x"] + p[0], e["y"] + p[1]) for p in e["points"]]
        if len(pts) > 1: CONT.append((lvl, LineString(pts)))
def profile(p0, n, maxd=400.0):
    """[(d_j, z_m)] průsečíky paprsku z p0 ve směru n s vrstevnicemi, seřazené."""
    ray = LineString([p0, (p0[0] + n[0] * maxd, p0[1] + n[1] * maxd)])
    out = []
    for lvl, ls in CONT:
        h = ray.intersection(ls)
        for g in getattr(h, "geoms", (h,)):
            if g.geom_type == "Point": out.append((math.dist(p0, (g.x, g.y)), lvl - ZREF))
    return sorted(out)
if __name__ == "__main__":
    print(len(CONT), sorted({l for l, _ in CONT})[:60], ZREF)
    A=(199.5,-281.5);B=(232.5,-243.2); P=((A[0]+B[0])/2,(A[1]+B[1])/2)
    L=math.dist(A,B);u=((B[0]-A[0])/L,(B[1]-A[1])/L);n=(u[1],-u[0])
    print(P,n,[(round(d,1),round(z,2)) for d,z in profile(P,n)])
