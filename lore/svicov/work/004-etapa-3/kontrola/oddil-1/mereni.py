"""Measurements of section 1 (kitchen and store), v3 against v2. Writes nothing into the project.
Use: ~/.venvs/svicov/bin/python mereni.py <terrain.excalidraw> <empty temp dir>"""
import math, os, runpy, sys
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

TER, TMP = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../maps/nastroje'))
os.chdir(ROOT)
def build(stage):
    os.environ['ETAPY'] = stage
    sys.argv = ['draw.py', TER, os.path.join(TMP, 'm-' + stage + '.excalidraw')]
    return runpy.run_path(os.path.join(ROOT, 'draw.py'))
V2, V3 = build('etapy_vez.py'), build('etapa3.py')
M = V3['UNIT_M']
MAIN, WK, GD = V3['MAIN'], V3['WK'], V3['GD']
EAST = (-GD[1], GD[0])                                   # across the kitchen, towards the curtain
def r(p): return (round(p[0], 1), round(p[1], 1))
def m(u): return round(u * M, 2)
def hit(p, d, geom, far=200.0):
    ray = LineString([p, (p[0] + d[0] * far, p[1] + d[1] * far)])
    g = ray.intersection(geom)
    return far if g.is_empty else Point(p).distance(g)
def verts(g, tol=0.8): return [r(p) for p in g.simplify(tol).exterior.coords][:-1]

print('\n== rohy (jednotky náčrtu) ==')
NW, NA, NU, NM = V3['K3_NW'], (113.0, -176.0), V3['NU'], V3['NM']
def along(p, d, t): return (p[0] + d[0] * t, p[1] + d[1] * t)
print('nové čelo kuchyně, vnější: dvorní roh', r(NW), '| u hradby', r(along(NW, NU, hit(NW, NU, MAIN))))
KI = V3['KIT3_IN'].difference(MAIN)
KI = max(getattr(KI, 'geoms', [KI]), key=lambda g: g.area)
SI = V3['SK_IN']
print('kuchyně vnitřek:', verts(KI))
print('sklad vnitřek:', verts(SI))
print('sklad dvorní zeď (obrys):', verts(V3['SK_WALL'], 0.4))
for n in ('K3_WIN', 'K3_DOOR', 'SK_DOOR', 'SK_VENT'):
    print('otvor', n, 'střed', r(V3[n].centroid.coords[0]))

print('\n== světlé rozměry (m) ==')
def inner_face(y, room):
    s = room.intersection(LineString([(0, y), (300, y)]))
    return (s.bounds[0], y)
for name, room, ys in (('kuchyně', KI, (-75, -100, -125, -145, -158)), ('sklad', SI, (-185, -200, -215, -224))):
    for y in ys:
        p = inner_face(y, room); p = (p[0] + 0.05, p[1])
        print(f'{name} šířka kolmo k dvorní zdi od y={y}:', m(hit(p, EAST, MAIN) + 0.05))
def face_len(a, d, geom): return m(hit(a, d, geom))
# lengths along the courtyard inner face
ko = (106.9, -139.3)                                      # old inner north corner (v2)
kn = V3['KIT3_IN'].exterior
nw_in = min(kn.coords, key=lambda p: p[1] + p[0] * 0.2)
print('nový vnitřní roh kuchyně', r(nw_in), '| prodloužení podél dvorní zdi', m(math.dist(ko, nw_in)))
ce = (152.3, -124.5)                                      # old inner north face at the curtain (v2)
ne_in = along(nw_in, NU, hit(nw_in, NU, MAIN))
print('vnitřní roh u hradby', r(ne_in), '| prodloužení podél hradby', m(math.dist(ce, ne_in)))
print('délka kuchyně podél dvorní zdi (rovný úsek od y=-83 + jižní lom)', m(math.dist((87.9, -81.1), nw_in) + math.dist((87.9, -81.1), (84.7, -64.5))))
print('délka vnitřku vnitřní strany nového čela', m(math.dist(nw_in, ne_in)))
print('plocha kuchyně v2 / v3 m2', round(V3['KIT_IN'].difference(MAIN).area * M * M, 1), round(KI.area * M * M, 1))
SU, SN = V3['SU'], V3['SN']
s_sw = V3['_cross'](along(NW, SN, WK), SU, NW, NU)
s_nw = along(s_sw, SU, hit(s_sw, SU, MAIN))
s_se = along(s_sw, NU, hit(s_sw, NU, MAIN))
print('sklad: JZ', r(s_sw), 'SZ', r(s_nw), 'JV', r(s_se))
print('sklad délka podél dvorní zdi', m(math.dist(s_sw, s_nw)), '| šířka podél nového čela', m(math.dist(s_sw, s_se)))
nn = (s_nw[0] + 0.3, s_nw[1] + 0.8)
d_ = (math.cos(math.radians(7)), math.sin(math.radians(7)))
print('sklad šířka podél osamělé zdi (cca)', m(hit(nn, d_, MAIN)))
print('sklad plocha m2', round(SI.area * M * M, 1), '| nejdelší svislý rozměr', m(SI.bounds[3] - SI.bounds[1]))
print('tloušťka nových zdí', m(WK), '| dveře kuchyně-sklad', m(2 * V3['D1_HW']), '| dveře dvůr-sklad', m(2 * V3['D2_HW']),
      '| větrání vně', m(2.0), '| okno vně', m(3.2))

