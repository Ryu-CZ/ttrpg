"""Kontrola c2 a opakování měření výhledu K7 metodikou 006."""
from pathlib import Path
import math
import os
import runpy
import sys
import tempfile

import numpy as np
from shapely.geometry import LineString, Point

here = Path(__file__).resolve().parent
root = here.parents[2]
mode = sys.argv[1]
src = {"pred": root/"work/007-hradby-teren/build/teren-c.excalidraw",
       "po": here/"teren-s.excalidraw"}[mode]
old = root/"work/007-hradby-teren/build/mrizka-b-po.npy"
grid = np.load(old if mode == "pred" else here/"mrizka-008.npy")
os.chdir(here/"generator")
sys.path.insert(0,str(Path.cwd()))
os.environ["ETAPY"] = "etapa4.py"
os.environ.pop("E4_MODULES", None)
with tempfile.TemporaryDirectory(dir=here) as tmp:
    sys.argv = ["draw.py", str(src), f"{tmp}/v4.excalidraw"]
    g = runpy.run_path("draw.py", run_name="__main__")

def ground(x, y):
    x, y = (x+230)/2, (y+460)/2
    i, j = int(x), int(y)
    u, v = x-i, y-j
    return ((1-v)*((1-u)*grid[j,i]+u*grid[j,i+1]) +
            v*((1-u)*grid[j+1,i]+u*grid[j+1,i+1]) - g["HILL"]["z_ref"])

for name, key, z in (("čítárna","c","read1"),("sklad S","s1","guard1"),("sklad J","s2","guard1")):
    segment = g["E4C_SEGS"][key]
    floor = g["E4C_Z"][z] - g["E4C_T"]
    outer = [floor-ground(*p) for p in segment["pts_out"]]
    mid = [floor-ground((p[0]+q[0])/2, (p[1]+q[1])/2)
           for p,q in zip(segment["pts_out"],segment["pts_face"])]
    print(f"c2 {name}: vnější hrana {min(outer):.4f} až {max(outer):.4f} m;"
          f" minimum podle c2 {min(outer+mid):.4f} m")

t1 = (root/"work/006-etapa-4/build/d2/mereni-t1.py").read_text()
exec(t1[t1.index("outer, walls,"):])
