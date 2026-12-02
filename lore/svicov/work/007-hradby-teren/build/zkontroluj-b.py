"""Kontrola P2–P4 nad skutečnými mřížkami terrain.py a pořízenými CSV."""
import csv
import json
from pathlib import Path
import re
import subprocess
import sys

import numpy as np
from shapely import contains_xy
from shapely.geometry import Polygon

HERE = Path(__file__).resolve().parent
TASK = HERE.parent
TOOLS = TASK.parents[1] / "maps/nastroje"
sys.path[:0] = [str(TOOLS), str(TASK / "mereni")]
from kopec import Hill, YARD_Q, YARD_R, WELL_C, PADS
from mer import outside_foot, unit, wall_rings, walls

pred = np.load(HERE / "mrizka-b-pred.npy")
po = np.load(HERE / "mrizka-b-po.npy")
d = po - pred
yy, xx = np.indices(d.shape)
x, y = 2*xx-230, 2*yy-460

hill = Hill.__new__(Hill)
mask = np.array([any(hill.foot_weights((i, j))[k] for k in (0, 2))
                 for i,j in zip(x.flat,y.flat)]).reshape(d.shape)
print(f"Mřížka {d.shape[1]}×{d.shape[0]}, rozsah Δ [{d.min():.6f}, {d.max():.6f}] kroků;"
      f" >0,01 kroku {np.count_nonzero(abs(d)>0.01)}, mimo masku {abs(d[~mask]).max():.9f}")
assert abs(d[~mask]).max() <= .01

src = (TOOLS/"terrain.py").read_text()
polys = {name: Polygon(eval(re.search(fr"^{name} = (\[.*?\])", src, re.M | re.S)[1]))
         for name in ("BAILEY", "GARDEN", "CORE")}
for name, poly in polys.items():
    zone = contains_xy(poly, x, y)
    print(f"{name}: {abs(d[zone]).max():.9f} kroku")
    if name != "CORE":
        assert abs(d[zone]).max() <= .01
yard = ((x-WELL_C[0])/YARD_R[0])**2 + ((y-WELL_C[1])/YARD_R[1])**2 <= YARD_Q[1]**2
assert abs(d[yard]).max() <= .01
print(f"YARD: {abs(d[yard]).max():.9f} kroku")
for i, (name,c,r0,r1,_) in enumerate(PADS):
    radius = r0 if i==0 else r1
    zone = (x-c[0])**2 + (y-c[1])**2 <= radius**2
    print(f"PADS {name}: R {radius:g} j., max |Δ| {abs(d[zone]).max():.9f}")
    assert abs(d[zone]).max() <= .01

def read(mode):
    return json.loads((HERE/f"teren-b-{mode}.excalidraw").read_text())
a,b=read("pred"),read("po")
for i in ("svicov_south", "svicov_river", "svicov_rock"):
    assert a[i]==b[i]
assert a["svicov_hill"]["road_ctl"]==b["svicov_hill"]["road_ctl"]
for pattern in ("path profile:", "downhill steps on path:", "Práh:"):
    ls=lambda mode:[l for l in (HERE/f"teren-b-{mode}.log").read_text().splitlines() if l.startswith(pattern)]
    assert ls("pred")==ls("po") and ls("po")
print("Most, řeka, hladina, cesta, prahy: metadata / kontrolní profily beze změny")

for f in ("tabulka.md", "rohy.csv", "stanice.csv"):
    assert (HERE/"pred-b"/f).read_bytes() == (HERE/"pred"/f).read_bytes(), f
print("Původní měření bajtově shodné.")
def rows(folder, name):
    return list(csv.DictReader((HERE/folder/(name+".csv")).open()))
old=rows("pred","stanice")
new=rows("po","stanice")
for k, lo, hi in (("K05",10.97,18.64), ("K06",.47,10.12)):
    for label, rs in (("před",old), ("po",new)):
        selected=[r for r in rs if r["usek"]==k and lo<=float(r["st_m"])<=hi]
        s=[float(r["zlom_m"]) for r in selected if r["trida_zlom"]=="S"]
        p=[float(r["plosina_od_zdi_m"]) for r in selected]
        print(k,label, f"n {len(selected)}, S {min(s)}–{max(s)} m ({len(s)} stanic),"
              f" plošina max. {max(p)} m, >3 m {sum(w>3 for w in p)}")
        if label=="po":
            assert len(s)==len(selected) and max(s)<=1 and max(p)<=1

old=rows("pred","rohy"); new=rows("po","rohy")
for corner, levels in (("K05/K06",range(5,11)),("K06/K07",range(5,12)),("K07/K08",range(1,8)),
                      ("K08/K09",(9,10)),("K03/K04",(10,)),("R04/R03",(6,))):
    for level in levels:
        def entry(rs):
            selected=[r for r in rs if r["roh"]==corner and int(r["vrstevnice_krok"])==level]
            return min(selected,key=lambda r:float(r["odsazeni_m"])) if selected else None
        before,after=entry(old),entry(new)
        print(corner,level, *(f"R {r['R_m']} m, d {r['odsazeni_m']} m" if r else "—" for r in (before,after)))
        if corner=="K07/K08":
            assert after and float(after["R_m"])>=5
specs={s[0]:s for s in walls()[0]}
from hashlib import sha256
f=HERE/"v1-b.excalidraw"
rim=wall_rings(f,sha256(f.read_bytes()).hexdigest())["zdivo-lic-2-0"]
for item in new:
    distance=float(item["odsazeni_m"])
    if distance>4 or float(item["R_m"])>=5:
        continue
    a,b=item["roh"].split("/")
    origin=specs[a][3]
    u,v=unit(*specs[a][2:]),unit(*specs[b][2:])
    n=unit((0,0),(-u[1]-v[1],u[0]+v[0]))
    shifted=outside_foot(origin,n,rim) if a.startswith("K") else origin
    from math import dist
    target=distance+dist(origin,shifted)*.12
    before=[r for r in old if r["roh"]==item["roh"] and r["vrstevnice_krok"]==item["vrstevnice_krok"]]
    closest=min(before,key=lambda r:abs(float(r["odsazeni_m"])-target)) if before else None
    status="původní" if closest and float(closest["R_m"])<5 else "nový"
    print("Ostrý roh",status,item["roh"],item["vrstevnice_krok"],"d",distance,"R",item["R_m"])

# Blue = cut, red = raise, neutral background is unchanged. Mask edge grey.
rgb = np.full((*d.shape,3), 246, dtype=np.uint8)
edge = mask & ~np.roll(mask,1,axis=0) | mask & ~np.roll(mask,1,axis=1)
rgb[edge]=[172,172,172]
for active,color in ((d<-.01,np.array([25,98,220])),(d>.01,np.array([206,58,27]))):
    scale=np.minimum(abs(d[active])/2,1)[:,None]*.82+.18
    rgb[active]=246*(1-scale)+color*scale
ppm=f"P6\n{d.shape[1]} {d.shape[0]}\n255\n".encode()+rgb.tobytes()
subprocess.run(["magick","ppm:-","-scale","200%",str(HERE/"teren-b-rozdil.png")],input=ppm,check=True)
