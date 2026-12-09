"""Hrubá 3D zkouška podle plánku v4: nový terén, cesta a most okolo hradu z kroku 013.
Použití: python teren3d.py scena.json plan.json vystup.json"""
import json, sys
import numpy as np, shapely
from shapely.geometry import Polygon, MultiPoint, LineString
from shapely.ops import unary_union

S = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2])); M = S['meshes']
way = np.array(P['way']); width = np.array(P['width']); iB = P['i']
river = np.array(P['river']); arm = np.array(P['arm'])
c0 = np.array([-8., -28.]); v = river - c0; v /= np.linalg.norm(v, axis=1)[:, None]
bell = np.where((river[:, 1] > -45) & (river[:, 1] < -14) & (river[:, 0] < 0), np.sin(np.pi * np.clip((river[:, 1] + 45) / 31, 0, 1)), 0)
river = river + v * (2.2 * bell)[:, None]
west = lambda pts: 3.5 * np.clip((pts[:, 1] + 38) / 16, 0, 1) * (pts[:, 0] < 0)
river[:, 0] -= west(river); arm[:, 0] -= .8 * west(arm)
WL = -19.0   # hladina vůči nádvoří
H = .4; X = np.arange(-70, 60.01, H); Y = np.arange(-80, 75.01, H)
GX, GY = np.meshgrid(X, Y, indexing='ij'); XY = np.c_[GX.ravel(), GY.ravel()]; pts = shapely.points(XY)
SH = GX.shape
dist = lambda g: shapely.distance(pts, g).reshape(SH)

CORE = {'Hradby', 'Hlavní věž', 'Studna', 'Knihovna', 'Schodišťová věžička', 'Severozápadní křídlo', 'Rychta', 'Východní křídlo', 'Věž T1'}
WARD = {'Vnější brána', 'Stáje', 'Čítárna'}
LOW = ('Opěrná zeď předhradí', 'Nízká zeď')
polys, wpts = [], []
for g, n, k, vs, fs in M:
    if g in CORE and not n.startswith(LOW):
        for f in fs:
            p = Polygon([vs[a][:2] for a in f])
            if p.is_valid and p.area > 1e-4: polys.append(p)
    if g in WARD or n.startswith('Opěrná zeď předhradí'): wpts += [v[:2] for v in vs]
u = unary_union(polys).buffer(.6).buffer(-.6)
core = unary_union([Polygon(p.exterior) for p in getattr(u, 'geoms', [u])])
ward = MultiPoint(wpts + [(18, 33), (16, 0), tuple(P['G'])]).convex_hull.difference(core)

# původní výška terénu pod jádrem
ter = next(m for m in M if m[1].startswith('Skalní ostroh'))
T = np.array(ter[3])
cell = lambda q: tuple(np.clip(np.rint((q - T[:, :2].min(0)) / .24).astype(int), 0, 2000).T)
I = cell(T[:, :2]); O = np.full((max(I[0]) + 1, max(I[1]) + 1), -30.)
np.maximum.at(O, I, T[:, 2])
old = O[tuple(np.clip(a, 0, s - 1) for a, s in zip(cell(XY), O.shape))].reshape(SH)

Z = np.full(SH, -12.); fix = np.zeros(SH, bool)
def pin(mask, z):
    Z[mask] = np.broadcast_to(z, SH)[mask]; fix[mask] = True

# okraje a protější břeh
rl = np.vstack([[river[0, 0], 90], river, [75, -63]])
far = shapely.contains_xy(Polygon(np.vstack([rl, [[75, -95], [-90, -95], [-90, 90]]])), XY).reshape(SH)
dr = dist(LineString(rl))
pin(far, np.minimum(WL + .6 + .32 * np.maximum(dr - 2, 0), -9 - 2 * np.sin(GX / 11) * np.cos(GY / 13) + 1.2 * np.sin(GX / 4.5 + GY / 7)))
pin((GX >= 59.5) & ~far, np.clip(WL + 1 + (GY + 60) * .11, WL + 1, -11))
pin((GY >= 74.5) & ~far, -17)
# břeh na straně hradu
pin(~far & (dr < 2.6) & (dr > 1.6), WL + .7)

