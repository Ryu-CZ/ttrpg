"""016 v3: z výsledku hledání udělá osu (přímky + tečné oblouky), niveletu a měření na referenci.

python trasa_016.py REF.npz VARIANTA.json → stdout (souhrn) a VARIANTA_osa.npz (osa po 0,5 m + měření)
Reference = teren_bez_cest.py (příroda se skálou bez zemních prací cest). Měří se na ose, na hraně lavice
±2 m a 8 m vně hrany (±10 m). Obrat = změna směru > 120° v okně 40 m osy; S-ohyb = opačné zatáčky
(každá ≥ 20° na 20 m) blíž než 40 m.
"""
import json, math, sys
import numpy as np
from shapely.geometry import LineString
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from teren_paprsek import Teren

t = Teren(sys.argv[1]); V = json.load(open(sys.argv[2])); deck = V['mostovka']
if 'body' not in V: V['body'] = [[*u[:2], 0] for u in V['uzly']]
P = np.array(V['body'])
GM = np.array([23.778, -6.948]); GDIR = np.array([0.32769518, 0.9447835]); F = GM - 18 * GDIR; zF = -7 - 18 * .14
# 1) lomové body: ručně zadané V['uzly'] (x, y), jinak zjednodušení cesty z hledání (odchylka ≤ 5 m); konec přesně v F
U = V.get('uzly'); RU = [u[2] if len(u) > 2 else None for u in U] if U else []
N = np.array([u[:2] for u in U], float) if U else np.array(LineString(P[:, :2]).simplify(5.0).coords)
if 'uzly' not in V: N[-1] = F
else: N = np.vstack([N, F])
# 2) oblouky: poloměr co největší (≤ 25 m), tečny zaberou nejvýš 45 % sousedních úseků
def osa(N):
    seg, last, R, arcs = [], N[0], [], []
    for k in range(1, len(N) - 1):
        a, b, c = N[k - 1], N[k], N[k + 1]
        u = (b - a) / np.linalg.norm(b - a); v = (c - b) / np.linalg.norm(c - b)
        ang = math.atan2(u[0] * v[1] - u[1] * v[0], u @ v)
        room = .45 * min(np.linalg.norm(b - a), np.linalg.norm(c - b))
        r = RU[k] if k < len(RU) and RU[k] else min(25., room / max(math.tan(abs(ang) / 2), 1e-6)); R.append((k, math.degrees(ang), r))
        d = r * math.tan(abs(ang) / 2); p, q = b - u * d, b + v * d
        seg.append(('p', last, p)); n = np.array([-u[1], u[0]]) * math.copysign(r, ang)
        seg.append(('o', p, q, p + n, ang, r)); last = q
    seg.append(('p', last, N[-1]))
    pts = []
    for sg in seg:
        if sg[0] == 'o' and abs(sg[4]) > math.radians(90): arcs.append(len(pts))
        if sg[0] == 'p':
            L = np.linalg.norm(sg[2] - sg[1]); n = max(2, int(L / .5))
            pts += [sg[1] + (sg[2] - sg[1]) * x for x in np.linspace(0, 1, n)[:-1]]
        else:
            _, p, q, c, ang, r = sg; a0 = math.atan2(*(p - c)[::-1]); n = max(4, int(abs(ang) * r / .5))
            pts += [c + r * np.array([math.cos(a0 + ang * x), math.sin(a0 + ang * x)]) for x in np.linspace(0, 1, n)[:-1]]
        if sg[0] == 'o' and abs(sg[4]) > math.radians(90): arcs[-1] = (arcs[-1], len(pts))
    pts.append(N[-1]); return np.array(pts), R, arcs
