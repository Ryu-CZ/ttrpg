"""R1R: layout checks of all insets and of the plan, new against old. Use: python3 kolize.py <old.excalidraw> <new.excalidraw>"""
import json, re, sys
from shapely.geometry import LineString, box
def load(p): return {e['id']: e for e in json.load(open(p))['elements']}
def geom(e):
    if e.get('points') and len(e['points']) > 1:
        return LineString([((e['x'] + a) / 4, (e['y'] + b) / 4) for a, b in e['points']])
    return box(e['x'] / 4 + 0.3, e['y'] / 4 + 0.5, (e['x'] + e['width'] * 0.86) / 4, (e['y'] + e['height']) / 4 - 0.5)
def check(d):
    G = {i: geom(e) for i, e in d.items()}
    fr = {i[:-6]: box(*G[i].bounds) for i in d if i.endswith('-ramec')}
    out = {'ramecky pres sebe': {(a, b) for a in fr for b in fr if a < b and fr[a].intersects(fr[b])}, 'pres hranu ramecku': set(),
           'text x text': set(), 'text x cara': set(), 'krizeni odkazu a kot': set()}
    T = [i for i, e in d.items() if e['type'] == 'text']
    lines = [i for i, e in d.items() if e['type'] == 'line' and not re.search(r'-srafa|-vypln-|^vrst-|-ramec$', i)]
    for n, F in fr.items():
        for i in lines + T:
            if G[i].intersects(F) and not F.buffer(0.7).contains(G[i]): out['pres hranu ramecku'].add((n, i))
    for k, a in enumerate(T):
        for b in T[k + 1:]:
            if G[a].intersects(G[b]): out['text x text'].add(tuple(sorted((a, b))))
    for t in T:
        own = {t.replace('-t-', '-odkaz-'), t.replace('-kota-t-', '-kota-'), t.replace('-kota-t', '-kota-'), re.sub(r'-t$', '-odkaz', t)}
        for i in lines:
            if i not in own and G[i].intersects(G[t]): out['text x cara'].add((t, i))
    L = [i for i in lines if re.search(r'-(odkaz|kota)-?', i)]
    for k, a in enumerate(L):
        for b in L[k + 1:]:
            if G[a].intersects(G[b]): out['krizeni odkazu a kot'].add(tuple(sorted((a, b))))
    return fr, out
a, b = load(sys.argv[1]), load(sys.argv[2])
fa, oa = check(a); fb, ob = check(b)
print('ramecky', sorted(fa), '->', sorted(fb))
print('prvku', len(a), '->', len(b))
for k in ob:
    new, gone = sorted(ob[k] - oa.get(k, set())), sorted(oa.get(k, set()) - ob[k])
    print(f'== {k}: celkem {len(ob[k])} (dřív {len(oa[k])}), nove {len(new)}, zmizelo {len(gone)}')
    for x in new: print('   +', x)
ix = [e['index'] for e in json.load(open(sys.argv[2]))['elements']]
print('index jedinecne a vzestupne:', all(x < y for x, y in zip(ix, ix[1:])))
