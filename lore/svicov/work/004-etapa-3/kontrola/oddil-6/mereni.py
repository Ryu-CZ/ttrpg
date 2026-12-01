"""Checks of section 6 (common check): courtyard clear widths v3 against v2, plan collisions, roof drainage data,
reproducibility and hashes, text overlaps, list of labels, crops. Measures only; changes no geometry.
Writes only into the temp dir and the PNGs next to this file.
Use: ~/.venvs/svicov/bin/python mereni.py <terrain.excalidraw> <empty temp dir>"""
import hashlib, json, math, os, re, runpy, shutil, subprocess, sys
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import nearest_points, unary_union

sys.dont_write_bytecode = True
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
build('etapa0.py', 'v1'); V2 = build('etapy_vez.py', 'v2'); G = build('etapa3.py', 'v3'); build('etapa3.py', 'v3b')
M = G['UNIT_M']; U = 1 / M
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def j(p): return f'({p[0]:.0f}; {p[1]:.0f})'
def cz(x, n=2): return f'{x:.{n}f}'.replace('.', ',')

print('\n== hashe a reprodukovatelnost ==')
readme = open('README.md').read()
for n, f in (('v1', 'svicov-plan-v1-jadro'), ('v2', 'svicov-plan-v2-etapa1-2'), ('v3', 'svicov-plan-v3-etapa3')):
    for suf in ('.excalidraw', '-nahled.png'):
        x = sha(os.path.join(TMP, n + suf))
        print(f'{n}{suf} {x} | maps shodný: {x == sha("../" + f + suf)} | v README: {x in readme}')
for suf in ('.excalidraw', '-nahled.png'):
    a, b = sha(os.path.join(TMP, 'v3' + suf)), sha(os.path.join(TMP, 'v3b' + suf))
    print(f'v3 podruhé{suf} {b} | shodné s prvním: {a == b}')
for f in ('../svicov-tom-plan.excalidraw', '../svicov-plan-etapa3-vize.excalidraw',
          '../../work/004-etapa-3/uzivatel-vize-etapa3.png', TER):
    print(os.path.basename(f), sha(f))
for n in ('MAIN', 'LIB_GROUND', 'LIB_UPPER', 'STAIR', 'GALLERY', 'WELL', 'WORKSHOP', 'wall_old', 'ROM_E', 'GOT_E'):
    print(n, 'shodné s v2:', V2[n].equals_exact(G[n], 1e-9))
print('ROAD_PTS shodné s v2:', V2['ROAD_PTS'] == G['ROAD_PTS'])

# ---------- ground-level obstacles ----------
def lines_of(g, prefix): return [l for l in g['EXTRA_LINES'] if l[0].startswith(prefix)]
def obstacles(g, v3):
    P, uoct, urect = g['P'], g['uoct'], g['urect']
    lib = unary_union([urect(0, 0, g['E_GABLE'], 62), g['LIB_SHELL'], uoct(g['TUR_C'], g['TUR_R'])])
    posts = [Polygon(l[1]) for l in lines_of(g, 'e1-rumpal-sloup')]
    rope = [LineString(l[1]).buffer(0.3) for l in lines_of(g, 'e1-rumpal-val') + lines_of(g, 'e1-rumpal-klika')]
    o = {'hradba a staré zdi': g['MAIN'],
         'knihovna a věžička': lib,
         'schody k ochozu': g['STAIR'],
         'studna s rumpálem': unary_union([g['circle'](g['WELL_C'], g['WR_O']), g['WELL']] + posts + rope),
         'kuchyně': (g['KIT3_OUT'] if v3 else g['KIT_OUT']).difference(g['MAIN']),
         'dílna': unary_union([g['WORKSHOP']] + ([g['WS_WALL']] if v3 else
                              [g['front'].buffer(1.5, cap_style=2)])).difference(g['MAIN']),
         'křídlo dveří věžička–dvůr (otevřené)': LineString(lines_of(g, 'dv-vez-dvur-kridlo')[0][1]).buffer(0.25)}
    if v3:
        o.update({'sklad': unary_union([g['SK_FOOT'], g['SK_WALL']]), 'Přijímna': g['H_FOOT_P'],
                  'příložky dvůr': unary_union(g['LF_PAD_Y']), 'SZ podpora': g['LW_SUPP'],
                  'SZ pilíře': unary_union(g['LW_PIERS'])})
    return o
