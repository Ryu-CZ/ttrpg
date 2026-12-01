"""HR-2 crops and HR-3 measurements of the combined wave H. Measures only.
Use from maps/nastroje: python -B mereni.py <terrain.excalidraw> <empty temp dir> [grid.pkl]
grid.pkl (optional) = contour grid saved by work/003-prirozeny-kopec/kontrola/fix-3a/mrizka.py."""
import math, os, pickle, re, runpy, subprocess, sys
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import nearest_points, unary_union
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
TER, TMP = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
GRID = os.path.abspath(sys.argv[3]) if len(sys.argv) > 3 else None
os.environ['ETAPY'] = 'etapa3.py'
OUT = os.path.join(TMP, 'v3.excalidraw')
sys.argv = ['draw.py', TER, OUT]
G = runpy.run_path(os.path.join(os.getcwd(), 'draw.py'))
M = G['UNIT_M']; U = 1 / M; A = M * M
def cz(x, n=2): return f'{x:.{n}f}'.replace('.', ',')
def body(name): return unary_union([g for n, g, _ in G['NEW_BODIES'] if n == name])
P, tq = G['P'], G['tq']

print('\n== dum: plochy (m2) ==')
foot, front = G['DU_FOOT'], G['DU_FRONT']
inner = foot.difference(G['DU_BODY'])
print('hrube', cz(foot.area * A, 1), '| bez celni zdi', cz(foot.difference(front).area * A, 1))
free = foot.difference(unary_union([front, G['DU_GABLE'], G['DU_CROSS'], G['DU_FEED']]))
def part(v0, v1): return free.intersection(G['urect'](G['E_GABLE'] - 5, v0, 300, v1)).area * A
hall, parlour, annex = part(-10, G['DU_PV']), part(G['DU_PV'], G['DU_GV']), part(G['DU_GV'], 300)
print('sin s klinem (vc. schodiste a kominu)', cz(hall, 2), '| bez kominu', cz(hall - free.intersection(G['DU_CHIM']).area * A, 2),
      '| jizba', cz(parlour, 2), '| jizba bez kamen', cz(parlour - G['DU_STOVE'].area * A - free.intersection(G['DU_CHIM']).intersection(G['urect'](0, G['DU_PV'], 300, 300)).area * A, 2),
      '| pristavek', cz(annex, 2))
print('schodiste', cz(unary_union([G['DU_FL1'], G['DU_LAND'], G['DU_FL2']]).area * A, 2), '| kamna', cz(G['DU_STOVE'].area * A, 2), '| komin', cz(G['DU_CHIM'].area * A, 2))

print('\n== sirky (m) ==')
def sides(poly):
    c = list(poly.exterior.coords)
    return [cz(math.dist(c[i], c[i + 1]) * M) for i in range(2)]
for n in ('DU_FL1', 'DU_FL2', 'DU_LAND', 'DU_BALC'): print(n, 'strany (delka s, sirka v)', sides(G[n]))
def clear_width(poly, axis, trim):
    """narrowest chord of the polygon square to the axis (away from its ends)"""
    best = None; L_ = axis.length; t = trim
    while t < L_ - trim:
        a, b, p = axis.interpolate(t - .3), axis.interpolate(t + .3), axis.interpolate(t)
        h = math.hypot(b.x - a.x, b.y - a.y); n = (-(b.y - a.y) / h, (b.x - a.x) / h)
        ray = LineString([(p.x - n[0] * 14, p.y - n[1] * 14), (p.x + n[0] * 14, p.y + n[1] * 14)])
        i = ray.intersection(poly)
        segs = [s for s in getattr(i, 'geoms', [i]) if not s.is_empty and s.distance(p) < .5]
        if segs:
            w = segs[0].length * M
            if best is None or w < best[0]: best = (w, round(p.x, 1), round(p.y, 1))
        t += .5
    return best
cax = G['DU_CAXIS']
w = clear_width(G['DU_CORR'], cax, 0.7 * U)
print('chodba: nejuzsi tetiva kolmo na osu (bez 0,7 m u koncu)', cz(w[0]), 'u', w[1:], '(u lomu a posunu kolem kominu je tetiva sikma)')
for r in (1.2, 1.19, 1.15, 1.1, 1.0):
    e = G['DU_CORR'].buffer(-r * U / 2 + 0.01)
    a_, b_ = cax.interpolate(0.7 * U), cax.interpolate(cax.length - 0.7 * U)
    if any(c.distance(a_) < r * U and c.distance(b_) < r * U for c in getattr(e, 'geoms', [e]) if not c.is_empty):
        print('chodba: souvisle projde kruh o prumeru', cz(r), 'm'); break
