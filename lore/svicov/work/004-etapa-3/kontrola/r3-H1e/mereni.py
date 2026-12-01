"""H1e check: door and window of the workshop. Use: m_h1e.py <terrain> <tmp dir>"""
import math, os, runpy, sys
from shapely.geometry import LineString, Point, Polygon
TER, TMP = sys.argv[1], sys.argv[2]
ROOT = os.getcwd()
os.environ['ETAPY'] = 'etapa3.py'
sys.argv = ['draw.py', TER, os.path.join(TMP, 'v3.excalidraw')]
V = runpy.run_path(os.path.join(ROOT, 'draw.py'))
M, f, WN, WK, O, T = (V[k] for k in ('UNIT_M', '_wface', 'WN', 'WK', 'O', 'T'))
u = lambda p: (p[0] - O[0]) * T[0] + (p[1] - O[1]) * T[1]
L = {l[0]: l[1] for l in V['EXTRA_LINES']}
for n, t, g in (('dvere', V['D3_T'], V['WS_DOOR']), ('okno', V['W3_T'], V['WS_WIN'])):
    p = f.interpolate(t, normalized=True)
    w = []
    for d in (0.1, WK - 0.1):
        k = V['_wk']; U = V['WU']; c = (k[0] + WN[0] * d, k[1] + WN[1] * d)
        w.append(LineString([(c[0] - U[0] * 20, c[1] - U[1] * 20), (c[0] + U[0] * 80, c[1] + U[1] * 80)]).intersection(g).length * M)
    print(n, 'stred', (round(p.x, 1), round(p.y, 1)), 'u', round(u((p.x, p.y)), 2), 'sirka vne/uvnitr m', [round(x, 2) for x in w])
s = lambda t, h: t * f.length - h
print('pilir okno(vnitrni spaleta)-dvere m', round((s(V['D3_T'], V['D3_HW']) - V['W3_T'] * f.length - 4.0) * M, 2))
walls, ath = V['ALLW'], Polygon(L['e1-athanor'])
sec = {i: Polygon([L[i + '-kridlo'][0]] + L[i + '-oblouk']) for i in ('dv-dilna-dvur', 'dv-dilna')}
for i, g in sec.items():
    print(i, 'vysec v zdivu m2', round(g.buffer(-0.3).intersection(walls).area * M * M, 3), 'od athanoru m', round(g.distance(ath) * M, 2))
print('vysece mezi sebou m', round(sec['dv-dilna'].distance(sec['dv-dilna-dvur']) * M, 2))
print('okno v zdivu mimo WS_WALL m2', round(V['WS_WIN'].intersection(V['KIT3_OUT']).area * M * M, 3),
      '| dvere x kuchyne m2', round(V['WS_DOOR'].intersection(V['KIT3_OUT']).area * M * M, 3))
o = Point(V['WS_OUTLET'])
print('vyusteni -> dvere m', round(o.distance(f.intersection(V['WS_DOOR'])) * M, 2))
# front wall of the entry house (u 132.9-139.4, not part of this step)
for n, g in (('dvere', V['WS_DOOR']), ('okno', V['WS_WIN'])):
    c = f.intersection(g); us = [u(q) for q in c.coords]
    print(n, 'na licu u', round(min(us), 2), '-', round(max(us), 2))
