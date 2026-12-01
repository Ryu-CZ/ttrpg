"""Protected geometry, layout, collisions, scale bars and Excalidraw format (criteria 1, 8, 9, 10).
Needs kontrola/v?-excalidraw.json (measured text widths) from excalidraw.mjs. Writes mereni/shoda.txt."""
import sys, json, math, re, collections
sys.dont_write_bytecode = True
from shapely.geometry import Polygon, LineString, box, Point
from shapely.ops import unary_union
from model import *
M = 0.12
lines = []
def P(*a): lines.append(' '.join(str(x) for x in a)); print(lines[-1])
INSET = ('v-', 'p-', 'vyrez-hradba', 'vyrez-knihovna', 'pohled-')
NUDGE = {'e2-knihovna-t': (-10, 0), 'e0-studna-t': (0, -6)}    # v2 only: deliberate small label shifts
KEYS = ('type', 'strokeColor', 'backgroundColor', 'fillStyle', 'strokeWidth', 'strokeStyle', 'opacity', 'angle', 'text', 'fontSize', 'fontFamily', 'groupIds', 'polygon', 'roughness')
contour = lambda i: i.startswith('vrst-') and i != 'vrst-vrchol'
legend = lambda i: i.startswith('leg-') or i.startswith('m-meritko')
def bbox(e, size=None):
    if 'points' in e:
        xs = [e['x'] + p[0] for p in e['points']]; ys = [e['y'] + p[1] for p in e['points']]
        return min(xs), min(ys), max(xs), max(ys)
    w, h = size or (e['width'], e['height'])
    return e['x'], e['y'], e['x'] + w, e['y'] + h
def geom(e, size=None):
    if 'points' in e: return LineString([(e['x'] + p[0], e['y'] + p[1]) for p in e['points']])
    g = box(*bbox(e, size))
    if e.get('angle'):
        from shapely.affinity import rotate
        c = (e['x'] + e['width'] / 2, e['y'] + e['height'] / 2)
        g = rotate(box(c[0] - (size or (e['width'], 0))[0] / 2, c[1] - e['height'] / 2, c[0] + (size or (e['width'], 0))[0] / 2, c[1] + e['height'] / 2), e['angle'], origin=c, use_radians=True)
    return g
