"""Measurements of task 003, criteria 3-9 and 12-14 (criterion 10: hladina.py; criterion 11 waived by the user).
Writes mereni/mereni.txt and mereni/vyrezy.csv. H0 = final field of task 001, H = field with hill=1.
Heights in contour steps. Metres vertically and slopes in % only under the working estimate 1 step = 1 m."""
import sys, math, statistics, csv
sys.dont_write_bytecode = True
from model import *
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely.prepared import prep
ns = load(); S = ns['SOUTH']; HL = ns['HILL']; H = HL.H; H0 = S.H
kopec = sys.modules.get('kopec') or __import__('kopec', None, None, [], 0)
import jih
H_grid, H0_grid = grids(ns)
v1, v2, b1, b2 = plan(V1), plan(V2), plan(B1), plan(B2)
X0, X1, Y0, Y1, D = GRID
lines = []
def P(*a): lines.append(' '.join(str(x) for x in a)); print(lines[-1], flush=True)
def lerp(a, b, u): return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
def q(v, f):
    v = sorted(v); return v[min(len(v) - 1, int(f * (len(v) - 1) + 0.5))]
def stats(v, d=2): return f'min {min(v):.{d}f} / medián {q(v, .5):.{d}f} / p95 {q(v, .95):.{d}f} / max {max(v):.{d}f}'
def ev(points): return sample2(ns, list(points))      # (H, H0, d, s, level)
def lattice(poly, step):
    x0, y0, x1, y1 = poly.bounds; pp = prep(poly)
    return [(x, y) for y in [y0 + step / 2 + step * j for j in range(int((y1 - y0) / step) + 1)]
            for x in [x0 + step / 2 + step * i for i in range(int((x1 - x0) / step) + 1)] if pp.contains(Point(x, y))]
def slopes(points, h=0.5):
    """|grad H| and |grad H0| in % (1 step = 1 m)"""
    four = [(x + dx, y + dy) for x, y in points for dx, dy in ((h, 0), (-h, 0), (0, h), (0, -h))]
    v = ev(four); out = [[], []]
    for k in range(len(points)):
        a, b, c, d = v[4 * k:4 * k + 4]
        for i in (0, 1): out[i].append(math.hypot(a[i] - b[i], c[i] - d[i]) / (2 * h) / M * 100)
    return out

# ====== 3 corner tower - west wall ======
P('## 3 Kout věž–západní zeď: lomy vrstevnic (mimo koryto a skálu, d > 20 j.); úhel = změna směru mezi úseky 8 j. před a 8 j. za bodem')
def turning(grid, win):
    ct = contour_fn(grid); x0, y0, x1, y1 = win; worst = []; per = []
    for level in range(-8, 13):
        for line in ct(level):
            if len(line) < 3: continue
            al = along(line, 1.0); pp = [p for _, p in al]
            ss = [a for a, _ in al]
            def at(a):
                import bisect
                i = min(max(bisect.bisect_right(ss, a) - 1, 0), len(ss) - 2)
                f = (a - ss[i]) / ((ss[i + 1] - ss[i]) or 1)
                return lerp(pp[i], pp[i + 1], f)
            a = 8.0
            while a <= ss[-1] - 8.0:
                c = at(a)
                if x0 <= c[0] <= x1 and y0 <= c[1] <= y1 and S.nearest(c)[0] > 20:
                    b, e = at(a - 8), at(a + 8)
                    u = (c[0] - b[0], c[1] - b[1]); w = (e[0] - c[0], e[1] - c[1])
                    ang = abs(math.degrees(math.atan2(u[0] * w[1] - u[1] * w[0], u[0] * w[0] + u[1] * w[1])))
                    per.append(ang); worst.append((ang, level, round(c[0]), round(c[1])))
                a += 1.0
    return per, max(worst) if worst else None
for name, win in (('kout (x −140..70, y −120..130)', (-140, -120, 70, 130)),
                  ('severní a SZ lomy hradeb (x −110..260, y −390..−200)', (-110, -390, 260, -200)),
                  ('západní zeď (x −160..−60, y −180..−30)', (-160, -180, -60, -30))):
    for lab, g in (('před (001)', H0_grid), ('po', H_grid)):
        per, w = turning(g, win)
        if per: P(f'{name}, {lab}: vzorků {len(per)}; úhel {stats(per, 1)} °; podíl > 45°: {100 * sum(a > 45 for a in per) / len(per):.2f} %; největší (úhel, hladina, x, y) {tuple([round(w[0], 1)] + list(w[1:]))}')
        else: P(f'{name}, {lab}: žádná vrstevnice mimo pás d > 20 j.')

# ====== 4 levels along the west wall ======
P('\n## 4 Profil podél horní západní hradby (krok 1 j. = 0,12 m)')
A_, B_, C_, E_ = (-98.0, -142.0), (-99.0, -116.0), (-81.0, -48.0), (-32.0, -18.0)
TC, TR = (30.9, 36.7), 7.25 / M
lo, hi = 0.0, 1.0
for _ in range(60):
    mid = (lo + hi) / 2
    if math.dist(lerp(C_, E_, mid), TC) > TR: lo = mid
    else: hi = mid
