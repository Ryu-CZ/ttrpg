"""Checks of section 5b (north-west wing, cross-section B-B and courtyard view): heights, door onto the wall walk,
walk under the roof, collisions, agreement of the view with the plan of 5a, diff to commit 345fc35, hashes, crops.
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
M = G['UNIT_M']; U = 1 / M
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
MAIN, OUT, SUP = G['MAIN'], G['LW_OUT'], G['LW_SUPP']
nwq, td, h = G['_nwq'], G['lq_td'], G['lq_h']
def sn(c): return ((c[0] - G['LW_NWP'][0]) * G['LW_NWD'][0] + (c[1] - G['LW_NWP'][1]) * G['LW_NWD'][1],
                   (c[0] - G['LW_NWP'][0]) * G['LW_NWN'][0] + (c[1] - G['LW_NWP'][1]) * G['LW_NWN'][1])

print('\n== hashe ==')
readme = open('README.md').read()
for n, f in (('v1', 'svicov-plan-v1-jadro'), ('v2', 'svicov-plan-v2-etapa1-2'), ('v3', 'svicov-plan-v3-etapa3')):
    for new, old in ((f'{n}.excalidraw', f'../{f}.excalidraw'), (f'{n}-nahled.png', f'../{f}-nahled.png')):
        x = sha(os.path.join(TMP, new))
        print(n, new, x, '| soubor v maps shodný:', x == sha(old), '| v README:', x in readme)
for f in ('../svicov-tom-plan.excalidraw', '../svicov-plan-etapa3-vize.excalidraw',
          '../../work/004-etapa-3/uzivatel-vize-etapa3.png', TER):
    print(os.path.basename(f), sha(f))
for n in ('MAIN', 'LIB_GROUND', 'LIB_UPPER', 'STAIR', 'GALLERY', 'WELL', 'wall_old', 'ROM_E', 'GOT_E'):
    print(n, 'shodné s v2:', V2[n].equals_exact(G[n], 1e-9))
print('ROAD_PTS shodné s v2:', V2['ROAD_PTS'] == G['ROAD_PTS'])

S, CO, CI, NY, NYI = G['LQ_S'], G['LQ_CO'], G['LQ_CI'], G['LQ_NY'], G['LQ_NYI']
print('\n== řez B–B ==')
a, b = G['LW_AX'][G['LQ_FIELD']], G['LW_AX'][G['LQ_FIELD'] + 1]
print(f'osa pole t={G["LQ_TM"] * M:.3f} m (pilíře t={a * M:.3f}, {b * M:.3f}); s po SZ hradbě {S * M:.3f} m')
print(f'bod na ose pilířů (náčrt j.) {tuple(round(v, 1) for v in G["_qm"])}')
cut = LineString([nwq(S, CO - 8), nwq(S, NY + 8)])
print('řez protíná pilíř:', any(cut.intersects(p) for p in G['LW_PIERS']), '| nejbližší pilíř',
      round(min(cut.distance(p) for p in G['LW_PIERS']) * M, 2), 'm | dveře', round((S - G['LW_DS1']) * M, 2),
      'm od řezu | líc knihovny', round(cut.distance(G['LIB_GROUND']) * M, 2), 'm')
print(f'hradba {(CI - CO) * M:.3f} m; líc křídla ke dvoru n={NY * M:.3f}, vnitřní {NYI * M:.3f}; světlá šířka patra '
      f'{(NYI - G["LW_SUP"]) * M:.2f} m; podloubí od podpory k pilíři {(NYI - G["LW_SUP"]) * M:.2f} m')
print(f'okap {G["LQ_EAVE"]:.3f}; střecha nad lícem hradby {G["lq_hn"](CI):.3f}; nad vnitřním lícem zadní zdi '
      f'{G["lq_hn"](G["LW_SUP"]):.3f}; nejvýš v křídle {G["LQ_HTOP"]:.3f}; trám podlahy rozpětí '
      f'{(NYI - G["LW_SUP"]) * M:.2f} m')

print('\n== podloubí ==')
for k, (a, b) in enumerate(G['LQ_ARCH']):
    print(f'oblouk {k + 1}: světle {b - a:.3f} m, pata +{G["LQ_SPR"]}, vrchol +{G["LQ_APX"]}')
print(f'podchozí výška: pod vrcholem {G["LQ_APX"]} m, u pilíře {G["LQ_SPR"]} m, pod trámy {G["LQ_B0"]} m')

print('\n== dveře a ochoz ==')
s0, s1 = G['LW_DS0'], G['LW_DS1']
def crown(s):
    g = LineString([nwq(s, 5), nwq(s, -20)]).intersection(MAIN)
    p = min(getattr(g, 'geoms', [g]), key=lambda q: q.distance(Point(nwq(s, 0))))
    v = [sn(c)[1] for c in p.coords]; return (max(v) - min(v)) * M, max(v) * M
w = [crown(s0 + (s1 - s0) * k / 20) for k in range(21)]
print(f'dveře s {s0 * M:.3f}–{s1 * M:.3f} m, začátek podpory (vnitřní líc) {G["LW_S_SUP"] * M:.3f} m, ostění '
      f'{(s0 - G["LW_S_SUP"]) * M:.2f} m; střed náčrt {tuple(round(v, 1) for v in nwq((s0 + s1) / 2, 0))}, m '
      f'{tuple(round(v * M, 2) for v in nwq((s0 + s1) / 2, 0))}')
print(f'koruna před dveřmi: min {min(x[0] for x in w):.3f} max {max(x[0] for x in w):.3f} m; vnitřní líc koruny proti '
      f'zadní zdi {min(x[1] for x in w):+.3f} až {max(x[1] for x in w):+.3f} m')
def octa(a): return G['uoct']((G['CXT'], G['TUR_C'][1]), a / math.cos(math.pi / 8))
walk = Polygon([nwq(s, n) for s, n in ((-15, 0.3), (s1, 0.3), (s1, -16), (-15, -16))]).intersection(MAIN)
for nm, g in (('trám nadstavby (+8,0, přesah 1 j.)', octa(G['SW_'] + 1)), ('těleso nadstavby', octa(G['SW_']))):
    ov = walk.intersection(g)
    smax = max(sn(c)[0] for q in getattr(ov, 'geoms', [ov]) for c in q.exterior.coords)
    print(f'{nm}: na koruně sahá do s={smax * M:.3f} m; od ostění dveří volno {(s0 - smax) * M:.3f} m; plocha nad '
          f'korunou {ov.area * M * M:.2f} m2')
roof = G['LQ_ROOF']
print(f'střecha ∩ zdivo hradby (půdorys) {roof.intersection(MAIN).area * M * M:.5f} m2; obrys patra ∩ MAIN '
      f'{OUT.intersection(MAIN).area * M * M:.5f} m2')
dn = [h(td(nwq(s, G['LW_SUP']))[1]) for s in (s0, s1)]; dn0 = [h(td(nwq(s, 0))[1]) for s in (s0, s1)]
top = G['LQ_FL'] + G['LF_DH']
print(f'nadpraží +{top}: ke spodku vazného trámu {G["LQ_CR"] - top:.2f} m; ke střeše u vnitřního líce '
      f'{min(dn) - top:.2f}–{max(dn) - top:.2f} m; zdivo zadní zdi nad nadpražím u hradby '
      f'{min(dn0) - top:.2f}–{max(dn0) - top:.2f} m')
sector = Polygon([nwq(s0, G['LW_SUP'])] + [nwq(s0 + G['LW_DW'] * math.cos(math.pi / 2 * k / 16),
                 G['LW_SUP'] + G['LW_DW'] * math.sin(math.pi / 2 * k / 16)) for k in range(17)])
celo = Polygon(next(l[1] for l in G['EXTRA_LINES'] if l[0] == 'e3-szk-celo'))
print(f'křídlo dveří: mimo obrys patra {sector.difference(OUT).area * M * M:.4f} m2; k čelu {sector.distance(celo) * M:.2f} m')
e0, e1 = (G['P'](*G['_dq'](G['LW_A'], t)) for t in (-G['_dh'], G['_dh']))
print(f'krátké strany bez zdi: od vnitřního líce podpory k čelu {math.dist(nwq(G["LW_S_SUP"], G["LW_SUP"]), e0) * M:.2f} m, '
      f'od čela ke knihovně {math.dist(e1, (4.3, -227.6)) * M:.2f} m')

print('\n== kolize střechy ==')
for nm, g in (('okap nadstavby', octa(G['EW_'])), ('těleso nadstavby', octa(G['SW_'])),
              ('dřík', G['uoct'](G['TUR_C'], G['TUR_R'])), ('obrys patra knihovny', G['LF_POLY']),
              ('zdivo knihovny a věžičky (přízemí)', G['LIB_GROUND'])):
    print(f'{nm}: vodorovně {roof.distance(g) * M:.2f} m, průnik {roof.intersection(g).area * M * M:.4f} m2')
print(f'výšky: střecha křídla {G["LQ_EAVE"]:.2f}–{G["LQ_HTOP"]:.2f}; okap nadstavby {G["VT_EAVE"]}, vrchol '
      f'{G["VT_TOP"]}; knihovna okap {G["LS_EAVE"]:.2f}, hřeben nejvýš {G["LS_RMAX"]:.2f}; dnešní nadezdění '
      f'knihovny do {G["H_EAVE"]}')

print('\n== shoda pohledu s půdorysem 5a ==')
els = {e['id']: e for e in json.load(open(os.path.join(TMP, 'v3.excalidraw')))['elements']}
def xs(i): e = els[i]; return [(e['x'] + p[0]) / 4 for p in e['points']]
cd, p0 = G['LW_CD'], G['LW_S']
def tt(x): return (x - G['WX0']) / (G['M1'] * G['LQ_VK'])
rows = []
for k, p in enumerate(G['LW_PIERS']):
    tp = [((c[0] - p0[0]) * cd[0] + (c[1] - p0[1]) * cd[1]) * M for c in p.exterior.coords]
    v = [tt(x) for x in xs(f'w-pilir-{k}')]
    rows.append((f'P{k + 1} osa', (min(tp) + max(tp)) / 2, (min(v) + max(v)) / 2))
    rows.append((f'P{k + 1} šířka', max(tp) - min(tp), max(v) - min(v)))
for k in range(len(G['LQ_ARCH'])):
    v = [tt(x) for x in xs(f'w-oblouk-{k}')]
    rows.append((f'pole {k + 1} světlost', (G['LW_AX'][k + 1] - G['LW_AX'][k] - G['LW_PIL']) * M, max(v) - min(v)))
    w = [tt(x) for x in xs(f'w-okno-{k}')]
    rows.append((f'okno {k + 1} osa / osa pole', (G['LW_AX'][k + 1] + G['LW_AX'][k]) / 2 * M, (min(w) + max(w)) / 2))
d = [tt(x) for x in xs('w-dvere')]
pd = [td(c)[0] for c in (nwq(s0, 0), nwq(s1, 0))]
rows += [('dveře levé ostění', min(pd), min(d)), ('dveře pravé ostění', max(pd), max(d)),
         ('konec křídla', math.dist(G['LW_S'], G['LW_E']) * M, tt(xs('w-konec')[0]))]
for n, a, b in rows: print(f'| {n} | {a:.3f} | {b:.3f} | {abs(a - b):.3f} |' + (' NÁLEZ' if abs(a - b) > 0.05 else ''))
print('počet oblouků', sum(1 for i in els if re.fullmatch(r'w-oblouk-\d+', i)), '| pilířů',
      sum(1 for i in els if re.fullmatch(r'w-pilir-\d+', i)), 'v půdorysu', len(G['LW_PIERS']))

print('\n== proti commitu 345fc35 (5a) ==')
def by(t): return {e['id']: e for e in json.loads(t)['elements']}
new = by(open(os.path.join(TMP, 'v3.excalidraw')).read())
prev = by(subprocess.run(['git', 'show', '345fc35:./../svicov-plan-v3-etapa3.excalidraw'], capture_output=True,
                         text=True, check=True).stdout)
st = lambda e: {k: v for k, v in e.items() if k not in ('index', 'seed', 'versionNonce')}
add, gone = [i for i in new if i not in prev], [i for i in prev if i not in new]
chg = [i for i in new if i in prev and st(new[i]) != st(prev[i])]
fam = lambda ids: sorted({re.sub(r'(-(lic|srafa|vypln)-.*|-\d+)+$', '', i) for i in ids})
print('přibylo', len(add), fam(add), '\nubylo', len(gone), fam(gone), '\nzměněno', len(chg), fam(chg))
print('přibylé mimo rámečky 5b:', [i for i in add if not re.match(r'(q-|w-|rez5b|pohled5b|e3-rez-B|e3-szk)', i)])

svg = open(os.path.join(TMP, 'v3.svg')).read()
def crop(name, x0, y0, x1, y1, k):
    s = re.sub(r'viewBox="[^"]*" width="[^"]*" height="[^"]*"',
               f'viewBox="{x0*4} {y0*4} {(x1-x0)*4} {(y1-y0)*4}" width="{int((x1-x0)*k)}" height="{int((y1-y0)*k)}"', svg, count=1)
    open(os.path.join(TMP, 'c.svg'), 'w').write(s)
    subprocess.run(['rsvg-convert', os.path.join(TMP, 'c.svg'), '-o', os.path.join(HERE, name + '.png')], check=True)
crop('rez', G['QSX0'] - 2, G['QSY0'] - 2, G['QSX1'] + 2, G['QSY1'] + 2, 4)
x, y = G['Qv'](0, 7.6)
crop('ulozeni', x - 38, y - 40, x + 44, y + 36, 12)
crop('pohled', G['WSX0'] - 2, G['WSY0'] - 2, G['WSX1'] + 2, G['WSY1'] + 2, 4)
(x0, y0), (x1, y1) = G['Wv'](-4.6, 15.0), G['Wv'](4.0, 5.5)
crop('vezicka', x0, y0, x1, y1, 9)
crop('znacka-mapa', -25, -310, 95, -205, 9)
