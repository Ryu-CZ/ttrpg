"""Measurements of section 4c (courtyard view of the library upper floor): heights against the 4b section and the fix
of 4b, pier axes against the 4a plan, all read back from the drawn elements; comparison with v2 and the committed v3
of the fix of 4b; crops. Writes only into the temp dir and the PNGs next to this file.
Use: ~/.venvs/svicov/bin/python mereni.py <terrain.excalidraw> <empty temp dir>"""
import json, os, re, runpy, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TER, TMP = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
ROOT = os.path.abspath(os.path.join(HERE, '../../../../maps/nastroje'))
os.chdir(ROOT)
def build(stage):
    os.environ['ETAPY'] = stage
    sys.argv = ['draw.py', TER, os.path.join(TMP, 'm-' + stage + '.excalidraw')]
    return runpy.run_path(os.path.join(ROOT, 'draw.py'))
V2, G = build('etapy_vez.py'), build('etapa3.py')
M, M1 = G['UNIT_M'], G['M1']
def els(t): return {e['id']: e for e in json.loads(t)['elements']}
new = els(open(os.path.join(TMP, 'm-etapa3.py.excalidraw')).read())
def pts(i):
    e = new[i]; return [((e['x'] + p[0]) / 4, (e['y'] + p[1]) / 4) for p in e['points']]
def body(n): return [p for i in new if i.startswith(n + '-lic-') for p in pts(i)]
# drawn coordinates back to (v | u, h)
def R(q): return [(x - G['RX0'], (G['RY0'] - y) / M1) for x, y in q]
def S(q): return [((x - G['NX0']) / G['NK'], G['NH0'] + (G['NSY1'] - 38 - y) / (M1 * G['NK'])) for x, y in q]
def C(q): return [((G['CX0'] - x) / G['CK'], (G['CGY'] - y) / (M1 * G['CK'])) for x, y in q]
def U(q): return [G['_uv'](p)[0] for p in q]
us = lambda q: [p[0] for p in q]
hs = lambda q: [p[1] for p in q]
def at(a, b, u): return a[1] + (b[1] - a[1]) * (u - a[0]) / (b[0] - a[0])

rows = []
def row(name, src, a, c, metres=False):
    k = 1 if metres else M
    rows.append((name, src, a * k, c * k, (c - a) * k))
def H(name, src, a, c): row(name, src, a, c, True)
roof = C(pts('c-strecha'))
krov = R(pts('r-krokve'))
H('podlaha patra', '4b řez', max(hs(R(pts('r-podlaha-patra')))), min(hs(C(body('pohled4c-patro')))))
H('římsa / koruna knihovní zdi', '4b řez', max(hs(R(body('rez4b-zed-dvur')))), max(hs(C(body('pohled4c-zed')))))
H('koruna horní zdi (skrytá)', '4b řez', max(hs(R(body('rez4b-horni-dvur')))), C(pts('c-koruna-skryta'))[0][1])
H('okap', '4b řez', krov[2][1], roof[0][1])
H('hřeben v ose 4', '4b řez', krov[1][1], at(roof[1], roof[2], G['LS_U']))
H('hřeben u severního štítu', 'oprava 4b náčrt', S(pts('s-strecha'))[1][1], roof[1][1])
H('hřeben u jižního konce', 'oprava 4b (výpočet)', G['lf_ridge'](G['LF_U1']), roof[2][1])
for nm, f in (('parapet okna sálu', min), ('hrot okna sálu', max)):
    H(nm, '4b řez', f(hs(R(pts('r-okno-dvur')))), f(hs(C(pts('c-okno-sal-3')))))
