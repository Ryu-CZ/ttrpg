"""Kontrola geometrie Z1–Z3 v jednotkách generátoru, před serializací do Excalidraw."""
import argparse
import csv
import math
import os
import sys
from pathlib import Path

from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
TASK = HERE.parent
TOOLS = TASK.parents[1] / "maps/nastroje"
sys.path[:0] = [str(TOOLS), str(TASK / "mereni")]
from kopec import ROAD_BAND
from mer import plus, unit, walls
from sraz import ROAD_HALF

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("etapa", choices=("etapa0.py", "etapy_vez.py", "etapa3.py"))
args = parser.parse_args()
os.chdir(TOOLS)
os.environ["ETAPY"] = args.etapa
sys.argv = ["draw.py", str(HERE / "teren.excalidraw"), ""]
ns = {"__file__": "draw.py"}
source = Path("draw.py").read_text()
exec(source.split("    if callable(globals().get('FINISH_PLAN')):")[0], ns)

old = ns["MAIN"]
ns["FINISH_PLAN"]()
foot = ns["MAIN"]
add = foot.difference(old)
m = ns["UNIT_M"]

def parts(g):
    return getattr(g, "geoms", (g,))

def report(name, g):
    print(f"{name}: průnik {g.intersection(add).area*m*m:.9f} m², odstup {g.distance(add)*m:.3f} m")

print("Přídavek:", round(add.area*m*m, 3), "m²; odebráno:", old.difference(foot).area*m*m, "m²")
holes = [LineString(r.coords) for p in parts(foot) for r in p.interiors]
for p in parts(old):
    for r in p.interiors:
        a = LineString(r.coords)
        print("Vnitřní prstenec: Hausdorff", min(a.hausdorff_distance(b) for b in holes), "j.")
for name in ("GATEB", "ENTR", "RET", "STAB", "DECK_POLY"):
    report(name, ns[name])
report("Věž", ns["ellipse"](ns["TC"], ns["TR_O"], ns["TR_O"]))
report("Vnitřní cesta", LineString(ns["ROAD_PTS"]).buffer(ROAD_BAND[0], quad_segs=32))
report("Příchod k mostu / vnější cesta", LineString(ns["SOUTH"]["road"]).buffer(ROAD_HALF, quad_segs=32))
for name, g, _ in ns["NEW_BODIES"]:
    area = g.intersection(add).area*m*m
    if area > 0.0001 and not name.startswith(("vyrez", "pohled", "rez")):
        print("Překryv dalšího tělesa:", name, f"{area:.4f} m²")

if "GARDEN_DOOR" in ns:
    gp = ns["gp"]
    passage = Polygon([gp(-3.49, -2), gp(3.49, -2), gp(3.49, 25), gp(-3.49, 25)])
    print("Zahradní průchod — šířka 0,8388 m, plocha překryvu se zdí:", foot.intersection(passage).area*m*m)
    n = ns["_pout"]
    gaps = []
    for i in range(101):
        s = ns["PW_"] * (i / 50 - 1)
        centre, put = ns["_pv"](s, 0), ns["_pv"](s, ns["PO_"])
        def last_hit(g):
            ray = LineString([plus(centre, n, -16), plus(centre, n, 16)])
            q = ray.intersection(g)
            return max(sum((x-y)*d for x,y,d in zip(p,centre,n))
                       for ln in parts(q) if ln.geom_type == "LineString" for p in ln.coords)
        c, f = last_hit(old), last_hit(foot)
        gaps.append([(math.dist(put,centre)-e)*m for e in (f, (f+c)/2, c)])
    print("Prevét nejmenší vůle na čele (pata, římsa +2,5, římsa +5,0) [m]:",
          *[round(min(g), 4) for g in zip(*gaps)])

print("G1 — naplánovaná světlost 2 m, přesah do celé její prodloužené délky [m²]:")
n, c = ns["G1N"], ns["G1"]
u = (n[1], -n[0])
gate = Polygon([plus(plus(c,u,w),n,d) for w,d in ((-1/m,-4), (1/m,-4), (1/m,25), (-1/m,25))])
print("původní", old.intersection(gate).area*m*m, "nový", foot.intersection(gate).area*m*m)

if args.etapa == "etapa0.py":
    with (HERE/"pred/stanice.csv").open() as f:
        rows = list(csv.DictReader(f))
    for k, _, a, b in walls()[0]:
        if not k.startswith("K"):
            continue
        u = unit(a,b)
        n = (-u[1],u[0])
        vals, exceptions = [], []
        for r in rows:
            if r["usek"] != k:
                continue
            p = (float(r["x_j"]), float(r["y_j"]))
            ray = LineString([plus(p,n,-25),plus(p,n,18)])
            def limits(g):
                segments = [s for s in parts(g.buffer(1e-8).intersection(ray))
                            if s.geom_type=="LineString" and s.distance(Point(p))<0.015]
                if not segments:
                    return 0,0
                t = [sum((x-y)*d for x,y,d in zip(q,p,n)) for s in segments for q in s.coords]
                return min(t),max(t)
            oldin, oldout = limits(old)
            a1, b1 = limits(foot)
            if abs(a1-oldin) > .001:
                print("Posun protějšího líce:", k, r["st_m"], (a1-oldin)*m)
            w = (b1-a1)*m
            if 1.8-1e-6 <= w <= 2+1e-6:
                vals.append(w)
            else:
                exceptions.append((r["st_m"], round(w,3), round((b1-oldout)*m,3)))
        print(k, len(vals), f"{min(vals):.3f}–{max(vals):.3f}" if vals else "-", "výjimky (st., tl., příd.)", exceptions)
        if k not in ("K01", "K13"):
            continue
        length = math.dist(a,b)
        jamb, direction = (a, u) if k == "K01" else (b, (-u[0],-u[1]))
        for target in (1.80, 1.89):
            for i in range(1, int(length*m/0.01)):
                p = plus(jamb, direction, i*0.01/m)
                ray = LineString([plus(p,n,-18),plus(p,n,18)])
                hit = [g for g in parts(foot.intersection(ray)) if g.geom_type == "LineString"]
                if any(g.length*m >= target for g in hit):
                    print(f"{k}: od ostění k tloušťce ≥{target:.2f} m: {i*0.01:.2f} m")
                    break
