"""Measurements of section 2 (Igor's workshop), v3 against v2, plus an annotated crop (chimney, routes).
Writes only into the temp dir and dilna-cesty.png next to this file.
Use: ~/.venvs/svicov/bin/python mereni.py <terrain.excalidraw> <empty temp dir>"""
import json, math, os, re, runpy, subprocess, sys
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
TER, TMP = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
ROOT = os.path.abspath(os.path.join(HERE, '../../../../maps/nastroje'))
os.chdir(ROOT)
def build(stage):
    os.environ['ETAPY'] = stage
    sys.argv = ['draw.py', TER, os.path.join(TMP, 'm-' + stage + '.excalidraw')]
    return runpy.run_path(os.path.join(ROOT, 'draw.py'))
V2, V3 = build('etapy_vez.py'), build('etapa3.py')
M = V3['UNIT_M']
def r(p): return (round(p[0], 1), round(p[1], 1))
def m(u): return round(u * M, 2)
def a2(g): return round(g.area * M * M, 2)
W, WU, WN, WK = V3['WS_WALL'], V3['WU'], V3['WN'], V3['WK']
lines = {l[0]: l[1] for l in V3['EXTRA_LINES']}

print('\n== nová zeď ==')
print('obrys:', [r(p) for p in W.simplify(0.4).exterior.coords][:-1])
k = V3['_wk']
face = LineString([k, V3['p1']]).difference(V3['MAIN'])
end = max(face.coords, key=lambda p: math.dist(k, p))
inner = LineString([(k[0] + WN[0] * WK - WU[0] * 8, k[1] + WN[1] * WK - WU[1] * 8),
                    (V3['p1'][0] + WN[0] * WK + WU[0] * 8, V3['p1'][1] + WN[1] * WK + WU[1] * 8)])
inner = inner.intersection(W.buffer(0.05))
ic = sorted(inner.coords, key=lambda p: p[1])
print('dvorní líc: roh kuchyně', r(k), '| u věže', r(end), '| délka m', m(math.dist(k, end)))
print('vnitřní líc: u kuchyně', r(ic[0]), '| u věže', r(ic[-1]), '| délka m', m(math.dist(ic[0], ic[-1])))
print('tloušťka m', m(WK), '| osa starého čela', r(V3['p0']), r(V3['p1']), '| tloušťka starého čela m', m(3.0))
f = V3['_wface']
for n, t, g in (('dveře', V3['D3_T'], V3['WS_DOOR']), ('okno', V3['W3_T'], V3['WS_WIN'])):
    p = f.interpolate(t, normalized=True)
    print(n, 'střed na dvorním líci', r((p.x, p.y)), '| od rohu kuchyně m', m(t * f.length))
def across(g, depth):
    c = (k[0] + WN[0] * depth, k[1] + WN[1] * depth)
    return m(LineString([(c[0] - WU[0] * 20, c[1] - WU[1] * 20), (c[0] + WU[0] * 80, c[1] + WU[1] * 80)]).intersection(g).length)
print('dveře šířka vně / uvnitř m', across(V3['WS_DOOR'], 0.1), across(V3['WS_DOOR'], WK - 0.1))
print('okno šířka vně / uvnitř m', across(V3['WS_WIN'], 0.1), across(V3['WS_WIN'], WK - 0.1))
dl = (V3['D3_T'] * f.length - V3['D3_HW']) - (V3['W3_T'] * f.length + 4.0)
print('pilíř mezi oknem (vnitřní špaleta) a dveřmi m', m(dl))

print('\n== plocha dílny ==')
w2 = V2['WS_IN'].difference(V2['TIMBER']); w3 = V3['WS_IN'].difference(W)
print('výpis generátoru WS_IN (k ose čela) m2', a2(V2['WS_IN']))
print('světlá bez zdiva čela: v2', a2(w2), '| v3', a2(w3), '| rozdíl', round(a2(w3) - a2(w2), 2))

print('\n== zachované ==')
for n in ('MAIN', 'KIT', 'WORKSHOP', 'WELL'):
    print(n, 'v2 == v3' if n != 'KIT' else 'v2 == v3 (kuchyně v2 proměnná)', V2[n].equals_exact(V3[n], 1e-9))
l2 = {l[0]: l[1] for l in V2['EXTRA_LINES']}
for i in ('e1-krb', 'e1-digestor', 'e1-komin', 'e1-athanor', 'e1-pec-kour', 'dv-dilna-kridlo', 'dv-dilna-oblouk'):
    print(i, 'beze změny', l2[i] == lines[i])