H('patka okna sálu', '4b řez', R(pts('r-okno-dvur-patka'))[0][1], C(pts('c-okno-sal-3'))[2][1])
H('podlaha sálu (kóta)', '4b řez', R(pts('r-kota-1'))[0][1], C(pts('c-kota-sal'))[-1][1])
b = R(body('rez4b-operak'))
H('opěrák u zdi', '4b řez', max(hs(b)), max(hs(C(body('pohled4c-operaky')))))
H('opěrák na vnějším líci', '4b řez', max(h for v, h in b if abs(v - 70) < 0.1), C(pts('c-operak-hlava-3'))[0][1])
b = R(body('rez4b-priloz-dvur'))
H('příložka u opěráku', '4b řez', max(hs(b)), max(hs(C(body('pohled4c-priloz')))))
H('příložka na vnějším líci', '4b řez', min(h for v, h in b if h > 0), C(pts('c-priloz-hlava-3'))[0][1])
b = R(body('rez4b-pilir-dvur'))
H('pilíř u zdi', '4b řez', max(hs(b)), max(hs(C(pts('c-pilir-3')))))
H('pilíř na vnějším líci', '4b řez', min(h for v, h in b if h > 9), C(pts('c-pilir-hlava-3'))[0][1])
H('vrchol věžičky (řez)', '4b řez', R(pts('r-vez-makovice-tyc'))[0][1], C(pts('c-vez-makovice-tyc'))[0][1])
H('vrchol věžičky (náčrt)', 'oprava 4b náčrt', max(hs(S(pts('s-vez-strecha')))), max(hs(C(pts('c-vez-strecha')))))
H('stěny nadstavby nahoře', 'oprava 4b náčrt', max(hs(S(pts('s-nadstavba')))), max(hs(C(pts('c-vez-nadstavba-0')))))
for nm, a_, c_ in (('dveře', 's-dvere', 'c-dvere'), ('podesta', 's-podesta', 'c-podesta')):
    a, c = S(pts(a_)), C(pts(c_))
    for t, f in (('spodek', min), ('vrch', max)): H(f'{nm}: {t}', 'oprava 4b náčrt', f(hs(a)), f(hs(c)))
    for t, f in (('sever', min), ('jih', max)): row(f'{nm}: {t} (u)', 'oprava 4b náčrt', f(us(a)), f(us(c)))
a, c = S(pts('s-odstup')), C(pts('c-mezera'))
row('mezera okap nadstavby → štít', 'oprava 4b náčrt', max(us(a)) - min(us(a)), max(us(c)) - min(us(c)))
outline = [u for i in new if i.startswith('e3-patro-obrys-') for u in U(pts(i))]
gable = U(pts('e3-patro-stit-z'))
row('vnější líc severního štítu (u)', '4a půdorys', min(gable), C(pts('c-patro-stit'))[0][0])
row('jižní konec patra (u)', '4a půdorys', max(outline), C(pts('c-patro-jih'))[0][0])
row('délka patra', '4a půdorys', max(outline) - min(outline), C(pts('c-patro-jih'))[0][0] - C(pts('c-patro-stit'))[0][0])
for k in range(4):
    a = sum(U(pts(f'e3-patro-osa-{k}'))) / 2
    row(f'osa pilíře {k + 1} (u)', '4a půdorys', a, sum(f(us(C(pts(f'c-pilir-{k}')))) for f in (min, max)) / 2)
print('| Prvek | Zdroj | 4a/4b (m) | 4c (m) | Rozdíl (m) |\n|---|---|---|---|---|')
for n, s, a, c, d in rows:
    d = 0.0 if abs(d) < 0.005 else d
    print(f'| {n} | {s} | {a:.2f} | {c:.2f} | {d:.2f} |'.replace('.', ','))
print('řádků', len(rows), '| nálezy nad 0,05 m:', [r[0] for r in rows if abs(r[4]) > 0.05])

print('\n== okna patra ==')
for k in range(4):
    c = C(pts(f'c-okno-patro-{k}')); lo, hi = min(us(c)), max(us(c))
    near = min(max(lo - max(us(C(pts(f'c-pilir-{j}')))), min(us(C(pts(f'c-pilir-{j}')))) - hi) for j in range(4))
    print(f'okno {k + 1}: osa u={(lo + hi) / 2:.2f}, šířka {(hi - lo) * M:.2f} m, {min(hs(c)):.2f}..{max(hs(c)):.2f}, '
          f'k nejbližšímu pilíři {near * M:.2f} m')