O2, O3 = obstacles(V2, False), obstacles(G, True)
ALONG = G['_along']
G2, G2N = G['G2'], G['G2N']
def free_space(o):
    d = G['_unit']((0, 0), G2N); n = (-d[1], d[0]); c = ALONG(G2, d, 2.0)
    stop = LineString([ALONG(c, n, -14), ALONG(c, n, 14)]).buffer(1.5)       # closes the gate towards the outside
    f = box(-130, -345, 205, 90).difference(unary_union(list(o.values()) + [stop]))
    comp = next(p for p in getattr(f, 'geoms', [f]) if p.contains(Point(60, -150)))
    assert comp.bounds[0] > -129 and comp.bounds[2] < 204 and comp.bounds[1] > -344 and comp.bounds[3] < 89, comp.bounds
    return comp
F2, F3 = free_space(O2), free_space(O3)

def widest(free, o, A, B):
    """widest disc (diameter, m) that can get from a position touching A to a position touching B; with bottleneck"""
    def test(w):
        r = w * U / 2
        e = free.buffer(-r)
        cs = [c for c in getattr(e, 'geoms', [e]) if not c.is_empty]
        a = [c for c in cs if c.distance(A) <= r + 0.3]; b = [c for c in cs if c.distance(B) <= r + 0.3]
        return any(x is y for x in a for y in b), a, b
    lo, hi = 0.05, 12.0
    assert test(lo)[0], (A, B)
    if test(hi)[0]: return hi, '—'
    while hi - lo > 0.004:
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if test(mid)[0] else (lo, mid)
    _, a, b = test(lo + 0.03)
    if not a: where, q = 'u začátku', A.centroid
    elif not b: where, q = 'u cíle', B.centroid
    else:
        pa, pb = nearest_points(unary_union(a), unary_union(b))
        where, q = 'v trase', Point((pa.x + pb.x) / 2, (pa.y + pb.y) / 2)
    near = sorted((q.distance(g), n) for n, g in o.items())[:2]
    return lo, f'{where} {j((q.x, q.y))}: ' + ' / '.join(n for _, n in near)

P, tq, gp_, face_frame = G['P'], G['tq'], G['_gp'], G['face_frame']
def on_face(line, t):
    p, d, n = face_frame(line, t); return Point(p), (-n[0], -n[1])
start = Point(ALONG(G2, G2N, -16))
sa, sb, sp = G['ST1'], G['SV1'], G['_sp']
t_door = Point(P(*tq(G['TUR_R'] + 0.3, 0)))
_fc = V2['front'].interpolate(0.5, normalized=True)
v2front = Point(_fc.x - V2['_fn'][0] * 1.8, _fc.y - V2['_fn'][1] * 1.8)         # courtyard face of the timber door
dp3 = G['_wface'].interpolate(G['D3_T'], normalized=True)
kit_door = on_face(G['_cw'], 0.52)
store_door = on_face(G['_sface'], G['D2_T'])
house_door = Point(gp_(G['H_DC'], G['H_V'] + 0.2))
lib_door = Point(P(G['E_GABLE'] + 1.0, 40.5))
well2, well3 = O2['studna s rumpálem'], O3['studna s rumpálem']
routes = [  # name, target v2, target v3
    ('brána → studna (obruba)', well2, well3),
    ('brána → konec cesty pod věží', Point(G['ROAD_PTS'][-1]), Point(G['ROAD_PTS'][-1])),
    ('brána → pata schodů na ochoz (z boku, první 1 m)', LineString([sp(sa - 8, sb + 0.3), sp(sa, sb + 0.3)]),
     LineString([sp(sa - 8, sb + 0.3), sp(sa, sb + 0.3)])),
    ('brána → pata schodů na ochoz (zepředu, čelo 1. stupně)', Point(sp(sa + 0.4, (G['SV0'] + sb) / 2)),
     Point(sp(sa + 0.4, (G['SV0'] + sb) / 2))),
    ('brána → dveře Přijímny (ve v2 totéž místo)', house_door, house_door),
    ('brána → dveře dílny', Point(v2front.x, v2front.y), Point(dp3.x - G['WN'][0] * .3, dp3.y - G['WN'][1] * .3)),
    ('brána → dveře kuchyně', kit_door[0], kit_door[0]),
    ('brána → dveře skladu (ve v2 totéž místo)', store_door[0], store_door[0]),
    ('brána → dveře věžička–dvůr (podloubím)', t_door, t_door),
    ('brána → jižní dveře knihovny', lib_door, lib_door),
]
print('\n== 1a. nejširší průchod na trase od vnitřní brány (průměr kruhu, m) ==')
print('začátek trasy', j((start.x, start.y)), '(asi 1,9 m uvnitř za průchodem G2)')
for name, A2, A3 in routes:
    w2, k2 = widest(F2, O2, start, A2); w3, k3 = widest(F3, O3, start, A3)
    print(f'| {name} | {cz(w2)} | {cz(w3)} | {cz(w3 - w2)} | {k3} | {"NÁLEZ" if w3 < 1.5 else "OK"} |  v2: {k2}')