print('\n== cesta u vnitřní brány a skladu: světlá šířka kolmo k ose (zdivo + studna) ==')
def widths(G, cond):
    pts = G['ROAD_PTS']; line = LineString(pts); out = []
    s = 0.0
    while s < line.length:
        a, b = line.interpolate(s), line.interpolate(min(line.length, s + 0.5))
        s += 0.5
        if a.distance(b) < 1e-6 or not cond((a.x, a.y)): continue
        d = ((b.x - a.x) / a.distance(b), (b.y - a.y) / a.distance(b))
        l = hit((a.x, a.y), (-d[1], d[0]), G['ALLW'], 400); rr = hit((a.x, a.y), (d[1], -d[0]), G['ALLW'], 400)
        out.append((l + rr, min(l, rr), (a.x, a.y)))
    return out
G2 = V3['G2']
zones = (('vnitřní brána (průchod G2, do 10 j. od středu)', lambda p: math.dist(p, G2) <= 10),
         ('mezi branou a osamělou zdí, podél skladu (x 117–175, y<-225)', lambda p: 117 <= p[0] <= 175 and p[1] < -225 and math.dist(p, G2) > 10),
         ('za západním koncem osamělé zdi k dvoru (x 55–117, y -250 až -165)', lambda p: 55 <= p[0] < 117 and -250 <= p[1] <= -165))
for name, c in zones:
    for lab, G in (('v2', V2), ('v3', V3)):
        w = widths(G, c)
        a = min(w); b = min(w, key=lambda t: t[1])
        print(f'{name} | {lab}: min šířka {m(a[0])} m u {r(a[2])}; nejblíž ose {m(b[1])} m u {r(b[2])}')
road = LineString(V3['ROAD_PTS'])
SKB = unary_union([V3['SK'], V3['SK_WALL']])
print('osa cesty -> sklad (nové zdivo)', m(road.distance(SKB)), '| osa cesty -> prodloužení kuchyně', m(road.distance(V3['KIT_NEW'])))
print('stopa skladu -> střed vnitřní brány G2', m(V3['SK_FOOT'].distance(Point(G2))))
print('stopa skladu severně od osamělé zdi (průnik s volnou plochou nad ní), m2:',
      round(V3['SK_FOOT'].difference(Polygon([(100, -150), (200, -150), (200, -227), (176.8, -227.0), (157.8, -227.9), (132.2, -230.9), (117, -233.0), (100, -233)])).area * M * M, 2))
well = Point(V3['WELL_C'])
for lab, G in (('v2', V2['KIT']), ('v3', unary_union([V3['KIT_KEEP'], V3['KIT_NEW'], V3['SK']]))):
    print('studna (vnější obruba) -> kuchyně/sklad', lab, m(well.distance(G) - V3['WR_O']))

print('\n== dveře ==')
lines = {l[0]: l[1] for l in V3['EXTRA_LINES']}
ids = ('dv-sklad-kuchyne', 'dv-sklad-dvur', 'dv-kuchyne', 'dv-zahrada', 'dv-dilna')
sec = {i: Polygon([lines[i + '-kridlo'][0]] + lines[i + '-oblouk']) for i in ids}
walls = V3['ALLW']
for i in ids:
    print(i, 'výseč v zdivu m2', round(sec[i].buffer(-0.3).intersection(walls).area * M * M, 3),
          '| překryv s jinou výsečí m2', round(sum(sec[i].intersection(sec[j]).area for j in ids if j != i) * M * M, 3))

print('\n== vyústění ==')
o = Point(V3['OUTLET'])
for n, face in (('SK_DOOR', V3['_sface']), ('K3_WIN', V3['_k3face'])):     # to the opening on the courtyard face
    seg = face.intersection(V3[n])
    print('vyústění -> otvor na dvorním líci', n, m(o.distance(seg)), '| otvor -> osa cesty', m(road.distance(seg)))
print('vyústění (hrot šipky) -> dvorní líc', m(o.distance(V3['_k3face'])))
print('vyústění -> cesta', m(o.distance(road)), '| -> studna', m(o.distance(well) - V3['WR_O']), '| -> brána G2', m(o.distance(Point(G2))))

print('\n== zachované prvky ==')
print('KIT_DOOR_Y, KIT_WINS, GARDEN_DOOR shodné s v2:', V2['KIT_DOOR_Y'].equals_exact(V3['KIT_DOOR_Y'], 1e-9),
      all(a.equals_exact(b, 1e-9) for a, b in zip(V2['KIT_WINS'], V3['KIT_WINS'])), V2['GARDEN_DOOR'].equals_exact(V3['GARDEN_DOOR'], 1e-9))
print('hradba a věž (MAIN) shodné s v2:', V2['MAIN'].equals_exact(V3['MAIN'], 1e-9),
      '| studna, cesta:', V2['WELL'].equals_exact(V3['WELL'], 1e-9), V2['ROAD_PTS'] == V3['ROAD_PTS'])
old = V2['KIT'].difference(V3['KIT3_IN'])
print('staré zdivo kuchyně ubylo jen uvnitř nového vnitřku; ubylo m2:', round(V2['KIT'].difference(V3['KIT_KEEP']).area * M * M, 2),
      '| nové zdivo zasahuje do staré stopy m2:', round(V3['KIT_NEW'].intersection(V2['KIT_OUT']).area * M * M, 4),
      '| nejjižnější bod nového zdiva y', round(V3['KIT_NEW'].bounds[3], 1))
