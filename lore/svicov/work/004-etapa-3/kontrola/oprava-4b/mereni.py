"""Measurements of the fix of 4b (north end of the library upper floor and the stair turret), v3 against v2 and the
committed v3 of 4b, plus crops. Writes only into the temp dir and the PNGs next to this file.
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
M = G['UNIT_M']
def m(u): return round(u * M, 2)
U0, CXT, SW, EW = (G[k] for k in ('LF_U0', 'CXT', 'SW_', 'EW_'))
P, poly = G['P'], G['LF_POLY']
print('== konec patra == u', U0, '=', m(U0), 'm | délka patra m', m(G['LF_U1'] - U0))
print('odstup obrysu/štítu od okapu nadstavby', m(U0 - CXT - EW), '| od tělesa nadstavby', m(U0 - CXT - SW),
      '| od osmibokého dříku (půdorys)', m(poly.distance(G['uoct'](G['TUR_C'], G['TUR_R']))))
print('rohy štítu (náčrt):', [tuple(round(c, 1) for c in P(U0, v)) for v in (G['lf_west'](U0), G['LF_V_Y'])],
      '| šířka štítu m', m(G['LF_V_Y'] - G['lf_west'](U0)))
inner = U0 + G['LF_GT']
print('vnitřní líc štítu u', inner)
for n, ax, half in (('dvůr', G['LF_AX_Y'], 3.75), ('západ', G['LF_AX_W'], 2.5)):
    print(f'  {n} osa 1 u={ax[0]:.2f}: od vnitřního líce {m(ax[0] - inner)} m, od vnějšího {m(ax[0] - U0)} m, '
          f'hrana zesílení {m(ax[0] - half - inner)} m')
    print(f'    rozteče od štítu: {m(ax[0] - inner)} / ' + ' / '.join(str(m(b - a)) for a, b in zip(ax, ax[1:])))
dv, dw = G['LF_DV'], G['LF_DW']
print('== dveře == střed v', dv, '| v', dv - dw / 2, '..', dv + dw / 2, '| šířka', m(dw), '| výška', G['LF_DH'],
      '|', G['H_EAVE'], '..', round(G['H_EAVE'] + G['LF_DH'], 2), '| podesta délka', m(U0 - CXT - SW))
print('  střed dveří (náčrt)', tuple(round(c, 1) for c in P(U0, dv)),
      '| výška střechy v místě dveří', round(G['LS_TIE1'] + (dv - dw / 2 - G['lf_west'](U0)) * M * G['_tan'], 2))
print('== věžička == vrchol', G['VT_TOP'], '(dříve 15.8, +', round(G['VT_UP'], 2), ') | stěny', G['H_SUP0'] + 0.3, '..',
      round(G['VT_EAVE'], 2), '| zlom', round(G['VT_KINK'], 2), '| tyč', G['VT_TOP'] + 1.0)
for u in (U0, G['LS_U'], G['LF_U1']):
    print(f'  hřeben u={u:.2f}: {G["lf_ridge"](u):+.3f}, věžička nad ním {G["VT_TOP"] - G["lf_ridge"](u):.3f}')
print('== kolize == obrys x osmiboký dřík m2', round(poly.intersection(G['uoct'](G['TUR_C'], G['TUR_R'])).area * M * M, 3),
      '| x severozápadní hradba m2', round(poly.intersection(G['NW_STUB'].intersection(G['MAIN'])).area * M * M, 3))
strip = G['urect'](0, G['lf_west'](0), U0, G['LF_V_Y']).difference(G['uoct'](G['TUR_C'], G['TUR_R']))
print('pruh bez patra severně od štítu: délka', m(U0), 'm, plocha mimo osmiúhelník m2', round(strip.area * M * M, 1))
print('štít nad zdivem knihovny (LIB_UPPER) – podíl stopy',
      round(G['urect'](U0, G['lf_west'](U0), inner, G['LF_V_Y']).intersection(G['LIB_UPPER'].union(G['MAIN'])).area /
            G['urect'](U0, G['lf_west'](U0), inner, G['LF_V_Y']).area, 2))
for n in ('STAIR', 'GALLERY'):
    print(n, 'od obrysu m', m(poly.distance(G[n])))

print('\n== zachované proti v2 ==')
for n in ('MAIN', 'LIB_GROUND', 'LIB_UPPER', 'STAIR', 'GALLERY', 'wall_old', 'ROM_E', 'GOT_E'):
    print(n, V2[n].equals_exact(G[n], 1e-9))
def els(t): return {e['id']: e for e in json.loads(t)['elements']}
new = els(open(os.path.join(TMP, 'm-etapa3.py.excalidraw')).read())
old = els(subprocess.run(['git', 'show', '3185179:./../svicov-plan-v3-etapa3.excalidraw'], capture_output=True, text=True, check=True).stdout)
st = lambda e: {k: v for k, v in e.items() if k not in ('index', 'seed', 'versionNonce')}
add, gone = [i for i in new if i not in old], [i for i in old if i not in new]
chg = [i for i in new if i in old and st(new[i]) != st(old[i])]
fam = lambda ids: sorted({re.sub(r'(-(lic|srafa|vypln)-.*|-\d+)$', '', i) for i in ids})
print('proti 4b: přibylo', len(add), fam(add), '\n ubylo', len(gone), fam(gone), '\n změněno', len(chg), fam(chg))
def box(e):
    pts = e.get('points') or [[0, 0], [e.get('width', 0), e.get('height', 0)]]
    xs = [(e['x'] + p[0]) / 4 for p in pts]; ys = [(e['y'] + p[1]) / 4 for p in pts]
    return min(xs), min(ys), max(xs), max(ys)
# the new frame: everything inside, nothing else inside it
fr = (G['NSX0'], G['NSY0'], G['NSX1'], G['NSY1'])
def inside(b, f): return b[0] >= f[0] - 0.5 and b[1] >= f[1] - 0.5 and b[2] <= f[2] + 0.5 and b[3] <= f[3] + 0.5
print('prvky náčrtu mimo rámeček:', [i for i in new if i.startswith('s-') and not inside(box(new[i]), fr)])
print('cizí prvky v novém rámečku:', [i for i in new if not i.startswith('s-') and
      not (box(new[i])[2] < fr[0] or box(new[i])[0] > fr[2] or box(new[i])[3] < fr[1] or box(new[i])[1] > fr[3])])
sf = (G['LSX0'], G['LSY0'], G['LSX1'], G['LSY1'])
print('prvky řezu mimo rámeček:', [i for i in new if i.startswith('r-') and not inside(box(new[i]), sf)])

src = os.path.join(TMP, 'm-etapa3.py.excalidraw'); png = os.path.join(TMP, 'c.png')
subprocess.run([sys.executable, 'render.py', src, png], check=True, env=dict(os.environ, RS='0.6'), stdout=subprocess.DEVNULL)
svg = open(png.replace('.png', '.svg')).read()
def crop(name, x0, y0, x1, y1, k):
    s = re.sub(r'viewBox="[^"]*" width="[^"]*" height="[^"]*"',
               f'viewBox="{x0*4} {y0*4} {(x1-x0)*4} {(y1-y0)*4}" width="{int((x1-x0)*k)}" height="{int((y1-y0)*k)}"', svg, count=1)
    open(os.path.join(TMP, 'c.svg'), 'w').write(s)
    subprocess.run(['rsvg-convert', os.path.join(TMP, 'c.svg'), '-o', os.path.join(HERE, name + '.png')], check=True)
c = P(25, 22)
crop('sever-pudorys', c[0] - 45, c[1] - 38, c[0] + 55, c[1] + 42, 10)
I = G['I']
crop('sever-sal', *I(-30, -45), *I(60, 150), 6)
crop('podelny-nacrt', fr[0] - 2, fr[1] - 2, fr[2] + 2, fr[3] + 2, 5)
crop('rez', sf[0] - 2, sf[1] - 2, sf[2] + 2, sf[3] + 2, 5)
