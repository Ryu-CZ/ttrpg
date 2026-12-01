"""Wave S check of one frame. Use: m_s.py <v3.excalidraw> <prefix q|w>   (sketch units)"""
import json, sys
from shapely.geometry import LineString, box
els = {e['id']: e for e in json.load(open(sys.argv[1]))['elements']}
P = sys.argv[2]
fr = els[P + '-ramec']; xs = [(fr['x'] + a) / 4 for a, _ in fr['points']]; ys = [(fr['y'] + b) / 4 for _, b in fr['points']]
F = box(min(xs), min(ys), max(xs), max(ys)); print('ramec', [round(v, 1) for v in F.bounds])
def g(e):
    if e.get('points') and len(e['points']) > 1:
        return LineString([((e['x'] + a) / 4, (e['y'] + b) / 4) for a, b in e['points']])
    k = 0.86                                              # element width of a text overestimates the rendered one
    return box(e['x'] / 4 + 0.3, e['y'] / 4 + 0.5, (e['x'] + e['width'] * k) / 4, (e['y'] + e['height']) / 4 - 0.5)
inn = {i: e for i, e in els.items() if i.startswith((P + '-', {'q':'rez5b','w':'pohled5b','x':'rez6','y':'pohled6'}[P]))}
T = [i for i in inn if inn[i].get('text')]
print('mimo ramec:', [i for i, e in inn.items() if not F.buffer(0.6).contains(g(e))])
print('text x text:', [(a, b) for n, a in enumerate(T) for b in T[n + 1:] if g(inn[a]).intersects(g(inn[b]))])
for t in T:
    own = (t.replace('-t-', '-odkaz-'), t.replace('-kota-t', '-kota-'))
    h = sorted({i.split('-srafa')[0] + ('(srafa)' if 'srafa' in i else '') for i, e in inn.items() if i != t and not e.get('text') and i not in own and g(e).intersects(g(inn[t]))})
    if h: print('text x cara:', t, h[:6])
L = [i for i in inn if '-odkaz-' in i or (P + '-kota-' in i and not inn[i].get('text'))]
print('krizeni odkazu a kot:', [(a, b) for n, a in enumerate(L) for b in L[n + 1:] if g(inn[a]).intersects(g(inn[b]))])
