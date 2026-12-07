"""Export geometrie v4 z neměněných podkladů; souřadnice náčrtu až do vytvoření sítí."""
import json
import math
import os
from pathlib import Path
import runpy
import sys

import numpy as np
from shapely import constrained_delaunay_triangles, set_precision
from shapely.geometry import LineString, Point, Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import nearest_points, unary_union

from vysky import KOTY

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / 'model3d/.cache'
GEN = ROOT / 'maps/nastroje'
TERRAIN = ROOT / 'work/008-teren-sever/build/teren-s.excalidraw'
terrain = json.loads(TERRAIN.read_text())
os.chdir(GEN)
os.environ['ETAPY'] = str(GEN / 'etapa4.py')
sys.path.insert(0, str(GEN))
sys.argv[1:] = [str(TERRAIN), str(CACHE / 'kontrolni-plan.json')]
g = runpy.run_path(str(GEN / 'draw.py'))
os.chdir(CACHE.parent)

def src(k):
    return g[k]

def h(k):
    value, _ = KOTY[k]
    return float(src(value) if isinstance(value, str) else value)

U = src('UNIT_M')
ref = terrain['svicov_hill']['z_ref']
south = terrain['svicov_south']
field = np.load(ROOT / 'work/008-teren-sever/build/mrizka-008.npy')
assert field.shape == (481, 331)
# Mřížka 008 je terén 007 se severní korekcí (stejná jako v4).
x0, y0, step = -230, -460, 2

def ground(x, y):
    i = max(0, min((x - x0) / step, field.shape[1] - 1.00001))
    j = max(0, min((y - y0) / step, field.shape[0] - 1.00001))
    a, b = int(i), int(j)
    u, v = i - a, j - b
    # Stejné rozdělení čtyřúhelníku jako v síti.
    p, q, r, s = field[b, a], field[b, a+1], field[b+1, a+1], field[b+1, a]
    return float(p + (q - p)*u + (r - q)*v if u >= v else p + (r - s)*u + (s - p)*v) - ref

def xyz(x, y, z):
    return [round(x * U, 6), round(-y * U, 6), round(z, 6)]

def parts(poly):
    if poly.geom_type == 'Polygon' and not poly.is_empty:
        yield poly
    elif hasattr(poly, 'geoms'):
        for p in poly.geoms:
            yield from parts(p)

checks = []
meshes = []
failed = False

def add(group, name, kind, vs, fs):
    meshes.append((group, name, kind, [xyz(*p) for p in vs], fs))

def solid(group, name, geom, lo, hi, kind='zdivo', plan=None, direct_ground=False):
    """Extruze s funkcí výšky spodku a vršku; víčka jsou triangulována i u polygonu s děrami."""
    global failed
    vs, fs = [], []
    raw = unary_union(list(parts(geom)))
    if raw.is_empty:
        raise ValueError(name + ': prázdný polygon')
    poly = set_precision(raw.buffer(0), .0001)
    if plan:
        # Polygonální prach z průniků (šířka desetiny mm) nemá stavební obrys.
        expected = set_precision(raw, .000001) if plan is True else plan
        iou = poly.intersection(expected).area/poly.union(expected).area
        delta = poly.boundary.hausdorff_distance(expected.boundary) * U
        checks.append(f'{name}: IoU {iou:.5f}; obrys Δmax {delta:.4f} m')
        failed |= delta > .20
    elevations = []
    gaps = []
    if direct_ground:
        # Podélné dělení paty, aby dlouhé tětivy nepřemostily prohlubeň.
        poly = poly.segmentize(step)
    bottom = lo if callable(lo) else lambda x, y: lo
    top = hi if callable(hi) else lambda x, y: hi
    for p in parts(poly):
        p = orient(p, 1)
        bm = {}
        def index(x, y, side):
            k = x, y, side
            if k not in bm:
                low, high = bottom(x, y), top(x, y)
                if side == 0 and direct_ground:
                    gaps.append(low - ground(x, y))
                if side:
                    elevations.append(high)
                bm[k] = len(vs)
                vs.append((x, y, max(low + .003, high) if side else low))
            return bm[k]
        for tri in constrained_delaunay_triangles(p).geoms:
            c = list(orient(tri, 1).exterior.coords)[:-1]
            fs.extend(([index(*r, 0) for r in c], [index(*r, 1) for r in c[::-1]]))
        for ring in [p.exterior, *p.interiors]:
            c = list(ring.coords)
            for a, b in zip(c, c[1:]):
                if direct_ground:
                    for t in (.25, .5, .75):
                        x,y = (a[k]+(b[k]-a[k])*t for k in range(2))
                        gaps.append((1-t)*bottom(*a)+t*bottom(*b)-ground(x,y))
                fs.append([index(*b, 0), index(*a, 0), index(*a, 1), index(*b, 1)])
    add(group, name, kind, vs, fs)
    if gaps:
        gap = max(gaps)
        checks.append(f'{name}: pata minus terén (vzorky hran) max {gap:+.3f} m')
        failed |= gap > .01
    return max(elevations)