if math.dist(E_, TC) > TR:      # the straight wall ends before the circle: take the radial foot of its end point
    JB = lerp(TC, E_, TR / math.dist(TC, E_)); wall = [A_, B_, C_, E_, JB]
else:
    JB = lerp(C_, E_, lo); wall = [A_, B_, C_, JB]
P(f'čára hradby (vnější líc z náčrtu): {[(round(x, 2), round(y, 2)) for x, y in wall]}; napojení věže B {JB[0]:.2f};{JB[1]:.2f}')
def offset_pts(line, off, step=1.0):
    """samples along the wall with a normal offset; positive = outwards (west / south-west)"""
    out = []; acc = 0.0
    for a, b in zip(line, line[1:]):
        l = math.dist(a, b); d_ = ((b[0] - a[0]) / l, (b[1] - a[1]) / l); n = (-d_[1], d_[0])
        if n[0] > 0: n = (-n[0], -n[1])
        for k in range(int(l / step) + 1):
            c = lerp(a, b, k * step / l)
            out.append((acc + k * step, (c[0] + n[0] * off, c[1] + n[1] * off)))
        acc += l
    return out
for lab, off in (('vně, 12 j. od líce', 12.0), ('vně, 1,5 j. od líce', 1.5), ('uvnitř, 10 j. od líce', -10.0)):
    sp = offset_pts(wall, off); v = ev([p for _, p in sp])
    for nm, i in (('po', 0), ('před (001)', 1)):
        hs = [r[i] for r in v]
        levels = sorted({math.floor(max(hs[j - 1], hs[j])) for j in range(1, len(hs)) if math.floor(hs[j - 1]) != math.floor(hs[j])})
        i0, i1 = hs.index(min(hs)), hs.index(max(hs))
        P(f'{lab}, {nm}: {len(hs)} vzorků; min {hs[i0]:.3f} ve stanici {sp[i0][0] * M:.2f} m ({sp[i0][1][0]:.1f};{sp[i0][1][1]:.1f}), max {hs[i1]:.3f} ve stanici {sp[i1][0] * M:.2f} m ({sp[i1][1][0]:.1f};{sp[i1][1][1]:.1f}); křížené celočíselné hladiny {levels}; první křížení každé: '
          + str([(lv, next(round(sp[j][0] * M, 2) for j in range(1, len(hs)) if min(hs[j - 1], hs[j]) < lv <= max(hs[j - 1], hs[j]))) for lv in levels]))
P('páry bodů přes zeď (stanice m: vně 1,5 j. / uvnitř 10 j.), po:')
o, i_ = offset_pts(wall, 1.5, 10.0), offset_pts(wall, -10.0, 10.0)
vo, vi = ev([p for _, p in o]), ev([p for _, p in i_])
P('  ' + '; '.join(f'{s * M:.1f}: {a[0]:.2f} / {b[0]:.2f}' for (s, _), a, b in zip(o, vo, vi)))

# ====== 5 summit, well, yard ======
P('\n## 5 Temeno, studna, dvůr')
SM, WC = (43.0, -52.0), kopec.WELL_C
zref = H0(WC)
P(f'S {SM}: H = {H(SM):.9f} (odchylka od 12,6: {H(SM) - 12.6:.2e}); H0 = {H0(SM):.6f}')
P(f'studna {WC[0]:.5f};{WC[1]:.5f}: H = {H(WC):.12f}, H0 = {zref:.12f}, rozdíl {H(WC) - zref:.2e}; Z_REF = {HL.data({})["z_ref"]:.12f}')
for lab, s_ in (('západní úsek u studny', S.nearest(WC)[1]),):
    P(f'převýšení studny nad referenční hladinou nejbližšího úseku (s = {s_:.1f}, L = {S.level(s_):.4f}): {H(WC) - S.level(s_):.4f}; před opravou {zref - S.level(s_):.4f}')
road = pts(v2['e-cesta']); rl = LineString(road)
inner = Polygon([(WC[0] + 42 * math.cos(2 * math.pi * k / 360), WC[1] + 56 * math.sin(2 * math.pi * k / 360)) for k in range(360)])
pp = lattice(inner, 1.0); v = ev(pp)
for lab, lo_, hi_ in (('mimo pás cesty (od osy > 21 j.)', 21.0, 1e9), ('doběh cesty (8,3–21 j.)', 8.3, 21.0), ('pás cesty (≤ 8,3 j.)', 0.0, 8.3)):
    w = [(abs(r[0] - r[1]), p) for p, r in zip(pp, v) if lo_ <= rl.distance(Point(p)) < hi_]
    if w: P(f'vnitřní elipsa 42×56 j., {lab}: {len(w)} bodů, max |H−H0| {max(w)[0]:.2e} u {max(w)[1][0]:.1f};{max(w)[1][1]:.1f}')
