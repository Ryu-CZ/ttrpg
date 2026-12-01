"""Measurements of section 5a (north-west wing, plan): outline, crown width, support, arcade piers, clear widths,
comparison with v2 and the committed v3 of section 4c, hashes of v1/v2/v3, crops.
Writes only into the temp dir and the PNGs next to this file.
Use: ~/.venvs/svicov/bin/python mereni.py <terrain.excalidraw> <empty temp dir>"""
import hashlib, json, math, os, re, runpy, subprocess, sys
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import nearest_points, unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
TER, TMP = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
ROOT = os.path.abspath(os.path.join(HERE, '../../../../maps/nastroje'))
os.chdir(ROOT)
def build(stage, name):
    os.environ['ETAPY'] = stage
    out = os.path.join(TMP, name + '.excalidraw')
    sys.argv = ['draw.py', TER, out]
    g = runpy.run_path(os.path.join(ROOT, 'draw.py'))
    png = os.path.join(TMP, name + '.png')
    subprocess.run([sys.executable, 'render.py', out, png], check=True, env=dict(os.environ, RS='0.6'),
                   stdout=subprocess.DEVNULL)
    subprocess.run(['rsvg-convert', png.replace('.png', '.svg'), '-o', os.path.join(TMP, name + '-nahled.png')], check=True)
    return g
build('etapa0.py', 'v1'); V2 = build('etapy_vez.py', 'v2'); G = build('etapa3.py', 'v3')
M = G['UNIT_M']; U = 1 / M
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def m(p): return f'({p[0] * M:.2f}; {p[1] * M:.2f})'
def j(p): return f'({p[0]:.1f}; {p[1]:.1f})'
MAIN, OUT, SUP, PIERS = G['MAIN'], G['LW_OUT'], G['LW_SUPP'], G['LW_PIERS']
uv = G['_uv']

print('\n== hashe ==')
readme = open('README.md').read()
for n, f in (('v1', 'svicov-plan-v1-jadro'), ('v2', 'svicov-plan-v2-etapa1-2'), ('v3', 'svicov-plan-v3-etapa3')):
    for new, old in ((f'{n}.excalidraw', f'../{f}.excalidraw'), (f'{n}-nahled.png', f'../{f}-nahled.png')):
        h = sha(os.path.join(TMP, new))
        print(n, new, h, '| soubor v maps shodný:', h == sha(old), '| v README:', h in readme)
for f in ('../svicov-tom-plan.excalidraw', '../svicov-plan-etapa3-vize.excalidraw',
          '../../work/004-etapa-3/uzivatel-vize-etapa3.png', TER):
    print(os.path.basename(f), sha(f))

print('\n== obrys (náčrt j. | m) ==')
corn = list(OUT.simplify(0.8).exterior.coords)[:-1]
for c in corn: print(j(c), m(c), 'u,v j.', [round(v, 1) for v in uv(c)])
print('lom hradby (LW_TIP)', j(G['LW_TIP']), m(G['LW_TIP']))
print('dvorní hrana', j(G['LW_S']), m(G['LW_S']), '->', j(G['LW_E']), m(G['LW_E']),
      f"délka {math.dist(G['LW_S'], G['LW_E']) * M:.2f} m")
print('odchylka od červené linie: začátek', round(math.dist(G['LW_S'], (22, -216)) * M, 2), 'm, konec',
      round(math.dist(G['LW_E'], (102, -298)) * M, 2), 'm')
print(f'plocha patra {OUT.area * M * M:.1f} m2')
def ray(p, d, geom, far=200):
    g = LineString([p, (p[0] + d[0] * far, p[1] + d[1] * far)]).intersection(geom)
    return min((Point(p).distance(q) for q in getattr(g, 'geoms', [g]) if not q.is_empty), default=None)
nwd, nd = G['LW_NWD'], G['LW_ND']
walls = [('SZ hradba', G['LW_NWP'], nwd, G['LW_NWN']), ('severní hradba', G['LW_NP'], nd, G['LW_NN'])]
TIP = G['LW_TIP']
for nm, p0, d, n, in walls:
    near = SUP.buffer(0.3)
    ss = [k * 0.5 for k in range(-60, 400)]
    on = [s for s in ss if LineString([(p0[0] + d[0] * s + n[0] * v, p0[1] + d[1] * s + n[1] * v) for v in (0.5, 3.5)]
                                      ).intersects(near)]
    s_tip = (TIP[0] - p0[0]) * d[0] + (TIP[1] - p0[1]) * d[1]
    s0, s1 = min(on), max(on)
    s0, s1 = (s0, min(s1, s_tip)) if nm == 'SZ hradba' else (max(s0, s_tip), s1)
    print(f'\n== {nm}: délka líce pod křídlem {(s1 - s0) * M:.2f} m ==')
    wd = []
    s = s0
    while s <= s1:
        if abs(s - s_tip) * M >= 1.3:
            q = (p0[0] + d[0] * s, p0[1] + d[1] * s)
            g = LineString([(q[0] + n[0] * 5, q[1] + n[1] * 5), (q[0] - n[0] * 20, q[1] - n[1] * 20)]).intersection(MAIN)
            part = min(getattr(g, 'geoms', [g]), key=lambda p: p.distance(Point(q)))
            wd.append((part.length * M, q))
        s += 1.0
    lo, hi = min(wd), max(wd)
    print(f'koruna: min {lo[0]:.2f} m u {j(lo[1])}, max {hi[0]:.2f} m u {j(hi[1])}, průměr '
          f'{sum(w for w, _ in wd) / len(wd):.2f} m, vzorků {len(wd)}, pod 1,0 m: {sum(w < 1.0 for w, _ in wd)}')
    # depth of the wing: from the wall face to the courtyard line, square to the wall
    for f in (0.05, 0.35, 0.65, 0.95):
        s = s0 + (s1 - s0) * f; q = (p0[0] + d[0] * s, p0[1] + d[1] * s)
        r = ray(q, n, LineString([G['LW_S'], G['LW_E']]))
        if r: print(f'  hloubka křídla od líce k dvorní hraně u {j(q)}: {r * M:.2f} m')

