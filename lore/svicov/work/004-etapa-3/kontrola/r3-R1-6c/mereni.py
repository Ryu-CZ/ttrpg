"""R1-6c check: courtyard view c and the outlet in the plan. Run from maps/nastroje of the worktree:
python -B mereni.py <terrain.excalidraw> <empty temp dir>"""
import contextlib, io, json, os, re, runpy, sys
from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union
sys.dont_write_bytecode = True
os.environ['ETAPY'] = 'etapa3.py'
OUT = os.path.join(sys.argv[2], 'v3.excalidraw')
sys.argv = ['draw.py', sys.argv[1], OUT]
with contextlib.redirect_stdout(io.StringIO()): G = runpy.run_path(os.path.abspath('draw.py'))
M, P = G['UNIT_M'], G['P']
els = {e['id']: e for e in json.load(open(OUT))['elements']}
pts = lambda i: [((els[i]['x'] + a) / 4, (els[i]['y'] + b) / 4) for a, b in els[i]['points']]
def g(i):
    e = els[i]
    if e.get('points') and len(e['points']) > 1: return LineString(pts(i))
    return box(e['x'] / 4 + 0.3, e['y'] / 4 + 0.5, (e['x'] + e['width'] * 0.86) / 4, (e['y'] + e['height']) / 4 - 0.5)
F = box(*g('c-ramec').bounds)
inn = [i for i in els if i.startswith(('c-', 'pohled4c'))]
T = [i for i in inn if els[i].get('text')]
print('c: mimo ramec', [i for i in inn if not F.buffer(0.6).contains(g(i))])
print('c: text x text', [(a, b) for n, a in enumerate(T) for b in T[n + 1:] if g(a).intersects(g(b))])
L = [i for i in inn if re.match(r'c-(odkaz|kota)-', i) and not els[i].get('text')] + ['c-mezera-odkaz']
L = sorted(set(L))
print('c: krizeni odkazu a kot', [(a, b) for n, a in enumerate(L) for b in L[n + 1:] if g(a).intersects(g(b))])
for t in ('c-t-pult', 'c-t-chrlic', 'c-pozn'):
    print('c:', t, 'protina', sorted(i for i in inn if i != t and i != t.replace('-t-', '-odkaz-') and i != 'c-ramec' and g(i).intersects(g(t))))
sc = lambda i: [round((G['CGY'] - y) / (G['M1'] * G['CK']), 3) for _, y in pts(i)]
uu = lambda i: [round((G['CX0'] - x) / G['CK'], 2) for x, _ in pts(i)]
for i in ('c-pult', 'c-chrlic'):
    print(i, 'u', min(uu(i)), max(uu(i)), '| h', min(sc(i)), max(sc(i)))
print('chrlic spodek nad hrotem oken salu m', round(min(sc('c-chrlic')) - G['H_APEX'], 3), '| hornim okrajem pod korunou zdi', round(G['H_EAVE'] - max(sc('c-chrlic')), 3))
own = ('e3-odtok-pult-osa', 'e3-odtok-pult-hrot')
a = unary_union([g(i) for i in own])
print('plan: sipka protina', sorted(i for i in els if i not in own and els[i].get('points') and g(i).intersects(a)),
      '| texty', [i for i, e in els.items() if e.get('text') and g(i).intersects(a)])
tip = Point(P(G['R16_SU'], G['R16_SP']))
for n, geo in (('drik vezicky', G['uoct'](G['TUR_C'], G['TUR_R'])), ('pilire a operaky SZ', unary_union([x for k, x, _ in G['NEW_BODIES'] if k == 'etapa3-szk-pilire'])),
               ('zdivo hradby', G['MAIN']), ('prilozky dvorni', unary_union(G['LF_PAD_Y']))):
    print('usti chrlice ->', n, round(tip.distance(geo) * M, 2), 'm')
print('usti -> kridlo dveri vezicka-dvur', round(min(LineString(l[1]).distance(tip) for l in G['EXTRA_LINES'] if l[0].startswith('dv-vez-dvur')) * M, 2), 'm')
