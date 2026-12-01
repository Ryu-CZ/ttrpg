"""R1-9 check of the view y. Use: python3 mereni.py <v3.excalidraw> (needs shapely)."""
import json, re, sys
from shapely.geometry import LineString, Polygon, box
els = {e['id']: e for e in json.load(open(sys.argv[1]))['elements']}
pts = lambda i: [((els[i]['x'] + a) / 4, (els[i]['y'] + b) / 4) for a, b in els[i]['points']]
def g(i):
    e = els[i]
    if e.get('points') and len(e['points']) > 1: return LineString(pts(i))
    return box(e['x'] / 4 + 0.3, e['y'] / 4 + 0.5, (e['x'] + e['width'] * 0.86) / 4, (e['y'] + e['height']) / 4 - 0.5)
rows = []
for i, e in els.items():
    m = re.fullmatch(r'y-kota-t(\d+)', i)
    if m:
        v = re.match(r'([+±])(\d+(?:,\d+)?)', e['text'])
        rows.append((pts('y-kota-' + m.group(1))[-1][1], float(v.group(2).replace(',', '.'))))
my = sum(r[0] for r in rows) / len(rows); mh = sum(r[1] for r in rows) / len(rows)
s = sum((r[0] - my) * (r[1] - mh) for r in rows) / sum((r[0] - my) ** 2 for r in rows); y0 = my - mh / s
H = lambda y: (y - y0) * s
print('meritko z', len(rows), 'kot, odchylka m', round(max(abs(H(r[0]) - r[1]) for r in rows), 3))
def rng(i): hs = [H(y) for _, y in pts(i)]; return f'{min(hs):+.2f} az {max(hs):+.2f}'
for i in sorted(i for i in els if i.startswith('y-okno') and 'points' in els[i]): print(i, rng(i))
roof = [i for i in els if re.fullmatch(r'y-strecha-\d+', i)]
print('strecha domu nejniz (spicka presahu)', f'{min(H(y) for i in roof for _, y in pts(i)):+.2f}')
for n in ('pohled6-knihovna', 'pohled6-patro', 'pohled6-operak'):
    ids = [i for i in els if re.fullmatch(n + r'-lic-\d+-\d+', i)]
    hs = [H(y) for i in ids for _, y in pts(i)]; print(n, 'casti', len(ids), f'{min(hs):+.2f} az {max(hs):+.2f}')
F = box(*g('y-ramec').bounds)
inn = [i for i in els if i.startswith(('y-', 'pohled6'))]
T = [i for i in inn if els[i].get('text')]
print('mimo ramec:', [i for i in inn if not F.buffer(0.6).contains(g(i))])
print('text x text:', [(a, b) for n, a in enumerate(T) for b in T[n + 1:] if g(a).intersects(g(b))])
for t in T:
    own = {t.replace('-t-', '-odkaz-'), t.replace('-kota-t', '-kota-')}
    h = sorted(i for i in inn if i != t and not els[i].get('text') and i not in own and i != 'y-ramec' and '-srafa' not in i and g(i).intersects(g(t)))
    if h: print('text x cara:', t, h[:6])
L = [i for i in inn if re.match(r'y-(odkaz|kota)-', i) and not els[i].get('text')]
print('krizeni odkazu a kot:', [(a, b) for n, a in enumerate(L) for b in L[n + 1:] if g(a).intersects(g(b))])
