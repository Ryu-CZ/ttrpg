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
s_j = M.project(Point(sraz.M[26])); s_c = M.project(Point(139.8, 47.35)); s_g = M.project(Point(170.5, 65.5))
print('skála sraz prvky:', [e['id'] for e in els if e['id'].startswith('skala') and 'sraz' in e['id']][:3],
      '| ostatní skála:', sum(e['id'].startswith('skala') for e in els))
# ends on masonry
ends = {}
for lv, i, c in con:
    for q in (c.coords[0], c.coords[-1]):
        p = Point(q)
        if p.distance(wall) <= 0.8 and M.distance(p) <= 1.6:
            s = M.project(p)
            w = 'věž' if s <= s_j + 0.3 else 'běh 2' if s <= s_c + 0.3 else 'vstupní zeď' if s <= s_g + 0.3 else 'brána'
            a = math.degrees(math.atan2(q[1] - TC[1], q[0] - TC[0]))
            ends.setdefault(w, []).append((lv, round(q[0], 1), round(q[1], 1), round(a) if w == 'věž' else None))
for w in ('věž', 'běh 2', 'vstupní zeď', 'brána'):
    e = sorted(ends.get(w, []), key=lambda t: t[1]); print(w, len(e), 'konců, čar', len(e), e)
# loose ends near the bluff (not on masonry, not on another rock element or sheet edge)
rock = unary_union([line(e) for e in els if e['id'].startswith('skala-hrana')])
loose = [(lv, tuple(round(v, 1) for v in q)) for lv, i, c in con for q in (c.coords[0], c.coords[-1])
         if -40 < q[0] < 190 and 45 < q[1] < 170 and Point(q).distance(wall) > 0.8 and c.coords[0] != c.coords[-1]]
print('volné konce v okolí srazu (x -40..190, y 45..170):', loose)
# first three contours below the tower, rays every 5 deg
print('úhel | (hladina, vzdál. od M m) | radiální rozestupy | kolmé rozestupy')
rad, per, first = [], [], []
for a in range(135, 44, -5):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); p = (TC[0] + sraz.TR_O * c, TC[1] + sraz.TR_O * s)
    ray = LineString([p, (p[0] + 80 * c, p[1] + 80 * s)]); hit = []
    for lv, i, l in con:
        x = ray.intersection(l)
        if not x.is_empty: hit += [(Point(p).distance(q), lv, l, q) for q in getattr(x, 'geoms', [x])]
    hit.sort(key=lambda t: t[0]); h3 = hit[:3]
    r = [(h3[k + 1][0] - h3[k][0]) * U for k in range(2)]; q = [h3[k][3].distance(h3[k + 1][2]) * U for k in range(2)]
    rad += [(v, a) for v in r]; per += [(v, a) for v in q]; first.append((h3[0][0] * U, a))
    print(a, [(h[1], round(h[0] * U, 2)) for h in h3], [round(v, 2) for v in r], [round(v, 2) for v in q])
for n, v in (('radiální', rad), ('kolmý', per), ('zeď–1. vrstevnice', first)):
    print(n, 'min %.2f m (%d°) max %.2f m (%d°)' % (*min(v), *max(v)))
# merged lines: samples of one contour closer than LIM to another one
for LIM in (0.8, 1.7, 2.5):
    close = []
    for k, (lv, i, c) in enumerate(con):
        for t in range(int(c.length * 2) + 1):
            p = c.interpolate(t / 2)
            if not (-40 < p.x < 190 and 45 < p.y < 170): continue
            for lv2, i2, c2 in con[k + 1:]:
                if i2.rsplit('-', 1)[0] != i.rsplit('-', 1)[0] and c2.distance(p) < LIM:
                    close.append((p.x, p.y, tuple(sorted((lv, lv2))), M.distance(p) * U))
    cl = []
    for x, y, pr, dm in close:
        for g in cl:
            if g['pr'] == pr and any(math.hypot(x - a, y - b) < 2 for a, b in g['pts']): g['pts'].append((x, y)); g['dm'].append(dm); break
        else: cl.append({'pr': pr, 'pts': [(x, y)], 'dm': [dm]})
    print('blíž než %.2f m:' % (LIM * U), [(g['pr'], 'x %.0f..%.0f' % (min(p[0] for p in g['pts']), max(p[0] for p in g['pts'])), 'y %.0f..%.0f' % (min(p[1] for p in g['pts']), max(p[1] for p in g['pts'])), 'délka~%.1f m' % (len(g['pts']) * 0.5 * U), 'od M %.2f–%.2f' % (min(g['dm']), max(g['dm']))) for g in cl if len(g['pts']) > 2])