walls = [e for i, e in v2.items() if '-lic-' in i and not i.startswith(('leg-', 'pohled', 'rez', 'vyrez'))]
solid = unary_union([Polygon(pts(e)).buffer(0) for e in walls if len(e['points']) > 3])
hulls = [unary_union([Polygon(pts(e)).buffer(0) for i, e in v2.items() if i.startswith(pre) and '-lic-' in i]).convex_hull
         for pre in ('etapa2-knihovna', 'etapa1-kuchyne', 'etapa1-pristresek', 'etapa1-schody')]
tower = Point(TC).buffer(TR, 64)
core = Polygon(ns['CORE'])
buildings = unary_union(hulls + [tower, solid])
free = core.difference(buildings)
road_area = free.intersection(rl.buffer(8.3))
P(f'plochy uvnitř CORE (obalové čáry budov přibližné: konvexní obaly knihovny, kuchyně, přístřešku, schodů; kruh věže): CORE {core.area * M * M:.0f} m², budovy a zdi {core.intersection(buildings).area * M * M:.0f} m², volný dvůr {free.area * M * M:.0f} m², z toho pás cesty ±1 m {road_area.area * M * M:.0f} m²')
for lab, geo in (('volný dvůr mimo cestu', free.difference(rl.buffer(8.3))), ('pás cesty', road_area), ('pod budovami a zdmi (informativně)', core.intersection(buildings))):
    p2 = lattice(geo, 2.0); s_new, s_old = slopes(p2)
    P(f'{lab}: sklon po [%] {stats(s_new, 1)}; před {stats(s_old, 1)}; plocha se sklonem ≤ 10 %: po {100 * sum(x <= 10 for x in s_new) / len(s_new):.0f} %, před {100 * sum(x <= 10 for x in s_old) / len(s_old):.0f} %')

# ====== 6 the drawn road ======
P('\n## 6 Skutečná kreslená cesta od Aᵥ přes most, G a vnitřní brány (krok ≤ 0,1 j.)')
outer = pts(v2['e-cesta-vnejsi'])
G, AN, BB, AV, END = outer
P(f'XY vnitřní cesty shodné s baseline: {v2["e-cesta"]["points"] == b2["e-cesta"]["points"] and (v2["e-cesta"]["x"], v2["e-cesta"]["y"]) == (b2["e-cesta"]["x"], b2["e-cesta"]["y"])}; vnější: {v2["e-cesta-vnejsi"]["points"] == b2["e-cesta-vnejsi"]["points"]}; v1 = v2: {v1["e-cesta"]["points"] == v2["e-cesta"]["points"]}; spoj v G: {math.dist(G, road[0]):.4f} j.')
legs = [('most Aᵥ→Aₙ (mostovka)', [AV, BB, AN], True), ('vnější Aₙ→G', [AN, G], False), ('vnitřní G→konec', road, False)]
seq = []; acc = 0.0
for lab, line, deck in legs:
    al = along(line, 0.1); v = [(0.0, 0.0, 0, 0, 0)] * len(al) if deck else ev([p for _, p in al])
    seq += [(lab, acc + a, p, r[0], r[1]) for (a, p), r in zip(al, v)]
    acc += al[-1][0]
P(f'výšky na spojích: mostovka 0; H(Aₙ) = {H(AN):.2e}, H(Aᵥ) = {H(AV):.2e}; G: H {H(G):.6f}, H0 {H0(G):.6f}')
def drops(vals):
    top = -1e9; worst = (0.0, 0); single = (0.0, 0)
    for k, h in enumerate(vals):
        if top - h > worst[0]: worst = (top - h, k)
        top = max(top, h)
        if k and vals[k - 1] - h > single[0]: single = (vals[k - 1] - h, k)
    return worst, single
for lab, i in (('po', 3), ('před (001)', 4)):
    w, s1 = drops([r[i] for r in seq])
    P(f'{lab}: celá trasa {len(seq)} vzorků, {seq[-1][1] * M:.2f} m; největší pokles proti dosud dosaženému maximu {w[0]:.2e} (stanice {seq[w[1]][1] * M:.2f} m, {seq[w[1]][2][0]:.2f};{seq[w[1]][2][1]:.2f}); největší pokles mezi sousedními vzorky {s1[0]:.2e}')
for lab, _, _ in legs:
    part = [r for r in seq if r[0] == lab]
    dif = [r[3] - r[4] for r in part]
    length = (part[-1][1] - part[0][1]) * M
    for nm, i in (('po', 3), ('před', 4)):
        win = []
        j = 0
        for k, r in enumerate(part):
            while part[j][1] < r[1] - 1.0 / M: j += 1
            if r[1] - part[j][1] > 0.9 / M: win.append((r[i] - part[j][i]) / ((r[1] - part[j][1]) * M) * 100)
        step_ = max(abs(b[i] - a[i]) for a, b in zip(part, part[1:]))
        P(f'{lab}, {nm}: délka {length:.2f} m, výška {part[0][i]:.4f} → {part[-1][i]:.4f}, průměrný sklon {(part[-1][i] - part[0][i]) / length * 100:.2f} %, sklon na 1 m: min {min(win):.1f} / max {max(win):.1f} %; největší skok mezi vzorky {step_:.4f}')
    P(f'{lab}: H−H0 min {min(dif):.4f} / max {max(dif):.4f}; na začátku {dif[0]:.2e}, na konci {dif[-1]:.2e}')

