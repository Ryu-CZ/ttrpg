# usage (venv with shapely): python -B mereni.py <grid.pkl from mrizka.py> [v1-jadro|v2-etapa1-2|v3-etapa3]
import json, math, sys, pickle, os
sys.dont_write_bytecode = True
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../maps'))
sys.path.insert(0, ROOT + '/nastroje')
import sraz
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union
G = pickle.load(open(sys.argv[1], 'rb')); g, X0, Y0, D = G['grid'], G['X0'], G['Y0'], G['D']
def h(p):
    u, v = (p[0] - X0) / D, (p[1] - Y0) / D; i, j = int(u), int(v); a, b = u - i, v - j
    return (g[j][i]*(1-a)*(1-b) + g[j][i+1]*a*(1-b) + g[j+1][i]*(1-a)*b + g[j+1][i+1]*a*b)
M = LineString(sraz.M); TOP = LineString(sraz.TOP); lens = Polygon(sraz.FACES[0]['top'] + sraz.FACES[0]['foot'])
d = json.load(open(ROOT + '/svicov-plan-%s.excalidraw' % (sys.argv[2] if len(sys.argv) > 2 else 'v1-jadro')))
def line(e): return LineString([((e['x'] + p[0]) / 4, (e['y'] + p[1]) / 4) for p in e['points']])
con = [(e['customData']['vyska'], line(e)) for e in d['elements'] if e['id'].startswith('vrst-') and e['type'] == 'line']
U = 0.12
def row(label, p, n):
    at = lambda t: (p[0] + n[0]*t, p[1] + n[1]*t)
    ray = LineString([p, at(60)])
    i = ray.intersection(TOP); gap = None
    if not i.is_empty: gap = min(Point(p).distance(q) for q in getattr(i, 'geoms', [i]))
    near = Point(p).distance(TOP)
    cnt = None
    if gap is not None:
        hs = [h(at(gap*k/40)) for k in range(41)]
        cnt = sum(1 for L in range(-10, 14) if min(hs) < L <= max(hs))
    w = None
    li = ray.intersection(lens)
    if not li.is_empty:
        w = max(Point(p).distance(Point(c)) for q in getattr(li, 'geoms', [li]) for c in q.coords)
    # first terrain level below the crown along the ray, first drawn contour crossing
    h0 = h(at(1.0)); first = None; prev = h0; t = 1.0
    while t < 60:
        t += 0.1; z = h(at(t))
        if math.floor(z) < math.floor(prev): first = (math.floor(prev), t*U); break
        prev = z
    drawn = []
    for lv, c in con:
        x = ray.intersection(c)
        if not x.is_empty: drawn += [(Point(p).distance(q)*U, lv) for q in getattr(x, 'geoms', [x])]
    drawn = min(drawn) if drawn else None
    f = lambda v, k=2: '–' if v is None else ('%.*f' % (k, v)).replace('.', ',')
    print('| %s | (%s; %s) | %s | %s | %s | %s | %s | %s | %s | %s |' % (label, f(p[0],1), f(p[1],1),
        f(None if gap is None else near*U), '–' if cnt is None else cnt, f(h(p)), f(h(at(1/U))), f(h(at(3/U))),
        f(None if w is None else w*U),
        '–' if first is None else '%d v %s m' % (first[0], f(first[1])), '–' if drawn is None else '%d v %s m' % (drawn[1], f(drawn[0]))))
    return near*U if gap is not None else None
print('| Bod | souřadnice | mezera M–hrana (m) | vrstevnic M–hrana | výška na M | +1 m | +3 m | pata čočky od M (m) | 1. hladina pole pod korunou | 1. kreslená vrstevnice na paprsku |')
print('|---|---|---|---|---|---|---|---|---|---|')
TC, R = sraz.TC, sraz.TR_O
j = sraz.M[26]; ja = math.degrees(math.atan2(j[1]-TC[1], j[0]-TC[0]))
for a in list(range(150, int(ja), -10)):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    row('věž %d°%s' % (a, ' (jih)' if a == 90 else ''), (TC[0]+R*c, TC[1]+R*s), (c, s))
c, s = math.cos(math.radians(45)), math.sin(math.radians(45)); row('věž 45° (JV)', (TC[0]+R*c, TC[1]+R*s), (c, s))
def on(a, b, t):
    u = sraz.jih.unit(a, b); return (a[0]+u[0]*t, a[1]+u[1]*t), (-u[1], u[0])
a, b = j, (112.0, 54.0); p, n = on(a, b, 0.5*math.dist(a, b)); row('běh 2: prodloužení k věži', p, n)
for k, (a, b, t) in enumerate((((112,54),(137,48),0.5),((112,54),(137,48),25.2))):
    p, n = on(a, b, t); row('běh 2: +%s m od (112; 54)' % ('0,1' if k == 0 else '3,0'), p, n)