# cesta: výška podle délky, brána -6, most -13,7
s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(way, axis=0), axis=1))]
zway = -6 - 7.7 * np.clip(s / s[iB], 0, 1)
d2 = np.full(len(XY), 1e9); near = np.zeros(len(XY), int)
for c in range(0, len(way), 50):
    q = ((XY[:, None, :] - way[None, c:c + 50]) ** 2).sum(2)
    j = q.argmin(1); v = q[np.arange(len(XY)), j]; b = v < d2
    d2[b] = v[b]; near[b] = j[b] + c
dw = np.sqrt(d2).reshape(SH); near = near.reshape(SH)
zr = zway[near]; half = width[near] / 2

# stěna nad horním ramenem: pata věže -3
gate_s = s < s[iB] * .5
up = LineString(way[(np.arange(len(way)) < np.searchsorted(s, 52)) & (way[:, 1] < -13)])
tower = (3.6, -4.4)
rt = np.hypot(GX - tower[0], GY - tower[1])
pin((rt < 11) & (GY < -4), -3)
# jádro a předhradí
inside = shapely.contains_xy(core.buffer(.4), XY).reshape(SH)
pin(inside, old)
wd = shapely.contains_xy(ward, XY).reshape(SH)
pin(wd & ~inside, -6 + 5 * np.clip((GY + 10) / 42, 0, 1))
# sráz vně obratu a dolního ramene: 2 až 3,5 m za krajem už nízko
turn_c = np.array([-11., -25.])
low_part = (near < iB) & (s[near] > 38) & (np.hypot(GX - turn_c[0], GY - turn_c[1]) > 7.5) & ((GX < -11) | (GY < -43))
pin(low_part & (dw - half > 4.6) & (dw - half < 5.6) & ~far, np.minimum(zr - 4.5, WL + 2.5))
# cesta samotná (do mostu a za mostem)
road = (dw < half + .7) & (near <= iB) & ~inside
pin(road, zr)
south = LineString([(1, -51.5), (1, -57), (-6, -63), (-20, -67), (-70, -70)])
pin((dist(south) < 2.6) & far, -13.7)
# skalní stupeň mezi rameny cesty (č. 3)
step = LineString([(-10.5, -25.3), (-6, -25.8), (-1, -26.8), (3, -28.5)])
ds = dist(step); above = shapely.contains_xy(Polygon([(-10.5, -25.3), (-6, -25.8), (-1, -26.8), (3, -28.5), (3, -15), (-10.5, -15)]), XY).reshape(SH)
pin(above & (ds < .9) & ~road, -10.0)
pin(~above & (ds > .5) & (ds < 1.5) & (GX > -11) & (GX < 3) & ~road, -12.6)
# staré koryto na východě (náčrt uživatele nacrt-v3-2d-stare-koryto.png), suché dno v polovině mezi hladinou a mostem
OLDZ = (WL - 13.7) / 2 - np.clip((40 - GY) / 90, 0, 1)   # k jihu o metr níž
# souřadnice odečtené z náčrtu nacrt-v4 (14 px = 1 m); na jihu posun o 8 m, řeka v 3D leží jižněji než v podkladu náčrtu
def px(pts):
    q = np.array(pts, float)
    out = np.c_[3.6 + (q[:, 0] - 575) / 14, -4.4 - (q[:, 1] - 585) / 14]
    out[:, 1] -= 8 * np.clip((q[:, 1] - 800) / 180, 0, 1) * np.clip((1150 - q[:, 0]) / 200, 0, 1)
    return out
inner = px([(760, -540), (880, -250), (1005, 25), (1040, 85), (1068, 135), (1100, 195), (1142, 255), (1175, 345), (1183, 460), (1172, 510), (1180, 567),
            (1190, 625), (1177, 688), (1120, 760), (1065, 808), (1005, 855), (920, 887), (845, 918), (790, 975), (740, 1022), (714, 1042), (692, 1126),
            (672, 1180), (666, 1215), (690, 1260), (700, 1700)])
outer = px([(850, -540), (960, -250), (1075, 15), (1088, 87), (1155, 140), (1195, 212), (1220, 297), (1237, 370), (1270, 470), (1262, 590), (1235, 720),
            (1255, 775), (1217, 880), (1165, 945), (1068, 958), (1004, 972), (919, 982), (850, 975), (832, 1045), (765, 1052), (752, 1118),
            (748, 1156), (768, 1220), (796, 1260), (800, 1700)])
