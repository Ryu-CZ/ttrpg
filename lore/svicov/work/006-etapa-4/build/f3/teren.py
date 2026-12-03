"""Výšková a kolizní kontrola odvodnění, spouštět z kořene projektu."""
import io
import math
import os
from contextlib import redirect_stdout
from pathlib import Path
import runpy
import sys

import numpy as np
from shapely.geometry import LineString
from shapely.prepared import prep

root = Path.cwd()
here = Path(__file__).resolve().parent
os.chdir(root / "maps/nastroje")
sys.path.insert(0, str(Path.cwd()))
os.environ["ETAPY"] = "etapa4.py"
sys.argv = ["draw.py", "../../work/008-teren-sever/build/teren-s.excalidraw", str(here / "po.excalidraw")]
with redirect_stdout(io.StringIO()):
    g = runpy.run_path("draw.py", run_name="__main__")
grid = np.load(root / "work/008-teren-sever/build/mrizka-008.npy")
m = g["UNIT_M"]

def z(pt):
    x, y = pt
    u, v = (x + 230) / 2, (y + 460) / 2
    i, j = int(u), int(v)
    r, s = u - i, v - j
    return (1-s)*((1-r)*grid[j,i]+r*grid[j,i+1])+s*((1-r)*grid[j+1,i]+r*grid[j+1,i+1])-g["HILL"]["z_ref"]

wall = prep(g["ALLW"].union(g["SK_IN"]).union(g["E4_SACHTA_OUT"]).union(
    g["unary_union"]([geom for _, geom in g["E4_GROUND"]])).buffer(.15))

def trace(p, step=.25):
    path = [p]
    for _ in range(2500):
        opts = sorted((z(q), q) for k in range(32) if
                      (q := (p[0] + step*math.cos(k*math.tau/32), p[1] + step*math.sin(k*math.tau/32))))
        nxt = next((q for h, q in opts if h < z(p)-1e-8 and not wall.intersects(LineString([p, q]))), None)
        if nxt is None:
            break
        p = nxt
        path.append(p)
    return path

if __name__ == "__main__":
    for key, pt in (("vyústění f2 žlábku", g["e4_zlab_b"]),
                    ("svod", g["_along"](g["OUTLET"], g["_fall"], 3.0))):
        for step in (.25, .10):
            path = trace(pt, step)
            print(key, f"krok {step*m:.3f} m:", *(f"({x:.2f},{y:.2f}) {z((x,y)):.3f}" for x,y in path[::max(1,len(path)//12)]),
                  f"→ {path[-1]} z={z(path[-1]):.4f}, délka {LineString(path).length*m:.2f} m")
    for branch in g["e4_odtok_vetve"]:
        line = LineString(branch)
        hs = [z(line.interpolate(i/300, normalized=True).coords[0]) for i in range(301)]
        assert all(j < h for h, j in zip(hs, hs[1:]))
        assert not wall.intersects(line)
        print(f"Větev {line.length*m:.2f} m: {hs[0]:.4f} → {hs[-1]:.4f} m")

    # Návrhový profil dna (není změnou mřížky). Posledních 0,87 m má zpevněný otevřený skluz.
    route = g["e4_odtok_trasa"]
    bed = [-.49, -.59, -.66, -.71, -.84, -.91, -.93, -.98, -1.06, -1.86]
    grade, depths = [], []
    for a, b, h, j in zip(route, route[1:-1], bed, bed[1:]):
        line = LineString([a,b])
        grade.append((h-j)/(line.length*m))
        assert not wall.intersects(line.buffer(.1/m))
        for i in range(101):
            f = i/100
            depths.append(z(line.interpolate(f, normalized=True).coords[0]) - (h+f*(j-h)))
    assert min(grade) >= .019 and min(depths) > 0
    chute = LineString(route[-2:])
    hs = [z(chute.interpolate(i/100, normalized=True).coords[0]) for i in range(101)]
    assert all(j < h for h,j in zip(hs,hs[1:]))
    assert not wall.intersects(chute.buffer(.1/m))
    print(f"Krytý žlábek {LineString(route[:-1]).length*m:.2f} m: sklony "
          f"{min(grade):.2%} až {max(grade):.2%}, dno {min(depths):.3f}–{max(depths):.3f} m pod povrchem; "
          f"skluz {chute.length*m:.2f} m, vyústění {hs[-1]:.4f} m")
    for wall_id in ("_c2", "_c1"):
        assert LineString(route).intersection(g[wall_id]).length > 0

    for key, pts, *_ in g["EXTRA_LINES"]:
        if key.startswith("e4-predhradi-spad-") and "hrot" not in key:
            arrow = LineString(pts)
            hs = [z(arrow.interpolate(i/100, normalized=True).coords[0]) for i in range(101)]
            assert all(j < h for h,j in zip(hs,hs[1:])) and not wall.intersects(arrow)

    path = trace(route[-1])
    river = LineString(g["HILL"]["river"]["axis"]) if "river" in g["HILL"] else LineString(g["RIVER"])
    line = LineString(path)
    print("Odtok z předhradí (podél východního okraje cesty, dolní branou a pak do údolí):")
    for y in (-200,-140,-100,-50,0,45,57,65,75,90,120,150):
        p = min(path,key=lambda p:abs(p[1]-y))
        print(f"  ({p[0]:.2f}, {p[1]:.2f}) z={z(p):.3f} m")
    print(f"  konec trasování {path[-1]} z={z(path[-1]):.3f} m; "
          f"vzdálenost k ose řeky {line.distance(river)*m:.3f} m")
    assert line.intersects(g["GATE"]) and not wall.intersects(line)