bax = G['DU_BAXIS']
print('lavka: delka osy v tvaru', cz(bax.intersection(G['DU_BRIDGE']).length * M), 'sirka', cz(G['DU_CW'] * M))

print('\n== komin ==')
lib_door = LineString([P(G['E_GABLE'], 36), P(G['E_GABLE'], 45)])
ch = G['DU_CHIM']
dl = [e for e in G['EXTRA_LINES'] if e[0].startswith('dv-') and 'knihov' in e[0]]
print('komin - jizni dvere knihovny (otvor v 36-45): nejblizsi', cz(ch.distance(lib_door) * M), '| stred-stred', cz(ch.centroid.distance(lib_door.centroid) * M),
      '| komin - lic stitu knihovny', cz(ch.distance(LineString([P(G['E_GABLE'], -20), P(G['E_GABLE'], 200)])) * M))

# ---------- passages, method of section 6 ----------
def lines_of(prefix): return [l for l in G['EXTRA_LINES'] if l[0].startswith(prefix)]
lib = unary_union([G['urect'](0, 0, G['E_GABLE'], 62), G['LIB_SHELL'], G['uoct'](G['TUR_C'], G['TUR_R'])])
posts = [Polygon(l[1]) for l in lines_of('e1-rumpal-sloup')]
rope = [LineString(l[1]).buffer(0.3) for l in lines_of('e1-rumpal-val') + lines_of('e1-rumpal-klika')]
O = {'hradba a stare zdi': G['MAIN'], 'knihovna a vezicka': lib,
     'studna s rumpalem': unary_union([G['circle'](G['WELL_C'], G['WR_O']), G['WELL']] + posts + rope),
     'kuchyne': G['KIT3_OUT'].difference(G['MAIN']),
     'dilna': unary_union([G['WORKSHOP'], G['WS_WALL']]).difference(G['MAIN']),
     'kridlo dveri vezicka-dvur': LineString(lines_of('dv-vez-dvur-kridlo')[0][1]).buffer(0.25),
     'sklad': unary_union([G['SK_FOOT'], G['SK_WALL']]), 'Prijimna': G['DU_FOOT'],
     'prilozky dvur': unary_union(G['LF_PAD_Y']), 'SZ podpora': G['LW_SUPP'],
     'SZ pilire a operaky': body('etapa3-szk-pilire')}
ALONG, G2, G2N = G['_along'], G['G2'], G['G2N']
d = G['_unit']((0, 0), G2N); n = (-d[1], d[0]); c = ALONG(G2, d, 2.0)
stop = LineString([ALONG(c, n, -14), ALONG(c, n, 14)]).buffer(1.5)
f = box(-130, -345, 205, 90).difference(unary_union(list(O.values()) + [stop]))
F = next(p for p in getattr(f, 'geoms', [f]) if p.contains(Point(60, -150)))
assert F.bounds[0] > -129 and F.bounds[2] < 204 and F.bounds[1] > -344 and F.bounds[3] < 89, F.bounds
def widest(A_, B_):
    def test(w):
        r = w * U / 2; e = F.buffer(-r)
        cs = [c_ for c_ in getattr(e, 'geoms', [e]) if not c_.is_empty]
        a = [c_ for c_ in cs if c_.distance(A_) <= r + 0.3]; b = [c_ for c_ in cs if c_.distance(B_) <= r + 0.3]
        return any(x is y for x in a for y in b), a, b
    lo, hi = 0.05, 12.0
    assert test(lo)[0]
    if test(hi)[0]: return hi, '-'
    while hi - lo > 0.004:
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if test(mid)[0] else (lo, mid)
    _, a, b = test(lo + 0.03)
    if not a: where, q = 'u zacatku', A_.centroid
    elif not b: where, q = 'u cile', B_.centroid
    else:
        pa, pb = nearest_points(unary_union(a), unary_union(b)); where, q = 'v trase', Point((pa.x + pb.x) / 2, (pa.y + pb.y) / 2)
    near = sorted((q.distance(g), nm) for nm, g in O.items())[:2]
    return lo, f'{where} ({q.x:.0f}; {q.y:.0f}): ' + ' / '.join(nm for _, nm in near)
