"""Export geometrie v4 z neměněných podkladů; souřadnice náčrtu až do vytvoření sítí."""
import json
import math
import os
from pathlib import Path
import runpy
import sys

import numpy as np
from shapely import constrained_delaunay_triangles, set_precision, union_all
from shapely.geometry import LineString, Point, Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import nearest_points, polygonize, unary_union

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

def solid(group, name, geom, lo, hi, kind='zdivo', direct_ground=False, seams=()):
    """Extruze s funkcí výšky spodku a vršku; víčka jsou triangulována i u polygonu s děrami."""
    global failed
    vs, fs = [], []
    raw = unary_union(list(parts(geom)))
    if raw.is_empty:
        raise ValueError(name + ': prázdný polygon')
    poly = set_precision(raw.buffer(0), .0001)
    elevations = []
    gaps = []
    if direct_ground:
        # Podélné dělení paty, aby dlouhé tětivy nepřemostily prohlubeň.
        poly = poly.segmentize(step)
    bottom = lo if callable(lo) else lambda x, y: lo
    top = hi if callable(hi) else lambda x, y: hi
    boundary_faces = {}
    bm = {}
    if seams:
        edges = union_all([poly.boundary, *seams], grid_size=.0001)
        cells = [p for p in polygonize(edges) if poly.covers(p.representative_point())]
    else:
        cells = list(parts(poly))
    for p in cells:
        p = orient(p, 1)
        def index(x, y, side):
            k = round(x, 9), round(y, 9), side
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
                    # Maximum na zlomech triangulované mřížky, ne jen u vzorků.
                    for start,end,origin in ((a[0],b[0],x0),(a[1],b[1],y0),
                                             (a[0]-a[1],b[0]-b[1],x0-y0)):
                        for j in range(math.floor((min(start,end)-origin)/step)+1,
                                       math.ceil((max(start,end)-origin)/step)):
                            t=(origin+j*step-start)/(end-start)
                            x,y=(a[k]+(b[k]-a[k])*t for k in range(2))
                            gaps.append((1-t)*bottom(*a)+t*bottom(*b)-ground(x,y))
                ia, ib = index(*a, 0), index(*b, 0)
                edge = tuple(sorted((ia, ib)))
                if edge in boundary_faces:
                    del boundary_faces[edge]
                else:
                    boundary_faces[edge] = [ib, ia, index(*a, 1), index(*b, 1)]
    fs.extend(boundary_faces.values())
    add(group, name, kind, vs, fs)
    if gaps:
        gap = max(gaps)
        checks.append(f'{name}: pata minus terén (hrany v lomech mřížky) max {gap:+.3f} m')
        failed |= gap > .01
    return max(elevations)

def founded(x, y):
    return ground(x, y) - .35

def quota(key, measured):
    global failed
    expected = h(key)
    delta = abs(measured - expected)
    checks.append(f'{key}: model {measured:+.3f} / stavební konstanta {expected:+.3f} m; Δ {delta:.3f} ({KOTY[key][1]})')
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
solid('Most', 'Mostovka', deck, zdeck - h('most tloušťka'), zdeck)
for i, point in enumerate((br['castle_end'], br['village_end'])):
    seat = deck.intersection(Point(point).buffer(10))
    solid('Most', f'Opěra {i+1}', seat, founded, zdeck - h('most tloušťka'), direct_ground=True)

# Schématické zábradlí po obou dlouhých hranách mostovky.
for j,(a,b) in enumerate(((br['deck'][0],br['deck'][1]),(br['deck'][3],br['deck'][2])),1):
    side=LineString([a,b])
    rail=side.buffer(.065/U,cap_style=2).intersection(deck)
    solid('Most',f'Madlo {j}',rail,zdeck+.95,zdeck+1.07)
    for i in range(7):
        p=side.interpolate(.035+i*.155,normalized=True)
        solid('Most',f'Sloupek mostu {j}.{i+1}',p.buffer(.095/U,quad_segs=2).intersection(deck),
              zdeck-.008,zdeck+1.03)

