"""Varianta terénu 017 (výchozí): kopec, cesta od mostu, dnešní řeka a staré koryto kolem hradu z v4.

Přepíše .cache/scena.json vytvořenou exportem 008: nahradí terén a most, založené zdivo posadí
na nový terén, předhradí zvedne k nové bráně. Rozměry v metrech, nádvoří = 0. Tvar cesty a řeky
je v teren.json; souřadnice koryta a srázů jsou odečtené z náčrtů uživatele (git tag pred-uklidem, work/017-kopec/).
"""
import json
from pathlib import Path
import numpy as np, shapely
from shapely.geometry import Polygon, MultiPoint, LineString
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
SCENE = HERE / '.cache/scena.json'
S = json.loads(SCENE.read_text()); P = json.loads((HERE / 'teren.json').read_text()); M = S['meshes']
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

# skála sahá k patám zdí jádra, aby se zdivo nemuselo protahovat dolů
foot = np.full(SH, -99.)
for g, nm, kd, vs, fs in M:
    if g in CORE and not nm.startswith(LOW):
        a = np.array(vs, float)
        c = np.clip(np.rint((a[:, :2] - T[:, :2].min(0)) / .24).astype(int), 0, np.array(O.shape) - 1)
        for x, y, z in a[a[:, 2] <= O[c[:, 0], c[:, 1]] + .05]:
            i, j = int(round((x - X[0]) / H)), int(round((y - Y[0]) / H))
            sl_ = (slice(max(i - 2, 0), i + 3), slice(max(j - 2, 0), j + 3))
            foot[sl_] = np.maximum(foot[sl_], z + .1)
Z = np.where(road | wd, Z, np.maximum(Z, foot))
gx, gy = np.gradient(Z, H); slope = np.hypot(gx, gy)
# vnitřní brána: cesta předhradím vede oběma průchody, práh je rovný
gateway = [P['G'], (26, 5), (28, 20), (28.1, 23.7), (25.6, 26.8), (21.9, 29.2), (18.1, 30.6), (16, 36)]
road_z = lambda y: -5.9 + 5 * np.clip((y + 10) / 42, 0, 1)
gd = dist(LineString(gateway[2:]))
Z = np.where(gd < 1.5, road_z(GY) - .12, Z)
# opěrná a hradební zídka podél cesty předhradím: uvnitř terén v úrovni cesty, venku k východu padá
rv = np.vstack([np.array(vs)[:, :2] for g, n, k, vs, fs in M if n.startswith('Opěrná zeď předhradí')])
ys = np.arange(np.floor(rv[:, 1].min()), rv[:, 1].max() + 1)
xo = np.array([rv[np.abs(rv[:, 1] - y) < 1.5, 0].max() for y in ys])         # vnější líc zdi
d_out = GX - np.interp(GY, ys, xo)
taper = np.clip((GY - ys[0]) / 3, 0, 1) * np.clip((ys[-1] + 1 - GY) / 2, 0, 1)
band = (GY > ys[0]) & (GY < ys[-1] + 1)
Z = np.where(band & (d_out > .3) & (d_out < 7), np.minimum(Z, road_z(GY) - taper * (2.6 + .5 * d_out)), Z)
Z = np.where(band & (d_out <= .3) & (d_out > -2.5), road_z(GY) - .15, Z)
# hradní zahrada: skalní výběžek východně od jádra téměř v rovině horního nádvoří (obrys z náčrtu, 1 j. = 0,12 m)
garden = Polygon([(x * .12, -y * .12) for x, y in [(140, -58), (147, -53), (199, -137), (185, -194), (181, -197), (139, -61)]])
garden = unary_union([garden, garden.buffer(.6), Polygon([(15.8, 6.5), (17.6, 6.4), (22.2, 23.3), (20.4, 23.6)])]).buffer(.3)
Z = np.where(shapely.contains_xy(garden, XY).reshape(SH), -.4, Z)
# skalní reliéf: na strmých stěnách posun do stran (svislý šum tam není vidět)
amp = np.where(dc < 14, .25, 1) * np.clip(slope - .8, 0, 1) * (dw > half + 2) * (dist(core) > 1.2) * (rd > 2.5) * (gd > 2.5)
ox = amp * (1.1 * noise(9) + .55 * noise(3.5)); oy = amp * (.7 * noise(8) + .4 * noise(3))
V = np.c_[XY + np.c_[ox.ravel(), oy.ravel()], (Z + amp * .6 * noise(4)).ravel()].round(3).tolist()
idx = np.arange(Z.size).reshape(SH)
quads = np.stack([idx[:-1, :-1], idx[1:, :-1], idx[1:, 1:], idx[:-1, 1:]], -1).reshape(-1, 4)
sl = ((slope[:-1, :-1] + slope[1:, 1:]) / 2).ravel()
sand = ((shoal | inbay | (da < 1.9)) & (Z < WL + .45) & (Z > WL - .3))[:-1, :-1].ravel()
bank = ((dc < 11) & (db > 5))[:-1, :-1].ravel()
rock = (sl > np.where(bank, 1.15, .85)) & ~sand
zq = np.stack([Z[:-1, :-1], Z[1:, :-1], Z[1:, 1:], Z[:-1, 1:]])                    # skalní stupeň pod zahradou
rock |= shapely.contains_xy(garden.buffer(1.5), XY).reshape(SH)[:-1, :-1].ravel() & (np.ptp(zq, axis=0) > .8).ravel()
# terén jako jedno uzavřené těleso: plocha, boky a podešev
nx, ny = SH
rim = np.r_[idx[:, 0], idx[-1, 1:], idx[-2::-1, -1], idx[0, -2:0:-1]]
n0 = len(V); m = len(rim)
TV = V + [[V[i][0], V[i][1], -30.] for i in rim]
TF = quads.tolist() + [[int(rim[(i + 1) % m]), int(rim[i]), n0 + i, n0 + (i + 1) % m] for i in range(m)] + [list(range(n0, n0 + m))[::-1]]
paint = np.where(rock, 1, np.where(sand, 2, 0)).tolist() + [1] * (m + 1)
out = []; below = {}
def add(group, name, kind, v, f):
    out.append([group, name, kind, np.round(np.asarray(v, float), 4).tolist(), f])
