"""016: osa trasy (tečné přímky a oblouky), niveleta a měření proti síti 014b (paprsek).

python trasa_016.py RASTR.npz → měření na stdout (varianty/A_osa.txt), trasa-body.json a varianty/A_osa.npy
Terén = teren_paprsek.Teren (síť „Skalní ostroh a údolí“, --teren=014b, beze změn).
"""
import json, math, sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from teren_paprsek import Teren

t = Teren(sys.argv[1])
DECK = -78.
GM = np.array([23.778, -6.948]); GDIR = np.array([0.32769518, 0.9447835]); F = GM - 18 * GDIR
# (x, y, poloměr oblouku v uzlu); první a poslední bez oblouku
UZLY = [(-18, -78, 0), (8, -82, 20), (42, -117, 12), (72, -80, 25), (122, -22, 25),
        (122, 30, 10),                                  # O1 (~130°)
        (4, -82.7, 6.5),                                    # O2 (~135°) na plošině staré smyčky 014
        (5, -58, 12), (F[0], F[1], 0)]
# niveleta: výšky v řídicích bodech (index uzlu → z), mezi nimi lineárně po staničení
# (uzel, posun po staničení m, z): obraty O1/O2 ±12/±8 m od středu oblouku na 8 %, ramena vyrovnaná
ZRIZ = [(0, 0, DECK), (5, -12, -41.2), (5, 12, -39.3), (6, -8, -18.6), (6, 8, -17.3), (8, 0, -7 - 18 * .14)]

def osa(uzly):
    P = np.array([u[:2] for u in uzly], float); R = [u[2] for u in uzly]
    seg = []; last = P[0]; tecny = {0: P[0]}
    for k in range(1, len(P) - 1):
        a, b, c = P[k - 1], P[k], P[k + 1]
        u = (b - a) / np.linalg.norm(b - a); v = (c - b) / np.linalg.norm(c - b)
        ang = math.atan2(u[0] * v[1] - u[1] * v[0], u @ v); d = R[k] * math.tan(abs(ang) / 2)
        p, q = b - u * d, b + v * d
        assert (p - last) @ u > 0, f'oblouk {k} se nevejde'
        seg.append(('p', last, p)); n = np.array([-u[1], u[0]]) * math.copysign(R[k], ang)
        seg.append(('o', p, q, p + n, ang, R[k])); last = q; tecny[k] = (p + q) / 2
    seg.append(('p', last, P[-1])); tecny[len(P) - 1] = P[-1]
    pts = []
    for s in seg:
        if s[0] == 'p':
            L = np.linalg.norm(s[2] - s[1]); n = max(2, int(L / .5))
            pts += [s[1] + (s[2] - s[1]) * x for x in np.linspace(0, 1, n)[:-1]]
        else:
            _, p, q, c, ang, r = s; a0 = math.atan2(*(p - c)[::-1]); n = max(4, int(abs(ang) * r / .5))
            pts += [c + r * np.array([math.cos(a0 + ang * x), math.sin(a0 + ang * x)]) for x in np.linspace(0, 1, n)[:-1]]
    pts.append(P[-1]); pts = np.array(pts)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
    return pts, s, seg

pts, s, seg = osa(UZLY)
# staničení řídicích bodů = nejbližší bod osy k uzlu (u oblouků střed oblouku)
P = np.array([u[:2] for u in UZLY], float)
_st = [0.]
for k in range(1, len(P)):
    lo = np.searchsorted(s, _st[-1]); _st.append(s[lo + np.argmin(np.linalg.norm(pts[lo:] - P[k], axis=1)[:max(1, int(80 / .5))]) if False else lo + np.argmin(np.linalg.norm(pts[lo:lo + 2000] - P[k], axis=1))])
def stan(k):
    return _st[k]
z = np.interp(s, [stan(k) + o for k, o, _ in ZRIZ], [v for _, _, v in ZRIZ])
# osa brány F → GM
gs = np.linspace(0, 18, 37)[1:]; pts = np.vstack([pts, F + gs[:, None] * GDIR]); s = np.r_[s, s[-1] + gs]
z = np.r_[z, z[-1] + .14 * gs]
hd = np.degrees(np.arctan2(*np.gradient(pts, axis=0).T[::-1]))
nrm = np.stack([-np.sin(np.radians(hd)), np.cos(np.radians(hd))], 1)
T0 = t(*pts.T); TL = t(*(pts + 2 * nrm).T); TR = t(*(pts - 2 * nrm).T)
eA, eL, eR = z - T0, z - TL, z - TR
gr = np.gradient(z, s) * 100
# most: západní konec = první bod od řeky na západ, kde terén ≥ mostovka
xw = np.arange(-40, -130, -.5); tw = t(xw, np.full_like(xw, -78.))
W = np.array([xw[np.argmax(tw >= DECK)], -78.])
out = {}
print(f'most: W {W} terén {float(t(*W)):.1f} → E (-18,-78) terén {float(t(-18,-78)):.1f}; délka {np.linalg.norm(W-[-18,-78]):.1f} m; mostovka {DECK}')
print(f'osa od E opěry k GM: {s[-1]:.1f} m, převýšení {z[-1]-z[0]:.2f} m, s mostem {s[-1]+np.linalg.norm(W-[-18,-78]):.1f} m')
print(f'sklon: max {gr.max():.1f} %, min {gr.min():.1f} %; >16,5 % celkem {np.sum(np.diff(s)[gr[1:]>16.5]):.0f} m')
print(f'násyp osa max {eA.max():.1f} (s={s[eA.argmax()]:.0f}), hrany max {max(eL.max(),eR.max()):.1f}; výkop osa max {-eA.min():.1f} (s={s[eA.argmin()]:.0f}), hrany max {-min(eL.min(),eR.min()):.1f}')
# vnější hrana = nižší terén; výkop na ní znamená zářez/kaňon
outer = np.where(TL < TR, eL, eR); print(f'výkop na vnější (nižší) hraně max {-outer.min():.1f} m')
# obraty a ohyby: změna směru v okně 40 m
turns = []; i = 0
while i < len(s):
    j = np.searchsorted(s, s[i] + 40); j = min(j, len(s) - 1)
    dd = np.abs(((hd[i:j + 1] - hd[i] + 180) % 360) - 180)
    if dd.max() > 120: k = i + dd.argmax(); turns.append((round(s[k]), *np.round(pts[k], 0), round(float(dd.max())))); i = np.searchsorted(s, s[k] + 20)
    else: i += 4
