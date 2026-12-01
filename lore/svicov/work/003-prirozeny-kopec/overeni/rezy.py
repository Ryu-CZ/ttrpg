"""Criterion 15: plans before/after with and without walls, delta-H map with the section positions (kontrola/),
control sections with CSV (rezy/). Needs rsvg-convert. H0 = final field of task 001, H = hill=1.
Horizontal metres = sketch units x 0.12; vertical "m" only under the working estimate 1 contour step = 1 m."""
import sys, math, subprocess, textwrap, csv
sys.dont_write_bytecode = True
from model import *
ns = load(); S = ns['SOUTH']; HL = ns['HILL']
import jih, kopec
Hg, H0g = grids(ns)
X0, X1, Y0, Y1, D = GRID
R, K = os.path.join(OUT, 'rezy'), os.path.join(OUT, 'kontrola')
v2 = plan(V2)
zref = S.H(kopec.WELL_C)
def lerp(a, b, u): return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;')
def render(path, svg):
    open(path + '.svg', 'w').write(svg)
    subprocess.run(['rsvg-convert', path + '.svg', '-o', path + '.png'], check=True)
def text(x, y, s, size=15, color='#000', anchor='start'):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{esc(s)}</text>'

# ---------- sections ----------
road_pts = pts(v2['e-cesta']); outer = pts(v2['e-cesta-vnejsi'])
G, AN, BB, AV, END = outer
locs = []
def point_on(al, a):
    a = min(max(a, 0.0), al[-1][0])
    for (s, p), (t, q) in zip(al, al[1:]):
        if a <= t + 1e-9: return lerp(p, q, (a - s) / ((t - s) or 1))
    return al[-1][1]