add('Krajina', 'Skalní ostroh a údolí', 'terén', TV, TF)
class Parts:
    def __init__(self): self.v, self.f = [], []
    def put(self, v, f):
        k = len(self.v); self.v += np.asarray(v, float).tolist(); self.f += [[k + i for i in q] for q in f]
    def save(self, group, name, kind):
        add(group, name, kind, self.v, self.f)
CUBE = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
x1, y1 = X[-1] - .05, Y[-1] - .05
water = Parts()
water.put([[x, y, z] for z in (WL - .6, WL) for x, y in ((X[0] + .05, Y[0] + .05), (x1, Y[0] + .05), (x1, y1), (X[0] + .05, y1))], CUBE)
water.save('Krajina', 'Řeka', 'voda')
def ribbon(group, name, kind, line, w, z, thick=.3):
    t = np.gradient(line, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; n = np.c_[-t[:, 1], t[:, 0]]
    w = np.broadcast_to(w, len(line))[:, None] / 2; m = len(line); z = np.broadcast_to(z, m)
    L, R = line + n * w, line - n * w
    v = np.vstack([np.c_[L, z], np.c_[R, z], np.c_[L, z - thick], np.c_[R, z - thick]])
    f = []
    for a in range(m - 1):
        b = a + 1
        f += [[a + m, b + m, b, a], [a + 2 * m, b + 2 * m, b + 3 * m, a + 3 * m], [a, b, b + 2 * m, a + 2 * m], [b + m, a + m, a + 3 * m, b + 3 * m]]
    f += [[0, 2 * m, 3 * m, m], [m - 1, 2 * m - 1, 4 * m - 1, 3 * m - 1]]
    add(group, name, kind, v, f)
keep = lambda l: l[np.r_[True, np.linalg.norm(np.diff(l, axis=0), axis=1) > 1e-3]]
ribbon('Krajina', 'Cesta k bráně', 'cesta', way[:iB + 1], width[:iB + 1], zway[:iB + 1] + .12)
br = way[iB:][way[iB:, 1] >= -51.6]
ribbon('Most', 'Mostovka', 'dřevo', br, 3.0, -13.55)
sl = np.array(south.segmentize(.5).coords)
for _ in range(40): sl[1:-1] = (sl[:-2] + sl[1:-1] + sl[2:]) / 3          # zaoblené lomy
# výhybna před mostem na straně Voskovic: most a obrat jsou jednopruhové
sd = np.r_[0, np.cumsum(np.linalg.norm(np.diff(sl, axis=0), axis=1))]
ribbon('Krajina', 'Cesta na Voskovice', 'cesta', sl, np.interp(sd, [0, 4, 6, 12, 14], [2.6, 2.6, 4.5, 4.5, 2.6]), -13.55)
up_road = np.array(LineString(gateway).segmentize(.5).coords)
ribbon('Krajina', 'Cesta předhradím', 'cesta', up_road, 2.6, road_z(up_road[:, 1]))
def box(group, name, kind, a0, a1, b0, b1, z0, z1):
    p = Parts()
    p.put([[x, y, z] for z in (z0, z1) for x, y in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))], CUBE)
    p.save(group, name, kind)
