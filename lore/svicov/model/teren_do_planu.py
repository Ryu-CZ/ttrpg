"""Terén, řeka, cesta a most z 3D modelu do 2D plánu (plan/generator/data/teren-model.json).
Spouští sestav.sh; po změně terénu se musí znovu vyrobit plán a model sestavit podruhé."""
import json
from pathlib import Path
import numpy as np
from shapely.geometry import LineString, Polygon, box
from shapely.ops import linemerge, unary_union

HERE = Path(__file__).resolve().parent
U, WL = .12, -19.0                      # metrů na jednotku náčrtu, hladina
WIN = box(-218, -428, 328, 590)         # mapové okno v jednotkách náčrtu
T = np.load(HERE / '.cache/teren.npz'); X, Y, Z = T['X'], T['Y'], T['Z']
M = json.loads((HERE / '.cache/scena.json').read_text())['meshes']
sk = lambda pts: [(round(x / U, 2), round(-y / U, 2)) for x, y in pts]

def smooth(line, step=2., half=5):
    """vyhladí zoubky z mřížky terénu: převzorkování a klouzavý průměr; konce otevřených čar zůstávají"""
    if line.length < 4 * step: return line
    pts = np.array([line.interpolate(d).coords[0] for d in np.linspace(0, line.length, int(line.length / step) + 1)])
    ker = np.ones(2 * half + 1) / (2 * half + 1)
    for _ in range(2):
        if line.is_ring:
            ring = pts[:-1]
            pad = np.pad(ring, ((half, half), (0, 0)), 'wrap')
            ring = np.c_[[np.convolve(pad[:, k], ker, 'valid') for k in (0, 1)]].T
            pts = np.vstack([ring, ring[:1]])
        else:
            pad = np.pad(pts, ((half, half), (0, 0)), 'reflect', reflect_type='odd')
            pts = np.c_[[np.convolve(pad[:, k], ker, 'valid') for k in (0, 1)]].T
    return LineString(pts)

def clip(geom, tol=.25, soft=False):
    if soft: geom = unary_union([smooth(l) for l in getattr(geom, 'geoms', [geom])])
    g = geom.simplify(tol).intersection(WIN)
    return [[[round(a, 2), round(b, 2)] for a, b in p.coords] for p in getattr(g, 'geoms', [g])
            if p.geom_type == 'LineString' and p.length > 3]

def contour(level):
    segs = []
    low = Z < level
    mixed = np.argwhere((low[:-1, :-1] != low[1:, :-1]) | (low[:-1, :-1] != low[:-1, 1:]) | (low[:-1, :-1] != low[1:, 1:]))
    for i, j in mixed:
        c = [(X[i], Y[j], Z[i, j]), (X[i+1], Y[j], Z[i+1, j]), (X[i+1], Y[j+1], Z[i+1, j+1]), (X[i], Y[j+1], Z[i, j+1])]
        q = []
        for a, b in zip(c, c[1:] + c[:1]):
            if (a[2] < level) != (b[2] < level):
                t = (level - a[2]) / (b[2] - a[2])
                q.append((round(float(a[0] + t * (b[0] - a[0])), 4), round(float(a[1] + t * (b[1] - a[1])), 4)))
        segs += [LineString(sk(q[k:k+2])) for k in range(0, len(q) - 1, 2) if q[k] != q[k+1]]
    if not segs: return []
    return clip(linemerge(segs), .6, soft=True)

def outline(names):
    """půdorysný obrys horních ploch pojmenovaných pásů"""
    polys = [Polygon(sk([v[a][:2] for a in f])) for g, n, k, v, fs in M if n in names for f in fs]
    return unary_union([p.buffer(.05) for p in polys if p.is_valid and p.area > .5]).buffer(-.05)

road = outline(('Cesta k bráně', 'Cesta na Voskovice'))
deck = outline(('Mostovka',))
road = road.buffer(4).buffer(-8).buffer(4)      # bez zoubků v lomech
edges = road.difference(deck).boundary
bx0, by0, bx1, by1 = deck.bounds
garden = outline(('Zahradní opěrná zeď',))
braced = outline(('Zahradní opěrná zeď', 'Zahradní opěráky'))
def ring(g):
    g = g.buffer(1.5, join_style=2).buffer(-1.5, join_style=2)          # slepí škvíry mezi úseky zdi
    g = max(getattr(g, 'geoms', [g]), key=lambda p: p.area)
    return [[round(a, 2), round(b, 2)] for a, b in g.simplify(.5).exterior.coords]
out = {
    'garden_wall': ring(garden),
    'garden_braced': ring(braced),
    'contours': [[h, p] for h in range(-30, 15) if h != WL for p in contour(h)],
    'banks': contour(WL),
    'road': clip(edges, .3),
    'bridge': {'x': round((bx0 + bx1) / 2, 2), 'y0': round(by0, 2), 'y1': round(by1, 2), 'half': round((bx1 - bx0) / 2, 2)},
}
(HERE.parent / 'plan/generator/data/teren-model.json').write_text(json.dumps(out, separators=(',', ':')) + '\n')
print('vrstevnice', len(out['contours']), 'břehy', len(out['banks']), 'cesta', len(out['road']), 'most', out['bridge'])