def cut(key, title, poly, note='', level='near', deck=None, road=None, datum=False, marks=()):
    """poly: list of XY points; road(arc units) -> surface height or None; deck = (from, to) arc units"""
    al = along(poly, 1.0); total = al[-1][0]
    v = sample2(ns, [p for _, p in al])
    rows = [(a, p, r) for (a, p), r in zip(al, v)]
    with open(f'{R}/{key}.csv', 'w', newline='') as f:
        w = csv.writer(f, delimiter=';')
        w.writerow(['stanice_j', 'stanice_m', 'x', 'y', 'H0_001', 'H', 'H_minus_Z_REF', 'referencni_hladina', 'povrch_cesty', 'd_od_osy_reky_j'])
        for a, p, r in rows:
            rd = road(a) if road else None
            w.writerow([f'{a:.2f}', f'{a * M:.3f}', f'{p[0]:.3f}', f'{p[1]:.3f}', f'{r[1]:.4f}', f'{r[0]:.4f}', f'{r[0] - zref:.4f}', f'{r[4]:.4f}', '' if rd is None else f'{rd:.4f}', f'{r[2]:.2f}'])
    near = [r for r in rows if r[2][2] < 60]
    lv = [(a, r[4]) for a, _, r in rows] if level is True or level and near else []
    hs = [r[0] for _, _, r in rows] + [r[1] for _, _, r in rows] + [h for _, h in lv] + ([0] if deck else []) + ([zref] if datum else [])
    lo, hi = math.floor(min(hs)) - 1, math.ceil(max(hs)) + 2
    L_m = total * M
    px = min(40.0, 1400 / L_m)
    ve = 1
    for cand in (1, 2, 3, 5, 10):
        if (hi - lo) * px * cand <= 520: ve = cand
    py = px * ve
    if (hi - lo) * py > 900: py = 900 / (hi - lo); px = py / ve
    head = textwrap.wrap(f'výšky ve vrstevnicových krocích (≈ m jen při pracovním převodu 1 krok = 1 m); vodorovně v metrech; '
                         + ('svislé i vodorovné měřítko stejné (1:1)' if ve == 1 else f'svislé převýšení {ve}×'), 100)
    leg = ('hnědě nový povrch (hill=1), šedě čárkovaně stav 001' + (', modře tečkovaně referenční hladina nejbližšího místa osy řeky (šířka toku neurčena)' if lv else '')
           + (', zeleně povrch cesty' if road else '') + (', černě mostovka 0,00' if deck else '') + (f', fialově čerchovaně stavební datum Z_REF = {zref:.4f} (±0 nádvoří)' if datum else ''))
    foot = textwrap.wrap(leg, 100) + textwrap.wrap(note, 100) if note else textwrap.wrap(leg, 100)
    x0, y0 = 80, 55 + 20 * len(head) + 20
    W = int(max(L_m * px + 130, 960)); Ht = int((hi - lo) * py + y0 + 60 + 20 * len(foot))
    X = lambda a: x0 + a * M * px; Y = lambda h: y0 + (hi - h) * py
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Ht}" font-family="sans-serif"><rect width="100%" height="100%" fill="white"/>', text(20, 30, title, 20)]
    o += [text(20, 55 + 20 * i, s, 15, '#555') for i, s in enumerate(head)]
    stepv = 1 if py > 18 else 2 if py > 9 else 5
    for h in range(lo, hi + 1):
        if h % stepv: continue
        o.append(f'<line x1="{x0}" y1="{Y(h)}" x2="{X(total)}" y2="{Y(h)}" stroke="#ddd"/>' + text(x0 - 8, Y(h) + 5, str(h), 14, anchor='end'))
    stepm = next(s for s in (1, 2, 5, 10, 20) if L_m / s <= 18)
    for m in range(0, int(L_m) + 1, stepm):
        o.append(f'<line x1="{X(m / M)}" y1="{Y(lo)}" x2="{X(m / M)}" y2="{Y(lo) + 6}" stroke="#000"/>' + text(X(m / M), Y(lo) + 22, f'{m} m', 14, anchor='middle'))
    def line(pp, style): o.append(f'<polyline fill="none" {style} points="' + ' '.join(f'{X(a):.1f},{Y(h):.1f}' for a, h in pp) + '"/>')
    line([(a, r[1]) for a, _, r in rows], 'stroke="#999" stroke-width="1.5" stroke-dasharray="6,5"')
    if lv: line(lv, 'stroke="#1971c2" stroke-width="1.4" stroke-dasharray="2,4"')
    if datum: line([(0, zref), (total, zref)], 'stroke="#7b2cbf" stroke-width="1.2" stroke-dasharray="10,4,2,4"')
    line([(a, r[0]) for a, _, r in rows], 'stroke="#9c6644" stroke-width="2.5"')
    if road:
        seg = [(a, road(a)) for a, _, _ in rows if road(a) is not None]
        if seg: line(seg, 'stroke="#2f9e44" stroke-width="1.4"')
    if deck:
        line([(deck[0], 0), (deck[1], 0)], 'stroke="#000" stroke-width="5"')
        o.append(text(X(sum(deck) / 2), Y(0) - 10, 'mostovka 0,00 (14 m)', 14, anchor='middle'))
    for k, (a, label) in enumerate(marks):
        h = sample2(ns, [point_on(al, a)])[0][0]
        o.append(f'<line x1="{X(a)}" y1="{y0}" x2="{X(a)}" y2="{Y(lo)}" stroke="#c00" stroke-width="0.8" stroke-dasharray="3,3"/>')
        o.append(text(min(X(a) + 3, W - 220), y0 + 14 + (k % 3) * 18, f'{label} ({h:.2f})', 14, '#c00'))
    o += [text(20, Y(lo) + 48 + 20 * i, s, 15) for i, s in enumerate(foot)]
    render(f'{R}/{key}', '\n'.join(o) + '</svg>')
    locs.append((key, poly))
    print(key, f'{L_m:.1f} m, převýšení {ve}x')

def yline(y, a, b): return [(a, y), (b, y)]
def arc_of(poly, p):
    al = along(poly, 0.25)
    return min(al, key=lambda r: math.dist(r[1], p))[0]
def wall_x(y, a=-200, b=0):
    from shapely.geometry import Polygon, LineString
    g = Polygon(ns['CORE']).intersection(LineString([(a, y), (b, y)]))
    return g.bounds[0], g.bounds[2]
w = wall_x(-140)[0]
cut('R01-zapad-y-140', 'Západní skála, řez y = −140 (řeka – hradba – dvůr)', yline(-140, -200, 60), marks=[(w + 200, 'vnější líc hradby')],
    note='Chráněné koryto (d ≤ 8 j.) je shodné se stavem 001.')
for y in (-80, -48, 0):
    x_w = wall_x(y, -190, 80)[0] if y < -18 else None           # y = 0 runs south of the curtain, along the tower
    cut(f'R02-kout-y{y}', f'Kout věž – západní zeď, řez y = {y}', yline(y, -190, 80), marks=[(x_w + 190, 'líc hradby')] if x_w else ())
