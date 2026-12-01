"""Criterion 17: which labels do contour lines cross (text box measured in Excalidraw), baseline of 001
against the new plans. Needs kontrola/v?-excalidraw.json. Writes mereni/popisky.txt."""
import sys, json, math
sys.dont_write_bytecode = True
from model import *
from shapely.geometry import LineString, box
from shapely.affinity import rotate
lines = []
def P(*a): lines.append(' '.join(str(x) for x in a)); print(lines[-1])
for name, newf, basef in (('v1', V1, B1), ('v2', V2, B2)):
    meas = json.load(open(os.path.join(OUT, 'kontrola', f'{name}-excalidraw.json')))['measured']
    res = {}
    for lab, f in (('001', basef), ('hill', newf)):
        d = plan(f)
        con = [LineString([(e['x'] + p[0], e['y'] + p[1]) for p in e['points']]) for i, e in d.items() if i.startswith('vrst-') and e['type'] == 'line']
        for i, e in d.items():
            if e['type'] != 'text': continue
            w, h = meas.get(i, (e['width'], e['height']))
            cx, cy = e['x'] + e['width'] / 2, e['y'] + e['height'] / 2
            x0 = e['x'] if e.get('textAlign', 'left') == 'left' else cx - w / 2
            g = box(x0, e['y'], x0 + w, e['y'] + h)
            if e.get('angle'): g = rotate(box(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), e['angle'], origin=(cx, cy), use_radians=True)
            res.setdefault(i, {'text': e['text'].replace('\n', ' / ')})[lab] = sum(c.intersects(g) for c in con)
    hit = {i: r for i, r in res.items() if r.get('001') or r.get('hill')}
    P(f'## {name}: {len(res)} popisků, vrstevnice protíná v 001 {sum(bool(r.get("001")) for r in res.values())}, nyní {sum(bool(r.get("hill")) for r in res.values())}')
    for i, r in sorted(hit.items(), key=lambda t: -t[1].get('hill', 0)):
        P(f'  {r["text"][:50]:50s}  001: {r.get("001", 0):2d} čar   nyní: {r.get("hill", 0):2d} čar   ({i})')
open(os.path.join(OUT, 'mereni', 'popisky.txt'), 'w').write('\n'.join(lines) + '\n')