# ====== 7 buildings and thresholds ======
P('\n## 7 Prahy, pata schodů, věžový plášť, zahrada, předhradí')
doors = {i[3:-7]: pts(e)[0] for i, e in v2.items() if i.startswith('dv-') and i.endswith('-kridlo')}
named = [('hlavní brána (G)', G), ('vnitřní brána G1', (213.24, -223.24)), ('vnitřní brána G2', (182.52, -243.29))]
named += [(f'dveře {k} (pant)', p) for k, p in sorted(doors.items())] + [(f'práh/pata: {n}', c) for n, c, *_ in kopec.PADS[:5]]
for nm, c in named:
    ring = [c] + [(c[0] + r * math.cos(k * math.pi / 8), c[1] + r * math.sin(k * math.pi / 8)) for r in (2.0, 4.0) for k in range(16)]
    v = ev(ring)
    P(f'{nm} {c[0]:.2f};{c[1]:.2f}: H {v[0][0]:.4f}, H0 {v[0][1]:.4f}, rozdíl {v[0][0] - v[0][1]:+.4f}, H−Z_REF {v[0][0] - zref:+.3f}; v okruhu 0,48 m max |H−H0| {max(abs(r[0] - r[1]) for r in v):.4f}, rozpětí H {min(r[0] for r in v):.3f}..{max(r[0] for r in v):.3f} (H0 {min(r[1] for r in v):.3f}..{max(r[1] for r in v):.3f})')
P('věžový plášť (úhel od +x k jihu: vně R+2 j. / uvnitř r−2 j.; H, v závorce H0):')
ro, ri = TR + 2, 4.25 / M - 2
ang = list(range(0, 360, 15))
vo = ev([(TC[0] + ro * math.cos(math.radians(a)), TC[1] + ro * math.sin(math.radians(a))) for a in ang])
vi = ev([(TC[0] + ri * math.cos(math.radians(a)), TC[1] + ri * math.sin(math.radians(a))) for a in ang])
for a, o_, i_ in zip(ang, vo, vi): P(f'  {a:3d}°: vně {o_[0]:7.3f} ({o_[1]:7.3f})   uvnitř {i_[0]:7.3f} ({i_[1]:7.3f})')
P(f'vně: H−Z_REF {min(r[0] for r in vo) - zref:+.3f} .. {max(r[0] for r in vo) - zref:+.3f} m; uvnitř {min(r[0] for r in vi) - zref:+.3f} .. {max(r[0] for r in vi) - zref:+.3f} m (podlahy v kresbě zůstávají ±0)')
GARDEN = Polygon(ns['GARDEN']); BAILEY = Polygon(ns['BAILEY'])
for lab, geo in (('zahrada', GARDEN), ('zahrada +8 j.', GARDEN.buffer(8)), ('předhradí mimo pás cesty (> 21 j.)', BAILEY.difference(rl.buffer(21))), ('předhradí v pásu cesty', BAILEY.intersection(rl.buffer(21)))):
    p2 = lattice(geo, 1.0); v = ev(p2)
    k = max(range(len(v)), key=lambda k: abs(v[k][0] - v[k][1]))
    P(f'{lab}: {len(p2)} bodů, max |H−H0| {abs(v[k][0] - v[k][1]):.4f} u {p2[k][0]:.1f};{p2[k][1]:.1f}')
EDGE = LineString([(147, -53), (199, -137), (185, -194)])
rows = []
for k in range(0, int(EDGE.length) + 1, 20):
    a, b = EDGE.interpolate(k), EDGE.interpolate(min(EDGE.length, k + 0.5))
    if a.distance(b) == 0: b, a = a, EDGE.interpolate(k - 0.5)
    t = ((b.x - a.x) / a.distance(b), (b.y - a.y) / a.distance(b)); n = (-t[1], t[0])
    if n[0] < 0: n = (-n[0], -n[1])                     # towards the road (east)
    c = EDGE.interpolate(k)
    v = ev([(c.x - n[0] * 3, c.y - n[1] * 3), (c.x + n[0] * 25, c.y + n[1] * 25)])
    rows.append(f'{k * M:.1f} m: nahoře {v[0][0]:.2f} ({v[0][1]:.2f}), dole {v[1][0]:.2f} ({v[1][1]:.2f}), převýšení {v[0][0] - v[1][0]:.2f} ({v[0][1] - v[1][1]:.2f})')
P('skalní hrana zahrady (3 j. nad hranou / 25 j. pod ní k cestě; v závorce H0):'); P('  ' + '\n  '.join(rows))