pts, R, arcs = osa(N)
gs = np.linspace(0, 18, 37)[1:]; nb = len(pts); pts = np.vstack([pts, F + gs[:, None] * GDIR])
s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
# 3) niveleta: oblouky obratů (> 90°) na 8 %, zbytek stejným sklonem tak, aby z(F) = zF; brána 14 %
ds = np.r_[0, np.diff(s[:nb])]; inarc = np.zeros(nb, bool)
for a, b in arcs: inarc[a:b] = True
La = ds[inarc].sum(); g = (zF - deck - .08 * La) / (s[nb - 1] - La)
z = deck + np.cumsum(np.where(inarc, .08, g) * ds)
z = np.r_[z, zF + .14 * gs]
hd = np.degrees(np.arctan2(*np.gradient(pts, axis=0).T[::-1]))
nrm = np.stack([-np.sin(np.radians(hd)), np.cos(np.radians(hd))], 1)
T = {o: t(*(pts + o * nrm).T) for o in (0, 2, -2, 10, -10)}
e0, e2, e10 = z - T[0], np.maximum(z - T[2], z - T[-2]), np.maximum(z - T[10], z - T[-10])
c0, c2 = T[0] - z, np.maximum(T[2] - z, T[-2] - z)
g10 = np.array([(np.interp(x + 10, s, z) - np.interp(x, s, z)) * 10 for x in s[s < s[-1] - 10]])
obr, i = [], 0
while i < len(s):
    j = min(np.searchsorted(s, s[i] + 40), len(s) - 1)
    dd = np.abs((hd[i:j + 1] - hd[i] + 180) % 360 - 180)
    if dd.max() > 120: m = i + dd.argmax(); obr.append((round(s[m]), *np.round(pts[m]).astype(int).tolist(), round(float(dd.max())))); i = np.searchsorted(s, s[m] + 30)
    else: i += 4
def okno(i): j = min(np.searchsorted(s, s[i] + 20), len(s) - 1); return (hd[j] - hd[i] + 180) % 360 - 180
zat = [(s[i], np.sign(okno(i))) for i in range(0, len(s) - 40, 4) if abs(okno(i)) >= 20]
sohyb = sorted({round(a) for (a, x), (b, y) in zip(zat, zat[1:]) if x != y and b - a < 40})
blz = []
for a in range(0, len(s), 8):
    d = np.linalg.norm(pts - pts[a], axis=1); far = np.abs(s - s[a]) > 60
    if far.any() and d[far].min() < 12: blz.append((round(s[a]), round(float(d[far].min()), 1)))
xw = np.arange(-40, -140, -.5); y0 = pts[0, 1]; tw = t(xw, np.full_like(xw, y0)); W = xw[np.argmax(tw >= deck)]
v = np.array([(W + pts[0, 0]) / 2, y0]) - [3.708, -4.404]
def usek(m): return f'{np.sum(np.diff(s)[m[1:]]):.0f} m'
print(f"{sys.argv[2].rsplit('/',1)[-1]}: most W ({W:.0f},{y0:.0f}) → E ({pts[0,0]:.0f},{y0:.0f}) {pts[0,0]-W:.0f} m, mostovka {deck}, "
      f"střed {np.linalg.norm(v):.0f} m od věže, azimut {(math.degrees(math.atan2(v[0], v[1])) + 360) % 360:.0f}°")
print(f"  sklon ramen {g*100:.1f} %, oblouky obratů {La:.0f} m na 8 %")
print(f"  osa {s[-1]:.0f} m (F→GM 18 m), převýšení {z[-1]-z[0]:.2f} m; sklon na 10 m max {g10.max():.1f} %, >16,5 % {np.sum(g10 > 16.5) * .5:.0f} m")
print(f"  obraty {len(obr)}: {obr}; S-ohyby {sohyb}; blízká ramena (<12 m) {blz[:6]}; jednoduchá {LineString(pts).is_simple}")
print(f"  ohyby uzlů > 30° (uzel, °, r): {[(k, round(a), round(r, 1)) for k, a, r in R if abs(a) > 30]}")
print(f"  násyp osa {e0.max():.1f}, hrana {e2.max():.1f}, 8 m vně {e10.max():.1f}; výkop osa {c0.max():.1f}, hrana {c2.max():.1f}")
print(f"  násyp na hraně > 6 m: {usek(e2 > 6)}, > 12 m: {usek(e2 > 12)}; terén 8 m vně o > 14 m níž (hřbet): {usek(e10 > 14)}")
sv = [(round(s[a]), round(s[b]), round(float(e2[a:b + 1].max()), 1)) for a, b in
      zip(np.where(np.diff(np.r_[0, (e2 > 6).astype(int)]) == 1)[0], np.where(np.diff(np.r_[(e2 > 6).astype(int), 0]) == -1)[0])]
print(f"  terasy (s od–do, max na hraně): {sv}")
np.savez(sys.argv[2].replace('.json', '_osa.npz'), s=s, x=pts[:, 0], y=pts[:, 1], z=z, T0=T[0], T2=T[2], Tm2=T[-2],
         T10=T[10], Tm10=T[-10], most=np.array([[W, y0], pts[0]]), uzly=N)