cut('R03-sever-jih-x43', 'Řez sever – jih přes temeno (x = 43)', [(43, -460), (43, 500)], marks=[(408, 'temeno S')])
sw = S.nearest(kopec.WELL_C)[2]
dwr = math.dist(sw, kopec.WELL_C)
end = lerp(kopec.WELL_C, sw, 1 + 25 / dwr)
cut('R04-studna-zapadni-reka', 'Studna – západní řeka (nejkratší spojnice, prodloženo za osu)', [kopec.WELL_C, end], marks=[(0.0, 'studna'), (dwr, 'osa řeky')], datum=True)
route = [AV, BB, AN, G] + road_pts[1:]
a_an = math.dist(AV, BB) + math.dist(BB, AN); a_g = a_an + math.dist(AN, G)
inner_len = along(road_pts, 1.0)[-1][0]
cesta_al = along(route, 1.0)
def road_surface(a):
    if a <= a_an + 1e-6: return 0.0
    return HL.H(point_on(cesta_al, a))
cut('R05-cesta', 'Skutečná kreslená cesta: Aᵥ – most – G – vnitřní brány – konec u věže', route, road=road_surface, deck=(0, a_an), level=False,
    marks=[(a_g, 'G'), (a_g + arc_of(road_pts, (213.24, -223.24)), 'G1'), (a_g + arc_of(road_pts, (182.52, -243.29)), 'G2')],
    note='Pod mostovkou ukazuje hnědá čára dno modelu; mostovka je samostatný povrch.')
def normal_far(s):
    tg = jih.unit(S.point_at(s - 0.7), S.point_at(s + 0.7)); n = (-tg[1], tg[0])
    if not S.far(jih.add(S.point_at(s), n, 3)): n = (-n[0], -n[1])
    return n
y_s = next(S.s[0] + k for k in range(2000) if S.point_at(S.s[0] + k)[1] >= -440)
for key, title, s0, s1, d in (('R06-terasa-podelny-zapad', 'Protější terasa, podélný profil západ (rovnoběžka 60 j. od osy, po proudu)', y_s, -80.0, 60.0),
                              ('R07-terasa-podelny-jih', 'Protější terasa, podélný profil jih (rovnoběžka 100 j. od osy, po proudu)', 60.0, S.s_end, 100.0)):
    runs = [[]]
    for k in range(int((s1 - s0) / 4) + 1):
        s = s0 + 4 * k; p = jih.add(S.point_at(s), normal_far(s), d)
        if X0 <= p[0] <= X1 and Y0 <= p[1] <= Y1 and abs(S.nearest(p)[0] - d) < 1: runs[-1].append(p)
        else: runs.append([])
    poly = max(runs, key=len)                  # longest part where the parallel really keeps its distance
    cut(key, title, poly, level=True, note='Hladina je referenční úroveň v nejbližším místě osy; terasa leží nad ní.')
for key, title, s in (('R08-terasa-pricny-zapad', 'Protější terasa, příčný řez na západě (od hradní banky přes osu na západ)', -230.0),
                      ('R09-terasa-pricny-jih', 'Protější terasa, příčný řez na jihu', S.sB + 110)):
    c = S.point_at(s); n = normal_far(s); d1 = 200.0
    while d1 > 40:
        p = jih.add(c, n, d1)
        if X0 <= p[0] <= X1 and Y0 <= p[1] <= Y1: break
        d1 -= 1
    cut(key, title, [jih.add(c, n, -30), jih.add(c, n, d1)], marks=[(30.0, 'osa řeky')])
cut('R10-sever-stara-nizina', 'Severní stará nížina (x = −20, y −460 … −250)', [(-20, -460), (-20, -250)])
cut('R11-severovychod', 'Severovýchod (y = −300, x 100 … 430)', yline(-300, 100, 430))
cut('R12-vychod', 'Východ (y = 0, x 200 … 430)', yline(0, 200, 430))
sc = S.nearest((340, 300))[1]
c = S.point_at(sc); nf = normal_far(sc); nc = (-nf[0], -nf[1])
cut('R13-niva', 'Niva u stájí: od osy řeky kolmo na hradní stranu', [c, jih.add(c, nc, 150)], marks=[(0.0, 'osa řeky')])
lib = kopec.library_line()
cut('R14-vyrez-knihovna', 'Zemní čára knihovního pohledu (vnější líc západní hradby)', [(x, y) for _, x, y in lib], level=False, datum=True,
    note=f'Výška v pohledu = H − Z_REF; porovnání bodů s exportem je v mereni/vyrezy.csv. Stanice u pohledu: u = {lib[0][0]:.0f} … {lib[-1][0]:.0f} j.')