# podpěrné zdivo zahrady: škarpovaná zeď kolem skalního stupně, předprseň 0,9 m nad zahradou, tři opěráky
gw = np.array([(17.7, 5.5), (18.6, 5.8), (25.0, 16.2), (23.1, 23.9), (21.4, 24.4)])
def slab(parts, p, q, z0, z1, t_in, t_out0, t_out1):
    d = (q - p) / np.linalg.norm(q - p); n_ = np.array([d[1], -d[0]])           # ven od zahrady
    parts.put([[*(p - n_ * t_in), z0], [*(q - n_ * t_in), z0], [*(q + n_ * t_out0), z0], [*(p + n_ * t_out0), z0],
               [*(p - n_ * t_in), z1], [*(q - n_ * t_in), z1], [*(q + n_ * t_out1), z1], [*(p + n_ * t_out1), z1]], CUBE)
gp = Parts()
for p, q in zip(gw[:-1], gw[1:]):
    d = (q - p) / np.linalg.norm(q - p); low = road_z((p[1] + q[1]) / 2) - 1.2
    slab(gp, p - d * .25, q + d * .25, low, .5, .5, 1.0, .35)
gp.save('Hradby', 'Zahradní opěrná zeď', 'zdivo')
gp = Parts()                                   # opěráky zvlášť: v etapách 0 a 1 ještě nestojí
for p, q, t in ((gw[1], gw[2], .3), (gw[1], gw[2], .72), (gw[2], gw[3], .5)):
    d = (q - p) / np.linalg.norm(q - p); c = p + (q - p) * t
    slab(gp, c - d * .5, c + d * .5, road_z(c[1]) - 1.2, -.8, 0, 1.7, .55)
gp.save('Hradby', 'Zahradní opěráky', 'zdivo')
bx = br[:, 0].mean()
for k, y in enumerate((-44.6, -50.4)):
    box('Most', f'Pilíř {k+1}', 'zdivo', bx - 1.7, bx + 1.7, y - .7, y + .7, WL - 1.8, -13.65)
for k, side in enumerate((-1.6, 1.4)):
    box('Most', f'Zábradlí {k+1}', 'dřevo', bx + side, bx + side + .2, -51.5, -43.4, -13.6, -12.7)