for name, newf, basef in (('v1', V1, B1), ('v2', V2, B2)):
    d = json.load(open(os.path.join(ROOT, newf))); els = d['elements']; new = {e['id']: e for e in els}
    base = plan(basef)
    meas = json.load(open(os.path.join(OUT, 'kontrola', f'{name}-excalidraw.json')))['measured']
    P(f'\n######## {name}')
    P('## 1 chráněná geometrie a styly proti baseline (bez vrstevnic)')
    gone = [i for i in base if not contour(i) and i not in new]
    added = [i for i in new if not contour(i) and i not in base]
    P(f'zmizelo: {sorted(gone)}'); P(f'přibylo ({len(added)}): {sorted(added)}')
    groups = collections.Counter(); worst = collections.Counter(); bad = []; textbox = []
    for i, a in base.items():
        if contour(i) or i not in new: continue
        b = new[i]
        grp = 'legenda' if legend(i) else 'výřez knihovny' if i.startswith(INSET) else 'ostatní'
        dx, dy = (1008.0, 0.0) if grp == 'výřez knihovny' else (0.0, (565 - 262) * 4.0) if grp == 'legenda' else (0.0, 0.0)
        if grp == 'legenda':
            if i == 'leg-titul' or not (i.startswith('leg-horni') or i.startswith('m-meritko')): pass
            else: dy = b['y'] - a['y']          # rows below the water row move by the added legend rows
        if i in NUDGE and name == 'v2': dx, dy = NUDGE[i][0] * 4.0, NUDGE[i][1] * 4.0
        dev = max(abs(b['x'] - a['x'] - dx), abs(b['y'] - a['y'] - dy))
        if 'points' in a:
            dev = max(dev, 1e9 if len(a['points']) != len(b.get('points', [])) else max(max(abs(p[0] - q[0]), abs(p[1] - q[1])) for p, q in zip(a['points'], b['points'])))
        diffk = [k for k in KEYS if a.get(k) != b.get(k)]
        if a['type'] == 'text':
            if (a['width'], a['height']) != (b['width'], b['height']): textbox.append(i)
        else: dev = max(dev, abs(a['width'] - b['width']), abs(a['height'] - b['height']))
        groups[grp] += 1; worst[grp] = max(worst[grp], dev)
        if dev > 0.011 or diffk: bad.append((grp, i, round(dev, 3), diffk))
    for g in groups: P(f'{g}: porovnáno {groups[g]} prvků, největší odchylka polohy/rozměru po odečtení posunu {worst[g]:.4f} exp. j.')
    P(f'odlišnosti nad 0,011 exp. j. nebo ve stylu: {bad if bad else "žádné"}')
    if name == 'v2': P(f'záměrně posunuté popisky (náčrtové j.), v odchylce odečteno: {NUDGE}')
    P(f'textové rámečky se změněnou velikostí (víceřádkové popisky, oprava ořezu): {sorted(textbox)}')
    moved = sorted(i for i in base if i.startswith(INSET) and not contour(i))
    if moved:
        old_frame = box(213 * 4, 112 * 4, 590 * 4, 382 * 4)
        inside_old = sorted(i for i, a in base.items() if not contour(i) and not legend(i) and old_frame.buffer(1).contains(box(*bbox(a))))
        P(f'výřez: prvků podle předpon {len(moved)}, ležících v původním rámu {len(inside_old)}, množiny shodné: {moved == inside_old} {set(moved) ^ set(inside_old) or ""}')
        for i in ('v-ramec', 't-ramec'):
            P(f'  {i}: {[round(v / 4, 2) for v in bbox(base[i])]} -> {[round(v / 4, 2) for v in bbox(new[i])]}')
    walls = [e for i, e in new.items() if re.search(r'-lic-\d+-\d+$', i) and not i.startswith(('leg-', 'pohled', 'rez', 'vyrez'))]
    solid = unary_union([Polygon(geom(e).coords).buffer(0) for e in walls if e['id'].startswith(('zdivo', 'etapa0'))])
    for rid in ('e-cesta', 'e-cesta-vnejsi'):
        r = geom(new[rid])
        P(f'cesta {rid}: nejmenší vzdálenost od lícních čar zdiva a staveb {min(r.distance(geom(w)) for w in walls) * M / 4:.3f} m; protíná lícní čáry: {[w["id"] for w in walls if r.intersects(geom(w))] or "ne"}')
    P(f'konec vnitřní a začátek vnější cesty: {geom(new["e-cesta"]).distance(Point(geom(new["e-cesta-vnejsi"]).coords[0])):.4f} exp. j.')

    P('## 10 formát')
    ids = [e['id'] for e in els]; ix = [e['index'] for e in els]
    bad_ = [e['id'] for e in els if e['type'] == 'line' and e['backgroundColor'] != 'transparent' and not Polygon(geom(e).coords).is_valid]
    oldbad = [i for i, e in base.items() if e['type'] == 'line' and e['backgroundColor'] != 'transparent' and not Polygon(geom(e).coords).is_valid]
    P(f'neplatné (samoprotínající) výplně: {bad_ or "žádné"}; tytéž v baseline: {sorted(bad_) == sorted(oldbad)}')
    P(f'JSON načten, type={d.get("type")}, prvků {len(els)}; unikátní id: {len(ids) == len(set(ids))}; indexy seřazené a unikátní: {all(a < b for a, b in zip(ix, ix[1:]))}; žádný nekončí 0: {not any(i.endswith("0") for i in ix)}; znaky: {all(re.fullmatch("[0-9A-Za-z]+", i) for i in ix)}')
    P(f'typy: {dict(collections.Counter(e["type"] for e in els))}; files: {d.get("files") or "žádné"}')
    filled = [e for e in els if e['type'] == 'line' and e['backgroundColor'] != 'transparent']
    P(f'vyplněné čáry {len(filled)}: fillStyle {dict(collections.Counter(e["fillStyle"] for e in filled))}; uzavřené: {all(e["points"][0] == e["points"][-1] for e in filled)}; žádná výplň nemá vnitřní prstence (každá je jeden obrys)')
    P(f'šrafy jako samostatné úsečky: {sum(1 for i in ids if "-srafa-" in i)}; prvků se skupinou {sum(1 for e in els if e["groupIds"])}')

    P('## 8 texty a značky')
    tx = {e['id']: e['text'] for e in els if e['type'] == 'text'}
    for i in ('e-reka-t', 'e0-most-t', 'e-voskovice-t', 'leg-reka-t', 'leg-most-t', 'leg-tok-t'): P(f'  {i}: {tx.get(i)!r} barva {new[i]["strokeColor"]} velikost {new[i]["fontSize"] / 4}')
    P(f'  výskyty "potok" v textech: {[t for t in tx.values() if "potok" in t.lower()] or "žádné"}')
    P(f'  zakázaná slova (jeskyn, archiv, Ramonovo tajem, pole, kamenný/dřevěný most, rok): {[t for t in tx.values() if re.search(r"jeskyn|archiv|tajem|\\bpole\\b|\\bpolí\\b|(kamenn|dřevěn)\\w* most|\\b1[0-9]{3}\\b", t, re.I)] or "žádná"}')

    P('## 9 rozvržení (náčrtové jednotky)')
    size = lambda e: tuple(meas[e['id']]) if e['id'] in meas else None
    def ext(sel):
        b = [geom(e, size(e)).bounds for e in els if sel(e['id'])]
        return [round(v / 4, 1) for v in (min(x[0] for x in b), min(x[1] for x in b), max(x[2] for x in b), max(x[3] for x in b))]
    frames = {i: box(*bbox(new[i])) for i in ('v-ramec', 't-ramec') if i in new}
    leg = ext(legend)
    mainmap = lambda i: contour(i) or i.startswith(('e-reka', 'e-tok', 'e-cesta', 'e0-most', 'e-voskovice'))
    P(f'  vrstevnice: {ext(contour)}; hlavní mapa (řeka, cesta, most, šipky): {ext(lambda i: mainmap(i) and not contour(i))}')
    P(f'  legenda se skutečnou šířkou písma: {leg}; kotva leg-zdivo-l {[round(v / 4, 2) for v in bbox(new["leg-zdivo-l"])]}, nadpis y {new["leg-titul"]["y"] / 4}; mezera mapa-nadpis {leg[1] - ext(mainmap)[3]:.1f} j.')
    for fi, f in frames.items():
        hit = [e['id'] for e in els if mainmap(e['id']) and geom(e, size(e)).intersects(f.buffer(-1))]
        P(f'  {fi} {[round(v / 4, 1) for v in f.bounds]}: prvků hlavní mapy a vrstevnic uvnitř: {hit or "žádný"}')
    if len(frames) == 2: P(f'  mezera mezi rámy výřezů {(frames["v-ramec"].bounds[1] - frames["t-ramec"].bounds[3]) / 4:.1f} j.; mezera mapa-výřez knihovny {frames["v-ramec"].bounds[0] / 4 - ext(mainmap)[2]:.1f} j.')
    for i, m in (('m-meritko', 10), ('v-meritko', 5), ('t-meritko', 5)):
        if i in new:
            b = bbox(new[i]); L = (b[2] - b[0]) / 4
            P(f'  měřítko {i}: {L:.3f} j. = {L * M:.4f} m (má být {m} m)')
    texts = [e for e in els if e['type'] == 'text']
    over = [(e['id'], size(e)[0] / e['width']) for e in texts if e['id'] in meas and size(e)[0] > e['width'] + 0.5]
    P(f'  text širší než rámeček (poměr): {[(i, round(r, 2)) for i, r in over] or "žádný"}')
    tt = [(a['id'], b['id']) for k, a in enumerate(texts) for b in texts[k + 1:] if geom(a, size(a)).intersection(geom(b, size(b))).area > 4]
    P(f'  překryvy text-text: {tt or "žádné"}')
    drawn = [e for e in els if e['type'] == 'line' and not contour(e['id'])]
    P('  texty protnuté kresbou (bez vrstevnic):')
    for e in texts:
        g = geom(e, size(e)).buffer(-2)
        h = [l['id'] for l in drawn if l['strokeColor'] != 'transparent' and geom(l).intersects(g)]
        if h: P(f'    {e["id"]}: {h[:8]}{" …" if len(h) > 8 else ""}')
    P('  nové popisky protnuté vrstevnicí: ' + str([i for i in ('e-reka-t', 'e0-most-t', 'e-voskovice-t') if any(contour(l["id"]) and geom(l).intersects(geom(new[i], size(new[i]))) for l in els)]))
open(os.path.join(OUT, 'mereni', 'shoda.txt'), 'w').write('\n'.join(lines) + '\n')
