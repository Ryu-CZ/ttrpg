"""Measurements of task 001 (criteria 2-6, 9, 10). Writes mereni/mereni.txt. Heights in contour steps;
metres vertically only under the working estimate 1 step = 1 m."""
import sys, math, heapq, statistics
sys.dont_write_bytecode = True
from model import *
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
_, Sp, _j = load(os.path.join(PREV, 'maps', 'nastroje'))
t, S, jih = load()
M = 0.12
lines = []
def P(*a): lines.append(' '.join(str(x) for x in a)); print(lines[-1], flush=True)
dist = math.dist
v1, v2, b1, b2 = plan(V1), plan(V2), plan(B1), plan(B2)
def lerp(a, b, u): return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
def sample(poly, step):
    out = []
    for a, b in zip(poly, poly[1:]):
        n = max(1, math.ceil(dist(a, b) / step))
        out += [lerp(a, b, k / n) for k in range(n)]
    return out + [poly[-1]]

P('## 2 Společná osa řeky')
old = [(float(x), float(y)) for x, y in t['RIVER']]
j = len(S.west) - 1
P(f'západní body do J0: {len(S.west)}; shodné s trasováním dosavadního režimu: {S.west == old[:j+1]}; poslední bod {S.west[-1]}')
P(f'zrušené pokračování na západ: {old[j+1:]}')
axis = S.axis
P(f'finální osa: {len(axis)} bodů, z toho jižních za J0: {len(S.south)-1}; konec {axis[-1]}')
P(f'B k ose: {LineString(axis).distance(Point(jih.B)):.6f} j.')
ctrl = LineString(jih.CTRL_BEFORE + jih.CTRL_AFTER)
P(f'největší odchylka zaoblené osy od lomené řídicí: {max(ctrl.distance(Point(p)) for p in sample(S.south, 1)):.2f} j.')
draw_n = LineString(axis).difference(Polygon(jih.DECK))
for name, pl in (('v1', v1), ('v2', v2)):
    rv = [pts(pl[k]) for k in sorted(pl) if k.startswith('e-reka-') and not k.endswith('-t')]
    want = LineString([q for q in axis if q[1] >= -400]).difference(Polygon(jih.DECK))
    got = unary_union([LineString(r) for r in rv])
    P(f'{name}: kreslené úseky řeky {len(rv)}, Hausdorff proti společné ose (s přerušením pod mostem) {got.hausdorff_distance(want):.4f} j.; B kresba->osa {max(LineString(axis).distance(Point(q)) for r in rv for q in r):.4f} j.')
P(f"v1 a v2 mají shodnou kresbu řeky: {all(v1[k]['points']==v2[k]['points'] and v1[k]['x']==v2[k]['x'] and v1[k]['y']==v2[k]['y'] for k in v1 if k.startswith('e-reka-') and not k.endswith('-t'))}")
oldline = LineString(pts(b1['e-potok-0']))
newl = LineString([q for q in S.west if q[1] >= -400])
seg = lambda g: g.intersection(box(-240, -399, 100, 150))
devs = [oldline.distance(Point(q)) for q in sample(list(seg(newl).coords), 0.5)]
devs2 = [newl.distance(Point(q)) for q in sample(list(seg(oldline).coords), 0.5)]
P(f'západní čára proti starému grafickému vyhlazení (y -399..150): max {max(devs+devs2):.2f} j. = {max(devs+devs2)*M:.2f} m, medián {statistics.median(devs):.2f} j.')

P('\n## 3 Hladina a dno')
P(f'délka jižní osy J0-J8: {S.s_end:.2f} j. = {S.s_end*M:.2f} m; J0-B: {S.sB:.2f} j. = {S.sB*M:.2f} m')
for n, s in (('J0', 0), ('B', S.sB), ('J8', S.s_end)): P(f'  {n}: referenční hladina {S.level(s):.4f}, model dna na ose {S.H(S.point_at(s)):.4f}')
def profile(s0, s1, step):
    n = math.ceil((s1 - s0) / step)
    return [(s0 + (s1 - s0) * k / n, S.H(S.point_at(s0 + (s1 - s0) * k / n))) for k in range(n + 1)]
