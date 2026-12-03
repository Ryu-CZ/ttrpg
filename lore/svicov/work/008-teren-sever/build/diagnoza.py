"""Profily 008 z mřížky 007 a průsečíky s izoliniemi před/po ořezu."""
import hashlib
import json
import math
from pathlib import Path
import sys

import numpy as np
from shapely.geometry import LineString, Point

ROOT = Path(__file__).resolve().parents[3]
TASK007 = ROOT / "work/007-hradby-teren"
sys.path.insert(0, str(TASK007 / "mereni"))
import mer

plan = ROOT / "maps/svicov-plan-v3-etapa3.excalidraw"
v1 = ROOT / "maps/svicov-plan-v1-jadro.excalidraw"
raw = TASK007 / "build/teren-c.excalidraw"
grid = np.load(TASK007 / "build/mrizka-b-po.npy")
old_grid = np.load(TASK007 / "build/mrizka-b-pred.npy")
assert grid.shape == old_grid.shape == (481, 331)
rim = mer.wall_rings(v1, hashlib.sha256(v1.read_bytes()).hexdigest())["zdivo-lic-2-0"]
specs, _ = mer.walls()


def height(p, field=grid):
    x, y = (p[0] + 230) / 2, (p[1] + 460) / 2
    i, j = int(x), int(y)
    assert 0 <= i < 330 and 0 <= j < 480, p
    u, v = x - i, y - j
    return (field[j, i] * (1-u) + field[j, i+1] * u) * (1-v) + (field[j+1, i] * (1-u) + field[j+1, i+1] * u) * v


def contours(path, scale):
    return [LineString([((e["x"]+x)/scale, (e["y"]+y)/scale) for x, y in e["points"]])
            for e in json.loads(path.read_text())["elements"]
            if e["id"].startswith("vrst-") and e["type"] == "line"]


def first(ray, lines):
    near = min((ray.project(p) * mer.SCALE for line in lines if line.intersects(ray)
                for p in mer.points(line.intersection(ray))), default=math.inf)
    return f"{near:.2f}" if math.isfinite(near) else "—"


before = contours(raw, 1)
after = contours(plan, 4)
print("Výšky jsou v krocích (pracovně 1 krok ≈ 1 m), stanice 007. Sklon paty je `z(1 m) − z(0)`. "
      "Plošina je nejdelší souvislý pás s absolutním sklonem pod 0,15 v posuvném metrovém okně "
      "do 5 m od paty (vzorek 0,05 m). První krok = průchod celé výškové hladiny v mřížce.")
print()
print("| Úsek | Stan. [m] | x [j.] | y [j.] | z0 | z2 | z5 | z10 | Pata [m/m] | Plošina [m] | "
      "První krok [m] | Před ořezem [m] | V3 [m] | z5 před 007 |")
print("|" + "---|" * 14)
for name, ring, a, b in specs[4:6]:
    t = mer.unit(a, b)
    n = (-t[1], t[0])
    length = math.dist(a, b) * mer.SCALE
    count = math.ceil(length / 3)
    for k in range(count):
        s = length * (k + 0.5) / count
        p = mer.plus(a, t, s / mer.SCALE)
        foot = mer.outside_foot(p, n, rim)
        def at(d):
            return mer.plus(foot, n, d / mer.SCALE)
        z = [height(at(k / 20)) for k in range(201)]
        first_step = next((f"{(j + (level-z[j])/(z[j+1]-z[j]))/20:.2f}"
                           for j in range(len(z)-1)
                           for level in range(math.ceil(min(z[j:j+2])), math.floor(max(z[j:j+2]))+1)
                           if z[j] != z[j+1]), "—")
        widths = []
        run = 0
        for j in range(81):
            if abs(z[j+20]-z[j]) < .15:
                run += 1
            else:
                widths.append(run)
                run = 0
        plateau = max([run, *widths]) / 20
        ray = LineString([foot, at(10)])
        print(f"| {name} | {s:.2f} | {foot[0]:.2f} | {foot[1]:.2f} | {z[0]:.2f} | {z[40]:.2f} | "
              f"{z[100]:.2f} | {z[200]:.2f} | {z[20]-z[0]:.2f} | {plateau:.2f} | {first_step} | {first(ray, before)} | {first(ray, after)} | {height(at(5), old_grid):.2f} |")
print()
print("Od krajního bodu K05 ke konci K01 u průjezdu: "
      f"{sum(math.dist(a, b) * mer.SCALE for _, _, a, b in specs[:4]):.2f} m po referenčním líci.")