floor = Polygon(np.vstack([inner, outer[::-1]])).buffer(0)
dfl = dist(floor); dc = np.where(dfl > 0, dfl + 2.6, 0)
side_in = shapely.contains_xy(Polygon(np.vstack([inner, [[-5, -100], [-5, 90]]])).buffer(0), XY).reshape(SH)
# opuštěné meandry na dně
def chaikin(q, n=4):
    for _ in range(n):
        a_, b_ = .75 * q[:-1] + .25 * q[1:], .25 * q[:-1] + .75 * q[1:]
        q = np.vstack([q[:1], np.column_stack([a_, b_]).reshape(-1, 2), q[-1:]])
    return q
meander = LineString(chaikin(px([(1040, 40), (1095, 150), (1175, 250), (1195, 350), (1235, 470), (1200, 580), (1235, 700), (1150, 735), (1195, 850),
                                 (1095, 880), (1075, 935), (960, 895), (900, 955), (815, 955), (800, 1030), (710, 1080), (730, 1150), (712, 1250)])))
# šrafované srázy u mostu z náčrtu: horní hrana
bluffs = [LineString(chaikin(px([(590, 995), (600, 965), (630, 945), (665, 937)]))), LineString(chaikin(px([(548, 1112), (522, 1170), (470, 1240)])))]
db = np.minimum(dist(bluffs[0]), dist(bluffs[1]))
rim = np.interp(GY, [-48, -38, -26, -12, 5, 40, 75], [-16, -14.5, -12, -8, -4.5, -5, -11])
free_c = ~road & ~wd & ~inside & ~far
pin(free_c & side_in & (dc > 9) & (dc < 10), rim)
pin(free_c & ~side_in & (dc > 9) & (dc < 10), np.minimum(rim + 1.5, -9.5) + .8 * np.sin(GY / 6) + .5 * np.sin(GX / 3.5 + GY / 9))
pin(free_c & (dc < 2.6), OLDZ + .25 * np.sin(GY / 5))
# řeka, rameno a mělčina
da = dist(LineString(arm))
pin(dr < 1.2, WL - 1.8)

for it in range(12000):
    A = np.pad(Z, 1, mode='edge')
    N = (A[:-2, 1:-1] + A[2:, 1:-1] + A[1:-1, :-2] + A[1:-1, 2:]) / 4
    Z = np.where(fix, Z, Z + 1.0 * (N - Z))
# jihovýchodní svah: od cesty plynule k řece
e = np.maximum(dw - half - .7, 0); t = e / (e + np.maximum(dr - 1.6, 0) + 1e-9)
slopeZ = zr + (WL + .6 - zr) * t ** 1.15
w = np.clip((GX + 2) / 8, 0, 1) * np.clip((-10 - GY) / 8, 0, 1) * (~far) * (~wd) * (~inside) * (near <= iB) * (~road) * np.clip((54 - GX) / 8, 0, 1) * np.clip((dc - 9) / 6, 0, 1)
Z = Z * (1 - w) + slopeZ * w
# změkčení hran mimo cestu a jádro
for _ in range(14):
    A = np.pad(Z, 1, mode='edge')
    Z = np.where(road | inside | wd, Z, (A[:-2, 1:-1] + A[2:, 1:-1] + A[1:-1, :-2] + A[1:-1, 2:] + Z) / 5)
# skalní nerovnost jen na strmých volných místech
rng = np.random.default_rng(3)
def noise(step):
    nx, ny = int(SH[0] / step) + 3, int(SH[1] / step) + 3
    a = rng.uniform(-1, 1, (nx, ny)); i, j = np.meshgrid(np.arange(SH[0]) / step, np.arange(SH[1]) / step, indexing='ij')
    a0, b0 = i.astype(int), j.astype(int); u, v = i - a0, j - b0
    return (a[a0, b0] * (1 - u) * (1 - v) + a[a0 + 1, b0] * u * (1 - v) + a[a0, b0 + 1] * (1 - u) * v + a[a0 + 1, b0 + 1] * u * v)