tw = kopec.tower_line()
cut('R15-vyrez-vez', 'Zemní čára řezu věží (osa vyvýšeného vstupu, x = −14,25 … 8,75 m)', [(tw[0][1], tw[0][2]), (tw[-1][1], tw[-1][2])], level=False, datum=True,
    note='Uvnitř věže (|x| < 4,25 m) kreslí výřez podlahu ±0, ne tuto hodnotu pole; zemina se kreslí jen vně zdiva (|x| > 7,25 m).')

# ---------- plans ----------
ct_new, ct_old = contour_fn(Hg), contour_fn(H0g)
def overlay(walls):
    o = []
    for i, e in v2.items():
        if e['type'] != 'line' or i.startswith(('leg-', 'pohled', 'rez', 'vyrez')): continue
        w_ = walls and ('-lic-' in i and i.startswith(('zdivo', 'etapa')))
        if w_ or i.startswith(('e-reka', 'e-cesta', 'e0-most-hrana')):
            col = '#1971c2' if 'reka' in i else '#2f9e44' if 'cesta' in i else '#000'
            o.append(f'<polyline fill="none" stroke="{col}" stroke-width="0.9" points="' + ' '.join(f'{x:.2f},{y:.2f}' for x, y in pts(e)) + '"/>')
    return o