south = profile(0, S.s_end, 0.5)
ref = [S.level(s) for s, _ in south]
P(f'jih (krok 0,5 j.): největší vzestup referenční hladiny po proudu {max(b-a for a,b in zip(ref,ref[1:])):.2e}')
P(f'jih: největší vzestup modelového dna po proudu {max(b[1]-a[1] for a,b in zip(south,south[1:])):.2e}; dno nad referenční hladinou nejvýše {max(h-S.level(s) for s,h in south):.2e}')
def bed_report(label, s0, s1, step=0.1):
    sv = sorted({s0 + (s1 - s0) * k / math.ceil((s1 - s0) / step) for k in range(math.ceil((s1 - s0) / step) + 1)}
                | {v for v in S.s[:len(S.axis)] if s0 <= v <= s1})
    pr = [(v, S.H(S.point_at(v))) for v in sv]
    low, dam = pr[0][1], 0.0
    for _, h in pr: low = min(low, h); dam = max(dam, h - low)
    P(f'{label}: {len(pr)} vzorků (krok {step} j. + všechny vrcholy), dno {min(h for _,h in pr):.4f} .. {max(h for _,h in pr):.4f}; '
      f'největší vzestup po proudu {max(b[1]-a[1] for a,b in zip(pr,pr[1:])):.2e}; největší protispádová hrázka {dam:.2e}; dno - referenční hladina nejvýše {max(h-S.level(v) for v,h in pr):.4f}')
bed_report(f'celá osa od severního konce modelu (y={S.axis[0][1]:.0f}) po J8', S.s[0], S.s_end)
bed_report('z toho západ, od severního konce po J0', S.s[0], 0.0)
bed_report('z toho západ v kresleném rozsahu (y>=-400) po J0', S.s[next(i for i,q in enumerate(S.ext) if q[1] >= -400)], 0.0)

P('\n## 3b Spojitost na ose (sken celé osy)')
EPS = 1e-5
def scan(H, step=0.1):
    """difference between the value on the axis and 1e-5 units to either side (vertices: 16 directions)"""
    res, n = [], 0
    for k, (a, b) in enumerate(zip(S.axis, S.axis[1:])):
        d_ = jih.unit(a, b); nn = (-d_[1], d_[0]); m = max(1, math.ceil(dist(a, b) / step))
        for i in range(m):
            c = lerp(a, b, i / m)
            if i == 0:
                around = [(c[0] + EPS * math.cos(j * math.pi / 8), c[1] + EPS * math.sin(j * math.pi / 8)) for j in range(16)]
            else:
                around = [jih.add(c, nn, EPS), jih.add(c, nn, -EPS)]
            h0 = H(c); hs = [H(q) for q in around]; n += 1
            res.append((max(max(hs + [h0]) - min(hs + [h0]), 0), c))
    return n, res
for label, (SS, H) in (('před opravou', (Sp, Sp.H)), ('po opravě', (S, S.H))):
    n, res = scan(H)
    bad = [r for r in res if r[0] > 0.01]
    w = max(res)
    P(f'{label}: {n} míst na ose (krok 0,1 j., vrcholy v 16 směrech), posun {EPS:g} j.; největší rozdíl {w[0]:.2e} kroku u {w[1][0]:.3f};{w[1][1]:.3f}; míst s rozdílem > 0,01: {len(bad)}')
for q in ((-128.0, -178.0), (-70.5, -316.0), (-20.0, -449.0)):
    P(f'  bod z review {q}: před H={Sp.H(q):.6f}, x-1e-5 {Sp.H((q[0]-EPS,q[1])):.6f}, x+1e-5 {Sp.H((q[0]+EPS,q[1])):.6f} | po H={S.H(q):.6f}, x-1e-5 {S.H((q[0]-EPS,q[1])):.6f}, x+1e-5 {S.H((q[0]+EPS,q[1])):.6f}')
