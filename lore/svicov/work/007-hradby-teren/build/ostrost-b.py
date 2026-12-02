"""Tentýž lokální poloměr jako rohy.csv, navíc vzorkovaný po celých izoliniích."""
import argparse
import hashlib
from pathlib import Path
import math
import sys

import numpy as np
from shapely import contains_xy, distance, points
from shapely.geometry import LineString, Polygon

HERE = Path(__file__).resolve().parent
TASK = HERE.parent
ROOT = TASK.parents[1]
TOOLS = ROOT / "maps/nastroje"
sys.path[:0] = [str(TOOLS), str(TASK / "mereni")]
import mer

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--probe", action="store_true", help="rychle bez nového priority flood; nejde o přejímku")
args = parser.parse_args()
source = (TOOLS / "terrain.py").read_text()
grid = np.load(HERE / "mrizka-b-pred.npy")
ny, nx = grid.shape
env = dict(X0=-230, Y0=-460, D=2, nx=nx, ny=ny, grid=grid)
exec(source[source.index("def contour(level):"):source.index("def clip_split(line):")], env)

if args.probe:
    sys.argv = ["terrain.py", str(ROOT / "maps/svicov-tom-plan.excalidraw"), "/dev/null", *mer.PARAMS.split()]
    state = {"__file__": str(TOOLS / "terrain.py")}
    exec(source.split("grid = HILL.solve")[0], state)
    hill = state["HILL"]
    after = grid.copy()
    for i, j in np.ndindex(grid.shape):
        p = -230 + j * 2, -460 + i * 2
        w = hill.foot_weights(p)
        if w[0] or w[2]:
            after[i, j] += hill.A(p) - hill.pre_foot(p)
else:
    after = np.load(HERE / "mrizka-b-po.npy")

plan = HERE / "v1-a.excalidraw"
rim = mer.wall_rings(plan, hashlib.sha256(plan.read_bytes()).hexdigest())["zdivo-lic-2-0"]
solid = Polygon(rim).buffer(0)

def curves(field, level):
    env["grid"] = field
    out = []
    reach = .75 / mer.SCALE
    for line_id, coords in enumerate(env["contour"](level)):
        if len(coords) < 3:
            continue
        line = LineString(coords)
        arc = np.arange(reach, line.length - reach, 3.0)
        if not len(arc):
            continue
        c = np.array([line.interpolate(s).coords[0] for s in arc])
        n = (c[:,0] > -187) & (c[:,0] < 225) & (c[:,1] > -415) & (c[:,1] < -45)
        n &= ~contains_xy(solid, c[:,0], c[:,1])
        n &= distance(rim, points(c)) <= 4 / mer.SCALE
        for s, (x, y) in zip(arc[n], c[n]):
            (a,b), (d,e) = [line.interpolate(s+k).coords[0] for k in (-reach,reach)]
            denom = abs((a-x)*(e-y)-(b-y)*(d-x)) * 2
            r = math.dist((a,b),(x,y))*math.dist((d,e),(x,y))*math.dist((a,b),(d,e))
            out.append((r / denom * mer.SCALE if denom > 1e-8 else math.inf,
                        x, y, line_id, s))
    return out

bad = []
changed = abs(after-grid) > 1e-10
for level in range(-7, 13):
    previous = curves(grid, level)
    sharp = [(a,b) for r,a,b,_,_ in previous if r < 5]
    for r, x, y, line_id, s in curves(after, level):
        if r >= 5:
            continue
        i,j = int((y+460)/2), int((x+230)/2)
        if changed[i-5:i+6,j-5:j+6].any() and all(math.hypot(x-a,y-b)>10 for a,b in sharp):
            ref = min(previous, key=lambda a: math.hypot(x-a[1], y-a[2]), default=None)
            bad.append((level,r,x,y,line_id,s,ref[0] if ref else math.nan))
for z,r,x,y,_,_,ref in sorted(bad, key=lambda a:a[1]):
    print(f"{z:+} ({x:.2f}; {y:.2f} j.) R před≈{ref:.2f} → po={r:.2f} m")
start = last = -math.inf
key = None
span = 0.0
for z,_,_,_,line_id,s,_ in sorted(bad, key=lambda a:(a[0], a[4], a[5])):
    if (z,line_id) != key or s - last > 3.01:
        start = s
    key, last = (z,line_id), s
    span = max(span, (s-start+3.0)*mer.SCALE)
print("Nové kandidáty R < 5 m:",len(bad))
print(f"Nejdelší souvislý pás (včetně jednoho vzorkovacího kroku): {span:.2f} m")
if args.probe:
    specs, bodies = mer.walls()
    from contextlib import redirect_stdout
    import io
    records = [(s, *mer.profiles(s,bodies,hill.A,rim)) for s in specs if s[0] in ("K07","K08")]
    env["grid"] = after
    with redirect_stdout(io.StringIO()) as table:
        mer.corners(records, env, rim)
    for row in table.getvalue().splitlines():
        if row.startswith("K07/K08,") and 1 <= int(row.split(",")[3]) <= 7:
            print(row)
    for s in specs:
        if s[0] in ("K05","K06"):
            l, rr = mer.profiles(s,bodies,hill.A,rim)
            print(s[0],[(round(r[0],2),r[-2:]) for r in rr if {"K05":10.97<=r[0]<=18.64,"K06":.47<=r[0]<=10.12}[s[0]]])