p, n = on((112,54),(137,48),12.8); row('běh 2: střed líce', p, n)
p, n = on((137,48),(139.8,47.35),1.4); row('u rohu (140; 45)', p, n)
for t in (0.12, 0.5, 0.88):
    a, b = (139.8,48.2),(171.2,55.5); p, n = on(a, b, t*math.dist(a,b)); row('vstupní zeď %d %%' % (t*100), p, n)
a, b = (170.5,65.5), sraz.M[-1]
for t in (0.1, 0.5, 0.85):
    p, n = on(a, b, t*math.dist(a,b)); row('brána líc %d %%' % (t*100), p, n)
# dense maxima
ring_end = M.project(Point(j)); end = M.project(Point(139.8, 47.35))
for nm, lo, hi in (('oblouk věže', 0, ring_end), ('běh 2', ring_end, end)):
    gm = 0; cmax = 0
    for k in range(int((hi-lo)/0.5)+1):
        p = M.interpolate(lo+k*0.5); q = TOP.interpolate(TOP.project(p)); gm = max(gm, p.distance(TOP)*U)
        hs = [h((p.x+(q.x-p.x)*m/20, p.y+(q.y-p.y)*m/20)) for m in range(21)]
        cmax = max(cmax, sum(1 for L in range(-10, 14) if min(hs) < L <= max(hs)))
    print('HUSTĚ %s (krok 0,06 m): max mezera %.3f m, max počet hladin mezi M a hranou %d' % (nm, gm, cmax))
# drawn contours inside the strip between M and TOP (outside masonry)
strip = Polygon(list(M.coords)[:-4] + list(TOP.coords)[::-1])
bad = [(lv, round(c.intersection(strip).length, 2)) for lv, c in con if c.intersection(strip).length > 0.01]
print('pás M–hrana platný', strip.is_valid, 'kreslené vrstevnice v pásu:', bad)
inl = [(lv, round(c.intersection(lens.buffer(-0.1)).length, 2)) for lv, c in con if c.intersection(lens.buffer(-0.1)).length > 0.01]
print('kreslené vrstevnice uvnitř čočky:', inl)
# region and levels
reg = sraz.EAST + sraz.NORTH + sraz.WEST
print('NORTH+WEST+EAST bez křížení:', LineString(sraz.NORTH + sraz.WEST).is_simple)
ends = []
for lv, c in con:
    for q in (c.coords[0], c.coords[-1]):
        q = Point(q); dist = q.distance(lens.exterior)
        if dist < 0.6: ends.append((lv, round(q.x,1), round(q.y,1), round(M.distance(q)*U,2), round(dist,3)))
print('konce vrstevnic na obrysu čočky (hladina, x, y, vzd. od M m, mezera j):')
for e in sorted(ends, key=lambda e: e[1]): print('  ', e)
# drawn masonry faces against M, the lens top and the drawn scalloped edge
els = [e for e in d['elements'] if e['type'] == 'line']
wall = unary_union([(line(e)) for e in els if e['id'].startswith('zdivo') and '-lic-' in e['id']])
hr = (line(next(e for e in els if e['id'] == 'skala-hrana-sraz')))
top = TOP
# along M up to the entrance-wall corner
end = M.project(Point(139.8, 47.35))
ring_end = M.project(Point(sraz.M[26]))
print('M length to ring junction %.1f, to corner %.1f' % (ring_end, end))
for name, a, b in (('věž', 0, ring_end), ('běh 2', ring_end, end)):
    w1 = w2 = w3 = 0; mn = 9
    for i in range(int((b - a) / 0.5) + 1):
        p = M.interpolate(a + i * 0.5)
        q = wall.interpolate(wall.project(p))            # nearest drawn masonry face
        w1 = max(w1, p.distance(wall)); w2 = max(w2, q.distance(top)); w3 = max(w3, q.distance(hr))
    print('%s: max M->kreslené zdivo %.3f j (%.3f m); zdivo->TOP %.3f j (%.3f m); zdivo->kreslená hrana %.3f j (%.3f m)' % (name, w1, w1*.12, w2, w2*.12, w3, w3*.12))
v = sorted(wall.interpolate(wall.project(M.interpolate(k * 0.5))).distance(hr) * U for k in range(int(end / 0.5) + 1))
print('zdivo -> kreslená vlnovka (m): min %.3f medián %.3f max %.3f; do 0,2 m %.0f %% bodů' % (v[0], v[len(v)//2], v[-1], 100 * sum(x <= 0.2 for x in v) / len(v)))