P(f'  J0: H={S.H(jih.J0):.6f}, v kruhu 1e-5 j. {min(S.H((jih.J0[0]+EPS*math.cos(j*math.pi/32), jih.J0[1]+EPS*math.sin(j*math.pi/32))) for j in range(64)):.6f} .. {max(S.H((jih.J0[0]+EPS*math.cos(j*math.pi/32), jih.J0[1]+EPS*math.sin(j*math.pi/32))) for j in range(64)):.6f}')

P('\n## 3c Koryto a rozsah opravy 1')
def cross(s0, s1, reach=45.0):
    """lowest surface minus bed in normal cross sections (points whose nearest axis point is the section)"""
    worst = (1e9, None)
    v = s0
    while v <= s1:
        c = S.point_at(v); tg = jih.unit(S.point_at(v - 0.7), S.point_at(v + 0.7)); nn = (-tg[1], tg[0])
        for sg in (1, -1):
            for k in range(1, int(reach / 0.25) + 1):
                q = jih.add(c, nn, sg * k * 0.25)
                dd, ss, _ = S.nearest(q)
                if dd < k * 0.25 - 0.05: break
                diff = S.H(q) - S.bed(ss)
                if diff < worst[0]: worst = (diff, (round(q[0], 2), round(q[1], 2), round(dd, 2)))
        v += 1.0
    return worst
w = cross(S.s[0] + 0.7, 0.0)
P(f'západ, příčné řezy po 1 j. do 45 j. od osy: nejnižší povrch - dno {w[0]:.2e} (u x;y;d = {w[1]}); záporná hodnota = prohlubeň pod dnem vedle koryta')
Xs = range(-230, 62, 1); Ys = range(-460, 211, 1)
ch = {'castle': [], 'far': []}
for y in Ys:
    for x in Xs:
        q = (float(x), float(y))
        dd, ss, _ = S.nearest(q)
        if ss >= 0 or dd >= 60: continue
        diff = S.H(q) - Sp.H(q)
        if abs(diff) > 1e-9: ch['far' if S.far(q) else 'castle'].append((dd, x, y, diff))
for side, lab in (('castle', 'hradní strana'), ('far', 'protější strana')):
    c = ch[side]; wide = [v for v in c if v[0] >= jih.CH_W]
    P(f'{lab}, západ (s<0), mřížka po 1 j., proti stavu před opravou: změněno {len(c)} bodů, d nejvýše {max(v[0] for v in c):.2f} j., rozdíl {min(v[3] for v in c):.3f} .. {max(v[3] for v in c):.3f}')
    for lo, hi in ((-460, -430), (-430, 211)):
        z = [v for v in wide if lo <= v[2] < hi]
        P(f'   za šířkou koryta (d >= {jih.CH_W:.0f} j.), y {lo}..{hi - 1}: {len(z)} bodů' + (f', d nejvýše {max(v[0] for v in z):.2f}, rozdíl {min(v[3] for v in z):.3f} .. {max(v[3] for v in z):.3f}' if z else ''))
same = lambda pred: max((abs(S.H(q) - Sp.H(q)) for q in ((float(x), float(y)) for y in range(-460, 501, 4) for x in range(-230, 431, 4)) if pred(q, *S.nearest(q)[:2])), default=0)
P(f'proti stavu před opravou (mřížka po 4 j.): horní terasa (protější, d >= 45) max rozdíl {same(lambda q,d,s: S.far(q) and d >= jih.D_BANK):.1e}; jižní řeka (s >= {jih.CH_JOIN:.0f}) obě strany {same(lambda q,d,s: s >= jih.CH_JOIN):.1e}; hradní strana d >= {jih.CH_FILL[1]:.0f} {same(lambda q,d,s: not S.far(q) and d >= jih.CH_FILL[1]):.1e}')
row = [(x / 10, S.H((x / 10, -140.0)) - Sp.H((x / 10, -140.0)), S.nearest((x / 10, -140.0))[0]) for x in range(-2300, 601)]
P(f'profil y=-140 proti stavu před opravou: změna jen pro d < {max((v[2] for v in row if abs(v[1]) > 1e-9), default=0):.2f} j. (x {min(v[0] for v in row if abs(v[1])>1e-9):.1f} .. {max(v[0] for v in row if abs(v[1])>1e-9):.1f}), největší {max(abs(v[1]) for v in row):.3f} kroku; mimo koryto max {max(abs(v[1]) for v in row if v[2] >= jih.CH_W):.1e}')
P(f'H pod středem mostu: {S.H(jih.B):.4f}; mostovka 0.00; pod mostem max H na ose mostu v pásu |d|<=15 j.: {max(S.H(lerp(jih.AN, jih.AV, k/1000)) for k in range(1001) if abs(k/1000-0.5)*jih.DECK_LEN<=15):.3f}')