print('\n== podpora ==')
print(f'plocha {SUP.area * M * M:.2f} m2, částí 1: {SUP.geom_type == "Polygon"}, odstup od zdiva hradby '
      f'{SUP.distance(MAIN) * M:.3f} m, průnik se zdivem {SUP.intersection(MAIN).area * M * M:.4f} m2')
for c in list(SUP.simplify(0.8).exterior.coords)[:-1]: print(' ', j(c), m(c))

print('\n== pilíře ==')
cd, cn = G['LW_CD'], G['LW_CN']
for k, (t, p) in enumerate(zip(G['LW_AX'], PIERS)):
    c = (p.centroid.x, p.centroid.y)
    print(f'P{k + 1} střed {j(c)} {m(c)} t={t * M:.2f} m')
for k, (a, b) in enumerate(zip(G['LW_AX'], G['LW_AX'][1:])):
    print(f'pole {k + 1}-{k + 2}: osově {(b - a) * M:.2f} m, světle {(b - a - G["LW_PIL"]) * M:.2f} m')
print(f'sál knihovny: rozteče', [round((b - a) * M, 2) for a, b in zip(G['BAYS'], G['BAYS'][1:])])
HARD = {'zdivo hradby a příčné zdi': MAIN, 'podpora': SUP, 'knihovna a věžička': G['LIB_GROUND']}
EXTRA = {i: g for i, g in ((l[0], LineString(l[1])) for l in G['EXTRA_LINES']) if i.startswith('dv-vez-dvur')}
def near(a, b):
    p, q = nearest_points(a, b); return a.distance(b) * M, (q.x, q.y)
for k, p in enumerate(PIERS):
    out = []
    for n, g in list(HARD.items()) + [('dveře věžička–dvůr (křídlo i oblouk)', unary_union(list(EXTRA.values())))]:
        d, q = near(p, g); out.append(f'{n} {d:.2f}')
    # depth of the walk behind the pier, square to the arcade
    rs = []
    for a in (-0.49, 0, 0.49):
        t = G['LW_AX'][k] + a * G['LW_PIL']
        q = (G['LW_S'][0] + cd[0] * t + cn[0] * (G['LW_PIL'] + 0.01), G['LW_S'][1] + cd[1] * t + cn[1] * (G['LW_PIL'] + 0.01))
        r = ray(q, cn, unary_union(list(HARD.values())))
        if r is not None: rs.append(r)
    print(f'P{k + 1}: ' + ' | '.join(out) + f' | kolmo za pilířem {min(rs) * M:.2f} m' if rs else f'P{k + 1}: {out}')
doors = unary_union(list(EXTRA.values()))
inner = LineString([(q[0] + cn[0] * G['LW_PIL'], q[1] + cn[1] * G['LW_PIL']) for q in (G['LW_S'], G['LW_E'])])
for nm, a, b in (('řada pilířů (vnitřní líc) – podpora SZ', inner, SUP), ('dveře věžička–dvůr – podpora', doors, SUP),
                 ('dveře věžička–dvůr – řada pilířů', doors, unary_union(PIERS)),
                 ('věžička – podpora (průchod kolem)', G['LIB_GROUND'], SUP)):
    p, q = nearest_points(a, b)
    print(f'{nm}: {a.distance(b) * M:.2f} m u {j((p.x, p.y))} – {j((q.x, q.y))}')

print('\n== studna a cesta ==')
well = unary_union([G['WELL']] + [LineString(l[1]) for l in G['EXTRA_LINES'] if l[0].startswith('e1-rumpal')])
for nm, g in (('obruba studny', G['WELL']), ('studna s rumpálem', well)):
    d, k = min((p.distance(g), k) for k, p in enumerate(PIERS))
    p, q = nearest_points(PIERS[k], g)
    print(f'{nm}: nejblíž P{k + 1} {d * M:.2f} m ({j((p.x, p.y))} – {j((q.x, q.y))}); obrys patra {OUT.distance(g) * M:.2f} m')