def founded(x, y):
    return ground(x, y) - .35

def quota(key, measured):
    global failed
    expected = h(key)
    delta = abs(measured - expected)
    checks.append(f'{key}: model {measured:+.3f} / výkres {expected:+.3f} m; Δ {delta:.3f} ({KOTY[key][1]})')
    failed |= delta > .10

def loft(group, name, levels, kind='střecha'):
    """Uzavřený plášť ze stejně indexovaných smyček; poslední smyčka smí být jeden vrchol."""
    vs, fs = [], []
    ids = []
    for points, z in levels:
        ids.append(list(range(len(vs), len(vs) + len(points))))
        vs.extend((x, y, z) for x, y in points)
    fs.append(ids[0])
    for low, high in zip(ids, ids[1:]):
        if len(high) == 1:
            fs.extend([b, a, high[0]] for a, b in zip(low, low[1:] + low[:1]))
        else:
            assert len(high) == len(low)
            fs.extend([low[(i+1)%len(low)], a, high[i], high[(i+1)%len(low)]] for i, a in enumerate(low))
    if len(ids[-1]) > 1:
        fs.append(ids[-1][::-1])
    add(group, name, kind, vs, fs)

def ring(c, r, n=96):
    return [(c[0]+r*math.cos(2*math.pi*i/n), c[1]+r*math.sin(2*math.pi*i/n)) for i in range(n)]

def relief():
    # Plná mřížka 008 (0,24 m), celistvá síť s uzavřenou podešví.
    xs = list(range(-230, 431, 2))
    ys = list(range(-460, 501, 2))
    xs = sorted(set(xs))
    nx, ny = len(xs), len(ys)
    vs = [(x,y,ground(x,y)) for y in ys for x in xs]
    fs = []
    for j in range(ny-1):
        for i in range(nx-1):
            a = j * nx + i
            fs += [[a, a+nx+1, a+1], [a, a+nx, a+nx+1]]
    rim = ([i for i in range(nx)] + [j*nx+nx-1 for j in range(1, ny)]
           + [(ny-1)*nx+i for i in range(nx-2,-1,-1)] + [j*nx for j in range(ny-2,0,-1)])
    n = len(vs)
    vs.extend((vs[i][0], vs[i][1], float(field.min()) - ref - 2) for i in rim)
    fs.append(list(range(n,n+len(rim))))
    fs.extend([a,b,n+(i+1)%len(rim),n+i] for i,(a,b) in enumerate(zip(rim,rim[1:]+rim[:1])))
    add('Krajina', 'Skalní ostroh a údolí', 'terén', vs, fs)

relief()
axis = LineString(south['axis'])
br = south['bridge']
j0 = axis.project(Point(south['axis'][south['j0_index']]))
zs = south['level']['j0'] - ref
ze = south['level']['j8'] - ref
water_z = lambda x, y: zs + (ze - zs)*max(0., axis.project(Point(x,y))-j0)/(axis.length-j0)
solid('Krajina', 'Řeka', axis.buffer(8, cap_style=2).intersection(box(-230,-460,430,500)),
      lambda x,y: water_z(x,y)-.25, water_z, 'voda')