start = Point(ALONG(G2, G2N, -16))
store = Point(G['face_frame'](G['_sface'], G['D2_T'])[0])
dv0, dv1 = 70.0, 79.0
house = Point(P(G['E_GABLE'] - 0.2, (dv0 + dv1) / 2))
wsd = G['_wface'].interpolate(G['D3_T'], normalized=True)
ws = Point(wsd.x - G['WN'][0] * .3, wsd.y - G['WN'][1] * .3)
tdoor = Point(P(*tq(G['TUR_R'] + 0.3, 0)))
print('\n== pruchody od vnitrni brany (prumer kruhu, m) ==')
for name, tgt, ref in (('brana - studna', O['studna s rumpalem'], 5.08), ('brana - sklad', store, 5.08),
                       ('brana - hlavni dvere', house, 5.08), ('brana - dvere dilny', ws, 4.90), ('brana - dvere vezicka-dvur', tdoor, 2.09)):
    w, k = widest(start, tgt)
    print(f'| {name} | {cz(w)} | {cz(ref)} | {cz(w - ref)} | {k} |')

# ---------- pockets at P1 and P5 ----------
print('\n== kapsy u P1 a P5 ==')
but = unary_union(G['LW_PIERS'] + [G['LW_BUTT']]); alls = body('etapa3-szk-pilire')
for i in (0, 4):
    p = G['LW_PIERS'][i]
    pc = min(getattr(alls, 'geoms', [alls]), key=lambda g: g.distance(p.centroid))
    print(f'P{i+1}: mezera telesa operaku k hradbe {cz(pc.distance(G["MAIN"]) * M)}, ke knihovne {cz(pc.distance(G["LIB_SHELL"]) * M)}, k podpore {cz(pc.distance(G["LW_SUPP"]) * M)}')

# ---------- ground at the feet of buttresses and door sills ----------
d = __import__('json').load(open(OUT))
con = [(e['customData']['vyska'], LineString([((e['x'] + q[0]) / 4, (e['y'] + q[1]) / 4) for q in e['points']])) for e in d['elements'] if e['id'].startswith('vrst-') and e['type'] == 'line']
src = __import__('json').load(open(TER))
raw = [(e['customData']['vyska'], LineString([(e['x'] + q[0], e['y'] + q[1]) for q in e['points']])) for e in src['elements'] if e['id'].startswith('vrst-')]
Z0 = src['svicov_hill']['z_ref']
if GRID:
    gd = pickle.load(open(GRID, 'rb')); g, X0, Y0, D = gd['grid'], gd['X0'], gd['Y0'], gd['D']
    def h(p):
        u, v = (p[0] - X0) / D, (p[1] - Y0) / D; i, j = int(u), int(v); a, b = u - i, v - j
        return g[j][i]*(1-a)*(1-b) + g[j][i+1]*a*(1-b) + g[j+1][i]*(1-a)*b + g[j+1][i+1]*a*b
print('\n== teren (hladiny pole; u studny z_ref %.3f = +-0) ==' % Z0)
pts = []
for i, p in enumerate(G['LW_PIERS']):
    ax = p.centroid
    blk = [g_ for g_ in getattr(G['LW_BUTT'], 'geoms', [G['LW_BUTT']]) if g_.distance(p) < 1]
    far = max((c_ for g_ in blk for c_ in g_.exterior.coords), key=lambda c_: Point(c_).distance(ax)) if blk else (ax.x, ax.y)
    foot_pts = [c_ for g_ in blk for c_ in g_.exterior.coords] + list(p.exterior.coords)
    pts.append((f'operak P{i+1}', foot_pts))
nrm = P(G['E_GABLE'], 74.5)
pts.append(('prah hlavnich dveri', [P(G['E_GABLE'], v_) for v_ in (70, 74.5, 79)]))
dpt = (wsd.x, wsd.y); wd = G['_unit']((0, 0), (-G['WN'][1], G['WN'][0]))
pts.append(('prah dveri dilny', [G['_along'](dpt, wd, t_ * U) for t_ in (-0.45, 0, 0.45)]))
for name, qs in pts:
    near = sorted((min(c.distance(Point(q)) for q in qs) * M, lv) for lv, c in raw)
    cross = sorted({lv for lv, c in raw for q in [None] if (len(qs) > 3 and c.intersects(Polygon(qs).convex_hull)) or (len(qs) <= 3 and c.intersects(LineString(qs)))})
    hs = [h(q) for q in qs] if GRID else None
    s = f'| {name} | '
    if hs: s += f'{cz(min(hs))} az {cz(max(hs))} | {cz(min(hs) - Z0)} az {cz(max(hs) - Z0)} | {cz(max(hs) - min(hs))} | '
    s += f'{near[0][1]} ({cz(near[0][0])} m) | {", ".join(map(str, cross)) or "zadna"} |'
    print(s)