print('\n== 1b. studna: nejmenší světlá mezera od obruby/rumpálu (m) ==')
def gap(a, b): return a.distance(b) * M
def where(a, b):
    p, q = nearest_points(a, b); return j(((p.x + q.x) / 2, (p.y + q.y) / 2))
for n in O3:
    if n == 'studna s rumpálem': continue
    d3 = gap(well3, O3[n]); d2 = gap(well2, O2[n]) if n in O2 else None
    if d3 < 10: print(f'| studna – {n} | {cz(d2) if d2 is not None else "—"} | {cz(d3)} | '
                      f'{cz(d3 - d2) if d2 is not None else "—"} | {where(well3, O3[n])} |')
road = LineString(G['ROAD_PTS'])
print(f'studna – osa cesty: v2 {cz(gap(well2, road))} v3 {cz(gap(well3, road))}; obruba bez rumpálu – osa '
      f'{cz(gap(G["WELL"], road))}; nejbližší zdivo celkem v2 '
      f'{cz(min(gap(well2, g) for n, g in O2.items() if g is not well2))} v3 '
      f'{cz(min(gap(well3, g) for n, g in O3.items() if g is not well3))}')

print('\n== 1c. volná hloubka před dveřmi, kolmo na líc (m; 3 paprsky přes šířku dveří 0,8 m, nejmenší) ==')
def depth(o, p, n, own):
    d = G['_unit']((0, 0), n); t = (-d[1], d[0]); best = 99.0; who = '—'
    for off in (-0.4 * U, 0.0, 0.4 * U):
        q = ALONG(ALONG((p.x, p.y), t, off), d, 0.6)
        ray = LineString([q, ALONG(q, d, 400)])
        for nm, g in o.items():
            if nm in own: continue
            i = ray.intersection(g)
            if i.is_empty: continue
            dd = (Point(q).distance(i) + 0.6) * M
            if dd < best: best, who = dd, nm
    return best, who
f2 = V2['front']; fn = V2['_fn']
doors = [('kuchyně', kit_door[0], kit_door[1], kit_door[0], kit_door[1], ('kuchyně',)),
         ('dílna', v2front, (-fn[0], -fn[1]), dp3, (-G['WN'][0], -G['WN'][1]), ('dílna', 'kuchyně')),
         ('sklad', store_door[0], store_door[1], store_door[0], store_door[1], ('sklad', 'kuchyně')),
         ('Přijímna', Point(gp_(G['H_DC'], G['H_V'])), G['_gn'], Point(gp_(G['H_DC'], G['H_V'])), G['_gn'], ('Přijímna',)),
         ('věžička–dvůr', t_door, (lambda a, b: (b[0] - a[0], b[1] - a[1]))(P(*G['TUR_C']), (t_door.x, t_door.y)),
          t_door, (lambda a, b: (b[0] - a[0], b[1] - a[1]))(P(*G['TUR_C']), (t_door.x, t_door.y)),
          ('knihovna a věžička', 'křídlo dveří věžička–dvůr (otevřené)')),
         ('knihovna jih', lib_door, G['uvv']((1, 0)), lib_door, G['uvv']((1, 0)), ('knihovna a věžička',))]
for name, p2, n2, p3, n3, own in doors:
    d2, w2 = depth(O2, p2, n2, own); d3, w3 = depth(O3, p3, n3, own)
    print(f'| před dveřmi: {name} {j((p3.x, p3.y))} | {cz(d2)} ({w2}) | {cz(d3)} ({w3}) | {cz(d3 - d2)} | '
          f'{"NÁLEZ" if d3 < 1.5 else "OK"} |')