deck = Polygon(br['deck'])
zdeck = br['deck_level'] - ref
solid('Most', 'Mostovka', deck, zdeck - h('most tloušťka'), zdeck, plan=True)
for i, point in enumerate((br['castle_end'], br['village_end'])):
    seat = deck.intersection(Point(point).buffer(10))
    solid('Most', f'Opěra {i+1}', seat, founded, zdeck - h('most tloušťka'), direct_ground=True)

tc = src('TC')
ro, ri = src('TR_O'), src('TR_I')
tower = Polygon(ring(tc, ro))
stone = Polygon(ring(tc, ro), [ring(tc,ri)])
main = src('CURTAIN_CROWN').difference(tower.buffer(.10)).difference(src('E4_GATES'))
# V západní knihovně nahradí korunu plášť, nikoli cimbuří.
quota('hradba', solid('Hradby', 'Koruna hradeb jádra', main, founded, h('hradba'),
                     plan=True, direct_ground=True))
added = src('_curtain_addition')()
outer = unary_union([main, added])
near = src('CURTAIN_CROWN').boundary
def batter(x,y):
    p = Point(x,y)
    a, b = p.distance(near), p.distance(outer.boundary)
    if a+b < .001:
        return h('příkos')
    return h('příkos') + (ground(x,y) - h('příkos'))*a/(a+b)
solid('Hradby', 'Příkos od terénu po svislý líc', added, founded, batter, plan=True, direct_ground=True)
covered = unary_union([src('LIB_SHELL').convex_hull, src('DU_FOOT'),
                       src('LW_OUT'), src('_t1_build')()[0]])
for i, run in enumerate(src('_CURTAIN_RUNS')):
    for a,b in zip(run,run[1:]):
        line = LineString([a,b])
        band = line.buffer(4,cap_style=2).intersection(main)
        if band.is_empty:
            continue
        for j in range(1, int(line.length*U/1.85)):
            post = LineString([line.interpolate(j*1.85/U), line.interpolate((j*1.85+.9)/U)]).buffer(
                .16/U, cap_style=2).intersection(band)
            if post.intersects(covered) or post.distance(src('LW_OUT')) < .4/U:
                continue
            if post.area > 1:
                solid('Hradby', f'Cimbuří {i+1}.{len(meshes)}', post,
                      h('hradba')-.08, h('cimbuří'))
for ident, name, key in [('RET','Opěrná zeď předhradí','opěrná zeď převýšení'),
                         ('ENTR','Nízká zeď k bráně','zahradní zeď převýšení')]:
    solid('Hradby', name, src(ident), founded, lambda x,y: ground(x,y)+h(key),
          plan=True, direct_ground=True)
foot = src('XFOOT') / U
loft('Hlavní věž','Příkos věže',[(ring(tc,foot), min(h('věž pata')-.4, min(ground(*p) for p in ring(tc,foot))-.35)),
     (ring(tc,foot), h('věž pata')), (ring(tc,ro), h('věž příkos'))], 'zdivo')
quota('věž koruna', solid('Hlavní věž', 'Románský plášť', stone, h('věž příkos'), h('věž koruna'), plan=True))
solid('Hlavní věž','Bedněná nástavba',Polygon(ring(tc,src('GX')/U)),h('věž koruna'),h('věž okap'))
loft('Hlavní věž','Stanová střecha',[(ring(tc,src('EXV')/U),h('věž okap')),
     (ring(tc,src('ZX')/U), h('věž zlom')),([tc],h('věž špice'))])
quota('věž špice', max(p[2] for p in meshes[-1][3]))
solid('Hlavní věž','Makovice',Polygon(ring(tc,.23/U,16)),h('věž špice'),h('věž makovice'))
solid('Studna','Kamenná obruba',src('WELL'),founded,h('studna'),plan=True,direct_ground=True)

exec(Path('budovy.py').read_text())
def save(panels=None):
    (CACHE/'scena.json').write_text(json.dumps(dict(meshes=meshes, checks=checks, failed=failed,
                                                   panels=panels or {}), separators=(',',':')))

if __name__ == '__main__':
    exec(Path('prekryvy.py').read_text())
    save(panels)
