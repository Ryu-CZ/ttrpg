"""R1-3 check: window openings in section B-B. Run from maps/nastroje: m_r13.py <terrain> <tmp dir>"""
import contextlib, io, math, os, runpy, sys
from shapely.geometry import LineString, Polygon
os.environ['ETAPY'] = 'etapa3.py'
TER, TMP = sys.argv[1], sys.argv[2]
sys.argv = ['draw.py', TER, os.path.join(TMP, 'm.excalidraw')]
with contextlib.redirect_stdout(io.StringIO()): V = runpy.run_path(os.path.abspath('draw.py'))
Qv, M1, K, N0, N1 = V['Qv'], V['M1'], V['QK'], V['LQ_NYI'], V['LQ_NY']
y0 = Qv(0, 0)[1]; h = lambda y: (y0 - y) / (M1 * K)
wall = [g for n, g, s in V['NEW_BODIES'] if n == 'rez5b-zed-dvur'][0]
print('zed: casti', len(getattr(wall, 'geoms', [wall])))
c = V['LQ_QWC']
for nm, n in (('vnitrni lic', N0 + 0.01), ('stred', (N0 + N1) / 2), ('dvorni lic', N1 - 0.01)):
    x = Qv(n, 0)[0]
    g = LineString([(x, Qv(0, 3.0)[1]), (x, Qv(0, 10.5)[1])]).intersection(wall)
    segs = sorted(sorted(h(p[1]) for p in s.coords) for s in getattr(g, 'geoms', [g]))
    gaps = [(round(a[1], 3), round(b[0], 3)) for a, b in zip(segs, segs[1:])]
    t = V['lq_td'](V['_nwq'](V['LQ_S'], n))[0]
    print(f'{nm}: poloha v pohledu t - osa okna {t - c:+.4f} m | zdivo {[(round(a,3), round(b,3)) for a, b in segs]} | otvory {gaps}')
w = V['LQ_WINT'][V['LQ_FIELD']]
print('osa okna v pohledu w-okno', round(w, 4), '| v rezu', round(c, 4))