road = LineString(G['ROAD_PTS'])
for nm, g in (('obrys patra', OUT), ('pilíře', unary_union(PIERS)), ('podpora', SUP)):
    p, q = nearest_points(g, road)
    print(f'osa cesty – {nm}: {g.distance(road) * M:.2f} m ({j((p.x, p.y))} – cesta {j((q.x, q.y))})')
p, q = nearest_points(OUT, road)
old = unary_union([V2['MAIN'], V2['LIB_GROUND']] + [g for n, g, _ in V2['NEW_BODIES'] if n.startswith('etapa')])
print(f'v2 v témže bodě cesty {j((q.x, q.y))}: nejbližší stavba {old.distance(q) * M:.2f} m')

print('\n== ochoz, věžička, dveře patra ==')
for nm, g in (('obrys patra', OUT), ('podpora', SUP), ('pilíře', unary_union(PIERS)), ('podesta', G['LW_LANDP'])):
    print(f'{nm} ∩ MAIN {g.intersection(MAIN).area * M * M:.4f} m2 | ∩ knihovna+věžička '
          f'{g.intersection(G["LIB_GROUND"]).area * M * M:.4f} m2')
for n in ('MAIN', 'LIB_GROUND', 'LIB_UPPER', 'STAIR', 'GALLERY', 'WELL', 'wall_old', 'ROM_E', 'GOT_E', 'H_FOOT_P' ):
    if n in V2: print(n, 'shodné s v2:', V2[n].equals_exact(G[n], 1e-9))
print('ROAD_PTS shodné s v2:', V2['ROAD_PTS'] == G['ROAD_PTS'])
print(f"nadstavba (okap, 8úhelník apotéma {G['EW_'] * M:.2f} m) → obrys patra: "
      f"{OUT.distance(G['uoct']((G['CXT'], G['TUR_C'][1]), G['EW_'] / math.cos(math.pi / 8))) * M:.2f} m")
print(f"podesta délka {(G['LW_A'] - G['LW_SHAFT']) * M:.2f} m, šířka {G['LW_LAND'] * M:.2f} m; přesah nadstavby za dřík "
      f"{(G['SW_'] - G['TW']) * M:.2f} m; podlaha +7,0, trám {G['H_SUP0']}, podlaha nadstavby {G['H_SUP0'] + 0.3}")
print('podesta → dřík (osmiboký obrys) m', round(G['LW_LANDP'].distance(G['uoct'](G['TUR_C'], G['TUR_R'])) * M, 3),
      '| podesta → obrys patra m', round(G['LW_LANDP'].distance(OUT) * M, 3))
print('podesta střed', j((G['LW_LANDP'].centroid.x, G['LW_LANDP'].centroid.y)))
door = [LineString(l[1]) for l in G['EXTRA_LINES'] if l[0].startswith('e3-szk-dv')]
print('dveře patra uvnitř obrysu:', all(d.within(OUT.buffer(0.1)) for d in door),
      '| dveřní střed', j(G['P'](*G['_dq'](G['LW_A'], 0))), m(G['P'](*G['_dq'](G['LW_A'], 0))))
lf = G['LF_POLY']
print(f'obrys křídla → obrys patra knihovny {OUT.distance(lf) * M:.2f} m')

print('\n== proti commitu b57f298 (4c) ==')
def els(t): return {e['id']: e for e in json.loads(t)['elements']}
new = els(open(os.path.join(TMP, 'v3.excalidraw')).read())
prev = els(subprocess.run(['git', 'show', 'b57f298:./../svicov-plan-v3-etapa3.excalidraw'], capture_output=True,
                          text=True, check=True).stdout)
st = lambda e: {k: v for k, v in e.items() if k not in ('index', 'seed', 'versionNonce')}
add, gone = [i for i in new if i not in prev], [i for i in prev if i not in new]
chg = [i for i in new if i in prev and st(new[i]) != st(prev[i])]
fam = lambda ids: sorted({re.sub(r'(-(lic|srafa|vypln)-.*|-\d+)$', '', i) for i in ids})
print('přibylo', len(add), fam(add), '\nubylo', len(gone), fam(gone), '\nzměněno', len(chg), fam(chg))

svg = open(os.path.join(TMP, 'v3.svg')).read()
def crop(name, x0, y0, x1, y1, k):
    s = re.sub(r'viewBox="[^"]*" width="[^"]*" height="[^"]*"',
               f'viewBox="{x0*4} {y0*4} {(x1-x0)*4} {(y1-y0)*4}" width="{int((x1-x0)*k)}" height="{int((y1-y0)*k)}"', svg, count=1)
    open(os.path.join(TMP, 'c.svg'), 'w').write(s)
    subprocess.run(['rsvg-convert', os.path.join(TMP, 'c.svg'), '-o', os.path.join(HERE, name + '.png')], check=True)
crop('kridlo', -55, -325, 130, -180, 7)
crop('vezicka', -42, -276, 36, -206, 14)
crop('sz-cip', 15, -325, 125, -265, 11)
q = nearest_points(unary_union(PIERS), G['WELL'])[0]
crop('studna-pilir', 0, -246, 105, -140, 9)