# ---------- DM-only wording in v3 ----------
txt = [e for e in d['elements'] if e['type'] == 'text']
raws = open(OUT, encoding='utf-8').read()
print('\n== neverejna slova v JSON v3 ==')
for pat in ('prohloub', 'ramon', 'první knihy', 'výkop', 'jeskyn', 'archiv', 'proměn', 'lich(?!ob)', 'tajn', 'tajem', 'zakáz', 'nemrtv', 'fylakt', 'z ruiny'):
    hits = [(e['id'], e['text'].replace('\n', ' / ')) for e in txt if re.search(pat, e['text'] + ' ' + e.get('originalText', ''), re.I)]
    print(pat, '| v souboru', len(re.findall(pat, raws, re.I)), '| v popiscich', hits)
print('popisku celkem', len(txt))
for i in ('e0-studna-t', 't-p2-t', 't-p3-t'):
    print(i, repr(next(e['text'] for e in txt if e['id'] == i)))

# ---------- crops (light preview) ----------
png = os.path.join(TMP, 'c.png')
subprocess.run([sys.executable, 'render.py', OUT, png], check=True, env=dict(os.environ, RS='1'), stdout=subprocess.DEVNULL)
svg = open(png[:-3] + 'svg').read()
def crop(name, b, px, pad):
    x0, y0, x1, y1 = b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad
    w, h_ = x1 - x0, y1 - y0
    t = re.sub(r'viewBox="[^"]*" width="[^"]*" height="[^"]*"', 'viewBox="%g %g %g %g" width="%g" height="%g"' % (4*x0, 4*y0, 4*w, 4*h_, px, px*h_/w), svg, count=1)
    p = os.path.join(TMP, name + '.svg'); open(p, 'w').write(t)
    subprocess.run(['rsvg-convert', p, '-o', os.path.join(HERE, name + '.png')], check=True)
    print('vyrez', name, [round(v) for v in (x0, y0, x1, y1)])
print()
crop('prijimna', G['DU_FOOT'].bounds, 1400, 14)
crop('dilna', unary_union([G['WORKSHOP'], G['WS_WALL']]).bounds, 1200, 18)
crop('sz-kridlo', unary_union([body('etapa3-szk-pilire'), G['LW_SUPP']]).bounds, 1400, 28)
crop('jadro', (-125, -340, 200, 105), 1600, 0)

# ---------- why the two door values differ from the design: other targets, same method (diagnostic only) ----------
print('\n== pruchody: jine cile (diagnostika) ==')
def seg(pa, pb): return LineString([pa, pb])
wd = G['_unit']((0, 0), (-G['WN'][1], G['WN'][0]))
alts = [('hlavni dvere, cela sirka otvoru v 70-79', seg(P(G['E_GABLE'] - 0.2, 70), P(G['E_GABLE'] - 0.2, 79))),
        ('hlavni dvere, kdyby byly na v 80-89 (navrh-r2 1.2), stred', Point(P(G['E_GABLE'] - 0.2, 84.5))),
        ('dvere dilny, cela sirka 0,9 m', seg(G['_along'](ws.coords[0], wd, -0.45 * U), G['_along'](ws.coords[0], wd, 0.45 * U))),
        ('misto 1,5 m pred hlavnimi dvermi', Point(P(G['E_GABLE'] - 1.5 * U, 74.5))),
        ('misto 1,5 m pred dvermi dilny', Point(G['_along'](ws.coords[0], (-G['WN'][0], -G['WN'][1]), 1.5 * U)))]
for name, tgt in alts:
    w, k = widest(start, tgt)
    print(f'| {name} | {cz(w)} | {k} |')

print('\nodstupy od rohu u dveri (m): zarubne dveri dilny -> dum', cz(min(Point(G['_along'](ws.coords[0], wd, s_ * 0.45 * U)).distance(G['DU_FOOT']) for s_ in (-1, 1)) * M),
      '| zarubne hlavnich dveri -> knihovna', cz(min(Point(P(G['E_GABLE'], v_)).distance(lib) for v_ in (70, 79)) * M))