print('\n== 1c2. kolem skladu a dílny: od dvorního líce k nejbližší jiné stavbě (m; bez těch, které se líce dotýkají) ==')
for nm, own, l2, l3 in (('sklad', ('sklad', 'kuchyně'), G['_sface'], G['_sface']),
                        ('dílna', ('dílna', 'kuchyně'), V2['front'], G['_wface'])):
    for other in O3:
        if other in own or other.startswith(('křídlo', 'hradba')): continue          # the faces end at the old walls
        d3 = O3[other].distance(l3) * M; d2 = O2[other].distance(l2) * M if other in O2 else None
        if d3 < 8: print(f'| líc {nm} – {other} | {cz(d2) if d2 is not None else "—"} | {cz(d3)} | '
                         f'{cz(d3 - d2) if d2 is not None else "—"} | {where(l3, O3[other])} |')

print('\n== 1d. dveřní křídla do dvora ==')
for l in G['EXTRA_LINES']:
    m = re.fullmatch(r'(?!v-|t-)(.*dv.*)-kridlo', l[0])
    if not m: continue
    if m.group(1) == 'e3-szk-dv': print('e3-szk-dv: v patře +7 na ochoz, do dvora nezasahuje'); continue
    arc = next(a for a in G['EXTRA_LINES'] if a[0] == m.group(1) + '-oblouk')[1]
    sec = Polygon([l[1][0]] + list(arc)).buffer(0)
    built = unary_union([g for n, g in O3.items() if 'křídlo' not in n])
    out = sec.difference(built).intersection(F3.buffer(0.3)).area / sec.area
    print(f'{m.group(1)}: podíl výseče ve volném dvoře {out:.0%}')
leaf = O3['křídlo dveří věžička–dvůr (otevřené)']
for n in ('SZ podpora', 'SZ pilíře', 'hradba a staré zdi'):
    print(f'otevřené křídlo věžička–dvůr – {n}: {cz(gap(leaf, O3[n]))} m (oblouk výseče: viz oddíl 5a 1,65 / 2,08)')
arc = Polygon([lines_of(G, 'dv-vez-dvur-kridlo')[0][1][0]] + list(lines_of(G, 'dv-vez-dvur-oblouk')[0][1])).buffer(0)
for n in ('SZ podpora', 'SZ pilíře'):
    print(f'výseč dveří věžička–dvůr – {n}: {cz(gap(arc, O3[n]))} m')

print('\n== 1e. podloubí SZ křídla (m) ==')
hard = unary_union([G['LW_SUPP'], O3['hradba a staré zdi'], O3['knihovna a věžička']])
CD, CN = G['LW_CD'], G['LW_CN']
for k, t in enumerate(G['LW_AX']):
    ds = []
    for o_ in (-2.4, -1.2, 0.0, 1.2, 2.4):                       # rays across the pier width, shortest
        q = ALONG(ALONG(G['LW_S'], CD, t + o_), CN, G['LW_PIL'] + 0.05)
        i = LineString([q, ALONG(q, CN, 200)]).intersection(hard)
        if not i.is_empty: ds.append(Point(q).distance(i) * M)
    print(f'za pilířem P{k + 1}, kolmo: {cz(min(ds)) if ds else "—"} | '
          f'nejkratší P{k + 1}–(podpora/zdivo): {cz(gap(G["LW_PIERS"][k], hard))}')
for k, (a, b) in enumerate(zip(G['LW_PIERS'], G['LW_PIERS'][1:])):
    print(f'pole P{k + 1}–P{k + 2}: světle {cz(gap(a, b))}')
shaft = G['uoct'](G['TUR_C'], G['TUR_R'])
print(f'kout dřík věžičky – čelo podpory: {cz(gap(shaft, G["LW_SUPP"]))} {where(shaft, G["LW_SUPP"])}')
for a, b in zip(range(1, 5), range(2, 6)):
    A = Point(ALONG(ALONG(G['LW_S'], CD, (G['LW_AX'][a - 1] + G['LW_AX'][b - 1]) / 2), CN, G['LW_PIL'] / 2))
    w, k = widest(F3, O3, start, A); wd, kd = widest(F3, O3, A, t_door)
    print(f'pole {a} (P{a}–P{b}): od brány do pole {cz(w)} | z pole ke dveřím věžičky {cz(wd)} {kd}')
