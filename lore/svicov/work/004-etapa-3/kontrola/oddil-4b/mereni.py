"""Measurements of section 4b (cross-section A-A of the library upper floor), roof against the stair turret and
the wall walk, v3 against v2 and the committed v3 of 4a, plus crops.
Writes only into the temp dir and the PNGs next to this file.
Use: ~/.venvs/svicov/bin/python mereni.py <terrain.excalidraw> <empty temp dir>"""
import json, math, os, re, runpy, subprocess, sys
from shapely.geometry import LineString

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
U, co, ci, uw, uy, iy = (G[k] for k in ('LS_U', '_co', '_ci', '_uw', '_uy', 'LS_IY'))
lfw, TIE1, EAVE = G['lf_west'], G['LS_TIE1'], G['LS_EAVE']
tan = G['_tan']
def ridge(u): return TIE1 + (uy - lfw(u)) / 2 * M * tan

print('== řez ==')
print('osa u', round(U, 2), '=', m(U), 'm')
for u, w in zip(G['LF_AX_Y'], G['LF_AX_W']):
    rw = [G['win_out'](c).intersection(G['MAIN']) for c in G['WIN_U']]
    ry = [G['win_yard'](c) for c in G['CENT']]
    print(f'  osy dvůr {u:.2f} / hradba {w:.2f}: ostění dvůr',
          m(min(LineString([G["P"](u, 50), G["P"](u, 77)]).distance(g) for g in ry)), 'hradba',
          m(min(LineString([G["P"](w, -25), G["P"](w, 8)]).distance(g) for g in rw)))
for k in ('H_FOOT', 'LS_GW', 'LS_FOUND', 'LS_FL1', 'H_SILL', 'H_SPRING', 'H_WALL', 'H_APEX', 'LS_B0', 'LS_B1', 'LS_FL2',
          'LS_TIE0', 'LS_TIE1', 'LS_EAVE', 'LS_HC', 'LS_RIDGE', 'H_EAVE', 'H_RIDGE'):
    print(f'  {k} {G[k]:+.2f}')
print('hradba tl.', m(ci - co), '| ústup západ', m(uw - co), '| nadezdění pod horní zdí', m(ci - uw))
print('zeď dvůr tl.', m(62 - 53), '| ústup dvůr', m(62 - uy), '| horní zeď na staré koruně', m(uy - 53),
      '| přes vnitřní líc', m(53 - iy))
pd, pw = uy + 0.5 / M, uw - co
print('pata dvůr: na staré koruně', m(pd - 53), '(horní zeď', m(uy - 53), '+ pilíř', m(pd - uy), ') | volná koruna vně', m(62 - pd),
      '| s rozšířením', m(pd - iy))
print('pata západ: na koruně +7', m(pw), '| s nadezděním a horní zdí na hradbě', m(ci - co),
      '| horní zeď na nadezdění', m(uw + G['LS_T'] - uw), 'z', m(ci - uw))
aw, ap = 0.6 * 3.0, 0.5 * (11.1 - 8.6)
vc = (aw * (uy - G['LS_T'] / 2) + ap * (uy + 0.25 / M)) / (aw + ap)
print('těžiště zdiva nad dvorní korunou od vnitřního líce m: jen zeď', m(uy - G['LS_T'] / 2 - 53), '| zeď+pilíř', m(vc - 53))
print('uložení trámu m: západ', m(ci - G['LS_BW']), '| dvůr', m(G['LS_BY'] - iy), '(z toho v původní zdi', m(G['LS_BY'] - 53),
      ') | rozpětí mezi vnitřními líci', m(53 - ci), '| nad hrotem oken', round(G['LS_B0'] - G['H_APEX'], 2))
print('vnější šířka patra', m(uy - uw), '| vnitřní', m(iy - uw - G['LS_T']), '| přesah vůči líci hradby', m(uw - 0.4 / M - co))
print('okap proti hlavě dvorního pilíře (m nad ní)', round(EAVE - (11.3 - 0.4 * (0.4 / 0.5)), 2))

print('\n== věžička ==')
top = G['H_TOP'] - 1.4
cx, sw, ew = G['CXT'], G['SW_'], G['EW_']
print('dřík do', G['H_SUP0'], '| nadstavba', G['H_SUP0'] + 0.3, '..', G['H_SUP1'], '| vrchol střechy', round(top, 2),
      '| makovice', round(top + 0.55 + 0.3, 2), '| tyč', round(top + 1.0, 2))
