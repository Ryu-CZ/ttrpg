"""HR-4 checks: moved labels and the workshop drain arrow. Run from maps/nastroje:
python -B mereni.py <terrain.excalidraw> <empty temp dir>. Text widths: Excalidraw advances fitted by hand below."""
import json, os, runpy, sys
from shapely.geometry import LineString, Polygon, box
from shapely.ops import unary_union
sys.dont_write_bytecode = True
os.environ['ETAPY'] = 'etapa3.py'
OUT = os.path.join(sys.argv[2], 'v3.excalidraw')
sys.argv = ['draw.py', sys.argv[1], OUT]
G = runpy.run_path(os.path.join(os.getcwd(), 'draw.py'))
M = G['UNIT_M']
d = json.load(open(OUT))
E = {e['id']: e for e in d['elements']}
geom = lambda e: LineString([((e['x'] + p[0]) / 4, (e['y'] + p[1]) / 4) for p in e['points']])
tbox = lambda e: box(e['x'] / 4, e['y'] / 4, (e['x'] + e['width']) / 4, (e['y'] + e['height']) / 4)
lines = {i: geom(e) for i, e in E.items() if e['type'] == 'line'}
walls, foot = G['ALLW'], G['DU_FOOT']
mark = box(34.32, -78, 42.0, -66.75)          # the triangle as Excalidraw draws it (x from the fitted width)
for i in ('vrst-vrchol', 'e3-vrchol-t', 'e3-prijimna-t', 'e3-pristavek-t'):
    b = mark if i == 'vrst-vrchol' else tbox(E[i])
    near = sorted((round(b.distance(l), 1), j) for j, l in lines.items() if not j.startswith('vrst-'))[:2]
    txt = sorted((round(b.distance(tbox(e)), 1), j) for j, e in E.items() if e['type'] == 'text' and j != i)[:2]
    con = [j for j, l in lines.items() if j.startswith('vrst-') and l.intersects(b)]
    inside = ''
    if i in ('e3-prijimna-t', 'e3-pristavek-t'):
        v = G['urect'](G['DU_FR1'], -10, 300, G['DU_GV0']) if i == 'e3-prijimna-t' else G['urect'](G['DU_FR1'], G['DU_GV1'], 300, 300)
        inside = f'| cely v casti domu: {foot.intersection(v).buffer(0.01).contains(b)}'
    print(i, repr(E[i]['text']), 'box', [round(c, 1) for c in b.bounds], '| ke zdivu', round(b.distance(walls), 1), '| cary', near, '| texty', txt, '| vrstevnice', con, inside)
a = [lines['e3-odtok-dilna-osa'], lines['e3-odtok-dilna-hrot']]
tip = G['WS_OUTLET']; T, O = G['T'], G['O']
cross = a[0].intersection(G['_wface'])
print('sipka: k obrysu domu m', round(min(g.distance(foot) for g in a) * M, 2), '| hrot ke zdivu m', round(a[1].distance(walls) * M, 2),
      '| pruchod licem dilny u', round(T[0] * (cross.x - O[0]) + T[1] * (cross.y - O[1]), 1),
      '| od otvoru dveri/okna j', round(a[0].distance(unary_union([G['WS_DOOR'], G['WS_WIN']])), 2), '| hrot u',
      round(T[0] * (tip[0] - O[0]) + T[1] * (tip[1] - O[1]), 1))
print('sipka protina', sorted(j for j, l in lines.items() if not j.startswith('e3-odtok-dilna') and any(l.intersects(g) for g in a)))