# ====== 8 river, channel, bridge ======
P('\n## 8 Řeka, koryto, most')
P(f'jih.py beze změny proti HEAD; mostové a cestní údaje: B {jih.B}, Aₙ {tuple(round(x, 4) for x in jih.AN)}, Aᵥ {tuple(round(x, 4) for x in jih.AV)}, délka {jih.DECK_LEN * M:.2f} m, šířka {jih.DECK_W * M:.2f} m, mostovka {jih.DECK_Z}')
rk = sorted(k for k in b2 if k.startswith(('e-reka', 'e0-most', 'e-tok')))
P(f'kreslené prvky řeky, mostu a směru toku shodné s baseline (body, poloha): {all(v2[k].get("points") == b2[k].get("points") and (v2[k]["x"], v2[k]["y"]) == (b2[k]["x"], b2[k]["y"]) for k in rk)} ({len(rk)} prvků)')
def normal_at(s):
    tg = jih.unit(S.point_at(s - 0.7), S.point_at(s + 0.7)); return (-tg[1], tg[0])
ss = [S.s[0] + 1 + k for k in range(int(S.s[-1] - S.s[0] - 2))]
band = [jih.add(S.point_at(s), normal_at(s), o_ / 2) for s in ss for o_ in range(-24, 25)]
v = ev(band)
inb = [r for r in v if r[2] <= 8.0]
P(f'chráněný pás: H = H0 pro d ≤ 8 j. (0,96 m): {len(inb)} bodů po celé ose, max |H−H0| {max(abs(r[0] - r[1]) for r in inb):.2e}')
P('pás pod hladinou za d = 8: viz pas.py (mereni/pas.txt)')
axis_s = sorted({S.s[0] + (S.s[-1] - S.s[0]) * k / int((S.s[-1] - S.s[0]) / 0.1) for k in range(int((S.s[-1] - S.s[0]) / 0.1) + 1)} | set(S.s))
v = ev([S.point_at(s) for s in axis_s])
hs = [r[0] for r in v]; low = hs[0]; dam = 0.0
for h in hs: low = min(low, h); dam = max(dam, h - low)
P(f'osa celá, {len(axis_s)} vzorků: max |H−H0| {max(abs(r[0] - r[1]) for r in v):.2e}; největší vzestup po proudu {max(b - a for a, b in zip(hs, hs[1:])):.2e}, protispádová hrázka {dam:.2e}; max (dno − hladina) {max(r[0] - S.level(s) for r, s in zip(v, axis_s)):.4f}')
EPS = 1e-5
def jump(offset, step=0.25):
    """largest difference of H between offset - 1e-5 and offset + 1e-5 from the axis, both sides, whole axis"""
    a, b = [], []
    for k in range(int((S.s[-1] - S.s[0] - 2) / step) + 1):
        s = S.s[0] + 1 + k * step; c = S.point_at(s); n = normal_at(s)
        for sg in ((1,) if offset == 0 else (1, -1)):
            a.append(jih.add(c, n, sg * (offset - EPS))); b.append(jih.add(c, n, sg * (offset + EPS)))
    va, vb = ev(a), ev(b)
    k = max(range(len(a)), key=lambda k: abs(va[k][0] - vb[k][0]))
    return len(a), abs(va[k][0] - vb[k][0]), a[k]
for off in (0.0, 8.0, 12.0):
    n_, w, p = jump(off)
    P(f'spojitost: vzdálenost {off:g} j. ± 1e-5 (krok 0,25 j.): {n_} dvojic, největší rozdíl {w:.2e} u {p[0]:.2f};{p[1]:.2f}')
verts = [(c[0] + EPS * math.cos(j * math.pi / 8), c[1] + EPS * math.sin(j * math.pi / 8)) for c in S.axis for j in range(16)]
v = ev(verts)
P(f'spojitost ve vrcholech osy (16 směrů, 1e-5 j.): {len(S.axis)} vrcholů, největší rozpětí {max(max(r[0] for r in v[k:k + 16]) - min(r[0] for r in v[k:k + 16]) for k in range(0, len(v), 16)):.2e}')
deck = Polygon(jih.DECK); dp = lattice(deck, 1.0); v = ev(dp)
for lab, lim in (('d ≤ 8 j.', 8), ('d ≤ 15 j.', 15), ('celá mostovka', 1e9)):
    w = [r for r in v if r[2] <= lim]
    P(f'pod mostem, {lab}: H−H0 {min(r[0] - r[1] for r in w):+.4f} .. {max(r[0] - r[1] for r in w):+.4f}, max H {max(r[0] for r in w):.3f}')
for lab, line in (('Aₙ→G', [AN, G]), ('Aᵥ→konec', [AV, END])):
    al = along(line, 0.5); v = ev([p for _, p in al])
    P(f'vnější cesta {lab}: {len(al)} vzorků, max |H−H0| {max(abs(r[0] - r[1]) for r in v):.2e}')
for lab, line in (('Aₙ→G', [jih.AN, jih.ROAD_G]), ('Aᵥ→konec', [jih.AV, jih.ROAD_END])):
    v = ev([p for _, p in along(line, 0.5)])        # exact axis; the exported polyline above is rounded to 0.0025 units
    P(f'vnější cesta {lab}, přesná osa z jih.py: {len(v)} vzorků, max |H−H0| {max(abs(r[0] - r[1]) for r in v):.2e}')