print(f'podpora – dveře věžička–dvůr (křídlo): {cz(gap(leaf, G["LW_SUPP"]))}')
w, k = widest(F2, O2, start, Point(ALONG(G['LW_S'], CN, 30))); w3, k3 = widest(F3, O3, start, Point(ALONG(G['LW_S'], CN, 30)))
print(f'plocha pozdějšího podloubí u věžičky: v2 {cz(w)} v3 {cz(w3)} {k3}')

print('\n== 1f. úzká místa pod 1,5 m mezi stavbami (nedotýkají se; v3, ve v2 stejná dvojice) ==')
NEWN = ('kuchyně', 'sklad', 'dílna', 'Přijímna', 'příložky dvůr', 'SZ podpora', 'SZ pilíře')
def parts(g): return [p for p in getattr(g, 'geoms', [g]) if not p.is_empty]
names = list(O3)
for i, a in enumerate(names):
    for b in names[i:]:
        for ka, pa in enumerate(parts(O3[a]) if a in ('SZ pilíře', 'příložky dvůr') else [O3[a]]):
            for kb, pb in enumerate(parts(O3[b]) if b in ('SZ pilíře', 'příložky dvůr') else [O3[b]]):
                if a == b or not (a in NEWN or b in NEWN): continue
                d = gap(pa, pb)
                if 0.005 < d < 1.5:
                    tag = (f' P{[round(x.centroid.x, 1) for x in G["LW_PIERS"]].index(round(pa.centroid.x, 1)) + 1}'
                           if a == 'SZ pilíře' else '') + (
                           f' P{[round(x.centroid.x, 1) for x in G["LW_PIERS"]].index(round(pb.centroid.x, 1)) + 1}'
                           if b == 'SZ pilíře' else '')
                    d2 = cz(gap(O2[a], O2[b])) if a in O2 and b in O2 else '—'
                    print(f'| {a} – {b}{tag} | {d2} | {cz(d)} | {where(pa, pb)} |')
print('průchody bran (světlost, m) v2/v3: G1 2,00, G2 2,00 (řez _c1/_c2 beze změny:',
      V2['_c1'].equals_exact(G['_c1'], 1e-9), V2['_c2'].equals_exact(G['_c2'], 1e-9), ') | hlavní brána 2,50')
print('schody: šířka', cz((G['SV1'] - G['SV0']) * M), '| ochoz', cz(G['GAL_W'] * M), '| dveře věže', cz(2 * G['DW'] * M))
fr = LineString([sp(sa, G['SV0']), sp(sa, G['SV1'])])
print(f'čelo 1. stupně – knihovna: {cz(gap(fr, O3["knihovna a věžička"]))} až '
      f'{cz(max(Point(c).distance(O3["knihovna a věžička"]) for c in fr.coords) * M)} m')

# ---------- 2. collisions ----------
print('\n== 2. kolize v půdorysu (překryv m2) ==')
new = {'prodloužení kuchyně': G['KIT3_OUT'].difference(G['KIT_OUT']).difference(G['MAIN']),
       'sklad (stopa a zeď)': O3['sklad'], 'zeď dílny': G['WS_WALL'], 'Přijímna': G['H_FOOT_P'],
       'příložky dvůr': O3['příložky dvůr'], 'příložky západ': unary_union(G['LF_PAD_W']),
       'SZ podpora': G['LW_SUPP'], 'SZ pilíře': O3['SZ pilíře']}
band = road.buffer(1.0 * U)
passages = unary_union([G['_c1'], G['_c2'], G['_gcut']])
tests = {'pás cesty 2 m': band, 'studna s rumpálem': well3, 'průchody bran': passages}
old = {'hradba a staré zdi': G['MAIN'], 'knihovna (stopa)': O3['knihovna a věžička'], 'schody': G['STAIR'],
       'dílna (stará stopa)': G['WORKSHOP'].difference(G['MAIN']), 'ochoz (+7, nad)': G['GALLERY'], 'kuchyně (stará stopa)': G['KIT_OUT'].difference(G['MAIN'])}
