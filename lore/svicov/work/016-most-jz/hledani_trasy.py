"""016 v3: hledání trasy most JZ → F (osa brány) na referenčním rastru (teren_bez_cest.py).

python hledani_trasy.py RASTR.npz MOSTOVKA NASYP VYKOP T HP [K=13] > vystup.json
Jádro je hledani.c (A*, přeloží se samo gcc -O2 do dočasné složky). Rastr 3 m, x −60…150, y −150…60
(bez omezení y ≤ 0). Zákaz S-ohybu: po zatáčce jedním směrem je opačná zatáčka možná až po K rovných
krocích (13 kroků ≥ 39 m). Násyp/výkop se hlídá proti min/max terénu v kruhu r 2 m kolem osy.
Start: buňky u paty svahu (x −30…−5, y −100…−40, terén mostovka −12…+1); cena startu = délka mostu + 40.
"""
import json, os, struct, subprocess, sys, tempfile
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from teren_paprsek import Teren
t = Teren(sys.argv[1]); deck, NASYP, VYKOP, T, HP = map(float, sys.argv[2:7])
K = int(sys.argv[7]) if len(sys.argv) > 7 else 13
G, DZ, Wt = 3., .25, 2.
gm = np.array([23.778, -6.948]); ax = np.array([0.32769518, 0.9447835]); F = gm - 18 * ax; zF = -7 - 18 * .14
xs = np.arange(-60, 151, G); ys = np.arange(-150, 61, G); gx, gy = np.meshgrid(xs, ys)
ring = [(0, 0)] + [(2 * np.cos(a), 2 * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 8, endpoint=False)]
S = np.stack([t(gx + a, gy + b) for a, b in ring]); Hc, Hmin, Hmax = S[0], S.min(0), S.max(0)
mask = ((gx > -30) & (gx < 75) & (gy > -16)) | (Hc < -87.5)
XMAX = float(os.getenv('XMAX', '1e9')); mask |= gx > XMAX          # volitelně: jen jižní bok (varianta se serpentinou)
# do 8 m od obrysu staveb (x −13…36, y ≥ −13,6) výkop nejvýš 1 m: skála 014b před lícem zůstane
vyk = np.where((gx > -21) & (gx < 44) & (gy > -22), 1., VYKOP)
start = []
for j, y in enumerate(ys):
    xw = np.arange(-40, -140, -.5); tw = t(xw, np.full_like(xw, y))
    if not (tw >= deck).any(): continue
    west = xw[np.argmax(tw >= deck)]
    for i, x in enumerate(xs):
        if -30 <= x <= -5 and -100 <= y <= -40 and deck - 12 <= Hc[j, i] <= deck + 1 and not mask[j, i]:
            start.append((i, j, float(x - west + 40)))
tmp = tempfile.mkdtemp()
exe = os.path.join(tmp, 'hledani'); subprocess.run(['gcc', '-O2', '-o', exe, os.path.join(D, 'hledani.c'), '-lm'], check=True)
with open(os.path.join(tmp, 'in.bin'), 'wb') as f:
    f.write(struct.pack('4i', len(xs), len(ys), K, len(start)))
    f.write(struct.pack('11f', G, DZ, deck, NASYP, VYKOP, Wt, T, (F[0] - xs[0]) / G, (F[1] - ys[0]) / G, zF, HP))
    for a in (Hc, Hmin, Hmax): f.write(a.astype('<f4').tobytes())
    f.write(mask.astype('u1').tobytes()); f.write(vyk.astype('<f4').tobytes())
    for i, j, c in start: f.write(struct.pack('iif', i, j, c))
subprocess.run([exe, os.path.join(tmp, 'in.bin'), os.path.join(tmp, 'out.txt')], check=True)
L = open(os.path.join(tmp, 'out.txt')).read().split('\n')
par = dict(mostovka=deck, nasyp=NASYP, vykop=VYKOP, T=T, HP=HP, K=K)
if L[0].startswith('NENALEZENO'):
    print(json.dumps(dict(nalezeno=False, **par))); sys.exit()
body = [[float(xs[int(i)]), float(ys[int(j)]), deck + int(k) * DZ, float(Hc[int(j), int(i)]), float(Hmin[int(j), int(i)]), float(Hmax[int(j), int(i)])]
        for i, j, d, k in (l.split() for l in L[1:] if l)]
print(json.dumps(dict(nalezeno=True, cena=float(L[0].split()[1]), body=body, **par)))