tc = src('TC')
ro, ri = src('TR_O'), src('TR_I')
tower = Polygon(ring(tc, ro))
stone = Polygon(ring(tc, ro), [ring(tc,ri)])
main = src('CURTAIN_CROWN').difference(tower.buffer(.06/U)).difference(src('E4_GATES'))
# V4 zachovává v kresbě i tětivy původního vnějšího líce věže.
# Odebereme tenké zbytkové čočky mezi těmito tětivami a výřezem,
# nikoli skutečné navazující úseky hradby.
near_tower=tower.buffer(.45/U)
cleanup=main.buffer(-.09/U,join_style=2).buffer(.09/U,join_style=2)
main=main.difference(near_tower).union(cleanup.intersection(near_tower)).simplify(.018/U)
main=main.difference(tower.buffer(.06/U))
# V západní knihovně nahradí korunu plášť, nikoli cimbuří.
# Definitivní síť koruny vznikne po odečtení pláště knihovny.
# Vrátit jen styk dvou skutečných úseků hradby s věží, nikoli čočky
# po původním výřezu. Spára končí přesně na polygonu dříku.
tongue=main.buffer(.085/U,join_style=2).intersection(tower.buffer(.065/U)).difference(tower)
main=main.union(tongue).difference(tower)
crown_foot=src('CURTAIN_CROWN')
raw_toe=src('_curtain_addition')()
# Drobné trhlinky uvnitř pásu i na styku se zdí uzavře zasunutí
# pod líc; 4 cm nestačí na přemostění žádného průchodu z v4.
lap=.04/U
added=raw_toe.buffer(lap,join_style=2).buffer(-lap,join_style=2)
added=added.union(raw_toe.buffer(lap,join_style=2).intersection(crown_foot))
added=added.difference(Polygon(ring(tc,src('XFOOT')/U)).buffer(-lap))
# Nosná šířka běžného příčného profilu pokračuje až do koncového řezu.
# Výška se u vrat, rohů a opěrek nepřepočítává ze vzdálenosti od řezu.
from statistics import median
profiles=[]
for run in src('_CURTAIN_RUNS'):
    for a,b in zip(run,run[1:]):
        line=LineString([a,b])
        dx,dy=src('_unit')(a,b)
        normal=(dy,-dx)
        mid=line.interpolate(.5,normalized=True).coords[0]
        along=src('_along')
        if crown_foot.covers(Point(along(mid,normal,1))):
            normal=(-dy,dx)
        widths=[]
        for t in (.1,.25,.5,.75,.9):
            p=line.interpolate(t,normalized=True).coords[0]
            ray=LineString([along(p,normal,-1),along(p,normal,30)])
            width=ray.intersection(raw_toe).length
            if width>.25/U:
                widths.append(width)
        profiles.append((line,median(widths)))
def batter(x,y):
    p=Point(x,y)
    d=p.distance(crown_foot)
    nearby=sorted((line.distance(p),w) for line,w in profiles)[:2]
    # Spojitá interpolace šířky v lomech, bez přepnutí v jedné hraně sítě.
    (d0,w0),(d1,w1)=nearby
    t=max(0.,.5-(d1-d0)*U)
    k=min(1.,d/(w0*(1-t)+w1*t))
    return h('příkos')+(ground(x,y)-h('příkos'))*k
solid('Hradby', 'Příkos od terénu po svislý líc', added, founded, batter, direct_ground=True)
covered = unary_union([src('LIB_SHELL').convex_hull,
                       main.intersection(src('urect')(1,-21,src('E_GABLE'),12)),
                       src('DU_FOOT'),src('LW_OUT'),src('_t1_build')()[0]]).buffer(.2/U)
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
          direct_ground=True)
foot = src('XFOOT') / U
loft('Hlavní věž','Příkos věže',[(ring(tc,foot), min(h('věž pata')-.4, min(ground(*p) for p in ring(tc,foot))-.35)),
     (ring(tc,foot), h('věž pata')), (ring(tc,ro), h('věž příkos'))], 'zdivo')
