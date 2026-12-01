"""H2a check: buttresses of the north-west wing. Run from maps/nastroje: m_h2a.py <terrain> <tmp dir>"""
import math, os, runpy, sys
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union
os.environ['ETAPY'] = 'etapa3.py'
TER, TMP = sys.argv[1], sys.argv[2]
sys.argv = ['draw.py', TER, os.path.join(TMP, 'v3.excalidraw')]
V = runpy.run_path(os.path.join(os.getcwd(), 'draw.py'))
M, MAIN, LIB, SUP, BUT = (V[k] for k in ('UNIT_M', 'MAIN', 'LIB_SHELL', 'LW_SUPP', 'LW_BUTT'))
allm = unary_union(V['LW_PIERS'] + [BUT])
print('\n== H2a ==')
print('casti pilire+operaky', len(getattr(allm.buffer(0.005), 'geoms', [1])), '| operaky m2', round(BUT.area * M * M, 2))
for n, g in (('hradba', MAIN), ('knihovna', LIB), ('podpora', SUP)):
    print('prekryv s', n, 'm2', round(BUT.intersection(g).area * M * M, 4))
parts = list(getattr(allm.buffer(0.005, join_style=2), 'geoms', []))
parts.sort(key=lambda p: V['LW_PIERS'][0].centroid.distance(p))
for i, p in enumerate(parts):
    print('P%d: k hradbe m %.3f | ke knihovne %.3f | k podpore %.3f' % (i + 1, p.distance(MAIN) * M, p.distance(LIB) * M, p.distance(SUP) * M))
# remaining slots: free area next to the end buttresses that a 0.9 m circle cannot reach
solid = unary_union([MAIN, LIB, SUP, allm])
r = 0.45 / M
for i in (0, len(parts) - 1):
    w = parts[i].buffer(8)
    free = w.difference(solid)
    reach = free.buffer(0)  # opening of the whole free space
    big = w.buffer(3 * r).difference(solid).buffer(-r).buffer(r)
    slot = free.difference(big.buffer(0.05)).intersection(parts[i].buffer(1.0))
    sl = [q for q in getattr(slot, 'geoms', [slot]) if q.area * M * M > 0.01]
    print('P%d: uzka mista < 0,9 m u operaku (m2, stred)' % (i + 1), [(round(q.area * M * M, 3), (round(q.centroid.x, 1), round(q.centroid.y, 1))) for q in sl])
ax = [p.centroid for p in V['LW_PIERS']]
print('hloubka do dvora m', round(13 * M, 2), '| volno mezi operaky m',
      [round(parts[i].intersection(V['_lwr'](-20, -13, 140, -0.5)).distance(parts[i + 1].intersection(V['_lwr'](-20, -13, 140, -0.5))) * M, 2) for i in range(len(parts) - 1)])
print('studna m', round(BUT.distance(V['WELL']) * M, 2), '| sklad m', round(BUT.distance(unary_union([V['SK_FOOT'], V['SK_WALL']])) * M, 2))
L = {l[0]: l[1] for l in V['EXTRA_LINES']}
for i in ('dv-vez-dvur', 'e3-szk-dv'):
    if i + '-oblouk' in L:
        s = Polygon([L[i + '-kridlo'][0]] + L[i + '-oblouk'])
        print(i, 'vysec -> operaky m', round(s.distance(BUT) * M, 2), '| zaves -> operaky m', round(Point(L[i + '-kridlo'][0]).distance(BUT) * M, 2))
print('cary pres operaky:', [l[0] for l in V['EXTRA_LINES'] if len(l[1]) > 1 and LineString(l[1]).intersects(BUT.buffer(-0.2))])
for i, n in ((0, 'P1'), (1, 'P5')):
    e = V['_lw_end'][i]
    c = e.bounds
    print('prizdeni', n, 'm2', round(e.difference(V['_lw_but'][0 if i == 0 else -1]).area * M * M, 3), 'casti', len(getattr(e, 'geoms', [e])))
h = Point(L['dv-vez-dvur-kridlo'][0])
print('zaves vezicka-dvur -> blok/prilozka P1 m', round(h.distance(V['_lw_but'][0]) * M, 2), '| -> prizdeni P1 m', round(h.distance(V['_lw_end'][0]) * M, 2))
