"""R1-2 check: closed wing end. Run from maps/nastroje: m_r12.py <terrain> <tmp dir>"""
import contextlib, io, math, os, runpy, sys
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union
os.environ['ETAPY'] = 'etapa3.py'
TER, TMP = sys.argv[1], sys.argv[2]
sys.argv = ['draw.py', TER, os.path.join(TMP, 'm.excalidraw')]
with contextlib.redirect_stdout(io.StringIO()): V = runpy.run_path(os.path.abspath('draw.py'))
M, L = V['UNIT_M'], {l[0]: l[1] for l in V['EXTRA_LINES']}
A_, B_ = V['LW_FILLS']; celo = V['_lw_celo']; P, dq, A, dh = V['P'], V['_dq'], V['LW_A'], V['_dh']
walls = unary_union([V['MAIN'], V['LW_SUPP'], celo, A_, B_])
for nm, sg, f, to in (('podpora', -1, A_, V['LW_SUPP']), ('knihovna', 1, B_, V['MAIN'])):
    c = P(*dq(A, sg * dh)); far = P(*dq(A - 15 * math.sqrt(.5), sg * (dh + 15 * math.sqrt(.5))))
    side = LineString([c, far]).difference(unary_union([V['LW_SUPP'], V['MAIN'], celo]))
    side = min(getattr(side, 'geoms', [side]), key=lambda g: g.distance(Point(c)))
    left = side.difference(walls.buffer(0.02))
    print('strana', nm, '| otvor pred vyplni m', round(side.length * M, 3), '| nezakryto po vyplni m', round(left.length * M, 3),
          '| vypln -> celo', round(f.distance(celo) * M, 3), '| ->', nm, round(f.distance(to) * M, 3), '| plocha m2', round(f.area * M * M, 2),
          '| mimo obrys patra m2', round(f.difference(V['LW_OUT']).area * M * M, 2))
for d in ('e3-szk-dv', 'e3-szk-dvm'):
    s = Polygon([L[d + '-kridlo'][0]] + L[d + '-oblouk'])
    print('vysec', d, '-> vypln a / b m', round(s.distance(A_) * M, 3), round(s.distance(B_) * M, 3), '| -> celo', round(s.distance(celo) * M, 3))
nw = lambda c: (c[0] - V['LW_NWP'][0]) * V['LW_NWN'][0] + (c[1] - V['LW_NWP'][1]) * V['LW_NWN'][1]
print('ochoz: vnejsi lic hradby -> vypln a, nejmene m', round((min(nw(c) for c in A_.exterior.coords) - V['LQ_CO']) * M, 3),
      '| vypln a pres korunu hradby m2', round(A_.intersection(V['MAIN']).area * M * M, 4))
cor = Polygon([V['_md'](a, b * V['LW_MDW'] / 2) for a, b in ((V['TW'], -1), (A + V['LW_WT'] + 3, -1), (A + V['LW_WT'] + 3, 1), (V['TW'], 1))])
print('pas 0,9 m od dveri mezipatra x vyplne m2', round(cor.intersection(unary_union([A_, B_])).area * M * M, 4))
for nm, f in (('a', A_), ('b', B_)):
    h = [V['lq_h'](V['lq_td'](c)[1]) for c in f.exterior.coords]
    t = [V['lq_td'](c)[0] for c in f.exterior.coords]
    print('vypln', nm, 'pohled t', round(min(t), 3), round(max(t), 3), '| spodek strechy nad ni', round(min(h), 2), round(max(h), 2), '| nadstavba: strechou prochazi pod okapem', V['VT_EAVE'] > max(h))
    ap = max(math.dist(c, V['P'](V['CXT'], V['TUR_C'][1])) for c in f.exterior.coords)
    ap0 = min(Point(V['P'](V['CXT'], V['TUR_C'][1])).distance(f), 99)
    print('   vzdalenost od osy nadstavby m', round(ap0 * M, 2), '| polovina sirky nadstavby (apotema) m', round(V['SW_'] * M, 2))
