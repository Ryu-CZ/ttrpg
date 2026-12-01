"""Measurements of section 4a (upper floor of the library, plan only), v3 against v2 and the committed v3, plus crops.
Writes only into the temp dir and the PNGs next to this file.
Use: ~/.venvs/svicov/bin/python mereni.py <terrain.excalidraw> <empty temp dir>"""
import json, os, re, runpy, subprocess, sys
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
TER, TMP = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
ROOT = os.path.abspath(os.path.join(HERE, '../../../../maps/nastroje'))
os.chdir(ROOT)
def build(stage):
    os.environ['ETAPY'] = stage
    sys.argv = ['draw.py', TER, os.path.join(TMP, 'm-' + stage + '.excalidraw')]
    return runpy.run_path(os.path.join(ROOT, 'draw.py'))
V2, V3 = build('etapy_vez.py'), build('etapa3.py')
M = V3['UNIT_M']
def m(u): return round(u * M, 2)
def r(p): return (round(p[0], 1), round(p[1], 1))
P, MAIN, UL, EG, BAYS = V3['P'], V3['MAIN'], V3['UL'], V3['E_GABLE'], V3['BAYS']
O, T, N = V3['O'], V3['T'], V3['N']
curt, west, VY = V3['_curtain_v'], V3['lf_west'], V3['LF_V_Y']
AY, AW, PY, PW = V3['LF_AX_Y'], V3['LF_AX_W'], V3['LF_PAD_Y'], V3['LF_PAD_W']
win_yard, win_out, urect = V3['win_yard'], V3['win_out'], V3['urect']
wall = urect(-3, 52, EG, 63)
rev_y = {f'okno sálu u={c:.1f}': win_yard(c) for c in V3['CENT']}
rev_y.update({f'štěrbina přízemí u={c:.1f}': win_yard(c, 1.0, 3.0, 59) for c in V3['CENT']})
rev_w = {f'okno hradby u={c:.1f}': win_out(c).intersection(MAIN) for c in V3['WIN_U']}
doors = {n: V3[n] for n in ('STAIR_DOOR', 'TUR_DOOR', 'SOUTH_DOOR')}
def near(g, d): return min((g.distance(x), n) for n, x in d.items())

for side, axes, pads, rev, v0, v1 in (('dvůr', AY, PY, rev_y, 50, 77), ('západ', AW, PW, rev_w, -25, 8)):
    print(f'\n== osy {side} ==')
    for i, (u, pad) in enumerate(zip(axes, pads)):
        ax = LineString([P(u, v0), P(u, v1)])
        (da, na), (dp, np_) = near(ax, rev), near(pad, rev)
        if side == 'dvůr':
            face, v_in, v_up, att = 62.0, 53.0, VY, 70.0
            vr = (70.0, 70 + 0.6 / M)
        else:
            o, vin = curt(u); v_up = west(u); v_in = vin; face = o
            vr = (vin, vin + 0.9 / M)
        print(f'osa {i+1}: u={u:.2f} ({m(u)} m od severozáp. rohu) | bod na líci patra {r(P(u, v_up))}, v={v_up:.2f} ({m(v_up)} m)'
              f'\n   líc zdi pod patrem v={face:.2f} | vnitřní líc v={v_in:.2f} | od líce patra k vnitřnímu líci {m(abs(v_up - v_in))} m'
              f'\n   osa -> ostění {m(da)} m ({na}) | zesílení -> ostění {m(dp)} m ({np_}) | -> dveře {m(near(pad, doors)[0])} m'
              f'\n   zesílení v {vr[0]:.2f}..{vr[1]:.2f}, rohy {[r(c) for c in list(pad.simplify(0.5).exterior.coords)[:-1]]}')
    ends = [BAYS[0]] + list(axes) + [UL]
    print('rozteče (štít–osy–štít) j.', [round(b - a, 2) for a, b in zip(ends, ends[1:])], 'm', [m(b - a) for a, b in zip(ends, ends[1:])])
print('\n== první západní osa ==')
rv = unary_union(list(rev_w.values()))
ok = [k / 100 for k in range(2900, 3800) if LineString([P(k / 100, -25), P(k / 100, 8)]).distance(rv) >= 0.3 / M]
print('vyhovující u', ok[0], '..', ok[-1])
for u in (34.0, 33.1):
    print(f'u={u}: osa -> ostění', m(LineString([P(u, -25), P(u, 8)]).distance(rv)), 'm')

print('\n== obrys ==')
for u in (V3['LF_U0'], V3['LF_U1']):
    for v in (west(u), VY): print(f'u={u:.2f} v={v:.2f} xy={r(P(u, v))}')