# ====== 9 west rock at y = -140 ======
P('\n## 9 Západní skála, řez y = −140 (krok 0,5 j.)')
xs = [-230 + 0.5 * k for k in range(int((43 + 230) / 0.5) + 1)]
v = ev([(x, -140.0) for x in xs])
face = core.intersection(LineString([(-230, -140), (0, -140)])).bounds[0]
axis_x = xs[min(range(len(xs)), key=lambda k: v[k][2])]
edge = [x for x, r in zip(xs, v) if x > axis_x and r[2] <= 8]
xe = max(edge)
P(f'osa řeky u x = {axis_x:.1f}; okraj koryta (d = 8) x = {xe:.1f}; vnější líc hradby x = {face:.1f}')
for nm, i in (('po', 0), ('před (001)', 1)):
    h = {x: r[i] for x, r in zip(xs, v)}
    fx = [x for x in xs if xe <= x <= face]
    foot = [(h[b] - h[a]) / (b - a) / M * 100 for a, b in zip(fx, fx[1:])]
    L_ = min(r[4] for r in v)
    rock = [(h[b] - h[a]) / (b - a) / M * 100 for a, b in zip(fx, fx[1:]) if h[a] < h[xe] + 0.8 * (h[fx[-1]] - h[xe])]
    sh = [x for x in xs if face <= x <= 43]
    shs = [(h[b] - h[a]) / (b - a) / M * 100 for a, b in zip(sh, sh[1:])]
    flat = best = 0.0
    for s_ in foot:
        flat = flat + 0.5 if s_ < 10 else 0.0; best = max(best, flat)
    P(f'{nm}: H(okraj koryta) {h[xe]:.3f}, H(líc) {h[fx[-1]]:.3f}, spád skalního boku {h[fx[-1]] - h[xe]:.3f} na {(fx[-1] - xe) * M:.2f} m')
    P(f'   bok od koryta po líc: sklon [%] min {min(foot):.1f} / medián {q(foot, .5):.1f} / max {max(foot):.1f}; spodních 80 % výšky: min {min(rock):.1f} / medián {q(rock, .5):.1f} / max {max(rock):.1f}')
    P(f'   nejdelší souvislý úsek se sklonem < 10 % pod hradbou {best * M:.2f} m; protispád (pokles směrem od řeky) max {max(0.0, -min(foot)):.2f} %; rameno líc→x=43: sklon [%] min {min(shs):.1f} / medián {q(shs, .5):.1f} / max {max(shs):.1f}, výška {h[face if face in h else fx[-1]]:.2f} → {h[43.0]:.2f}')
cd = [abs(r[0] - r[1]) for r in v if r[2] <= 8]
P(f'koryto na řezu (d ≤ 8): max |H−H0| {max(cd):.2e}')

# ====== 12 far terrace ======
P('\n## 12 Protější terasa')
P(f'H(Aᵥ) = {H(jih.AV):.2e}; spádové parametry m [kroky/j.]: sever {kopec.M_NORTH}, západ {kopec.M_WEST}, jih {kopec.M_SOUTH}, pod mostem {kopec.M_EAST}; hladina {jih.LEVEL_FALL} (= {jih.LEVEL_FALL / M * 100:.2f} %)')
nx, ny = len(H_grid[0]), len(H_grid)
nodes = [(i, j, (X0 + i * D, Y0 + j * D)) for j in range(1, ny - 1) for i in range(1, nx - 1)]
info = ev([p for _, _, p in nodes])
rd_out = LineString(outer)
def gmag(g, i, j): return math.hypot(g[j][i + 1] - g[j][i - 1], g[j + 1][i] - g[j - 1][i]) / (2 * D) / M * 100
upper, bank, trans = [], [], []
for (i, j, p), r in zip(nodes, info):
    if r[2] <= kopec.CH_W or not S.far(p): continue
    (bank if r[2] < 60 else trans if rd_out.distance(Point(p)) < 50 else upper).append((i, j, p, r))
for lab, zone in (('horní plocha (d ≥ 60 j., od cesty/mostu ≥ 50 j.)', upper), ('banka (8 < d < 60 j.)', bank), ('přechod u mostu a cesty', trans)):
    for nm, g in (('po', H_grid), ('před', H0_grid)):
        sl = [gmag(g, i, j) for i, j, _, _ in zone]
        P(f'{lab}, {nm}: {len(zone) * D * D * M * M:.0f} m², gradient [%] {stats(sl)}, sm. odchylka {statistics.pstdev(sl):.2f}; mimo 0,5–3 %: pod {100 * sum(x < 0.5 for x in sl) / len(sl):.1f} %, nad {100 * sum(x > 3 for x in sl) / len(sl):.1f} %')