P('\n## 4 Most (z exportu)')
for name, pl in (('v1', v1), ('v2', v2)):
    l, r = pts(pl['e0-most-hrana-l']), pts(pl['e0-most-hrana-p'])
    c = tuple(sum(q[i] for q in l + r) / 4 for i in (0, 1))
    a0, a1 = lerp(l[0], r[0], .5), lerp(l[1], r[1], .5)
    d_ = jih.unit(a0, a1); tg = jih.unit(S.point_at(S.sB - 5), S.point_at(S.sB + 5))
    ang = math.degrees(math.acos(abs(d_[0]*tg[0] + d_[1]*tg[1])))
    n_ = (-d_[1], d_[0])
    wid = abs((r[0][0]-l[0][0])*n_[0] + (r[0][1]-l[0][1])*n_[1])
    P(f'{name}: střed {c[0]:.4f};{c[1]:.4f} (odch. {dist(c, jih.B):.4f} j.), konce Aₙ {a0[0]:.4f};{a0[1]:.4f} (odch. {dist(a0,(146.11913,263.54152)):.4f}), Av {a1[0]:.4f};{a1[1]:.4f} (odch. {dist(a1,(116.77851,376.45848)):.4f}), délka {dist(a0,a1)*M:.4f} m, šířka {wid*M:.4f} m, úhel k řece {ang:.4f}°')
    road = pts(pl['e-cesta-vnejsi'])
    P(f'{name}: osa cesty od osy mostu max {max(LineString([a0,a1]).distance(Point(q)) for q in road[1:4]):.4f} j.; zlom G-Aₙ/most {math.degrees(math.acos(min(1,sum(x*y for x,y in zip(jih.unit(road[0],road[1]),jih.unit(road[1],road[3])))))):.3f}°, most/za Av {math.degrees(math.acos(min(1,sum(x*y for x,y in zip(jih.unit(road[1],road[3]),jih.unit(road[3],road[4])))))):.3f}°')
P(f'mostovka - referenční hladina u B: {0-S.level(S.sB):.4f} kroku (≈ m jen při pracovním převodu)')
P(f'terén u opěr: Aₙ {S.H(jih.AN):.6f}, Av {S.H(jih.AV):.6f}')

P('\n## 5 Vnější cesta (osa z exportu v1)')
road = pts(v1['e-cesta-vnejsi'])
G, An, Bp, Av, end = road
def surf(a):
    """road surface height at distance a from G: deck between the abutments, terrain elsewhere"""
    acc = 0
    for p, q in zip(road, road[1:]):
        L = dist(p, q)
        if a <= acc + L or q == road[-1]:
            pt = lerp(p, q, min(1, (a - acc) / L)); break
        acc += L
    on = dist(G, An) - 1e-9 <= a <= dist(G, An) + dist(An, Av) + 1e-9
    return (0.0 if on else S.H(pt)), pt, on