gx, gy = np.gradient(Z, H); steep = np.clip(np.hypot(gx, gy) - .6, 0, 1)
Z = Z + np.where(fix, 0, steep * (1.1 * noise(7) + .45 * noise(2.5)))
# skalky ve vnitřku obratu a na jihovýchodě
free0 = (dw > half + 1.6) & ~inside & ~wd & ~far & (dr > 3) & (dc > 7)
for cx, cy, r, hh in ((-6, -29, 2.6, 1.3), (-1.5, -31.5, 1.8, .9), (-9, -22.5, 1.5, .8), (8, -27, 3.5, 1.8), (13, -33, 2.8, 1.6),
                      (6, -37, 3, 1.7), (19, -29, 3.2, 1.5), (23, -39, 4, 2.0), (11, -22, 2, .9), (31, -31, 3.5, 1.4)):
    d = np.hypot((GX - cx) / 1.5, GY - cy) / r + .25 * noise(5)
    Z = Z + np.where(free0, hh * np.clip(1 - d * d, 0, 1) ** .5 * (1 + .45 * noise(2)), 0)
# zaoblený zářez na obou březích v místě, kde koryto protíná dnešní řeku
mouth = ~road & ~inside & ~wd & (dist(south) > 3) & (dw > half + 2) & (GY < -36)
dm_ = dc + 1.6 * noise(14) + .5 * noise(5)
u_ = np.clip((dm_ - 3) / 7, 0, 1); prof = OLDZ + 4.5 * u_ * u_ * (3 - 2 * u_)
fade = np.clip((dr - 1.5) / 2, 0, 1)
shoulder = mouth & (dm_ < 12) & (GY > -78)
Z = np.where(shoulder & (dm_ > 3), Z + np.maximum(prof - Z, 0) * fade * np.clip((12 - dm_) / 3, 0, 1) * np.clip((-36 - GY) / 5, 0, 1), Z)
Z = np.where(mouth, np.minimum(Z, np.where(dm_ < 11, prof, 99)), Z)
Z = np.where(mouth & (dm_ <= 3) & (dr > 2.2), OLDZ + .25 * np.sin(GY / 4), Z)
# srázy podle šraf a meandry na dně starého koryta
Z = np.where((db < 1.3) & ~road & ~inside & (dr > 2.4) & (dw > half + .8) & (dc > 4), -13.1 + .3 * noise(3), Z)
# stáří: tisíce let eroze a ukládání zeminy na obou březích dnešní řeky
dmd = dist(meander)
free_o = ~road & ~inside & ~wd & (dw > half + 1.2)
fill = OLDZ + .5 + .35 * noise(18) - .35 * np.clip(1 - (dmd / 5) ** 2, 0, 1)        # naplavená zemina, stopa meandru sotva znát
Z = np.where(free_o & (dc < 5), Z + np.maximum(fill - Z, 0) * np.clip((5 - dc) / 3, 0, 1), Z)
soft = free_o * np.clip((16 - dc) / 6, 0, 1) * np.clip((db - 1.5) / 3, 0, 1)          # srázy u mostu zůstávají
for _ in range(55):
    A = np.pad(Z, 1, mode='edge')
    Z = Z + soft * ((A[:-2, 1:-1] + A[2:, 1:-1] + A[1:-1, :-2] + A[1:-1, 2:]) / 4 - Z)
Z = Z + soft * (.35 * noise(16) + .12 * noise(6))
# propad v místě křížení: nová řeka staré koryto vymlela, víc po proudu (na jihu teče k východu)
cross = (17., -47.5)
ax = GX - cross[0]
ell = np.hypot(ax / np.where(ax > 0, 14, 8), (GY - cross[1]) / 10.5)
sag = 2.3 * np.clip(1 - ell ** 2, 0, 1) ** 1.3 * np.clip((10 - dc) / 5, 0, 1) * ~(road | inside | wd)
Z = np.maximum(Z - sag, np.minimum(Z, WL + .45))
# řeka a slepé rameno: koryto podle vzdálenosti, hladká břehová čára
rd = dist(LineString(rl))
Z = np.where(road, Z, np.minimum(Z, np.maximum(WL + (rd - 1.4) * 1.4, WL - 1.8)))
# slepé rameno: mělká zátoka a v ní hladká štěrková lavice
bay = np.vstack([arm, river[(river[:, 1] < arm[0, 1]) & (river[:, 1] > arm[-1, 1]) & (river[:, 0] < 0)][::-1]])
inbay = shapely.contains_xy(Polygon(bay).buffer(0).buffer(.9), XY).reshape(SH) & ~road
Z = np.where(inbay, np.minimum(Z, WL - .35), Z)
Z = np.where(road, Z, np.minimum(Z, np.maximum(WL + (da - 1.2) * 1.0, WL - .7)))
rv = river[(river[:, 0] < 0)]
mid = np.array([(a + rv[np.argmin(((rv - a) ** 2).sum(1))]) / 2 for a in arm])
mid = mid[int(.12 * len(mid)):int(.85 * len(mid))]
dm = dist(LineString(mid)); ends = np.minimum(np.hypot(GX - mid[0, 0], GY - mid[0, 1]), np.hypot(GX - mid[-1, 0], GY - mid[-1, 1]))
wid = np.clip(ends / 7, .25, 1) * 1.25
shoal = inbay & (dm < wid + .6)
Z = np.where(shoal, np.maximum(Z, WL + .3 - .5 * (dm / wid) ** 2), Z)
gx, gy = np.gradient(Z, H); slope = np.hypot(gx, gy)