j = V3['KIT_NEW']
print('zeď × kuchyně m2', a2(W.intersection(V3['KIT3_OUT'])), '| zeď × věž/hradba m2', a2(W.intersection(V3['MAIN'])),
      '| mezera ke kuchyni m', m(W.distance(V3['KIT_KEEP'])), '| k věži m', m(W.distance(V3['MAIN'])),
      '| zeď mimo původní WORKSHOP m2', a2(W.difference(V3['WORKSHOP'].buffer(0.05))))

print('\n== dveře a cesty k pracovní ploše ==')
def sector(i): return Polygon([lines[i + '-kridlo'][0]] + lines[i + '-oblouk'])
walls = unary_union([V3['ALLW']])
ids = ('dv-dilna-dvur', 'dv-dilna')
for i in ids:
    print(i, 'výseč v zdivu m2', a2(sector(i).buffer(-0.3).intersection(walls)))
ath = Polygon(lines['e1-athanor'])
for i in ids:
    print(i, 'výseč -> athanor m', m(sector(i).distance(ath)))
print('výseče mezi sebou m', m(sector(ids[0]).distance(sector(ids[1]))))
WORK = (106.0, -31.0)                                       # free floor in front of the athanor
dp = f.interpolate(V3['D3_T'], normalized=True)
def inw(s): return (dp.x + WN[0] * s, dp.y + WN[1] * s)
routes = {'ze dvora': [inw(-8), inw(WK + 10), WORK], 'z kuchyně': [(123.0, -70.0), (123.0, -45.0), WORK]}
leaves = unary_union([LineString(lines[i + '-kridlo']) for i in ids])
obst = unary_union([walls, ath, leaves])
for n, pts in routes.items():
    ln = LineString(pts)
    print('cesta', n, [r(p) for p in pts], '| délka m', m(ln.length), '| nejmenší vzdálenost osy od překážky m', m(ln.distance(obst)))
print('athanor -> nová zeď m', m(ath.distance(W)))

print('\n== vyústění ==')
o = Point(V3['WS_OUTLET'])
print('hrot', r(V3['WS_OUTLET']), '| -> dvorní líc m', m(o.distance(f)), '| -> venkovní dveře', m(o.distance(f.intersection(V3['WS_DOOR']))),
      '| -> věž', m(o.distance(V3['MAIN'])), '| -> cesta', m(o.distance(LineString(V3['ROAD_PTS']))),
      '| -> dvůr. dveře kuchyně', m(o.distance(V3['KIT_DOOR_Y'])))
print('osa cesty -> nová zeď m', m(LineString(V3['ROAD_PTS']).distance(W)))

# annotated crop: original chimney and routes (only in this picture, not in the map)
src = os.path.join(TMP, 'm-etapa3.py.excalidraw'); png = os.path.join(TMP, 'c.png')
subprocess.run([sys.executable, 'render.py', src, png], check=True, env=dict(os.environ, RS='0.6'))
s = open(png.replace('.png', '.svg')).read()
x0, y0, x1, y1 = 20, -118, 172, 30
s = re.sub(r'viewBox="[^"]*" width="[^"]*" height="[^"]*"',
           f'viewBox="{x0*4} {y0*4} {(x1-x0)*4} {(y1-y0)*4}" width="1760" height="{round(1760*(y1-y0)/(x1-x0))}"', s, count=1)
C = '#e8590c'
o_ = ''.join(f'<polyline points="{" ".join(f"{x*4},{y*4}" for x, y in p)}" fill="none" stroke="{C}" stroke-width="3" stroke-dasharray="9,6"/>'
             for p in routes.values())
o_ += f'<circle cx="{WORK[0]*4}" cy="{WORK[1]*4}" r="14" fill="none" stroke="{C}" stroke-width="3"/>'
o_ += f'<circle cx="{106*4}" cy="{-61.25*4}" r="22" fill="none" stroke="{C}" stroke-width="3"/>'
for x, y, t in ((52, -68, 'původní komín →'), (110, -28, 'pracovní plocha')):
    o_ += f'<text x="{x*4}" y="{y*4 if x > 100 else -61*4}" font-size="15" font-family="sans-serif" fill="{C}">{t}</text>'
open(os.path.join(TMP, 'c.svg'), 'w').write(s.replace('</svg>', o_ + '</svg>'))
subprocess.run(['rsvg-convert', os.path.join(TMP, 'c.svg'), '-o', os.path.join(HERE, 'dilna-cesty.png')], check=True)
