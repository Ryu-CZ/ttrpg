"""R1-6b check: local section u and longitudinal sketch s. Use: python3 mereni.py <v3.excalidraw> (needs shapely)."""
import json, math, re, sys
from shapely.geometry import LineString, box
els = {e['id']: e for e in json.load(open(sys.argv[1]))['elements']}
pts = lambda i: [((els[i]['x'] + a) / 4, (els[i]['y'] + b) / 4) for a, b in els[i]['points']]
def g(e):
    if e.get('points') and len(e['points']) > 1: return LineString(pts(e['id']))
    return box(e['x'] / 4 + 0.3, e['y'] / 4 + 0.5, (e['x'] + e['width'] * 0.86) / 4, (e['y'] + e['height']) / 4 - 0.5)
for P, extra in (('u', 'rez16'), ('s', None)):
    F = box(*LineString(pts(P + '-ramec')).bounds); print('== ramec', P, [round(v, 1) for v in F.bounds])
    inn = {i: e for i, e in els.items() if i.startswith((P + '-',) + ((extra,) if extra else ()))}
    T = [i for i in inn if inn[i].get('text')]
    print('mimo ramec:', [i for i, e in inn.items() if not F.buffer(0.6).contains(g(e))])
    print('text x text:', [(a, b) for n, a in enumerate(T) for b in T[n + 1:] if g(inn[a]).intersects(g(inn[b]))])
    for t in T:
        own = (t.replace('-t-', '-odkaz-'), t.replace('-kota-t-', '-kota-'))
        h = sorted(i for i, e in inn.items() if i != t and not e.get('text') and i not in own and i != P + '-ramec' and g(e).intersects(g(inn[t])))
        if h: print('text x cara:', t, h[:6])
    L = [i for i in inn if re.match(P + '-(odkaz|kota)-', i) and not inn[i].get('text')]
    print('krizeni odkazu a kot:', [(a, b) for n, a in enumerate(L) for b in L[n + 1:] if g(inn[a]).intersects(g(inn[b]))])
F = box(*LineString(pts('u-ramec')).bounds)
fr = [i for i in els if i.endswith('-ramec') and i != 'u-ramec']
print('prekryv okenka u s jinymi:', [i for i in fr if box(*LineString(pts(i)).bounds).intersects(F)],
      '| cizi cary v okenku u:', [i for i, e in els.items() if not i.startswith(('u-', 'rez16')) and e.get('points') and LineString(pts(i)).intersects(F)][:6])
# heights in the section, scale from the marks
rows = []
for i, e in els.items():
    m = re.fullmatch(r'u-kota-t-(.+)', i)
    if m:
        v = re.match(r'\+(\d+(?:,\d+)?)', e['text']); k = 'u-kota-' + m.group(1)
        if m.group(1) in ('pult-h', 'zlab-h', 'hradba', 'sal'): rows.append((pts(k)[-1][1], float(v.group(1).replace(',', '.'))))
my = sum(r[0] for r in rows) / len(rows); mh = sum(r[1] for r in rows) / len(rows)
s = sum((r[0] - my) * (r[1] - mh) for r in rows) / sum((r[0] - my) ** 2 for r in rows); y0 = my - mh / s
H = lambda y: (y - y0) * s
print('meritko z kot, odchylka m', round(max(abs(H(r[0]) - r[1]) for r in rows), 3))
def rng(ids): hs = [H(y) for i in ids for _, y in pts(i)]; return f'{min(hs):+.2f} az {max(hs):+.2f}'
for n in ('u-pult-hradba', 'u-pult-dvur', 'u-zlab', 'u-nadstavba', 'u-tram', 'u-profil'): print(n, rng([n]))
for n in ('rez16-hradba', 'rez16-nadezdeni', 'rez16-zed-dvur', 'rez16-lavka'):
    ids = [i for i in els if re.fullmatch(n + r'-lic-\d+-\d+', i)]; print(n, [rng([i]) for i in ids])
lav = [i for i in els if i.startswith('rez16-lavka-lic')]
z = LineString(pts('u-zlab')); deck = [p for i in lav for p in pts(i)]
x0, x1 = min(p[0] for p in deck), max(p[0] for p in deck); under = max(p[1] for p in deck)
def hz(x): q = z.intersection(LineString([(x, 0), (x, 2000)])); return H(q.y if q.geom_type == 'Point' else q.centroid.y)
print('mezera lavka (spod) - zlab: %.3f az %.3f m' % (H(under) - hz(x0), H(under) - hz(x1)))
for n in ('u-pult-hradba', 'u-pult-dvur'):
    print(n, 'zasah do prufilu lavky:', LineString(pts(n)).intersects(box(x0, min(p[1] for p in pts('u-profil')), x1, under - 0.01)))