print('nadstavba u', round(cx - sw, 2), '..', round(cx + sw, 2), '| okap nadstavby u', round(cx - ew, 2), '..', round(cx + ew, 2))
print('společná délka s patrem (od u=0): těleso', m(cx + sw), 'okap', m(cx + ew))
for u in (0.0, cx + sw, U, G['LF_U1']):
    print(f'  hřeben u={u:.2f}: {ridge(u):+.2f} (nad vrcholem věžičky {ridge(u) - top:+.2f}), poloha v={(lfw(u) + uy) / 2:.2f}')
vt = G['TUR_C'][1]
for u in (0.0, 7.5, cx + sw):
    print(f'  výška nové střechy nad osou věžičky v={vt}, u={u:.1f}: {TIE1 + (vt - lfw(u)) * M * tan:+.2f}')
oct_ = G['uoct'](G['TUR_C'], G['TUR_R'])
print('půdorys obrys patra x osmiboký dřík m2', round(G['LF_POLY'].intersection(oct_).area * M * M, 2))
print('\n== ochoz ==')
for n in ('STAIR', 'GALLERY', 'PREVET'):
    g = G[n]
    print(n, 'vodorovně od obrysu patra m', m(G['LF_POLY'].distance(g)), '| u od', round(min(G['_uv'](c)[0] for c in g.exterior.coords), 1))
print('severozápadní hradba (NW_STUB) x obrys patra m2', round(G['LF_POLY'].intersection(G['NW_STUB'].intersection(G['MAIN'])).area * M * M, 2))
print('jižní konec patra u', round(G['LF_U1'], 2), '| podesta schodů u', round(G['E_GABLE'], 2), '+')

print('\n== zachované proti v2 a 4a ==')
for n in ('MAIN', 'LIB_GROUND', 'LIB_UPPER', 'STAIR', 'GALLERY', 'wall_old', 'ROM_E', 'GOT_E', 'LF_POLY'):
    print(n, V2[n].equals_exact(G[n], 1e-9) if n in V2 else '(jen v3)')
def els(t): return {e['id']: e for e in json.loads(t)['elements']}
new = els(open(os.path.join(TMP, 'm-etapa3.py.excalidraw')).read())
old = els(subprocess.run(['git', 'show', 'a187517:./../svicov-plan-v3-etapa3.excalidraw'], capture_output=True, text=True, check=True).stdout)
strip = lambda e: {k: v for k, v in e.items() if k not in ('index', 'seed', 'versionNonce')}
add, gone = [i for i in new if i not in old], [i for i in old if i not in new]
chg = [i for i in new if i in old and strip(new[i]) != strip(old[i])]
fam = lambda ids: sorted({re.sub(r'(-(lic|srafa|vypln)-.*|-\d+)$', '', i) for i in ids})
print('proti 4a: přibylo', len(add), fam(add), '\n ubylo', len(gone), fam(gone), '\n změněno', len(chg), fam(chg))
box = lambda e: (min(e['x'] + p[0] for p in e.get('points', [[0, 0]])) / 4, min(e['y'] + p[1] for p in e.get('points', [[0, 0]])) / 4)
out = [i for i in add if not i.startswith('e3-rez') and not (G['LSX0'] - 1 <= box(new[i])[0] <= G['LSX1'] and G['LSY0'] - 1 <= box(new[i])[1] <= G['LSY1'])]
print('nové prvky mimo rámeček (kromě značky A):', out)

src = os.path.join(TMP, 'm-etapa3.py.excalidraw'); png = os.path.join(TMP, 'c.png')
subprocess.run([sys.executable, 'render.py', src, png], check=True, env=dict(os.environ, RS='0.6'), stdout=subprocess.DEVNULL)
svg = open(png.replace('.png', '.svg')).read()
def crop(name, x0, y0, x1, y1, k):
    s = re.sub(r'viewBox="[^"]*" width="[^"]*" height="[^"]*"',
               f'viewBox="{x0*4} {y0*4} {(x1-x0)*4} {(y1-y0)*4}" width="{int((x1-x0)*k)}" height="{int((y1-y0)*k)}"', svg, count=1)
    open(os.path.join(TMP, 'c.svg'), 'w').write(s)
    subprocess.run(['rsvg-convert', os.path.join(TMP, 'c.svg'), '-o', os.path.join(HERE, name + '.png')], check=True)
Rv = G['Rv']
crop('rez', G['LSX0'] - 2, G['LSY0'] - 2, G['LSX1'] + 2, G['LSY1'] + 2, 5)
crop('pata-zapad', *Rv(-27, 12.4), *Rv(19, 5.8), 18)
crop('pata-dvur', *Rv(31, 12.4), *Rv(77, 5.8), 18)
crop('znacka-A-mapa', -115, -200, 62, -70, 6)
