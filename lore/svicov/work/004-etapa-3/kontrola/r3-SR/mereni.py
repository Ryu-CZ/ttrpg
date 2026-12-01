"""SR: heights measured from the drawn elements of the four insets. Use: python3 mereni.py <v3.excalidraw>
(needs shapely). Height scale of each inset from its own level marks (<prefix>-kota-N and <prefix>-kota-tN)."""
import json, re, sys
from shapely.geometry import LineString, Polygon
from shapely.ops import unary_union
els = {e['id']: e for e in json.load(open(sys.argv[1]))['elements']}
pts = lambda i: [((els[i]['x'] + a) / 4, (els[i]['y'] + b) / 4) for a, b in els[i]['points']]
def body(prefix):
    ids = [i for i in els if re.fullmatch(re.escape(prefix) + r'-lic-\d+-\d+', i)]
    assert ids, prefix
    return [pts(i) for i in ids]
def scale(pre):
    """(k, y0): h = (y0 - y) * k, fitted over the level marks"""
    rows = []
    for i, e in els.items():
        m = re.fullmatch(re.escape(pre) + r'-kota-t(\d+)', i)
        if not m: continue
        v = re.match(r'([+±])(\d+(?:,\d+)?)', e['text'])
        k = f'{pre}-kota-{m.group(1)}'
        if v and k in els:
            p = pts(k); rows.append((p[-1][1], float(v.group(2).replace(",", ".")), e["text"]))   # last point of the mark = the level
    n = len(rows); my = sum(r[0] for r in rows) / n; mh = sum(r[1] for r in rows) / n
    s = sum((r[0] - my) * (r[1] - mh) for r in rows) / sum((r[0] - my) ** 2 for r in rows)
    y0 = my - mh / s
    return -s, y0, max(abs((y0 - r[0]) * -s - r[1]) for r in rows), n
def H(sc, y): return (sc[1] - y) * sc[0]
def hr(sc, ps): hs = [H(sc, y) for _, y in ps]; return min(hs), max(hs)
def show(name, sc, ps): a, b = hr(sc, ps); print(f'{name}: {a:+.2f} az {b:+.2f}')
def flat(ls): return [p for l in ls for p in l]
for pre in ('q', 'w', 'x', 'x-v', 'y'):
    sc = scale(pre)
    print(f'meritko {pre}: {sc[3]} kot, nejvetsi odchylka kot od primky {sc[2]:.3f} m')
X, V, Y, Q, W = (scale(p) for p in ('x', 'x-v', 'y', 'q', 'w'))
print('\n== x: pricny rez Prijimnou ==')
k = pts('x-krokve'); show('strecha (spicka presahu az hreben)', X, k)
for n in ('rez6-celni-zed', 'rez6-nadezdeni', 'rez6-hradba'): show(n, X, flat(body(n)))
for i in ('x-podlaha-prizemi', 'x-strop-0', 'x-strop-1', 'x-komin', 'x-kamna', 'x-chodba', 'x-chodba-komin'): show(i, X, pts(i))
uk = 1 / X[0]                      # sketch units of the inset per metre
front = flat(body('rez6-celni-zed')); nad = flat(body('rez6-nadezdeni'))
a, b = max(p[0] for p in front), min(p[0] for p in nad)
roof = LineString(k)
def roof_h(x):
    i = roof.intersection(LineString([(x, 0), (x, 5000)]))
    return H(X, max(g.y for g in getattr(i, 'geoms', [i])))
hs = [(roof_h(a + (b - a) * j / 400) - 7.0, (b - a) * j / 400 * X[0]) for j in range(401)]
print(f'patro +7,0: sirka mezi lici {(b - a) * X[0]:.3f} m; vyska pod carou strechy nejmene {min(hs)[0]:.2f} m '
      f'({min(hs)[1]:.2f} m od cela), u druhe zdi {hs[-1][0]:.2f} m, nejvic {max(hs)[0]:.2f} m; pod 2,0 m: {sum(h < 2.0 for h, _ in hs)} z 401 bodu')
print('rezerva nad 2,0 m u zdi pro krokev', f'{min(hs)[0] - 2.0:.2f} m')
print('\n== x-v: konec u veze ==')
show('stit (vrchol)', V, flat(body('rez6-stit')))
for i in ('x-v-okno', 'x-v-pult', 'x-v-lavka', 'x-v-parapet'):
    if i in els: show(i, V, pts(i))
st = hr(V, flat(body('rez6-stit')))[1]; ok = hr(V, pts('x-v-okno'))[0]
print(f'stit {st:.2f} pod parapetem okna veze {ok:.2f}: {ok - st:.2f} m')
print('\n== y: pohled na Prijimnu ==')
show('strecha', Y, pts('y-strecha-0')); show('komin', Y, pts('y-komin'))
lib = hr(Y, flat([pts(i) for i in els if i.startswith('pohled6-knihovna') and 'points' in els[i]]))[1]
rid = hr(Y, pts('y-strecha-0'))[1]
print(f'hreben domu {rid:.2f} | stit/hreben knihovny v pohledu {lib:.2f} | rozdil {lib - rid:.2f} m | proti +14,6 (stav etapy 2): {14.6 - rid:.2f} m')
for i in sorted(i for i in els if i.startswith(('y-okno', 'y-dvere')) and 'points' in els[i]): show(i, Y, pts(i))
print('\n== q: rez B-B ==')
for i in sorted(i for i in els if i.startswith('q-') and 'points' in els[i] and re.search('klenba|pilir|operak|okno|tram|podlaha|strecha|priloz', i)): show(i, Q, pts(i))
for n in sorted({re.sub(r'-lic-.*', '', i) for i in els if i.startswith('rez5b') and '-lic-' in i}): show(n, Q, flat(body(n)))
print('\n== w: pohled na SZ kridlo ==')
for i in sorted(i for i in els if i.startswith('w-') and 'points' in els[i] and re.search('okno|obl|strecha-0|operak', i))[:40]: show(i, W, pts(i))
print('\n== stit s dvermi po castech ==')
for l in body('rez6-stit'): show('rez6-stit cast', V, l)
if 'x-v-t-dvere' in els: print(repr(els['x-v-t-dvere']['text']))
print('\n== ramecky ==')
from shapely.geometry import box
fr = {i: box(*LineString(pts(i)).bounds) for i in els if i.endswith('-ramec')}
ns = sorted(fr)
print('ramecku', len(ns), '| prekryvy mezi ramecky:', [(a, b) for n, a in enumerate(ns) for b in ns[n + 1:] if fr[a].intersects(fr[b])],
      '| nejmensi mezera j', round(min(fr[a].distance(fr[b]) for n, a in enumerate(ns) for b in ns[n + 1:]), 1))
for i in sorted(els):
    if i.startswith('vrst-') and 'points' in els[i]:
        inner = LineString(pts(i)).intersection(fr['t-ramec'].buffer(-0.7))
        if not inner.is_empty: print('vrstevnice uvnitr t-ramec', i, round(inner.length, 1))
for n in ('q', 'w', 'x', 'y'):
    out = [i for i, e in els.items() if i != n + '-ramec' and not i.startswith((n + '-', {'q': 'rez5b', 'w': 'pohled5b', 'x': 'rez6', 'y': 'pohled6'}[n]))
           and 'points' in e and LineString(pts(i)).intersects(fr[n + '-ramec'])]
    print('cizi cary v ramecku', n, out[:5])