# skalní reliéf: na strmých stěnách posun do stran (svislý šum tam není vidět)
amp = np.where(dc < 14, .25, 1) * np.clip(slope - .8, 0, 1) * (dw > half + 2) * (dist(core) > 1.2) * (rd > 2.5)
ox = amp * (1.1 * noise(9) + .55 * noise(3.5)); oy = amp * (.7 * noise(8) + .4 * noise(3))
V = np.c_[XY + np.c_[ox.ravel(), oy.ravel()], (Z + amp * .6 * noise(4)).ravel()].round(3).tolist()
idx = np.arange(Z.size).reshape(SH)
quads = np.stack([idx[:-1, :-1], idx[1:, :-1], idx[1:, 1:], idx[:-1, 1:]], -1).reshape(-1, 4)
sl = ((slope[:-1, :-1] + slope[1:, 1:]) / 2).ravel()
sand = ((shoal | inbay | (da < 1.9)) & (Z < WL + .45) & (Z > WL - .3))[:-1, :-1].ravel()
bank = ((dc < 11) & (db > 5))[:-1, :-1].ravel()
rock = (sl > np.where(bank, 1.15, .85)) & ~sand
out = []
def add(name, color, v, f): out.append([name, color, v, f])
add('skála', (.52, .49, .45), V, quads[rock].tolist())
add('tráva', (.38, .47, .26), V, quads[~rock & ~sand].tolist())
add('písek', (.72, .64, .45), V, quads[sand].tolist())
wet = (np.minimum.reduce([Z[:-1, :-1], Z[1:, :-1], Z[1:, 1:], Z[:-1, 1:]]) < WL).ravel()
add('voda', (.12, .35, .65), np.c_[XY, np.full(len(XY), WL)].round(3).tolist(), quads[wet].tolist())
def ribbon(name, color, line, w, z):
    t = np.gradient(line, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; n = np.c_[-t[:, 1], t[:, 0]]
    w = np.broadcast_to(w, len(line))[:, None] / 2
    v = np.vstack([np.c_[line + n * w, z], np.c_[line - n * w, z]]); m = len(line)
    add(name, color, v.tolist(), [[a, a + 1, a + 1 + m, a + m] for a in range(m - 1)])
cob = (.62, .52, .38)
ribbon('cesta', cob, way[:iB + 1], width[:iB + 1], zway[:iB + 1] + .12)
br = way[iB:][way[iB:, 1] >= -51.6]
ribbon('mostovka', (.40, .28, .17), br, 3.6, np.full(len(br), -13.55))
ribbon('cesta za mostem', cob, np.array(south.segmentize(.5).coords), 3.2, np.full(len(south.segmentize(.5).coords), -13.55))
ribbon('cesta předhradím', cob, np.array(LineString([P['G'], (26, 5), (28, 20), (24, 32), (16, 36)]).segmentize(.5).coords), 3.2,
       -5.9 + 5 * np.clip((np.array(LineString([P['G'], (26, 5), (28, 20), (24, 32), (16, 36)]).segmentize(.5).coords)[:, 1] + 10) / 42, 0, 1))
def box(name, color, x0, x1, y0, y1, z0, z1):
    v = [[x, y, z] for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
    add(name, color, v, [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
stone = (.70, .67, .61); bx = br[:, 0].mean()
for y in (-44.6, -50.4):
    box('pilíř', stone, bx - 2, bx + 2, y - .7, y + .7, WL - 1.8, -13.65)
for side in (-1.9, 1.7):
    box('zábradlí', (.40, .28, .17), bx + side, bx + side + .2, -51.5, -43.4, -13.6, -12.7)
# zídky: vně obratu (nízká) a mezi rameny (opěrná)
t = np.gradient(way, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; n = np.c_[-t[:, 1], t[:, 0]]
def wall(name, line, z0, z1):
    for a in range(0, len(line) - 3, 3):
        p, q = line[a], line[a + 3]; d = q - p; d = d / np.linalg.norm(d); m = np.array([-d[1], d[0]]) * .3
        v = [[*c, z] for zs in (z0, z1) for c, z in ((p + m, zs[a]), (q + m, zs[a + 3]), (q - m, zs[a + 3]), (p - m, zs[a]))]
        add(name, stone, v, [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
k = np.where((s > 36) & (np.arange(len(way)) < iB - 20))[0]
side = way[k] + n[k] * (width[k, None] / 2 + .5)
if np.linalg.norm(side - turn_c, axis=1).mean() < np.linalg.norm(way[k] - n[k] * 2 - turn_c, axis=1).mean():
    side = way[k] - n[k] * (width[k, None] / 2 + .5)
wall('zídka obratu', side, zway[k] - 1.2, zway[k] + .9)
# les: kužely mimo cestu a vodu
slope_c = slope
free = (dw > half + 3.5) & (dr > 3.5) & ~inside & ~wd & (slope_c < .85) & (Z > WL + .9) & (dist(south) > 4)
forest = far | ((GY < -16) & (GX > 5)) | (dc < 16)
free &= (dc > 1.5) | (rng.uniform(size=SH) < .12)
free &= sag < .6
cand = np.argwhere(free & forest)
for a, b in cand[rng.choice(len(cand), min(1050, len(cand)), replace=False)]:
    c = np.array([X[a], Y[b]]) + rng.uniform(-.3, .3, 2); z = Z[a, b]; r = rng.uniform(.9, 1.6); h = rng.uniform(3, 6)
    ring = [[c[0] + r * np.cos(q), c[1] + r * np.sin(q), z] for q in np.linspace(0, 2 * np.pi, 7)[:-1]]
    add('strom', (.17, .30, .17), ring + [[c[0], c[1], z + h]], [[q, (q + 1) % 6, 6] for q in range(6)])
wall('opěrná zídka', np.array(step.segmentize(.5).coords), np.full(99, -12.8)[:len(step.segmentize(.5).coords)], np.full(99, -9.7)[:len(step.segmentize(.5).coords)])
# balvany
def boulder(x, y, r):
    z = Z[int((x - X[0]) / H), int((y - Y[0]) / H)]
    ring = lambda k, rr, dz: [[x + rr * np.cos(q + k) * rng.uniform(.6, 1.2), y + rr * np.sin(q + k) * rng.uniform(.6, 1.2), z + dz * rng.uniform(.7, 1.3)] for q in np.linspace(0, 2 * np.pi, 7)[:-1]]
    v = ring(0, r, -.3) + ring(.5, r * .75, r * .6) + [[x, y, z + r]]
    f = [[a, (a + 1) % 6, (a + 1) % 6 + 6, a + 6] for a in range(6)] + [[a + 6, (a + 1) % 6 + 6, 12] for a in range(6)]
    add('balvan', (.55, .52, .46), v, f)
spots = np.argwhere(free0 & (GY < -17) & (GY > -48) & (GX > -13) & (GX < 38) & (dw > half + 2))
for a, b in spots[rng.choice(len(spots), 90, replace=False)]:
    boulder(X[a], Y[b], rng.uniform(.25, 1.0) ** 1.5 + .2)
# hrad: jádro beze změny, předhradí zvednuté podle nové brány, starý most a zídka k němu pryč
lift = lambda y: 2 * np.clip((33 - y) / 43, 0, 1)
roof = {'zdivo': (.93, .90, .84), 'střecha': (.50, .27, .20), 'otvor': (.12, .12, .12)}
for g, nm, kd, vs, fs in M:
    if g in ('Krajina', 'Most') or nm.startswith('Nízká zeď k bráně'): continue
    a = np.array(vs, float)
    if g in WARD: a[:, 2] += lift(a[:, 1].mean())
    elif nm.startswith('Opěrná zeď předhradí'): a[:, 2] += lift(a[:, 1])
    add(nm, roof.get(kd, (.8, .8, .8)), a.tolist(), fs)
json.dump(out, open(sys.argv[3], 'w'))
g = (zway[0] - zway[iB]) / s[iB]
print('sklon', round(100 * g, 1), '% délka', round(s[iB], 1))
