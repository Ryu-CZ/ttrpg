"""R1-7 check: gable labels in the insets v and c. Use: m_r17.py <v3.excalidraw>  (sketch units)"""
import json, sys
from shapely.geometry import LineString, box
els = {e['id']: e for e in json.load(open(sys.argv[1]))['elements']}
def g(e):
    if e.get('points') and len(e['points']) > 1:
        return LineString([((e['x'] + a) / 4, (e['y'] + b) / 4) for a, b in e['points']])
    return box(e['x'] / 4, e['y'] / 4, (e['x'] + e['width']) / 4, (e['y'] + e['height']) / 4)
def nearest(i, skip=(), n=4):
    a = g(els[i])
    return sorted((round(a.distance(g(e)), 1), j) for j, e in els.items() if j != i and j not in skip and not j.startswith('vrst'))[:n]
print('v: popisek stitu, nejblizsi prvky:', nearest('v-e3-stit-t', n=5))
print('v: odkaz, nejblizsi prvky:', nearest('v-e3-stit-odkaz', n=4))
ids = ('dvere', 'sever', 'podesta')
for k in ids:
    t, l = g(els['c-t-' + k]), g(els['c-odkaz-' + k])
    print('c:', k, '| konec odkazu -> text', round(l.distance(t), 1), '| odkaz -> jine popisky',
          min((round(l.distance(g(e)), 1), j) for j, e in els.items() if j.startswith('c-') and 'text' in e and e.get('text') and j != 'c-t-' + k),
          '| popisek -> jine popisky', min((round(t.distance(g(e)), 1), j) for j, e in els.items() if j.startswith('c-') and e.get('text') and j != 'c-t-' + k),
          '| popisek -> cizi cary', min((round(t.distance(g(e)), 1), j) for j, e in els.items() if j.startswith('c-') and e.get('points') and j != 'c-odkaz-' + k))
L = [j for j in els if j.startswith('c-odkaz-')]
print('c: krizeni odkazu:', [(a, b) for i, a in enumerate(L) for b in L[i + 1:] if g(els[a]).intersects(g(els[b]))] or 'zadne')
for k in ids:
    l = g(els['c-odkaz-' + k])
    print('c:', k, 'vzdalenost odkazu od ostatnich dvou', [round(l.distance(g(els['c-odkaz-' + o])), 1) for o in ids if o != k])