total = sum(dist(a, b) for a, b in zip(road, road[1:]))
L1 = dist(G, An)
step = 1.0
sa = sorted(set([min(total, k * step) for k in range(int(total / step) + 2)] + [0, L1, L1 + dist(An, Bp), L1 + dist(An, Av), total]))
prof = [(a,) + surf(a) for a in sa]
h0, h1 = surf(0)[0], S.H(An)
P(f'G-Aₙ: délka {L1:.2f} j. = {L1*M:.3f} m; výška u G {h0:.4f} (dosavadní H(G) {t["H"](G):.4f}), u Aₙ {h1:.4f}; rozdíl {h0-h1:.4f}; průměrný sklon {(h0-h1)/(L1*M)*100:.2f} %')
def slopes(win):
    out = []
    for k in range(int((total - win) / 0.25) + 1):
        a = k * 0.25
        out.append(((surf(a + win)[0] - surf(a)[0]) / (win * M) * 100, a))
    return out
for win in (1.0, 0.5 / M):
    sl = [s for s in slopes(win) if s[1] + win <= L1 + 1e-9]
    mx = min(sl)
    P(f'  největší místní sklon G-Aₙ na úseku {win*M:.2f} m (posun 0,03 m): {-mx[0]:.2f} % mezi {mx[1]*M:.2f} a {(mx[1]+win)*M:.2f} m od G (bod {surf(mx[1])[1][0]:.1f};{surf(mx[1])[1][1]:.1f})')
fine = [surf(min(total, k * 0.1))[0] for k in range(int(total / 0.1) + 2)]
P(f'celá cesta G-(98;448), krok 0,012 m: největší výstup od brány mezi sousedními vzorky {max(b-a for a,b in zip(fine,fine[1:])):.2e} kroku; největší výškový rozdíl sousedů {max(abs(b-a) for a,b in zip(fine,fine[1:])):.4f}')
for n, a in (('G', 0), ('Aₙ', L1), ('B', L1 + dist(An, Bp)), ('Av', L1 + dist(An, Av)), ('konec', total)):
    e = 1e-4
    vals = [surf(max(0, min(total, a + d)))[0] for d in (-e, 0, e)]
    P(f'  spoj {n}: a={a*M:.3f} m, výšky těsně před/v/za {vals[0]:.6f} / {vals[1]:.6f} / {vals[2]:.6f}')
inner = [S.H((G[0] + (198.15-G[0])*k/50, G[1] + (57.9-G[1])*k/50)) for k in range(51)]
P(f'  za G směrem do hradu (vnitřní cesta k bráně): výšky {inner[0]:.4f} -> {inner[-1]:.4f}, shodné s baseline: {max(abs(h - t["H"]((G[0] + (198.15-G[0])*k/50, G[1] + (57.9-G[1])*k/50))) for k,h in enumerate(inner)):.1e}')
aft = L1 + dist(An, Av)
P(f'za Av: délka {(total-aft)*M:.2f} m, výška {surf(aft+1e-6)[0]:.4f} -> {surf(total)[0]:.4f}, sklon {(surf(aft+1e-6)[0]-surf(total)[0])/((total-aft)*M)*100:.2f} %')
P('profil po 0,48 m (vzdálenost od G [m], výška, povrch):')
for a, h, pt, on in prof[::4] + [prof[-1]]: P(f'  {a*M:6.2f}  {h:8.3f}  {"mostovka" if on else "terén"}')

P('\n## 6 Terén: vymezení, terasa, ochrana, prohlubně, švy')
X0, X1, Y0, Y1, D = -230, 430, -460, 500, 2
nx, ny = (X1 - X0) // D + 1, (Y1 - Y0) // D + 1
XY = lambda i, j: (X0 + i * D, Y0 + j * D)
new = [[S.H(XY(i, j)) for i in range(nx)] for j in range(ny)]
old = [[t['H'](XY(i, j)) for i in range(nx)] for j in range(ny)]
info = [[(S.nearest(XY(i, j))[:2], S.far(XY(i, j)), S.allowed(XY(i, j))) for i in range(nx)] for j in range(ny)]
area = (D * M) ** 2
out_diff = max((abs(new[j][i] - old[j][i]) for j in range(ny) for i in range(nx) if not info[j][i][2]), default=0)
P(f'mimo povolenou oblast (South.allowed): max |nové - dosavadní| = {out_diff:.1e}')
for label, sel in (('povolená hradní strana', lambda j, i: info[j][i][2] and not info[j][i][1]), ('protější strana', lambda j, i: info[j][i][1])):
    c = [(i, j) for j in range(ny) for i in range(nx) if sel(j, i) and abs(new[j][i] - old[j][i]) > 1e-6]
    ys = [XY(*q)[1] for q in c]; xs = [XY(*q)[0] for q in c]
    df = [new[j][i] - old[j][i] for i, j in c]
    P(f'{label}: změněno {len(c)*area:.0f} m², x {min(xs)}..{max(xs)}, y {min(ys)}..{max(ys)}, rozdíl {min(df):.2f} .. {max(df):.2f}')