def plan_svg(name, title, ct, box, scale, walls, extra=(), under=()):
    x0, y0, x1, y1 = box; W, Hh = (x1 - x0) * scale, (y1 - y0) * scale
    top = 92
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{max(W, 760):.0f}" height="{Hh + top:.0f}" font-family="sans-serif"><rect width="100%" height="100%" fill="white"/>',
         text(12, 24, title, 18),
         text(12, 46, 'vrstevnice po 1 kroku (silnější a popsané po 5, čísla = hladina v krocích); modře osa řeky, zeleně cesta' + (', černě zdivo' if walls else ', zdivo skryto'), 13, '#555'),
         text(12, 64, f'surové vrstevnice pole bez ořezu a bez zjednodušení; měřítko {scale / M:.1f} px/m; sever nahoře', 13, '#555'),
         f'<line x1="12" y1="80" x2="{12 + 10 / M * scale:.1f}" y2="80" stroke="#000" stroke-width="3"/>', text(18 + 10 / M * scale, 85, '10 m', 13),
         f'<svg x="0" y="{top}" width="{W:.0f}" height="{Hh:.0f}" viewBox="{x0} {y0} {x1 - x0} {y1 - y0}">'] + list(under)
    for level in range(-12, 13):
        for ln in ct(level):
            o.append(f'<polyline fill="none" stroke="#9c6644" stroke-width="{1.3 if level % 5 == 0 else 0.6}" points="' + ' '.join(f'{x:.2f},{y:.2f}' for x, y in ln) + '"/>')
            if len(ln) > 14 and (level % 5 == 0 or scale >= 3):
                x, y = ln[len(ln) // 2]
                if x0 + 6 < x < x1 - 6 and y0 + 6 < y < y1 - 6: o.append(text(x, y, str(level), 12 / scale * 1.0, '#1d3557', 'middle'))
    o += overlay(walls) + list(extra) + ['</svg></svg>']
    render(os.path.join(K, name), '\n'.join(o))
FULL, CORNER = (X0, Y0, X1, Y1), (-140, -120, 70, 130)
NORTH = (-110, -390, 270, -170)
for walls, tag in ((True, 'se-zdmi'), (False, 'bez-zdi')):
    for ct, when, lab in ((ct_old, 'pred', 'před (stav 001)'), (ct_new, 'po', 'po (hill=1)')):
        plan_svg(f'plan-{when}-{tag}', f'Celý list – {lab}', ct, FULL, 1.7, walls)
        plan_svg(f'kout-{when}-{tag}', f'Kout věž – západní zeď (x −140…70, y −120…130) – {lab}', ct, CORNER, 4.0, walls)
        plan_svg(f'sever-{when}-{tag}', f'Severní a severozápadní lomy hradeb – {lab}', ct, NORTH, 3.0, walls)
def colour(v):
    stops = [(-8, (8, 48, 107)), (-3, (49, 130, 189)), (-0.5, (189, 215, 231)), (-0.02, (247, 247, 247)),
             (0.02, (247, 247, 247)), (0.5, (252, 187, 161)), (3, (222, 45, 38)), (14, (103, 0, 13))]
    if v <= stops[0][0]: c = stops[0][1]
    elif v >= stops[-1][0]: c = stops[-1][1]
    else:
        for (a, ca), (b, cb) in zip(stops, stops[1:]):
            if a <= v <= b:
                f = (v - a) / (b - a); c = tuple(round(ca[k] + (cb[k] - ca[k]) * f) for k in range(3)); break
    return '#%02x%02x%02x' % c
cells = [f'<rect x="{X0 + i * D - D / 2}" y="{Y0 + j * D - D / 2}" width="{D + 0.3}" height="{D + 0.3}" fill="{colour(Hg[j][i] - H0g[j][i])}"/>'
         for j in range(len(Hg)) for i in range(len(Hg[0])) if abs(Hg[j][i] - H0g[j][i]) > 0.02]
dmin = min(Hg[j][i] - H0g[j][i] for j in range(len(Hg)) for i in range(len(Hg[0])))
dmax = max(Hg[j][i] - H0g[j][i] for j in range(len(Hg)) for i in range(len(Hg[0])))
lines_ = []
for key, poly in locs:
    if key.startswith(('R14', 'R15')): continue
    lines_.append('<polyline fill="none" stroke="#111" stroke-width="0.8" stroke-dasharray="5,3" points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in poly) + '"/>')
for key, (lx, ly) in {'R01': (-198, -144), 'R02 y−80': (-188, -84), 'R02 y−48': (-188, -52), 'R02 y0': (-188, -4), 'R03': (47, 480),
                      'R04': (20, -170), 'R05 cesta': (150, 220), 'R10': (-16, -440), 'R11': (380, -304), 'R12': (385, -4), 'R13': (365, 215)}.items():
    lines_.append(f'<text x="{lx}" y="{ly}" font-size="9" fill="#000" stroke="#fff" stroke-width="2.5" paint-order="stroke">{key}</text>')
for key, poly in locs:
    if key.startswith(('R06', 'R07', 'R08', 'R09')):
        x, y = poly[len(poly) // 2]
        lines_.append(f'<text x="{x + 3}" y="{y - 3}" font-size="9" fill="#000" stroke="#fff" stroke-width="2.5" paint-order="stroke">{key[:3]}</text>')
x0, y0, x1, y1 = FULL; sc_ = 1.8; W, Hh = (x1 - x0) * sc_, (y1 - y0) * sc_
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{Hh + 120:.0f}" font-family="sans-serif"><rect width="100%" height="100%" fill="white"/>',
     text(12, 24, 'Rozdíl výšek ΔH = H (hill=1) − H0 (001) a polohy kontrolních řezů', 18),
     text(12, 46, f'kroky (≈ m jen pracovně); rozsah na listu {dmin:+.2f} … {dmax:+.2f}; bílá: |ΔH| ≤ 0,02; vrstevnice = nové pole; čárkovaně řezy R01–R13', 13, '#555')]
for k, v in enumerate((-8, -5, -3, -1, -0.5, 0, 0.5, 1, 3, 6, 10, 14)):
    o.append(f'<rect x="{12 + 56 * k}" y="58" width="56" height="16" fill="{colour(v)}" stroke="#999"/>' + text(40 + 56 * k, 90, '≥ +14' if v == 14 else f'{v:+g}', 13, anchor='middle'))
o.append(f'<line x1="12" y1="106" x2="{12 + 10 / M * sc_:.1f}" y2="106" stroke="#000" stroke-width="3"/>' + text(18 + 10 / M * sc_, 111, '10 m', 13))
o.append(f'<svg x="0" y="120" width="{W:.0f}" height="{Hh:.0f}" viewBox="{x0} {y0} {x1 - x0} {y1 - y0}">')
o += cells
for level in range(-12, 13):
    for ln in ct_new(level):
        o.append(f'<polyline fill="none" stroke="#555" stroke-width="{0.8 if level % 5 == 0 else 0.35}" points="' + ' '.join(f'{x:.2f},{y:.2f}' for x, y in ln) + '"/>')
o += overlay(True) + lines_ + ['</svg></svg>']
render(os.path.join(K, 'delta-H'), '\n'.join(o))
print('delta H', dmin, dmax)
