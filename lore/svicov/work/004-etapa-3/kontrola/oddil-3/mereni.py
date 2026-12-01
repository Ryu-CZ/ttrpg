"""Measurements of section 3 (entry house "Přijímna"), v3 against v2 and the committed v3, plus a crop.
Writes only into the temp dir and prijimna.png next to this file.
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
gp, WK, S0, S1, VF = V3['_gp'], V3['WK'], V3['H_S0'], V3['H_S1'], V3['H_V']
H, FP, IN = V3['HOUSE'], V3['H_FOOT_P'], V3['H_IN']
MAIN, STAIR, GAL = V3['MAIN'], V3['STAIR'], V3['GALLERY']
TOWER = V3['ellipse'](V3['TC'], V3['TR_O'], V3['TR_O'])
lines = {l[0]: l[1] for l in V3['EXTRA_LINES']}
gd, gn = V3['_gd'], V3['_gn']
def sv(p):
    o = V3['_ga0']; d = (p[0] - o[0], p[1] - o[1])
    return (d[0] * gd[0] + d[1] * gd[1], d[0] * gn[0] + d[1] * gn[1])

print('\n== rohy (jednotky náčrtu) ==')
for n, g in (('vnější', FP), ('vnitřní', IN)):
    print(n, [(r(p), 's,v=' + str(r(sv(p)))) for p in g.simplify(0.4).exterior.coords][:-1])
print('délka vně m', m(S1 - S0), '| světlá délka', m(S1 - S0 - 2 * WK))
for n, s in (('sever', S0 + WK), ('jih', S1 - WK)):
    print('světlá hloubka', n, m(LineString([gp(s, -8), gp(s, VF + 8)]).intersection(IN).length),
          '| vnější hloubka od líce', m(LineString([gp(s, -8), gp(s, VF + 8)]).intersection(FP).length))
print('světlá plocha m2', a2(IN), '| půdorys se zdmi m2', a2(FP), '| tloušťka zdí m', m(WK))

print('\n== ochoz, věž ==')
vtow = min(sv(c)[0] for c in LineString([gp(S1, 0), gp(100, 0)]).intersection(TOWER).coords)
seg0 = vtow - V3['H_SEG']
SEG = GAL.intersection(Polygon([gp(seg0, -8), gp(100, -8), gp(100, 30), gp(seg0, 30)]))
print('styk líce s věží s =', round(vtow, 1), '| poslední úsek od s =', round(seg0, 1), 'délka m', m(V3['H_SEG']))
print('dům -> poslední úsek m', m(FP.distance(SEG)), '| dům -> věž', m(FP.distance(TOWER)),
      '| dům -> bod vstupu PD', m(FP.distance(Point(*V3['PD']))))
print('ochoz nad půdorysem domu m2', a2(GAL.intersection(FP)))

print('\n== schody, přístup ==')
st0, st1, sv0, sv1, sp = V3['ST0'], V3['ST1'], V3['SV0'], V3['SV1'], V3['_sp']
foot = LineString([sp(st1, sv0), sp(st1, sv1)])
print('dům -> schody (u hlavy) m', m(FP.distance(STAIR)), '| překryv m2', a2(FP.intersection(STAIR)))
for h in (3.6, 4.6, 5.6):
    t = st1 - h / 7.0 * (st1 - st0)
    low = STAIR.intersection(Polygon([sp(t, -5), sp(st1 + 5, -5), sp(st1 + 5, 20), sp(t, 20)]))
    print(f'dům -> část schodů níž než +{h} m: vodorovně', m(FP.distance(low)))
lib = unary_union([g for n, g, _ in V3['NEW_BODIES'] if n.startswith('etapa2')])
print('dům -> pata schodů m', m(FP.distance(foot)), '| dveře -> pata', m(FP.intersection(V3['H_DOOR']).distance(foot)))
print('dům -> knihovna m', m(FP.distance(lib)), '| dům -> jižní dveře knihovny', m(FP.distance(V3['SOUTH_DOOR'])),
      '| pata schodů (střed) -> knihovna', m(foot.interpolate(0.5, normalized=True).distance(lib)))
rest = unary_union([lib, FP])
print('pata schodů (dvorní roh) -> knihovna', m(Point(sp(st1, sv1)).distance(lib)),
      '| totéž -> dům', m(Point(sp(st1, sv1)).distance(FP)))

# side approach to the lowest steps: centre of a 1.2 m disc beside the courtyard side of the stair
for back in (3.0, 6.0, 9.0):
    c = Point(sp(st1 - back, sv1 + 0.6 / M))
    print(f'bok schodů {m(back)} m nad patou, bod 0,6 m od hrany: -> knihovna', m(c.distance(lib)), '| -> dům', m(c.distance(FP)),
          '| -> hradba', m(c.distance(MAIN)))
print('\n== dveře a okno ==')
def across(g, v):
    return m(LineString([gp(-10, v), gp(70, v)]).intersection(g).length)
print('dveře šířka vně / uvnitř m', across(V3['H_DOOR'], VF - 0.1), across(V3['H_DOOR'], VF - WK + 0.1))
print('okno šířka vně / uvnitř m', across(V3['H_WIN'], VF - 0.1), across(V3['H_WIN'], VF - WK + 0.1))
print('pilíř dveře–okno na vnitřním líci m', m(LineString([gp(V3['H_DC'], VF - WK + 0.01), gp(V3['H_WC'], VF - WK + 0.01)])
      .difference(unary_union([V3['H_DOOR'], V3['H_WIN']])).length))
sec = Polygon([lines['dv-prijimna-kridlo'][0]] + lines['dv-prijimna-oblouk'])
print('výseč dveří v zdivu m2', a2(sec.buffer(-0.3).intersection(unary_union([MAIN, H]))))

print('\n== vyústění ==')
o = Point(V3['H_OUTLET']); face = LineString([gp(S0, VF), gp(S1, VF)])
print('hrot', r(V3['H_OUTLET']), '| -> líc domu m', m(o.distance(face)), '| -> dveře', m(o.distance(face.intersection(V3['H_DOOR']))),
      '| -> hradba/věž', m(o.distance(MAIN)), '| -> pata schodů', m(o.distance(foot)), '| -> cesta', m(o.distance(LineString(V3['ROAD_PTS']))))

print('\n== zachované proti v2 ==')
for n in ('MAIN', 'STAIR', 'GALLERY', 'SOUTH_DOOR'):
    print(n, V2[n].equals_exact(V3[n], 1e-9))
def els(path_or_text):
    return {e['id']: e for e in json.loads(path_or_text)['elements']}
new = els(open(os.path.join(TMP, 'm-etapa3.py.excalidraw')).read())
old = els(subprocess.run(['git', 'show', 'e43a1e4:./../svicov-plan-v3-etapa3.excalidraw'], capture_output=True, text=True, check=True).stdout)
strip = lambda e: {k: v for k, v in e.items() if k not in ('index', 'seed', 'versionNonce')}
add, gone = [i for i in new if i not in old], [i for i in old if i not in new]
chg = [i for i in new if i in old and strip(new[i]) != strip(old[i])]
fam = lambda ids: sorted({re.sub(r'(-(lic|srafa)-.*|-\d+)$', '', i) for i in ids})
print('proti oddílu 2: přibylo', len(add), fam(add), '\n ubylo', len(gone), fam(gone), '\n změněno', len(chg), fam(chg))

src = os.path.join(TMP, 'm-etapa3.py.excalidraw'); png = os.path.join(TMP, 'c.png')
subprocess.run([sys.executable, 'render.py', src, png], check=True, env=dict(os.environ, RS='0.6'), stdout=subprocess.DEVNULL)
s = open(png.replace('.png', '.svg')).read()
x0, y0, x1, y1 = -112, -135, 45, 15
s = re.sub(r'viewBox="[^"]*" width="[^"]*" height="[^"]*"',
           f'viewBox="{x0*4} {y0*4} {(x1-x0)*4} {(y1-y0)*4}" width="{(x1-x0)*10}" height="{(y1-y0)*10}"', s, count=1)
open(os.path.join(TMP, 'c.svg'), 'w').write(s)
subprocess.run(['rsvg-convert', os.path.join(TMP, 'c.svg'), '-o', os.path.join(HERE, 'prijimna.png')], check=True)