rel = [H_grid[j][i] - r[4] for i, j, _, r in upper]
P(f'horní plocha: H − místní hladina {stats(rel)}')
def far_point(s, d):
    c = S.point_at(s); n = normal_at(s)
    if not S.far(jih.add(c, n, 3)): n = (-n[0], -n[1])
    return jih.add(c, n, d)
y_s = next(S.s[0] + k for k in range(2000) if S.point_at(S.s[0] + k)[1] >= -440)
for reach, s0, s1 in (('západní úsek', y_s, -40.0), ('jižní úsek', 60.0, S.s_end)):
    for d in (70.0, 100.0, 140.0):
        st = [s0 + 20 * k for k in range(int((s1 - s0) / 20) + 1)]
        pp = [far_point(s, d) for s in st]
        v = ev(pp)
        runs = []; cur = []
        for p, r in zip(pp, v):
            ok = abs(r[2] - d) < 1.0 and X0 <= p[0] <= X1 and Y0 <= p[1] <= Y1 and rd_out.distance(Point(p)) >= 50
            if ok: cur.append((p, r))
            elif cur: runs.append(cur); cur = []
        runs.append(cur)
        for nm, i in (('po', 0), ('před', 1)):
            sl = [(a[1][i] - b[1][i]) / (math.dist(a[0], b[0]) * M) * 100 for run in runs for a, b in zip(run, run[1:]) if math.dist(a[0], b[0]) > 5]
            if sl: P(f'{reach}, rovnoběžka d = {d:g} j., {nm}: {len(sl)} úseků, podélný spád po proudu [%] min {min(sl):.2f} / medián {q(sl, .5):.2f} / max {max(sl):.2f}; úseků stoupajících po proudu {sum(x < -1e-6 for x in sl)}, pod 0,4 %: {sum(x < 0.4 for x in sl)}')
    dense = [s0 + 2 * k for k in range(int((s1 - s0) / 2) + 1)]
    v = ev([far_point(s, 100.0) for s in dense])
    h = [r[0] for r, s in zip(v, dense) if abs(r[2] - 100) < 1]
    low = h[0]; rise = 0.0
    for z in h: low = min(low, z); rise = max(rise, z - low)
    P(f'{reach}, d = 100 j., krok 2 j.: největší vzestup po proudu proti dosavadnímu minimu {rise:.4f} kroku')

# ====== 13 low ground by the stables ======
P('\n## 13 Niva JV od stájí (okno x 260..420, y 180..340, krok 1 j.)')
win = [(260.5 + i, 180.5 + j) for j in range(160) for i in range(160)]
v = ev(win)
sel = [(p, r) for p, r in zip(win, v) if not S.far(p) and r[2] >= 14 and 0.6 <= r[0] - r[4] <= 1.5]
cells = unary_union([box(p[0] - 0.5, p[1] - 0.5, p[0] + 0.5, p[1] + 0.5) for p, _ in sel])
parts = sorted(getattr(cells, 'geoms', [cells]), key=lambda g: -g.area)
niva = parts[0]
poly = niva.simplify(1.5)
bx = poly.bounds
P(f'plocha 0,6 ≤ H−L ≤ 1,5 (d ≥ 14 j., hradní strana): {len(parts)} souvislých částí, největší {niva.area * M * M:.0f} m² ({100 * niva.area / cells.area:.1f} % vybraných); obrys (zjednodušený na 1,5 j.) {len(poly.exterior.coords) - 1} vrcholů, podíl plochy z opsaného obdélníku {niva.area / ((bx[2] - bx[0]) * (bx[3] - bx[1])):.2f}, obdélník x {bx[0]:.0f}..{bx[2]:.0f}, y {bx[1]:.0f}..{bx[3]:.0f}')
with open(os.path.join(OUT, 'mereni', 'niva-polygon.csv'), 'w') as f:
    f.write('x;y\n' + ''.join(f'{x:.1f};{y:.1f}\n' for x, y in poly.exterior.coords))
pin = prep(niva)
inside = [(p, r) for p, r in sel if pin.contains(Point(p))]
sn, so = slopes([p for p, _ in inside[::7]])
P(f'v ploše: H {stats([r[0] for _, r in inside])}; H−L {stats([r[0] - r[4] for _, r in inside])}; H0 dříve {stats([r[1] for _, r in inside])}')
P(f'v ploše sklon [%] po {stats(sn, 1)}; před {stats(so, 1)}')
castle = [r for p, r in zip(win, v) if not S.far(p) and r[2] >= 14]
P(f'okno, hradní strana d ≥ 14 j.: {len(castle) * M * M:.0f} m²; H−L < 0,6: {100 * sum(r[0] - r[4] < 0.6 for r in castle) / len(castle):.1f} %, 0,6–1,5: {100 * sum(0.6 <= r[0] - r[4] <= 1.5 for r in castle) / len(castle):.1f} %, > 1,5: {100 * sum(r[0] - r[4] > 1.5 for r in castle) / len(castle):.1f} %; minimum H−L {min(r[0] - r[4] for r in castle):.3f}')
cx, cy = niva.representative_point().coords[0]
s_c = S.nearest((cx, cy))[1]
for s in (s_c - 35, s_c, s_c + 35):
    c = S.point_at(s); n = normal_at(s)
    if S.far(jih.add(c, n, 3)): n = (-n[0], -n[1])
    pp = [jih.add(c, n, float(k)) for k in range(8, 151, 2)]
    v = ev(pp); h = [r[0] for r in v]
    top = h[0]; drop = 0.0
    for z in h: top = max(top, z); drop = max(drop, top - z)
    P(f'profil od řeky k hradu (s = {s:.0f}, d 8..150 j.): H {h[0]:.2f} → {h[-1]:.2f}; největší pokles směrem od řeky (mísa) {drop:.4f}; H−L v d = 20/40/60/80/120: ' + ' / '.join(f'{v[(d - 8) // 2][0] - v[(d - 8) // 2][4]:.2f}' for d in (20, 40, 60, 80, 120)))