c = [(i, j) for j in range(ny) for i in range(nx) if not info[j][i][1] and abs(new[j][i] - old[j][i]) > 0.5]
P(f'hradní strana se změnou > 0,5 kroku: {len(c)*area:.0f} m²; zvýšeno > 0,5: {sum(1 for i,j in c if new[j][i]>old[j][i])*area:.0f} m², sníženo > 0,5: {sum(1 for i,j in c if new[j][i]<old[j][i])*area:.0f} m²; nejmenší vzdálenost od hradních polygonů {min(S.castle_dist(XY(*q)) for q in c)*M:.2f} m')
# protected areas
prot = unary_union([Polygon(t['CORE']), Polygon(t['BAILEY']), Polygon(t['GARDEN']), Point(t['TOWER_C']).buffer(t['TOWER_R'])]).buffer(15)
road_in = LineString(pts(v1['e-cesta'])).buffer(15)
from shapely.prepared import prep
for label, geom in (('areál (jádro, předhradí, zahrada, věž + 15 j.)', prot), ('vnitřní cesta ± 15 j. (včetně obou bran a G)', road_in)):
    g = prep(geom); x0, y0, x1, y1 = geom.bounds
    q = [(x, y) for x in range(int(x0), int(x1) + 1) for y in range(int(y0), int(y1) + 1) if g.contains(Point(x, y)) and not (label.startswith('vnit') and y > 75)]
    P(f'{label}: {len(q)} vzorků po 1 j., max rozdíl {max(abs(S.H(p)-t["H"](p)) for p in q):.1e}')
WELL = (87.0 - 1 / M, -163.0 + 1 / M)
P(f'studna {WELL[0]:.2f};{WELL[1]:.2f}: H {S.H(WELL):.4f} / dosavadní {t["H"](WELL):.4f}')
row = [(x / 10, S.H((x / 10, -140.0)), t['H']((x / 10, -140.0)), S.far((x / 10, -140.0)), S.nearest((x / 10, -140.0))[0]) for x in range(-2300, 601)]
P(f'západní profil y=-140 proti dosavadnímu H(): hradní strana mimo koryto (d >= {jih.CH_W:.0f} j.) max rozdíl {max(abs(a-b) for x,a,b,f,d in row if not f and d >= jih.CH_W):.1e}; v korytě (d < {jih.CH_W:.0f} j., hradní strana) max {max(abs(a-b) for x,a,b,f,d in row if not f and d < jih.CH_W):.3f}; protější strana max {max(abs(a-b) for x,a,b,f,d in row if f):.2f} (povolená změna)')
# terrace
def grad(p, e=1.0):
    gx = (S.H((p[0] + e, p[1])) - S.H((p[0] - e, p[1]))) / (2 * e)
    gy = (S.H((p[0], p[1] + e)) - S.H((p[0], p[1] - e))) / (2 * e)
    return math.hypot(gx, gy) / M * 100
ok = {(i, j) for j in range(ny) for i in range(nx) if info[j][i][1] and info[j][i][0][0] >= jih.D_BANK + 1}
start = (round((jih.AV[0] - X0) / D), round((jih.AV[1] - Y0) / D) + 1)
seen, st = {start}, [start]
while st:
    i, j = st.pop()
    for q in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
        if q in ok and q not in seen: seen.add(q); st.append(q)
