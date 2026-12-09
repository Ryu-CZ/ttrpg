"""016: výška terénu svislým paprskem na skutečnou síť „Skalní ostroh a údolí“.

Použití:
  python teren_paprsek.py SCENA.json RASTR.npz   # rastr 1 m v okně trasy
  from teren_paprsek import Teren; t=Teren('rastr.npz'); t(x, y)
SCENA.json vzniká `export.py` s SVICOV_TEREN=014b (.cache/scena.json). Souřadnice modelu v m,
X na východ, Y na sever. Při více zásazích (převis) se bere nejvyšší, tj. první zásah paprsku shora.
"""
import json, sys
import numpy as np

OKNO = (-130., 150., -170., 60.)   # x0, x1, y0, y1
KROK = 1.0
BUNKA = 2.0

def trojuhelniky(scena, jmeno='Skalní ostroh a údolí'):
    for g, n, k, v, f in json.load(open(scena))['meshes']:
        if n == jmeno:
            v = np.asarray(v, float)
            tri = [];
            for face in f:                       # polygony → vějíř trojúhelníků
                for i in range(1, len(face) - 1):
                    tri.append((face[0], face[i], face[i + 1]))
            return v[np.asarray(tri)]
    raise KeyError(jmeno)

def paprsky(T, Q):
    """T: (n,3,3) trojúhelníky, Q: (m,2) body. Vrací nejvyšší z zásahu (nan bez zásahu)."""
    lo = T[:, :, :2].min(1); hi = T[:, :, :2].max(1)
    i0 = np.floor(lo / BUNKA).astype(int); i1 = np.floor(hi / BUNKA).astype(int)
    buckets = {}
    for t in range(len(T)):
        for a in range(i0[t, 0], i1[t, 0] + 1):
            for b in range(i0[t, 1], i1[t, 1] + 1):
                buckets.setdefault((a, b), []).append(t)
    out = np.full(len(Q), np.nan)
    for k, (x, y) in enumerate(Q):
        c = buckets.get((int(np.floor(x / BUNKA)), int(np.floor(y / BUNKA))))
        if not c: continue
        A, B, C = T[c, 0], T[c, 1], T[c, 2]
        v0 = B[:, :2] - A[:, :2]; v1 = C[:, :2] - A[:, :2]; v2 = np.array([x, y]) - A[:, :2]
        den = v0[:, 0] * v1[:, 1] - v1[:, 0] * v0[:, 1]
        ok = abs(den) > 1e-12
        u = np.where(ok, (v2[:, 0] * v1[:, 1] - v1[:, 0] * v2[:, 1]) / np.where(ok, den, 1), -1)
        w = np.where(ok, (v0[:, 0] * v2[:, 1] - v2[:, 0] * v0[:, 1]) / np.where(ok, den, 1), -1)
        hit = (u >= -1e-9) & (w >= -1e-9) & (u + w <= 1 + 1e-9)
        if hit.any():
            z = A[:, 2] + u * (B[:, 2] - A[:, 2]) + w * (C[:, 2] - A[:, 2])
            out[k] = z[hit].max()
    return out

class Teren:
    """Bilineární čtení rastru z paprsků (rastr 1 m; síť má krok ≈ 1 m)."""
    def __init__(self, path):
        d = np.load(path); self.X, self.Y, self.Z = d['X'], d['Y'], d['Z']
    def __call__(self, x, y):
        X, Y, Z = self.X, self.Y, self.Z
        x = np.asarray(x, float); y = np.asarray(y, float)
        i = np.clip(((x - X[0]) / KROK).astype(int), 0, len(X) - 2)
        j = np.clip(((y - Y[0]) / KROK).astype(int), 0, len(Y) - 2)
        u = (x - X[i]) / KROK; v = (y - Y[j]) / KROK
        return (Z[j, i] * (1 - u) + Z[j, i + 1] * u) * (1 - v) + (Z[j + 1, i] * (1 - u) + Z[j + 1, i + 1] * u) * v

if __name__ == '__main__':
    T = trojuhelniky(sys.argv[1])
    x0, x1, y0, y1 = OKNO
    c = T[:, :, :2].mean(1)
    T = T[(c[:, 0] > x0 - 5) & (c[:, 0] < x1 + 5) & (c[:, 1] > y0 - 5) & (c[:, 1] < y1 + 5)]
    X = np.arange(x0, x1 + KROK / 2, KROK); Y = np.arange(y0, y1 + KROK / 2, KROK)
    gx, gy = np.meshgrid(X, Y)
    Z = paprsky(T, np.c_[gx.ravel(), gy.ravel()]).reshape(gx.shape)
    np.savez_compressed(sys.argv[2], X=X, Y=Y, Z=Z)
    print('rastr', Z.shape, 'bez zásahu', int(np.isnan(Z).sum()))
