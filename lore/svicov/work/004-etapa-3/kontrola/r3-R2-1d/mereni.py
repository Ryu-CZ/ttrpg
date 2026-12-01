"""R2-1d check: stair of variant C. Run from maps/nastroje: mereni.py <terrain> <tmp dir>"""
import contextlib, io, json, math, os, runpy, sys
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ['ETAPY'] = 'etapa3.py'
TER, TMP = sys.argv[1], sys.argv[2]
out = os.path.join(TMP, 'm.excalidraw'); sys.argv = ['draw.py', TER, out]
with contextlib.redirect_stdout(io.StringIO()): V = runpy.run_path(os.path.abspath('draw.py'))
M, TC = V['UNIT_M'], V['TUR_C']
plat, st, sw, tur = V['R2_PLAT'], V['R2_STEPS'], V['R2_SWING'], V['uoct'](TC, V['TUR_R'])
both = unary_union([plat, st])
obs = {'operaky a pilire': unary_union(V['LW_PIERS'] + [V['LW_BUTT']]), 'hradba a stare zdi': V['MAIN'].difference(tur.buffer(0.05)),
       'zdivo knihovny': V['LIB_SHELL'].difference(tur.buffer(0.3)), 'podpora kridla': V['LW_SUPP'],
       'vypln a (od +3,8)': V['LW_FILLS'][0], 'vypln b (od +3,8)': V['LW_FILLS'][1]}
print('-- odstupy v pudorysu (m): podesta / schody')
for n, g in obs.items():
    print(f'  {n}: {plat.distance(g) * M:.2f} / {st.distance(g) * M:.2f} | prekryv m2 {both.intersection(g).area * M * M:.2f}')
face = LineString([V['_r2sw'](8, -12), V['_r2sw'](8, 12)])
print('-- podesta m2', round(plat.area * M * M, 2), '| sirka', round(2 * V['R2_PW'] * M, 2), '| od lice driku v ose dveri k hrane m',
      round(LineString([V['_r2sw'](0, 0), V['_r2sw'](V['R2_PS'], 0)]).difference(tur).length * M, 2),
      '| schody sirka', round(2 * V['R2_OW'] * M, 2), 'delka', round(V['_m'](V['R2_TRO']) * (V['R2_NO'] - 1) * M, 2))
print('-- vysec kridla (polomer m %.2f): mimo podestu a drik m2 %.3f | volne od hrany schodu m %.2f | pred kridlem k hrane podesty v ose m %.2f'
      % (9 * M, sw.difference(unary_union([plat, tur]).buffer(0.05)).area * M * M, sw.distance(st) * M, (V['R2_PS'] - 25.0) * M))
solid = unary_union([g for n, g in obs.items() if not n.startswith('vypln')] + [tur])
def comps(extra, w=0.9):
    free = Polygon([(-120, -330), (140, -330), (140, -120), (-120, -120)]).difference(unary_union([solid] + extra))
    return list(getattr(free.buffer(-w / M / 2 + 0.02), 'geoms', [free.buffer(-w / M / 2 + 0.02)]))
foot = V['_r2sw'](V['R2_PS'] + V['_m'](V['R2_TRO']) * (V['R2_NO'] - 1) + 0.45 / M + 0.3, 0)
pts = {'pata schodu (nastup)': foot, 'prostor pod mezipatrem za P1': (24.0, -252.0), 'kout u hradby pod pruchodem': (1.3, -251.9),
       'kout u knihovny': (4.7, -224.1)}
ref = Point(55.0, -200.0)
for n, p in pts.items():
    for lab, ex in (('bez schodu', []), ('se schody', [both])):
        c = [c for c in comps(ex) if c.distance(ref) < 0.1][0]
        print(f'  pruchod 0,9 m z dvora -> {n}, {lab}: {"ano" if c.distance(Point(p)) * M < 0.05 else "ne"} (od jadra {c.distance(Point(p)) * M:.2f} m)')
for n, g in obs.items():
    if not n.startswith('vypln') and both.distance(g) * M < 2.5: print('  mezera schody+podesta -', n, round(both.distance(g) * M, 2), 'm')
# headroom outside: joists of the passage floor (3.55), mezzanine beams (3.4) under the wing outline beyond the end wall
joist = V['R2_FLOOR']; mez = V['LW_OUT']
def zone(g, h): return [(n, round(g.intersection(a).area * M * M, 3)) for n, a in (('pod podlahou pruchodu', joist), ('pod obrysem kridla', mez)) if g.intersection(a).area > 0.5]
print('-- nad podestou (+1,5):', zone(plat, 1.5), '| vyska k tramum pruchodu', round(V['R2_JB'] - V['R2_SILL'], 2), '| k tramum mezipatra', round(V['LQ_MB0'] - V['R2_SILL'], 2))
t = V['_m'](V['R2_TRO'])
for j in range(V['R2_NO'] - 1):
    tread = V['_r2box'](V['R2_PS'] + t * j, V['R2_PS'] + t * (j + 1), V['R2_OW']); h = V['R2_SILL'] - (j + 1) * V['R2_RO']
    under = tread.intersection(mez).area / tread.area
    print(f'  stupen {j + 1}: +{h:.2f}, pod obrysem kridla {100 * under:.0f} %, vyska k +3,4: {V["LQ_MB0"] - h:.2f}')
# inner flight: the model of R2-1b with the values of the generator
src = open(os.path.join(HERE, '../r3-R2-1b/vypocet.py'), encoding='utf-8').read(); W = {}
exec(src.split("print('A) zadani mastera")[0], W)
W['DOOR0'], W['DOOR1'] = V['R2_E0'], V['R2_E1']
ok = W['check'](V['R2_E1'], V['R2_SWI'], V['R2_NI'], base=V['R2_SILL'], entry=(V['R2_E0'], V['R2_E1']), lintel=V['R2_DOOR_COURT'])
print('-- uvnitr: vyhovuje', ok, '| nejmensi podchozi vyska', round(W['check'].head, 3), '| stupen', round(V['R2_RI'], 3), '| naslap',
      round(math.radians(V['R2_SWI'] / (V['R2_NI'] - 1)) * 6.1 * M, 3), '| dvere', V['R2_SILL'], '..', V['R2_DOOR_COURT'], '| pod tramy', round(V['R2_JB'] - V['R2_DOOR_COURT'], 2))
ids = [l[0] for l in V['EXTRA_LINES']]
print('-- prvky: stare stupne e2 v planu', sum(i.startswith('e2-stupen-') for i in ids), '| stupne uvnitr', sum(i.startswith('e3-r2-stupen') for i in ids))
els = {e['id']: e for e in json.load(open(out))['elements']}
def g(e):
    if e.get('points') and len(e['points']) > 1: return LineString([((e['x'] + a) / 4, (e['y'] + b) / 4) for a, b in e['points']])
    return box(e['x'] / 4, e['y'] / 4 + .4, (e['x'] + e['width'] * .88) / 4, (e['y'] + e['height']) / 4 - .4)
b = g(els['e3-r2-t']); print('popisek e3-r2-t protina', [j for j, e in els.items() if j != 'e3-r2-t' and not j.startswith('vrst') and g(e).intersects(b)])
