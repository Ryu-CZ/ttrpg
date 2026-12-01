# usage (venv with shapely): python -B mereni.py <path to map .excalidraw>
import json, math, sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../maps/nastroje')))
import sraz
from shapely.geometry import LineString, Point
from shapely.ops import unary_union
d = json.load(open(sys.argv[1])); U = 0.12
els = [e for e in d['elements'] if e['type'] == 'line']
line = lambda e: LineString([((e['x'] + p[0]) / 4, (e['y'] + p[1]) / 4) for p in e['points']])
wall = unary_union([line(e) for e in els if e['id'].startswith('zdivo') and '-lic-' in e['id']])
con = [(e['customData']['vyska'], e['id'], line(e)) for e in els if e['id'].startswith('vrst-')]
M = LineString(sraz.M); TC = sraz.TC
jw = Point(sraz.M[1]); s_w = M.project(jw)
s_150 = M.project(Point(TC[0] + sraz.TR_O * math.cos(math.radians(150)), TC[1] + sraz.TR_O * math.sin(math.radians(150))))
ends = {'běh 1': [], 'věž západ': []}
for lv, i, c in con:
    for q in (c.coords[0], c.coords[-1]):
        p = Point(q)
        if p.distance(wall) <= 0.8 and M.distance(p) <= 1.6:
            s = M.project(p)
            if s <= s_150:
                ends['běh 1' if s <= s_w + 0.3 else 'věž západ'].append((lv, round(q[0], 1), round(q[1], 1), i))
for k, v in ends.items(): print(k, len(v), 'konců:', v)
area = lambda x, y: -100 < x < 5 and -75 < y < 100
print('konce na líci severně od rohu / za rohem (x -100..-75):', [(lv, tuple(round(v, 1) for v in q)) for lv, i, c in con for q in (c.coords[0], c.coords[-1]) if -100 < q[0] < -74 and -75 < q[1] < -40 and Point(q).distance(wall) <= 0.8])
print('volné konce v oblasti:', [(lv, tuple(round(v, 1) for v in q)) for lv, i, c in con for q in (c.coords[0], c.coords[-1]) if area(*q) and Point(q).distance(wall) > 0.8 and c.coords[0] != c.coords[-1]])
# smallest spacing between different contours in the western area, 0.5 unit samples
near = []
for k, (lv, i, c) in enumerate(con):
    for t in range(int(c.length * 2) + 1):
        p = c.interpolate(t / 2)
        if not area(p.x, p.y): continue
        for lv2, i2, c2 in con[k + 1:] + con[:k]:
            if lv2 != lv:
                dd = c2.distance(p)
                if dd < 6: near.append((dd, p.x, p.y, lv, lv2))
# per point nearest neighbour
best = {}
for dd, x, y, a, b in near:
    key = (x, y)
    if key not in best or dd < best[key][0]: best[key] = (dd, a, b)
mins = sorted((v[0], k, v[1], v[2]) for k, v in best.items())
dist_wall = lambda k: M.distance(Point(k)) * U
for name, sel in (('celá oblast', mins), ('pás do 3 m od zdiva', [m for m in mins if dist_wall(m[1]) <= 3])):
    if sel:
        d0, k, a, b = sel[0]; print('nejmenší rozestup, %s: %.2f m u (%.0f; %.0f), hladiny %d/%d' % (name, d0 * U, *k, a, b))
for LIM in (0.8, 1.7, 2.5):
    cl = []
    for dd, (x, y), a, b in mins:
        if dd >= LIM: break
        pr = tuple(sorted((a, b)))
        for g in cl:
            if any(math.hypot(x - u, y - v) < 3 for u, v in g['pts']): g['pts'].append((x, y)); g['lv'] |= {a, b}; break
        else: cl.append({'lv': {a, b}, 'pts': [(x, y)]})
    print('blíž než %.2f m:' % (LIM * U), [(sorted(g['lv']), 'x %.0f..%.0f' % (min(p[0] for p in g['pts']), max(p[0] for p in g['pts'])), 'y %.0f..%.0f' % (min(p[1] for p in g['pts']), max(p[1] for p in g['pts'])), len(g['pts'])) for g in cl])
# same level, different pieces
same = []
for k, (lv, i, c) in enumerate(con):
    for lv2, i2, c2 in con[k + 1:]:
        if lv2 == lv and i.rsplit('-', 1)[0] != i2.rsplit('-', 1)[0] and any(area(*q) and c2.distance(Point(q)) < 1.7 for q in c.coords): same.append((lv, i, i2))
print('stejná hladina blíž než 0,2 m:', same)
# profile of drawn contours on normals from the wall
for name, s in [('běh 1 u rohu', s_w * 0.12), ('běh 1 1/3', s_w * 0.35), ('běh 1 2/3', s_w * 0.67), ('věž 200°', None), ('věž 180°', None), ('věž 160°', None)]:
    if s is None:
        a = math.radians(float(name.split()[1][:-1])); n = (math.cos(a), math.sin(a)); p = (TC[0] + sraz.TR_O * n[0], TC[1] + sraz.TR_O * n[1])
    else:
        q = M.interpolate(s); p = (q.x, q.y); u = sraz.jih.unit(sraz.M[0], sraz.M[1]); n = (-u[1], u[0])
    ray = LineString([p, (p[0] + 70 * n[0], p[1] + 70 * n[1])]); hit = []
    for lv, i, c in con:
        x = ray.intersection(c)
        if not x.is_empty: hit += [(round(Point(p).distance(g) * U, 2), lv) for g in getattr(x, 'geoms', [x])]
    print(name, '(vzdál. m, hladina):', sorted(hit)[:10])