def stats(cells, label):
    sl = [grad(XY(*q)) for q in cells]
    P(f'{label}: {len(cells)} vzorků po {D} j. ({D*M:.2f} m), {len(cells)*area:.0f} m²; sklon min {min(sl):.2f} / medián {statistics.median(sl):.2f} / max {max(sl):.2f} % (centrální diference ±1 j.)')
    return sl
stats(seen, f'souvislá horní terasa (protější strana, d >= {jih.D_BANK+1:.0f} j., celá mřížka)')
in_clip = lambda x, y: ((x - 110) / 330) ** 2 + ((y + 60) / 400) ** 2 <= 1 or S.clip_extra(x, y)
vis = [q for q in seen if in_clip(*XY(*q))]
stats(vis, 'z toho uvnitř ořezu vrstevnic')
P(f'výšky terasy: {min(new[j][i] for i,j in seen):.3f} .. {max(new[j][i] for i,j in seen):.3f}; u Av {S.H(jih.AV):.4f}; jižně od B (y>=380) uvnitř ořezu {min(new[j][i] for i,j in vis if XY(i,j)[1]>=380):.3f} .. {max(new[j][i] for i,j in vis if XY(i,j)[1]>=380):.3f}')
P(f'terasa nad referenční hladinou: {min(new[j][i]-S.level(info[j][i][0][1]) for i,j in seen):.2f} .. {max(new[j][i]-S.level(info[j][i][0][1]) for i,j in seen):.2f} kroku')
bank = [(i, j) for j in range(ny) for i in range(nx) if info[j][i][1] and 1.5 <= info[j][i][0][0] < jih.D_BANK - 1]
stats(bank, f'přechodový břeh (protější strana, d {1.5}..{jih.D_BANK-1:.0f} j.)')
sw = [(i, j) for i, j in bank if info[j][i][0][1] > 30]
stats(sw, 'z toho jižní úsek (s > 30 j.)')
bs = []
for k in range(30, int(S.s_end) - 1, 2):
    c = S.point_at(k); tg = jih.unit(S.point_at(k - 1), S.point_at(k + 1)); n = (-tg[1], tg[0])
    if S.far(jih.add(c, n, 3)): n = (-n[0], -n[1])
    hs = [S.H(jih.add(c, n, i * 0.1)) for i in range(121)]
    bs.append(max(b - a for a, b in zip(hs, hs[1:])) / 0.1 / M * 100)
P(f'hradní břeh u jižní osy (d 0..12 j., krok 0,1 j., s po 2 j.): největší sklon {max(bs):.0f} %, medián maxim {statistics.median(bs):.0f} %')
# dry land below water
def below(H, cond):
    return [(i, j) for j in range(ny) for i in range(nx) if cond(i, j) and info[j][i][0][0] > 3 and H[j][i] < S.level(info[j][i][0][1]) - 0.05]
for lab, cond in (('jižně y>=220, celá šířka', lambda i, j: XY(i, j)[1] >= 220),
                  ('jižní řeka (s>0), do 100 j. od osy', lambda i, j: info[j][i][0][1] > 30 and info[j][i][0][0] <= 100 and S.castle_dist(XY(i, j)) > 0),
                  ('východ, hradní strana, y -460..219, x>=150', lambda i, j: XY(i, j)[1] < 220 and XY(i, j)[0] >= 150 and not info[j][i][1])):
    P(f'suchá zem pod referenční hladinou ({lab}): dosavadní {len(below(old,cond))*area:.0f} m² -> nová {len(below(new,cond))*area:.0f} m²')
def depressions(H):
    """priority flood: outlets = grid border and cells on the river axis"""
    fill = [[None] * nx for _ in range(ny)]; q = []
    for j in range(ny):
        for i in range(nx):
            if i in (0, nx-1) or j in (0, ny-1) or info[j][i][0][0] <= 2: fill[j][i] = H[j][i]; heapq.heappush(q, (H[j][i], i, j))
    while q:
        h, i, j = heapq.heappop(q)
        for a, b in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
            if 0 <= a < nx and 0 <= b < ny and fill[b][a] is None:
                fill[b][a] = max(h, H[b][a]); heapq.heappush(q, (fill[b][a], a, b))
    return fill
