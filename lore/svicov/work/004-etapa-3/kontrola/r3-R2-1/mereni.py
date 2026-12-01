"""R2-1 check: landing, passage floor, doors. Run from maps/nastroje: m_r21.py <terrain> <tmp dir>"""
import contextlib, io, json, math, os, runpy, sys
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union
os.environ['ETAPY'] = 'etapa3.py'
TER, TMP = sys.argv[1], sys.argv[2]
out = os.path.join(TMP, 'm.excalidraw'); sys.argv = ['draw.py', TER, out]
with contextlib.redirect_stdout(io.StringIO()): V = runpy.run_path(os.path.abspath('draw.py'))
M = V['UNIT_M']; land, fl, md = V['R2_LAND'], V['R2_FLOOR'], V['_md']
rise, step, th0, th1, so = (V[k] for k in ('R2_RISE', 'R2_STEP', 'R2_TH0', 'R2_TH1', 'R2_SOFFIT'))
print('podesta: uhly', th0, th1, '| sirka m', round((V['TUR_r'] - V['R2_NR']) * M, 3), '| plocha m2', round(land.area * M * M, 2))
def flight(th):                      # height of the flight above at angle th, sweep measured from the landing end
    sw = (th - th1) % 360.0
    sw = sw if sw > 0 else 360.0
    return V['R2_H'] + min(14, math.ceil(sw / step - 1e-9)) * rise if sw <= 14 * step else V['H_WALL']
heads = []
for k in range(0, int((th1 - th0) * 10) + 1):
    th = th0 + k / 10
    sw = (th - th1) % 360.0
    sw = sw if sw >= 360 - (th1 - th0) - 1e-9 else sw + 360
    h = V['R2_H'] + math.ceil(sw / step - 1e-9) * rise if sw <= 14 * step else V['H_WALL']
    heads.append((round(h - so - V['R2_H'], 3), round(th, 1)))
print('podchozi vyska nad podestou (po 0,1 deg): nejmene', min(heads), '| nejvice', max(heads))
bis = math.degrees(math.atan2(V['BIS_UV'][1], V['BIS_UV'][0]))
for nm, th, hw in (('dvere do salu', 0.0, 4.5), ('dvere do mezipatra', 135.0, V['LW_MDW'] / 2), ('dvere do dvora (dole)', bis, 4.5)):
    a = math.degrees(math.asin(hw / V['TUR_r']))
    print(nm, 'uhly', round(th - a, 1), round(th + a, 1), '| cele u podesty', th0 <= th - a and th + a <= th1)
end = V['A_MD'] if 'A_MD' in V else V['LW_A'] + math.sqrt(0.5)          # the end-wall line measured from the shaft axis
cor = Polygon([md(V['TW'], -V['LW_MDW'] / 2), md(end, -V['LW_MDW'] / 2), md(end, V['LW_MDW'] / 2), md(V['TW'], V['LW_MDW'] / 2)])
print('pas 0,9 m od dveri k celu: delka m', round((end - V['TW']) * M, 3), '| mimo podlahu m2', round(cor.difference(fl.buffer(0.1)).area * M * M, 4),
      '| x vyplne m2', round(cor.intersection(unary_union(V['LW_FILLS'])).area * M * M, 4))
print('vyska nad pruchodem: pod celem k tramum m', round(V['LQ_B0'] - V['R2_H'], 2), '| mezi drikem a celem bez konstrukce nad')
print('podlaha m2', round(fl.area * M * M, 2), '| x podpora', round(fl.intersection(V['LW_SUPP']).area * M * M, 4),
      '| x hradba', round(fl.intersection(V['MAIN']).area * M * M, 4))
tr = V['R2_TRIM']
print('pruvlak m', round(tr.length * M, 2), '| ulozeni v podpore / zdi m', round(tr.intersection(V['LW_SUPP']).length * M, 3),
      round(tr.intersection(V['MAIN']).length * M, 3))
for i, (ln, n0) in enumerate(V['R2_JOISTS']):
    print('tram', i, 'delka m', round(ln.length * M, 2), '| ulozeni v driku m', round(ln.intersection(V['uoct'](V['TUR_C'], V['TUR_R'])).length * M, 3),
          '| konec na pruvlaku m', round(ln.distance(tr) * M, 3), '| x otvor dveri do dvora m', round(ln.intersection(V['TUR_DOOR']).length * M, 3))
print('dvere do dvora: nadprazi', V['R2_DOOR_COURT'], '| spodek tramu', V['R2_JB'], '| spodek podesty', V['R2_H'] - so)
els = {e['id']: e for e in json.load(open(out))['elements']}
def g(e):
    if e.get('points') and len(e['points']) > 1: return LineString([((e['x'] + a) / 4, (e['y'] + b) / 4) for a, b in e['points']])
    return box(e['x'] / 4, e['y'] / 4 + .4, (e['x'] + e['width'] * .88) / 4, (e['y'] + e['height']) / 4 - .4)
for i in ('e3-r2-t', 's-r2-t'):
    b = g(els[i])
    print(i, 'protina', [j for j, e in els.items() if j != i and not j.startswith('vrst') and g(e).intersects(b)])