t = np.gradient(way, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; n = np.c_[-t[:, 1], t[:, 0]]
def wall(name, line, z0, z1):
    p_ = Parts()
    for a in range(0, len(line) - 3, 3):
        p, q = line[a], line[a + 3]; d = q - p; d = d / np.linalg.norm(d); m = np.array([-d[1], d[0]]) * .3
        v = [[*c, z] for zs in (z0, z1) for c, z in ((p + m, zs[a]), (q + m, zs[a + 3]), (q - m, zs[a + 3]), (p - m, zs[a]))]
        p_.put(v, CUBE)
    p_.save('Krajina', name, 'zdivo')
k = np.where((s > 36) & (np.arange(len(way)) < iB - 20))[0]
side = way[k] + n[k] * (width[k, None] / 2 + .5)
if np.linalg.norm(side - turn_c, axis=1).mean() < np.linalg.norm(way[k] - n[k] * 2 - turn_c, axis=1).mean():
    side = way[k] - n[k] * (width[k, None] / 2 + .5)
wall('Zídka obratu', side, zway[k] - 1.2, zway[k] + .9)
steps = np.array(step.segmentize(.5).coords)
wall('Opěrná zídka mezi rameny', steps, np.full(len(steps), -12.8), np.full(len(steps), -9.7))
np.savez_compressed(HERE / '.cache/teren.npz', X=X, Y=Y, Z=Z)
# les: kužely mimo cestu a vodu
slope_c = slope
free = (dw > half + 3.5) & (dr > 3.5) & ~inside & ~wd & (slope_c < .85) & (Z > WL + .9) & (dist(south) > 4)
forest = far | ((GY < -16) & (GX > 5)) | (dc < 16)
free &= (dc > 1.5) | (rng.uniform(size=SH) < .12)
free &= sag < .6
cand = np.argwhere(free & forest)
trees = Parts()
for a, b in cand[rng.choice(len(cand), min(1050, len(cand)), replace=False)]:
    c = np.array([X[a], Y[b]]) + rng.uniform(-.3, .3, 2); z = Z[a, b]; r = rng.uniform(.9, 1.6); h = rng.uniform(3, 6)
    ring = [[c[0] + r * np.cos(q), c[1] + r * np.sin(q), z] for q in np.linspace(0, 2 * np.pi, 7)[:-1]]
    trees.put(ring + [[c[0], c[1], z + h]], [[q, (q + 1) % 6, 6] for q in range(6)] + [[5, 4, 3, 2, 1, 0]])
trees.save('Krajina', 'Les', 'les')
# balvany
stones = Parts()
def boulder(x, y, r):
    z = Z[int((x - X[0]) / H), int((y - Y[0]) / H)]
    ring = lambda k, rr, dz: [[x + rr * np.cos(q + k) * rng.uniform(.6, 1.2), y + rr * np.sin(q + k) * rng.uniform(.6, 1.2), z + dz * rng.uniform(.7, 1.3)] for q in np.linspace(0, 2 * np.pi, 7)[:-1]]
    v = ring(0, r, -.3) + ring(.5, r * .75, r * .6) + [[x, y, z + r]]
    f = [[a, (a + 1) % 6, (a + 1) % 6 + 6, a + 6] for a in range(6)] + [[a + 6, (a + 1) % 6 + 6, 12] for a in range(6)]
    stones.put(v, f + [[5, 4, 3, 2, 1, 0]])
spots = np.argwhere(free0 & (GY < -17) & (GY > -48) & (GX > -13) & (GX < 38) & (dw > half + 2))
for a, b in spots[rng.choice(len(spots), 90, replace=False)]:
    boulder(X[a], Y[b], rng.uniform(.25, 1.0) ** 1.5 + .2)
stones.save('Krajina', 'Balvany', 'balvan')
# hrad: založené zdivo sleduje nový terén (rozdíl proti původnímu), předhradí se navíc zvedá k nové bráně
lift = lambda y: 2 * np.clip((33 - y) / 43, 0, 1)
def sample(G, org, h, q):
    f = np.clip((q - org) / h, 0, np.array(G.shape) - 1.001); i = f.astype(int); u, v = (f - i).T; a, b = i.T
    return G[a, b] * (1 - u) * (1 - v) + G[a + 1, b] * u * (1 - v) + G[a, b + 1] * (1 - u) * v + G[a + 1, b + 1] * u * v
old_h = lambda q: sample(O, T[:, :2].min(0), .24, q)
new_h = lambda q: sample(Z, np.array([X[0], Y[0]]), H, q)
for g, nm, kd, vs, fs in M:
    if g in ('Krajina', 'Most'): continue
    a = np.array(vs, float); q = a[:, :2]
    gap = a[:, 2] - old_h(q); founded = (gap <= .05) & ((g not in CORE) | nm.startswith(LOW))
    if g in WARD: a[:, 2] += lift(a[:, 1].mean())
    elif nm.startswith('Opěrná zeď předhradí'): a[:, 2] += lift(a[:, 1])
    a[founded, 2] = new_h(q[founded]) + np.minimum(gap[founded], -.05)
    # zeď od hlavní brány k hradbě jádra (plán v4); koruna v úrovni podlahy bytu strážce
    if nm.startswith('Nízká zeď k bráně'): a[~founded, 2] = -2.1
    if nm.startswith('Opěrná zeď předhradí'):          # předprseň 1,2 m nad cestou, pata hluboko pod vnějším terénem
        top = {}
        for x, y, z in a: top[(round(x, 2), round(y, 2))] = max(z, top.get((round(x, 2), round(y, 2)), -99))
        for p_ in a: p_[2] = road_z(p_[1]) + 1.2 if p_[2] >= top[(round(p_[0], 2), round(p_[1], 2))] - .01 else road_z(p_[1]) - 4.8
    add(g, nm, kd, a, fs)
for g, nm, kd, v, f in out:
    if g != 'Krajina':
        v = np.array(v)
        if (v[:, 2] <= new_h(v[:, :2]) + .017).any(): below[nm] = True
below['_rays'] = S['anchors']['_rays']
S.update(meshes=out, anchors=below, panels={}, krajina=None, rohy=[], barvy017=paint)
SCENE.write_text(json.dumps(S, separators=(',', ':')))
g_ = (zway[0] - zway[iB]) / s[iB]
print('017: sklon', round(100 * g_, 1), '% délka', round(s[iB], 1))