res = [curt(u)[0] + 0.4 / M - west(u) for u in V3['_us']]
print('ústup na západě proti kreslenému líci m', m(0.4 / M - max(res)), '..', m(0.4 / M - min(res)))
print('ústup dvůr m', m(62 - VY), '| ústup jih m', m(EG - V3['LF_U1']), '| uložení na štítu (od UL) m', m(V3['LF_U1'] - UL))
print('zasklení štítového okna u', UL + 4.5, '-> jižně od obrysu m', m(UL + 4.5 - V3['LF_U1']),
      '| vnitřní hrana špalety u', round(UL - 0.8, 2), '-> severně od obrysu m', m(V3['LF_U1'] - (UL - 0.8)))

print('\n== kolize ==')
pads = unary_union(PY + PW)
road = LineString(V3['ROAD_PTS'])
for n, g in (('dvorní', unary_union(PY)), ('západní', unary_union(PW))):
    print(n, '-> cesta m', m(g.distance(road)), '| -> studna m', m(g.distance(V3['WELL'])), '| překryv se zdivem MAIN m2',
          round(g.intersection(MAIN).area * M * M, 3))
lines = {l[0]: l[1] for l in V3['EXTRA_LINES']}
for d in ('dv-jih', 'dv-vez-sal', 'dv-vez-dvur'):
    sec = Polygon([lines[d + '-kridlo'][0]] + lines[d + '-oblouk'])
    print(d, '-> zesílení m', m(sec.distance(pads)))
for k in sorted(lines):
    if k.startswith('v-pult-'):
        g = Polygon(lines[k])
        for u, pad in zip(AW, PW):
            vin = curt(u)[1]
            q = Polygon([V3['I'](a, b) for a, b in ((u - 2.5, vin), (u + 2.5, vin), (u + 2.5, vin + 7.5), (u - 2.5, vin + 7.5))])
            if g.intersection(q).area > 0.1:
                print('sál: stopa západního zesílení u', round(u, 1), 'by kryla', k, 'm2', round(g.intersection(q).area * M * M, 2))

print('\n== zachované proti v2 a oddílu 3 ==')
for n in ('MAIN', 'LIB_GROUND', 'LIB_UPPER', 'STAIR', 'GALLERY', 'wall_old'):
    print(n, V2[n].equals_exact(V3[n], 1e-9))
def els(t): return {e['id']: e for e in json.loads(t)['elements']}
new = els(open(os.path.join(TMP, 'm-etapa3.py.excalidraw')).read())
old = els(subprocess.run(['git', 'show', 'b870d2f:./../svicov-plan-v3-etapa3.excalidraw'], capture_output=True, text=True, check=True).stdout)
strip = lambda e: {k: v for k, v in e.items() if k not in ('index', 'seed', 'versionNonce')}
add, gone = [i for i in new if i not in old], [i for i in old if i not in new]
chg = [i for i in new if i in old and strip(new[i]) != strip(old[i])]
fam = lambda ids: sorted({re.sub(r'(-(lic|srafa)-.*|-\d+)$', '', i) for i in ids})
print('proti oddílu 3: přibylo', len(add), fam(add), '\n ubylo', len(gone), fam(gone), '\n změněno', len(chg), fam(chg))

src = os.path.join(TMP, 'm-etapa3.py.excalidraw'); png = os.path.join(TMP, 'c.png')
subprocess.run([sys.executable, 'render.py', src, png], check=True, env=dict(os.environ, RS='0.6'), stdout=subprocess.DEVNULL)
svg = open(png.replace('.png', '.svg')).read()
def crop(name, x0, y0, x1, y1, k):
    s = re.sub(r'viewBox="[^"]*" width="[^"]*" height="[^"]*"',
               f'viewBox="{x0*4} {y0*4} {(x1-x0)*4} {(y1-y0)*4}" width="{int((x1-x0)*k)}" height="{int((y1-y0)*k)}"', svg, count=1)
    open(os.path.join(TMP, 'c.svg'), 'w').write(s)
    subprocess.run(['rsvg-convert', os.path.join(TMP, 'c.svg'), '-o', os.path.join(HERE, name + '.png')], check=True)
def around(name, p, hw, hh, k): crop(name, p[0] - hw, p[1] - hh, p[0] + hw, p[1] + hh, k)
I = V3['I']
crop('knihovna', -110, -262, 62, -70, 6)
crop('knihovna-sal', I(-30, -45)[0], I(-30, -45)[1], I(145, 95)[0], I(145, 95)[1], 5)
around('jizni-stit-sal', I(124, 26), 52, 30, 10)
around('jizni-stit-prizemi', P(124, 28), 48, 48, 9)
around('osa-dvur', P(BAYS[2], 62), 28, 28, 14)
around('osa-zapad', P(AW[0], -1), 28, 28, 14)