for lab, H in (('dosavadní', old), ('nové', new)):
    f = depressions(H)
    c = [(i, j) for j in range(ny) for i in range(nx) if XY(i, j)[1] >= 150 and f[j][i] - H[j][i] > 0.1]
    worst = max((f[j][i] - H[j][i] for i, j in c), default=0)
    wl = [(i,j) for i,j in c if H[j][i] < S.level(info[j][i][0][1])]
    P(f'uzavřené prohlubně y>=150 (hloubka > 0,1 kroku), {lab} model: {len(c)*area:.1f} m², nejhlubší {worst:.2f}, z toho pod referenční hladinou {len(wl)*area:.1f} m²')
    if lab == 'nové' and c: P('   místa:', sorted({(XY(i,j)[0]//20*20, XY(i,j)[1]//20*20) for i,j in c})[:30])
# seams
jumps = []
for j in range(ny):
    for i in range(nx):
        for a, b in ((i+1, j), (i, j+1)):
            if a < nx and b < ny and (info[j][i][2] or info[b][a][2]) and abs(new[j][i] - new[b][a]) > 0.25:
                p, q = XY(i, j), XY(a, b); hp, hq = new[j][i], new[b][a]
                for _ in range(14):
                    m = lerp(p, q, .5); hm = S.H(m)
                    if abs(hm - hp) > abs(hq - hm): q, hq = m, hm
                    else: p, hp = m, hm
                if abs(hq - hp) > 0.02:
                    base = max(abs(t['H'](q) - t['H'](p)), abs(t['H'](q, False) - t['H'](p, False)))
                    jumps.append((abs(hq - hp), p, S.far(p), S.far(q), S.nearest(p)[:2], base))
fresh = [v for v in jumps if v[5] < 0.02]
old_j = [v for v in jumps if v[5] >= 0.02]
if old_j:
    P(f'skoky dosavadního modelu: x {min(v[1][0] for v in old_j):.0f}..{max(v[1][0] for v in old_j):.0f}, y {min(v[1][1] for v in old_j):.0f}..{max(v[1][1] for v in old_j):.0f}, vzdálenost od osy řeky nejméně {min(v[4][0] for v in old_j):.1f} j.')
P(f'skoky (rozdíl > 0,02 kroku na délce < 0,001 j.) v povolené oblasti: {len(jumps)}; z toho na místě, kde skok má i dosavadní model: {len(jumps)-len(fresh)} (největší {max((v[0] for v in jumps if v[5]>=0.02), default=0):.3f}); nově vytvořené: {len(fresh)}')
for v, p, fa, fb, ns, base in sorted(fresh, reverse=True)[:12]:
    around = [S.H((p[0] + 1e-4 * math.cos(k * math.pi / 8), p[1] + 1e-4 * math.sin(k * math.pi / 8))) for k in range(16)]
    P(f'   nový {v:.3f} u {p[0]:.4f};{p[1]:.4f} d={ns[0]:.6f} s={ns[1]:.1f}; H přesně v bodě {S.H(p):.4f} (dosavadní {t["H"](p):.4f}), v okolí 1e-4 j. rozptyl {max(around)-min(around):.4f}')
for off in (0.5, 3, 10, 25, 45):
    d_ = jih.unit(S.point_at(-3), S.point_at(3)); n_ = (-d_[1], d_[0])
    vals = []
    for sg in (1, -1):
        a = [S.H(jih.add(S.point_at(s), n_, sg * off)) for s in (-8, -2, -0.2, 0.2, 2, 8)]
        vals.append(' '.join(f'{v:.3f}' for v in a))
    P(f'spojitost u J0, odsazení {off} j. (s = -8,-2,-0.2,0.2,2,8): strana A {vals[0]} | strana B {vals[1]}')
open(os.path.join(OUT, 'mereni', 'mereni.txt'), 'w').write('\n'.join(lines) + '\n')
