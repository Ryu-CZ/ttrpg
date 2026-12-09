"""016: hledání trasy most JZ → F (osa brány) po skutečném terénu 014b (rastr z teren_paprsek.py).

Stav = (buňka 3 m, směr po 45°, výška nivelety po 0,25 m). Krok rovně 3 m nebo šikmo 4,24 m,
změna směru nejvýš 45°; s POLOMER=1 po ní povinně rovný krok (r ≈ 7,8 m). Stoupání na krok: rovně 0,25/0,5 m (8,3/16,7 %),
šikmo 0,5/0,75 m (11,8/17,7 %); vodorovně jen v obratu. Mez: násyp (niveleta − terén) ≤ NASYP,
výkop ≤ VYKOP. Cena = délka + W·(násyp + 0,3·výkop) + T·(otočení po 45°).
Použití: python hledani_trasy.py RASTR.npz MOSTOVKA [NASYP VYKOP T POLOMER] > vystup.json
"""
import heapq, json, math, sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from teren_paprsek import Teren

rastr = sys.argv[1]; deck = float(sys.argv[2])
NASYP = float(sys.argv[3]) if len(sys.argv) > 3 else 6.
VYKOP = float(sys.argv[4]) if len(sys.argv) > 4 else 12.
T = float(sys.argv[5]) if len(sys.argv) > 5 else 15.
POLOMER = int(sys.argv[6]) if len(sys.argv) > 6 else 0
W = 2.; DZ = .25; G = 3.
t = Teren(rastr)
gm = np.array([23.778, -6.948]); ax = np.array([0.32769518, 0.9447835])
F = gm - 18 * ax; zF = -7 - 18 * .14
xs = np.arange(-60, 141, G); ys = np.arange(-150, 1, G)
H = t(*np.meshgrid(xs, ys))[..., None][..., 0]           # H[j,i]

def zakazano(x, y):
    # hradní jádro a předhradí (nad F) a řeka; most je zvlášť
    # jádro, předhradí a jejich okolí (x −30..75, y > −16); F leží těsně pod okrajem
    if -30 < x < 75 and y > -16: return True
    return False

DIRS = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]
def kroky(d):
    return [(0, .5), (1, .25)] if d % 2 == 0 else [(0, .75), (1, .5)]   # (typ, dz)

def zi(z): return int(round((z - deck) / DZ))
# start: východní opěra mostu = buňky u paty srázu, kde terén ≈ mostovka (−12..+1 m)
start = []
for j, y in enumerate(ys):
    for i, x in enumerate(xs):
        if -30 <= x <= -5 and -80 <= y <= -45 and deck - 12 <= H[j, i] <= deck + 1 and not zakazano(x, y):
            span = x - (-37.)                                   # délka od osy řeky
            for d in (0, 1, 7):
                start.append((span * 1.0 + 40, (i, j, d, 0, 0)))
goal_z = zi(zF)
fi, fj = int(round((F[0] - xs[0]) / G)), int(round((F[1] - ys[0]) / G))
dist = {}; prev = {}; pq = []
for c, s in start:
    dist[s] = c; heapq.heappush(pq, (c, s))
best = None
while pq:
    c, s = heapq.heappop(pq)
    if dist.get(s, 1e18) < c: continue
    i, j, d, k, tr = s
    if abs(i - fi) <= 1 and abs(j - fj) <= 1 and abs(k - goal_z) <= 2:
        best = s; break
    for dd in ((0,) if tr and POLOMER else (-1, 0, 1)):
        nd = (d + dd) % 8; dx, dy = DIRS[nd]; ni, nj = i + dx, j + dy
        if not (0 <= ni < len(xs) and 0 <= nj < len(ys)): continue
        x, y = xs[ni], ys[nj]
        if zakazano(x, y): continue
        L = G * math.hypot(dx, dy)
        for _, dz in kroky(nd) + ([(2, 0.)] if dd else []):
            nk = k + int(round(dz / DZ)); z = deck + nk * DZ
            if nk > goal_z + 2: continue
            e = z - H[nj, ni]
            if e > NASYP or -e > VYKOP or H[nj, ni] < -87.5: continue
            nc = c + L + W * (max(0, e) + .3 * max(0, -e)) + T * abs(dd)
            ns = (ni, nj, nd, nk, int(dd != 0))
            if nc < dist.get(ns, 1e18):
                dist[ns] = nc; prev[ns] = s; heapq.heappush(pq, (nc, ns))
if best is None:
    print(json.dumps({'nalezeno': False, 'mostovka': deck, 'nasyp': NASYP, 'vykop': VYKOP})); sys.exit()
path = [best]
while path[-1] in prev: path.append(prev[path[-1]])
path = path[::-1]
pts = [[float(xs[i]), float(ys[j]), deck + k * DZ, float(H[j, i])] for i, j, d, k, _ in path]
print(json.dumps({'nalezeno': True, 'mostovka': deck, 'nasyp': NASYP, 'vykop': VYKOP, 'T': T,
                  'cena': dist[best], 'body': pts}))
