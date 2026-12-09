"""Zkušební zvednutí jádra o D m: vše mimo jádro se sníží (krok 013, .cache/scena.json). Spouštět z model3d/."""
import json
import numpy as np, shapely
from shapely.geometry import Polygon, MultiPoint, box
from shapely.ops import unary_union
D = 3.0
S = json.load(open('.cache/scena.json'))
M = S['meshes']
WARD = {'Vnější brána', 'Stáje', 'Čítárna'}
LOW_WALLS = ('Opěrná zeď předhradí', 'Nízká zeď')
CORE = {'Hradby', 'Hlavní věž', 'Studna', 'Knihovna', 'Schodišťová věžička', 'Severozápadní křídlo', 'Rychta', 'Východní křídlo', 'Věž T1'}
core_polys, ward_pts = [], []
for g, n, k, vs, fs in M:
    if g in CORE and not n.startswith(LOW_WALLS):
        for f in fs:
            p = Polygon([vs[i][:2] for i in f])
            if p.is_valid and p.area > 1e-4: core_polys.append(p)
    if g in WARD or n.startswith(LOW_WALLS): ward_pts += [v[:2] for v in vs]
u = unary_union(core_polys).buffer(.6).buffer(-.6)
core = unary_union([Polygon(p.exterior) for p in getattr(u, 'geoms', [u])])
ward = MultiPoint(ward_pts + [(18, 33), (16, 0)]).convex_hull.difference(core)

def weight(xy):
    P = shapely.points(xy)
    out = np.clip(shapely.distance(P, core) / 2.0, 0, 1)          # skalní stupeň do 2 m od paty zdi
    ramp = np.clip((33 - xy[:, 1]) / 30, 0, 1)                    # předhradí: 0 u vnitřní brány, 1 u stájí
    t = np.clip(shapely.distance(P, ward) / 4.0, 0, 1)
    return ramp * (1 - t) + out * t

ter = next(m for m in M if m[1].startswith('Skalní ostroh'))
T = np.array(ter[3]); x0, y0 = T[:, 0].min(), T[:, 1].min()
cell = lambda xy: np.rint((np.asarray(xy)[:, :2] - (x0, y0)) / .24).astype(int)
I = cell(T); H = np.full(I.max(0) + 1, -1e9); np.maximum.at(H, (I[:, 0], I[:, 1]), T[:, 2])
height = lambda V: H[tuple(np.clip(cell(V), 0, np.array(H.shape) - 1).T)]
for m in M:
    g, n, k, vs, fs = m
    V = np.array(vs, float)
    if g in WARD or g == 'Most' or n == 'Řeka':
        V[:, 2] -= D
    elif m is ter:
        V[:, 2] -= D * weight(V[:, :2])
    else:   # zdi jádra: jen založení na terénu (v předhradí) sleduje pokles
        founded = V[:, 2] <= height(V) + .05
        if n.startswith(LOW_WALLS): V[:, 2] -= D * np.clip((33 - V[:, 1]) / 30, 0, 1)
        elif founded.any(): V[founded, 2] -= D * weight(V[founded, :2])
    m[3] = V.round(6).tolist()
# Oblouk řeky na západ o BULGE m: u mostu (y=-18) a na severu (y=58) se nemění.
import os
BULGE = float(os.environ.get('BULGE', 0))
riv = np.array(next(m for m in M if m[1] == 'Řeka')[3])
ys = np.arange(-60, 60, 1.0)
def per_y(fn, default):
    a = np.array([fn(y) if fn(y) is not None else default for y in ys]); return a
xr = per_y(lambda y: (lambda s: s[:, 0].mean() if len(s) else None)(riv[(abs(riv[:, 1] - y) < 1.5) & (riv[:, 0] < 0)]), -10)
def west_edge(y):
    c = core.intersection(box(-60, y - 1, 60, y + 1)); return None if c.is_empty else c.bounds[0]
xc = per_y(west_edge, -8) - 1.0
for m in (ter, next(m for m in M if m[1] == 'Řeka')):
    V = np.array(m[3], float); y = V[:, 1]
    bell = np.where((y > -18) & (y < 58), np.sin(np.pi * (y + 18) / 76), 0)
    a, b = np.interp(y, ys, xc), np.interp(y, ys, xr)
    share = np.clip((a - V[:, 0]) / np.maximum(a - b, 3), 0, 1)
    V[:, 0] -= BULGE * bell * share
    m[3] = V.round(6).tolist()
json.dump(S, open('.cache/scena.json', 'w'))
print('jádro m2', round(core.area), 'předhradí m2', round(ward.area))