def area(a, b): return a.intersection(b).area * M * M
print('| nová stavba | ' + ' | '.join(tests) + ' | k ose cesty m | ' + ' | '.join(old) + ' |')
for n, g in new.items():
    print(f'| {n} | ' + ' | '.join(cz(area(g, t), 3) for t in tests.values()) + f' | {cz(gap(g, road))} | ' +
          ' | '.join(cz(area(g, t), 3) for t in old.values()) + ' |')
print('nové mezi sebou (nenulové nebo dotyk):')
ns = list(new)
over = 0
for i, a in enumerate(ns):
    for b in ns[i + 1:]:
        x = area(new[a], new[b])
        if x > 0.0005: print(f'  PŘEKRYV {a} × {b}: {x:.4f}'); over += 1
        elif gap(new[a], new[b]) < 0.005: print(f'  dotyk {a} – {b} (překryv {x:.4f})')
print('  počet překryvů nových mezi sebou:', over)
up = {'patro knihovny +8,6': G['LF_POLY'], 'SZ patro +7': G['LW_OUT'], 'SZ střecha': G['LQ_ROOF']}
for n, g in up.items():
    print(f'nad terénem {n}: průchody bran {cz(area(g, passages), 3)}, pás cesty {cz(area(g, band), 3)}, k ose cesty '
          f'{cz(gap(g, road))} m, hradba {cz(area(g, G["MAIN"]), 3)}')
for a in up:
    for b in up:
        if a < b: print(f'nad terénem {a} × {b}: překryv {area(up[a], up[b]):.3f} m2')
print(f'staré proti pásu cesty (kontrola pásu): hradba {cz(area(G["MAIN"], band), 3)} m2 (průchody), studna '
      f'{cz(area(well3, band), 3)}')

# ---------- 3. drainage ----------
print('\n== 3. odtok ==')
def arrow(prefix): return lines_of(G, prefix)[0][1]
for nm, ax, tip in (('kuchyně + sklad', 'e3-odtok-osa', G['OUTLET']), ('dílna', 'e3-odtok-dilna-osa', G['WS_OUTLET']),
                    ('Přijímna', 'e3-odtok-prijimna-osa', G['H_OUTLET'])):
    a = arrow(ax); q = Point(tip)
    ds = {'kuchyně': kit_door[0], 'sklad': store_door[0], 'dílna': dp3, 'Přijímna': Point(gp_(G['H_DC'], G['H_V']))}
    near = sorted((q.distance(v) * M, k) for k, v in ds.items())[:2]
    print(f'{nm}: šipka {j(a[0])} → {j(tip)}; hrot od dveří: ' + ', '.join(f'{k} {cz(d)} m' for d, k in near) +
          f'; od studny {cz(gap(q, well3))} m; od osy cesty {cz(gap(q, road))} m')
ov = G['LS_OV']
print(f'knihovna patro: okap dvůr v={G["LF_V_Y"] + ov / M:.2f} j, líc spodní zdi v=62: okap {cz((62 - G["LF_V_Y"]) * M - ov)} m '
      f'dovnitř od líce (dopad na korunu +8,6)')
for u in (G['LF_U0'], G['LS_U'], G['LF_U1']):
    co = G['_curtain_v'](u)[0]; ev = G['lf_west'](u) - ov / M
    print(f'  západ u={u:.1f}: okap {cz((ev - co) * M)} m od vnějšího líce hradby (+ = uvnitř líce), výška {G["LS_EAVE"]:.2f}')
ny = G['LQ_NY'] + G['_ov']
print(f'SZ křídlo: okap {cz(G["LQ_OV"])} m před lícem pilířů, výška {G["LQ_EAVE"]:.2f}; dveře věžička–dvůr: '
      f'{cz(G["lq_td"]((t_door.x, t_door.y))[1])} m za lícem pilířů (+ = pod patrem); pod půdorysem patra: '
      f'{G["LW_OUT"].distance(t_door) * M:.2f} m od obrysu patra, od obrysu střechy {G["LQ_ROOF"].distance(t_door) * M:.2f} m')
ev = G['uoct']((G['CXT'], G['TUR_C'][1]), G['EW_'] / math.cos(math.pi / 8))
drip = ev.exterior
print(f'věžička stanová: okap přesahuje dřík o {cz((G["EW_"] - G["TW"]) * M)} m, výška {G["VT_EAVE"]}; dveře dvůr '
      f'uvnitř půdorysu okapu: {ev.contains(t_door)}; okapní hrana od dveří {cz(drip.distance(t_door) * M)} m; '
      f'protíná výseč dveří: {drip.intersects(arc)}')

