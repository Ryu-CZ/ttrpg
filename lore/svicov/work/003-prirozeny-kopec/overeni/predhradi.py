# Run from the task folder with an empty cache dir (model.py does not restore layer 8 from its cache):
#   TMPDIR=$(mktemp -d) ~/.venvs/svicov/bin/python overeni/predhradi.py
# fix 1c, point 1: |final H - H0| on the open ground of the outer bailey away from the inner road
import sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, 'overeni')
from model import *
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
from shapely.prepared import prep
ns = load(); HL = ns['HILL']
assert HL.bluff and HL.bluff.grid, 'layer 8 missing (stale cache)'
B = Polygon(ns['BAILEY'])
walls = prep(unary_union([Polygon(pts(e)).buffer(0) for i, e in plan(V2).items()
                          if '-lic-' in i and not i.startswith(('leg-', 'pohled', 'rez', 'vyrez')) and len(e['points']) > 3]))
d = 0.5; x0, y0, x1, y1 = B.bounds; pb = prep(B)
P = [(x0 + i * d, y0 + j * d) for j in range(int((y1 - y0) / d) + 1) for i in range(int((x1 - x0) / d) + 1)]
P = [p for p in P if pb.contains(Point(p)) and not walls.contains(Point(p))]
V = sample2(ns, P)
off = [HL.road.nearest(p)[0] for p in P]
print('bailey bbox %.0f..%.0f ; %.0f..%.0f, open nodes %d' % (x0, x1, y0, y1, len(P)))
for lab, lim in (('mimo +-1 m od cesty', 8.3), ('mimo +-2,5 m od cesty', 21.0)):
    q = [(v[0] - v[1], p) for v, p, o in zip(V, P, off) if o > lim]
    over = [t for t in q if abs(t[0]) > 0.15]
    lo, hi = min(q), max(q)
    print('%s: H-H0 %+.4f u %.1f;%.1f .. %+.4f u %.1f;%.1f; nad 0,15: %.2f m2 z %.1f m2'
          % (lab, lo[0], *lo[1], hi[0], *hi[1], len(over) * d * d * M * M, len(q) * d * d * M * M))
    if over:
        xs = [t[1][0] for t in over]; ys = [t[1][1] for t in over]
        print('   nad 0,15 v okně x %.1f..%.1f, y %.1f..%.1f' % (min(xs), max(xs), min(ys), max(ys)))
for p in ((177.5, -195.5), (177.75, -195.75)):
    v = sample2(ns, [p])[0]
    print('bod %s: H %.5f, H0 %.5f, H-H0 %+.5f, od cesty %.1f j.' % (p, v[0], v[1], v[0] - v[1], HL.road.nearest(p)[0]))
# components of the exceedance beyond the road band, with the share of each layer
q = [(v[0] - v[1], p, v[1]) for v, p, o in zip(V, P, off) if o > 21.0 and abs(v[0] - v[1]) > 0.15]
left = {p: (dh, h0) for dh, p, h0 in q}
while left:
    p = next(iter(left)); st = [p]; comp = [(p, left.pop(p))]
    while st:
        a = st.pop()
        for b in [r for r in left if abs(r[0] - a[0]) < 2 * d and abs(r[1] - a[1]) < 2 * d]:
            st.append(b); comp.append((b, left.pop(b)))
    p, (dh, h0) = max(comp, key=lambda c: abs(c[1][0]))
    xs = [c[0][0] for c in comp]; ys = [c[0][1] for c in comp]
    print('shluk %.2f m2, x %.1f..%.1f, y %.1f..%.1f, max %+.3f u %.1f;%.1f: vrstvy 1-6 %+.3f, odvodnění %+.3f, sráz %+.3f; od cesty %.1f j., rho dvora %.2f'
          % (len(comp) * d * d * M * M, min(xs), max(xs), min(ys), max(ys), dh, *p, HL.A(p) - h0, HL.correction(p),
             HL._at(HL.bluff.grid, p), HL.road.nearest(p)[0], math.hypot((p[0] - 78.66667) / 60, (p[1] + 154.66667) / 80)))
