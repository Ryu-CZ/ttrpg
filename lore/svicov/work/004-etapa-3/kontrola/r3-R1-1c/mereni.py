"""R1-1c check: mezzanine door. Run from maps/nastroje: m_r11c.py <terrain> <tmp dir>"""
import contextlib, io, math, os, runpy, sys
from shapely.geometry import LineString, Point, Polygon
os.environ['ETAPY'] = 'etapa3.py'
TER, TMP = sys.argv[1], sys.argv[2]
sys.argv = ['draw.py', TER, os.path.join(TMP, 'm.excalidraw')]
with contextlib.redirect_stdout(io.StringIO()): V = runpy.run_path(os.path.abspath('draw.py'))
M, L = V['UNIT_M'], {l[0]: l[1] for l in V['EXTRA_LINES']}
md, P, A, dq = V['_md'], V['P'], V['LW_A'], V['_dq']
celo = Polygon(L['e3-szk-celo'])
sec = Polygon([L['e3-szk-dvm-kridlo'][0]] + L['e3-szk-dvm-oblouk'])
face = LineString([md(V['TW'], -V['LW_MDW'] / 2), md(V['TW'], V['LW_MDW'] / 2)])
print('sirka dveri m', round(face.length * M, 3), '| prah', V['LQ_MFL'], 'nadprazi', V['LQ_MFL'] + V['LW_MDH'], '| tramy mezipatra nad od', V['LQ_B0'])
print('pruchod lic dveri -> celo m', round((A - (V['TW'] + (md(V['TW'], 0)[0] * 0))) * 0 + LineString([md(V['TW'], 0), md(V['TW'] + 30, 0)]).intersection(celo).distance(Point(md(V['TW'], 0))) * M, 3))
for n, g in (('celo', celo), ('podpora', V['LW_SUPP']), ('hradba', V['MAIN'])):
    print('vysec ->', n, 'm', round(sec.distance(g) * M, 3))
print('otvor x dvere do dvora v pudorysu m2', round(V['LW_MD'].intersection(V['TUR_DOOR']).area * M * M, 3), 'z', round(V['LW_MD'].area * M * M, 3))
print('otvor x dvere do salu m2', round(V['LW_MD'].intersection(V['STAIR_DOOR']).area * M * M, 3))
print('pohled w: t m', [round(t, 3) for t in V['LQ_MDT']])