print('obraty (>120° na 40 m):', turns)
for k in range(1, len(UZLY) - 1):
    a, b, c = P[k - 1], P[k], P[k + 1]; u, v = b - a, c - b
    print(f'  uzel {k} {tuple(P[k].round(0))}: změna směru {math.degrees(math.acos(np.clip(u@v/np.linalg.norm(u)/np.linalg.norm(v),-1,1))):.0f}°, r {UZLY[k][2]} m, z {np.interp(stan(k), s, z):.1f}, terén {float(t(*P[k])):.1f}')
# nesousední úseky: odstup a sklon terénu mezi nimi
from itertools import combinations
idx = np.arange(0, len(pts), 6); best = []
for a, b in combinations(idx, 2):
    if abs(s[a] - s[b]) < 60: continue
    d = np.linalg.norm(pts[a] - pts[b])
    if d < 25: best.append((d, a, b))
best.sort(); seen = []
for d, a, b in best[:200]:
    if any(abs(s[a] - x) < 30 and abs(s[b] - y) < 30 for x, y in seen): continue
    seen.append((s[a], s[b])); dz = abs(z[a] - z[b])
    print(f'  blízká ramena s={s[a]:.0f}/{s[b]:.0f}: {d:.1f} m, dz {dz:.1f} m → {math.degrees(math.atan2(dz,d)):.0f}°')
# palba/dohled: paprsek z věže (z 24, ochoz nástavby) a koruny jádra (z 7) na hlavu (z+1,7)
obs = [(3.7 + 7 * math.cos(a), -4.4 + 7 * math.sin(a), 24.) for a in np.linspace(0, 2 * math.pi, 12, endpoint=False)]
obs += [(x, -8.5, 7.) for x in np.arange(-12, 30, 4)] + [(-13.5, y, 7.) for y in np.arange(-6, 38, 6)]
def vidi(o, p):
    o = np.array(o); p = np.array(p); L = np.linalg.norm(p[:2] - o[:2]); n = int(L)
    if n < 10: return True
    q = o + (p - o) * np.linspace(0, 1, n)[:, None]; q = q[8:-3]
    return bool(np.all(q[:, 2] > t(q[:, 0], q[:, 1]) - .3))
vis = np.array([any(vidi(o, (*pts[k], z[k] + 1.7)) for o in obs) for k in range(0, len(pts), 4)])
ss = s[::4]; run = 0; worst = 0
for v, ds in zip(vis, np.r_[0, np.diff(ss)]):
    run = 0 if v else run + ds; worst = max(worst, run)
print(f'dohled z věže/koruny (jen terén): {vis.mean()*100:.0f} % bodů, nejdelší nekrytý úsek {worst:.0f} m')
hid = np.diff(np.r_[0, (~vis).astype(int), 0]); print('  nekryté úseky s:', [(round(ss[a]), round(ss[min(b, len(ss)) - 1])) for a, b in zip(np.where(hid == 1)[0], np.where(hid == -1)[0])])
for nm, a, b in [('R1', 0, stan(2)), ('R2', stan(2), stan(5) - 12), ('O1', stan(5) - 12, stan(5) + 12), ('R3', stan(5) + 12, stan(6) - 8), ('O2', stan(6) - 8, stan(6) + 8), ('R4', stan(6) + 8, s[-1] - 18), ('brána', s[-1] - 18, s[-1])]:
    m = (s >= a) & (s <= b); print(f'  {nm}: s {a:.0f}–{b:.0f} ({b-a:.0f} m), z {z[m][0]:.1f} → {z[m][-1]:.1f}, sklon {np.ptp(z[m])/(b-a)*100:.1f} %, násyp max {eA[m].max():.1f}/{max(eL[m].max(), eR[m].max()):.1f}, výkop max {-eA[m].min():.1f}/{-min(eL[m].min(), eR[m].min()):.1f}')
dmax = np.max(np.min(np.linalg.norm(pts[:, None, :] - np.array(obs)[None, :, :2], axis=2), axis=1))
print(f'nejvzdálenější bod osy od pozorovatele {dmax:.0f} m')
json.dump({'pozn': '016 v2: osa z trasa_016.py (terén 014b paprskem); x,y,z po 0,5 m; most zvlášť',
           'most': [W.tolist(), [-18, -78]], 'mostovka': DECK, 'uzly': UZLY[:-1] + [[*F.round(2), 0]],
           'osa': np.c_[pts, z].round(2)[::4].tolist()},
          open(__file__.rsplit('/', 1)[0] + '/trasa-body.json', 'w'))
np.save(__file__.rsplit('/', 1)[0] + '/varianty/A_osa.npy', np.c_[s, pts, z, T0, TL, TR])