# ---------- 5. text overlaps ----------
print('\n== 5. překryvy textů (odhad písmem náhledu) ==')
# widths of single characters of the preview font (no kerning); PIL comes from the system Python
_chars = sorted({c for n in ('v2', 'v3') for e in json.load(open(os.path.join(TMP, n + '.excalidraw')))['elements']
                 if e['type'] == 'text' for c in e['text']})
_font = subprocess.run(['fc-match', '-f', '%{file}', 'sans-serif'], capture_output=True, text=True, check=True).stdout
ADV = json.loads(subprocess.run(['python3', '-I', '-c', 'import json,sys\nfrom PIL import ImageFont\n'
    'f=ImageFont.truetype(sys.argv[1],100)\nprint(json.dumps({c:f.getlength(c)/100 for c in sys.argv[2]}))', _font,
    ''.join(c for c in _chars if c != '\n')], capture_output=True, text=True, check=True).stdout)
def boxes(path):
    els = json.load(open(path))['elements']
    texts, lines = [], []
    for k, e in enumerate(els):
        if e['type'] == 'text':
            fs = e['fontSize']; rows = e['text'].split('\n'); bx = []
            for i, r in enumerate(rows):
                w = sum(ADV[c] for c in r) * fs
                b = box(e['x'], e['y'] + fs * i + fs * 0.22, e['x'] + w, e['y'] + fs * (i + 1) + fs * 0.22)
                if e.get('angle'):
                    from shapely.affinity import rotate
                    b = rotate(b, e['angle'], origin=(e['x'] + e['width'] / 2, e['y'] + e['height'] / 2), use_radians=True)
                if r.strip(): bx.append(b)
            texts.append((k, e, unary_union(bx)))
        elif e.get('points') and len(e['points']) > 1:
            pts = [(e['x'] + p[0], e['y'] + p[1]) for p in e['points']]
            lines.append((k, e, LineString(pts)))
    return texts, lines
def fam(i): return re.sub(r'(-(lic|srafa|vypln)(-.*)?|-\d+)+$', '', i)
def overlaps(path):
    texts, lines = boxes(path); res = {}
    for a, (k, e, b) in enumerate(texts):
        for k2, e2, b2 in texts[a + 1:]:
            x = b.intersection(b2).area
            if x > 1: res[('text-text', e['id'], e2['id'])] = x
        for k2, l, g in lines:
            if not g.intersects(b): continue
            ln = g.intersection(b).length
            if ln < 4: continue
            res[('text-čára', e['id'], fam(l['id']))] = res.get(('text-čára', e['id'], fam(l['id'])), 0) + ln
        for k2, l, g in lines:
            if k2 > k and l.get('backgroundColor') not in (None, 'transparent') and len(g.coords) > 3:
                x = Polygon(g.coords).buffer(0).intersection(b).area
                if x > 4: res[('text zakrytý výplní', e['id'], fam(l['id']))] = x
    return res, texts
R3, T3 = overlaps(os.path.join(TMP, 'v3.excalidraw'))
R2, _ = overlaps(os.path.join(TMP, 'v2.excalidraw'))
byid = {e['id']: e for _, e, _ in T3}
for key in sorted(R3):
    kind, a, b = key; e = byid[a]
    print(f'{kind} | {a} «{e["text"].splitlines()[0][:40]}» | {b} | {R3[key]:.0f} | '
          f'{"už ve v2" if key in R2 else "v3"} | ({e["x"] / 4:.0f}; {e["y"] / 4:.0f})')

print('\n== 6. popisky v3 ==')
v2ids = {e['id']: e['text'] for e in json.load(open(os.path.join(TMP, 'v2.excalidraw')))['elements'] if e['type'] == 'text'}
for _, e, _ in T3:
    i = e['id']
    st = 'v2' if v2ids.get(i) == e['text'] else ('změněný' if i in v2ids else 'nový')
    print(f'{i} [{st}] ' + e['text'].replace('\n', ' / '))