print('jižní zasklení u', round(C(pts('c-jizni-sklo'))[0][0], 2), '| před koncem patra m',
      round((C(pts('c-jizni-sklo'))[0][0] - G['LF_U1']) * M, 2))

print('\n== zachované proti v2 ==')
for n in ('MAIN', 'LIB_GROUND', 'LIB_UPPER', 'STAIR', 'GALLERY', 'wall_old', 'ROM_E', 'GOT_E'):
    print(n, V2[n].equals_exact(G[n], 1e-9))
old = els(subprocess.run(['git', 'show', '68961eb:./../svicov-plan-v3-etapa3.excalidraw'], capture_output=True, text=True,
                         check=True).stdout)
st = lambda e: {k: v for k, v in e.items() if k not in ('index', 'seed', 'versionNonce')}
add, gone = [i for i in new if i not in old], [i for i in old if i not in new]
chg = [i for i in new if i in old and st(new[i]) != st(old[i])]
fam = lambda ids: sorted({re.sub(r'(-(lic|srafa|vypln)-.*|-\d+)$', '', i) for i in ids})
mine = lambda i: i.startswith(('c-', 'pohled4c-'))
print('proti opravě 4b: přibylo', len(add), '| z toho mimo 4c:', [i for i in add if not mine(i)])
print(' ubylo', len(gone), fam(gone), '\n změněno', len(chg), fam(chg))
def box(e):
    p_ = e.get('points') or [[0, 0], [e.get('width', 0), e.get('height', 0)]]
    xs = [(e['x'] + p[0]) / 4 for p in p_]; ys = [(e['y'] + p[1]) / 4 for p in p_]
    return min(xs), min(ys), max(xs), max(ys)
fr = (G['CSX0'], G['CSY0'], G['CSX1'], G['CSY1'])
def inside(b, f): return b[0] >= f[0] - 0.5 and b[1] >= f[1] - 0.5 and b[2] <= f[2] + 0.5 and b[3] <= f[3] + 0.5
print('prvky 4c mimo rámeček (i texty):', [i for i in new if mine(i) and not inside(box(new[i]), fr)])
print('cizí prvky v rámečku:', [i for i in new if not mine(i) and
      not (box(new[i])[2] < fr[0] or box(new[i])[0] > fr[2] or box(new[i])[3] < fr[1] or box(new[i])[1] > fr[3])])

src = os.path.join(TMP, 'm-etapa3.py.excalidraw'); png = os.path.join(TMP, 'c.png')
subprocess.run([sys.executable, 'render.py', src, png], check=True, env=dict(os.environ, RS='0.6'), stdout=subprocess.DEVNULL)
svg = open(png.replace('.png', '.svg')).read()
def crop(name, x0, y0, x1, y1, k):
    s = re.sub(r'viewBox="[^"]*" width="[^"]*" height="[^"]*"',
               f'viewBox="{x0*4} {y0*4} {(x1-x0)*4} {(y1-y0)*4}" width="{int((x1-x0)*k)}" height="{int((y1-y0)*k)}"', svg, count=1)
    open(os.path.join(TMP, 'c.svg'), 'w').write(s)
    subprocess.run(['rsvg-convert', os.path.join(TMP, 'c.svg'), '-o', os.path.join(HERE, name + '.png')], check=True)
Cv = G['Cv']
crop('pohled', fr[0] - 2, fr[1] - 2, fr[2] + 2, fr[3] + 2, 5)
crop('vezicka', *Cv(48, 19.2), *Cv(-24, 7.2), 12)
crop('jizni-stit', *Cv(144, 12.4), *Cv(96, 3.4), 12)
