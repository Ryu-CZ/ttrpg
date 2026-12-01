"""R2-1c: at which angle could the turret door to the courtyard stand? Run from maps/nastroje: dvere.py <terrain> <tmp dir>"""
import contextlib, io, math, os, runpy, sys
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union
os.environ['ETAPY'] = 'etapa3.py'
TER, TMP = sys.argv[1], sys.argv[2]
sys.argv = ['draw.py', TER, os.path.join(TMP, 'm.excalidraw')]
with contextlib.redirect_stdout(io.StringIO()): V = runpy.run_path(os.path.abspath('draw.py'))
P, TC, R, r, M = V['P'], V['TUR_C'], V['TUR_R'], V['TUR_r'], V['UNIT_M']
def D(th, s, w):
    c, sn = math.cos(math.radians(th)), math.sin(math.radians(th))
    return P(TC[0] + c * s - sn * w, TC[1] + sn * s + c * w)
tur = V['uoct'](TC, R)
walls = {'hradba a stare zdi': V['MAIN'].difference(tur.buffer(0.05)), 'knihovna': V['LIB_SHELL'].difference(tur.buffer(0.3)),
         'operaky a pilire': unary_union(V['LW_PIERS'] + [V['LW_BUTT']]), 'podpora kridla': V['LW_SUPP']}
ground = unary_union(list(walls.values()) + [tur, V['FOOTPRINT'].difference(tur.buffer(0.5)) if False else tur])
W = 0.9 / M
free = Polygon([(-120, -330), (140, -330), (140, -120), (-120, -120)]).difference(ground)
core = free.buffer(-W / 2 + 0.02)                       # centre line of a 0.9 m wide passage
courtyard = Point(55.0, -200.0)
comp = [g for g in getattr(core, 'geoms', [core]) if g.distance(courtyard) < 0.1]
assert comp
rows = []
for th in range(0, 360):
    a = math.degrees(math.asin(W / 2 / r))
    face = R * math.cos(math.pi / 8) / math.cos(math.radians((th + 22.5) % 45 - 22.5))     # octagon radius at th
    out = max(R * math.cos(math.pi / 8) / math.cos(math.radians((th + d + 22.5) % 45 - 22.5)) * math.cos(math.radians(d))
              for d in (-14, -7, 0, 7, 14))
    # doorway through the wall and the clear space of 0.9 x 0.9 m in front of it (leaf opening outwards)
    way = Polygon([D(th, r + 0.2, -W / 2), D(th, out + W, -W / 2), D(th, out + W, W / 2), D(th, r + 0.2, W / 2)]).difference(tur)
    hit = {n: way.intersection(g).area * M * M for n, g in walls.items()}
    hit = {n: round(v, 2) for n, v in hit.items() if v > 0.005}
    link = comp[0].distance(Point(D(th, out + W / 2 + 0.3, 0))) < 0.5
    landing = not ((th - a - 156) % 360 <= (334 - 156) - 2 * a)
    rows.append((th, a, landing, hit, link))
a = rows[0][1]
print('polovicni uhel dveri 0,9 m:', round(a, 1), '| stred mimo podestu jen v', round(156 + a, 1), 'az', round(334 - a, 1))
def runs(sel):
    out, start = [], None
    for th, *_ in rows:
        ok = sel(rows[th])
        if ok and start is None: start = th
        if not ok and start is not None: out.append((start, th - 1)); start = None
    if start is not None: out.append((start, 359))
    return out
print('volny vystup 0,9 x 0,9 m a spojeni s dvorem (bez ohledu na podestu):', runs(lambda x: not x[3] and x[4]))
print('dvere cele mimo podestu:', runs(lambda x: not x[2]))
print('oboji zaroven:', runs(lambda x: not x[2] and not x[3] and x[4]))
for th in (125, 178, 190, 205, 225, 245, 270, 290, 312):
    _, _, land, hit, link = rows[th]
    print(f'  {th:3d} deg: pod podestou {land} | pred dvermi zasahuje (m2) {hit} | spojeni s dvorem {link}')