print('počet', len(T3))
# marks by reading the labels against LORE.md (manual classification)
MARK_R = {'t-p2-t': 'jméno Ramona; neveřejné počátky tvrze', 't-p3-t': 'neveřejné počátky tvrze (pracovna, první knihy)',
          'e0-studna-t': 'prohloubení studny = vodítko k jeskyni (tu popisek neuvádí)'}
MARK_N = {**{i: 'vnitřek věže' for i in ('t-titul', 't-rez-t', 't-p0-t', 't-p1-t', 't-p4-t', 't-nadstavba-t', 't-komin-t',
                                        't-plan-t', 't-mural-t', 't-poklop-t')},
          **{i: 'vnitřek knihovny' for i in ('e2-knihovna-t', 'v-titul', 'v-plan-t', 'v-pulty-t', 'v-e3-patro-t', 'v-e3-stit-t',
                                            'e3-patro-t', 'r-titul', 'r-t-tram', 'r-t-sal', 'r-t-prizemi', 's-t-dvere',
                                            'c-t-dvere')},
          **{i: 'provozní nebo obytný prostor' for i in ('e1-kuchyne-t', 'e1-krb-t', 'e1-dilna-t', 'e1-athanor-t',
                                                        'e3-sklad-t', 'e3-vetrani-t', 'q-t-patro')},
          **{i: 'přístup a obrana' for i in ('e1-branka-t', 'e1-schody-t', 'e0-vstup-t', 't-vstup-t', 'p-vez-t', 'e2-vez-t',
                                            'e3-szk-dv-t', 'w-t-dvere', 's-kota-t-ochoz', 'leg-drevo-t', 'leg-horni-t')}}
assert not (set(MARK_R) | set(MARK_N)) - set(byid), (set(MARK_R) | set(MARK_N)) - set(byid)
hits = [e['id'] for _, e, _ in T3 if re.search(r'ramon|archiv|jesky|lich|zapov|zakázan|tajn', e['text'], re.I)]
print('hledaná slova (Ramon, archiv, jeskyně, lich, tajné):', hits)
with open(os.path.join(HERE, 'popisky.md'), 'w') as fh:
    fh.write('# Popisky v3\n\nZnačky: **R** Ramon / DM souvislost, **N** neveřejný prostor nebo údaj. Zařazení je ruční '
             '(proti LORE.md), k potvrzení.\n\n| id | stav proti v2 | značka | text |\n|---|---|---|---|\n')
    for _, e, _ in T3:
        i = e['id']
        st = 'v2' if v2ids.get(i) == e['text'] else ('změněný' if i in v2ids else 'nový')
        mk = f'**R** {MARK_R[i]}' if i in MARK_R else (f'**N** {MARK_N[i]}' if i in MARK_N else '')
        fh.write(f'| {i} | {st} | {mk} | ' + e['text'].replace('\n', ' / ').replace('|', '\\|') + ' |\n')
print('značky R', len(MARK_R), 'N', len(MARK_N))

# ---------- crops ----------
svg = open(os.path.join(TMP, 'v3.svg')).read()
def crop(name, x0, y0, x1, y1, k):
    s = re.sub(r'viewBox="[^"]*" width="[^"]*" height="[^"]*"',
               f'viewBox="{x0*4} {y0*4} {(x1-x0)*4} {(y1-y0)*4}" width="{int((x1-x0)*k)}" height="{int((y1-y0)*k)}"', svg, count=1)
    open(os.path.join(TMP, 'c.svg'), 'w').write(s)
    subprocess.run(['rsvg-convert', os.path.join(TMP, 'c.svg'), '-o', os.path.join(HERE, name + '.png')], check=True)
shutil.copy(os.path.join(TMP, 'v3-nahled.png'), os.path.join(HERE, 'cela-mapa.png'))
crop('dvur', -80, -285, 215, 5, 6)
els = {e['id']: e for e in json.load(open(os.path.join(TMP, 'v3.excalidraw')))['elements']}
print('\n== výřezy ==')
frames = sorted(i for i in els if i.endswith('-ramec'))
for i in frames:
    e = els[i]
    xs = [(e['x'] + p[0]) / 4 for p in e['points']]; ys = [(e['y'] + p[1]) / 4 for p in e['points']]
    crop('okno-' + i[:-6], min(xs) - 2, min(ys) - 2, max(xs) + 2, max(ys) + 2, 4)
    print(i, [round(v) for v in (min(xs), min(ys), max(xs), max(ys))])