# Plášť s vyvýšeným vstupem sestaví budovy.py po načtení operace walls().
solid('Hlavní věž','Bedněná nástavba',Polygon(ring(tc,src('GX')/U)),h('věž koruna'),h('věž okap'))
loft('Hlavní věž','Stanová střecha',[(ring(tc,src('EXV')/U,48),h('věž okap')),
     (ring(tc,src('ZX')/U,48), h('věž zlom')),([tc],h('věž špice'))])
quota('věž špice', max(p[2] for p in meshes[-1][3]))
solid('Hlavní věž','Tyč makovice',Polygon(ring(tc,h('makovice tyč poloměr')/U,12)),
      h('věž špice'),h('věž makovice'))
r=h('makovice koule poloměr')
zc=h('věž makovice')-h('makovice koule odsazení')
loft('Hlavní věž','Koule makovice',[(ring(tc,r*math.sin(math.pi*i/16)/U,32),
       zc-r*math.cos(math.pi*i/16)) for i in range(1,16)],'zdivo')
solid('Studna','Kamenná obruba',src('WELL'),founded,h('studna'),direct_ground=True)

exec(Path('budovy.py').read_text())
def save(panels=None):
    # Samostatná tělesa u terénu kotví graf kontaktů. Kontrola se vztahuje
    # ke skutečným vrcholům hotové sítě, nikoli k názvu nebo očekávané patě.
    below={n:True for g,n,k,vs,fs in meshes if g!='Krajina' and
           any(z<=ground(x/U,-y/U)+.017 for x,y,z in vs)}
    a,b=shopline.coords
    dx,dy=src('_unit')(a,b)
    normal=(-dy,dx)
    if shop.covers(Point(src('_along')(shopline.interpolate(.5,normalized=True).coords[0],normal,5))):
        normal=(-normal[0],-normal[1])
    below['_rays']=[
        (xyz(*src('_along')(shopline.interpolate(t,normalized=True).coords[0],normal,12),z),
         [-normal[0],normal[1],0],3.0) for t,z in ((.1,4.4),(.17,4.48),(.22,4.35))]
    (CACHE/'scena.json').write_text(json.dumps(dict(meshes=meshes, checks=checks, failed=bool(failed),
                                                   panels=panels or {}, anchors=below,
                                                   krajina=globals().get('krajina'),
                                                   rohy=globals().get('corner_levels',[])), separators=(',',':')))

if __name__ == '__main__':
    exec(Path('prekryvy.py').read_text())
    from kamery import CORNERS_XY
    corner_levels=[ground(x/U,-y/U) for x,y in CORNERS_XY]
    terrain=os.environ.get('SVICOV_TEREN')
    if terrain in ('014','014b','015'):
        from copy import deepcopy
        rock_revision=terrain in ('014b','015')
        cesta_015=terrain=='015'
        reference={}
        if rock_revision:
            original_meshes=meshes
            meshes=deepcopy(meshes)  # solid()/add() používají tentýž globální seznam.
            base=dict(globals(), checks=[], rock_revision=False, cesta_015=False, reference_only=True)
            try:
                exec(Path('krajina.py').read_text(), base)
                reference={m[1]:m for m in meshes if base['protected'](m)}
                reference_beds=base['foundation_edges']
                reference_ground=base['Z']
                if cesta_015:
                    meshes=deepcopy(original_meshes)
                    prev=dict(globals(), checks=[], cesta_015=False, reference_only=True)
                    exec(Path('krajina.py').read_text(), prev)
                    predchozi_teren=prev['Z']
                    del prev
            finally:
                meshes=original_meshes
            del base
        env=dict(globals(), reference_only=False)
        exec(Path('krajina.py').read_text(), env)
        ground, krajina, failed = env['ground'], env['krajina'], env['failed']
        panels = {}
    save(panels)
    if terrain=='017':
        runpy.run_path(str(ROOT/'model3d/teren_017.py'))