# ====== 14 both construction views from the same field ======
P('\n## 14 Výřezy v2 proti poli H (H − Z_REF) – výška přečtená z exportu a přímý výpočet')
rows = []
M1 = 1 / M
lib = kopec.library_line()
def lib_xy(u):
    for a, b in zip(lib, lib[1:]):
        if a[0] - 1e-6 <= u <= b[0] + 1e-6:
            f = (u - a[0]) / (b[0] - a[0]); return (a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f)
for x_, y_ in pts(v2['p-teren']):
    u = x_ - (415.0 + 252.0); u = min(max(u, lib[0][0]), lib[-1][0]); h = (300.0 - y_) * M
    p = lib_xy(round(u, 2)); rows.append(('knihovna', u, p, h))
for i in ('t-teren', 't-teren-v'):
    for x_, y_ in pts(v2[i]):
        xm = (x_ - 545.0) * M; h = (-150.0 - y_) * M
        rows.append(('vez', xm, (TC[0] + kopec.TOWER_RD[0] * xm / M, TC[1] + kopec.TOWER_RD[1] * xm / M), h))
v = ev([r[2] for r in rows])
with open(os.path.join(OUT, 'mereni', 'vyrezy.csv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter=';'); w.writerow(['vyrez', 'stanice (u j. / x m)', 'x', 'y', 'H', 'H0', 'H-Z_REF', 'vyska_z_exportu_m', 'rozdil_m'])
    for (nm, st, p, h), r in zip(rows, v):
        w.writerow([nm, f'{st:.3f}', f'{p[0]:.3f}', f'{p[1]:.3f}', f'{r[0]:.5f}', f'{r[1]:.5f}', f'{r[0] - zref:.5f}', f'{h:.5f}', f'{h - (r[0] - zref):.5f}'])
for nm in ('knihovna', 'vez'):
    part = [(st, p, h, r[0] - zref) for (n_, st, p, h), r in zip(rows, v) if n_ == nm]
    P(f'{nm}: {len(part)} bodů zemní čáry z exportu; max |export − (H−Z_REF)| {max(abs(a[2] - a[3]) for a in part):.4f} m')
    for st, p, h, want in part[::max(1, len(part) // 7)]:
        P(f'   stanice {st:8.2f}  XY {p[0]:8.2f};{p[1]:8.2f}  export {h:+.3f}  H−Z_REF {want:+.3f} m')
ground = pts(v2['p-teren']); gl = LineString(ground)
wall_pts = pts(v2['pohled-hradba-lic-0-0'])
low = [p for p in wall_pts if 300.0 - p[1] < 3.0 / M]        # vertices of the wall outline below +3 m
P(f'knihovní pohled: spodní hrana zdiva leží na zemní čáře (max vzdálenost {max(gl.distance(Point(p)) for p in low) * M:.4f} m, {len(low)} bodů); nejníže H−Z_REF {min(r[0] - zref for (n_, *_), r in zip(rows, v) if n_ == "knihovna"):+.3f} m, dřívější vodorovná pata −2,5 m')
tv = ev([(TC[0] + kopec.TOWER_RD[0] * x / M, TC[1] + kopec.TOWER_RD[1] * x / M) for x in [-13.25 + 0.05 * k for k in range(441)] if abs(x) >= 4.25])
P(f'řez věží: spodní hrana zdiva −1,0 m; nejnižší zemina u zdiva a hradby H−Z_REF {min(r[0] - zref for r in tv):+.3f} m (rezerva {min(r[0] - zref for r in tv) + 1.0:.3f} m)')
for pref in ('rez-vez', 'vyrez-', 't-podlaha', 'pohled-nadezdeni'):
    ks = sorted(k for k in v2 if k.startswith(pref))
    same = [k for k in ks if k in b2 and v2[k]['points'] == b2[k]['points'] and (v2[k]['x'], v2[k]['y']) == (b2[k]['x'], b2[k]['y'])]
    P(f'prvky {pref}*: {len(ks)}, shodné s baseline {len(same)}, nové/změněné {sorted(set(ks) - set(same))}')

open(os.path.join(OUT, 'mereni', 'mereni.txt'), 'w').write('\n'.join(lines) + '\n')
