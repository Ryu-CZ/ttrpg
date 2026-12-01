# Run from the task folder with an empty cache dir (model.py does not restore layer 8 from its cache):
#   TMPDIR=$(mktemp -d) ~/.venvs/svicov/bin/python overeni/cesta.py
# inner road G -> end: final H (with sraz.py) against fix 1a (H before layer 8) and H0 (task 001)
import sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, 'overeni')
from model import *
ns = load(); S = ns['SOUTH']; HL = ns['HILL']
assert HL.bluff and HL.bluff.grid, 'layer 8 missing (stale cache)'
H = HL.H; H0 = S.H; H1 = lambda p: HL.A(p) + HL.correction(p)
v = plan(V1); inner = pts(v['e-cesta']); G = pts(v['e-cesta-vnejsi'])[0]
if math.dist(inner[-1], G) < math.dist(inner[0], G): inner = inner[::-1]
print('spoj v G: %.4f j.' % math.dist(G, inner[0]))
al = along(inner, 0.1)
for lab, f in (('po', H), ('1a', H1), ('H0', H0)):
    z = [f(p) for _, p in al]
    L = al[-1][0] * M
    top = -1e9; drop = 0.0
    for h in z: drop = max(drop, top - h); top = max(top, h)
    win = []; j = 0
    for k, (a, _) in enumerate(al):
        while al[j][0] < a - 1 / M: j += 1
        d = (a - al[j][0]) * M
        if d > 0.9: win.append(((z[k] - z[j]) / d * 100, al[k][1]))
    mx = max(win, key=lambda t: t[0])
    print(f'{lab}: délka {L:.2f} m, {z[0]:.4f} -> {z[-1]:.4f}, průměr {(z[-1]-z[0])/L*100:.2f} %, max na 1 m {mx[0]:.1f} % u {mx[1][0]:.0f};{mx[1][1]:.0f}, min na 1 m {min(win)[0]:.1f} %, protispád {drop:.2e}')
    if lab == 'po': zn = z
    else:
        d = [a - b for a, b in zip(zn, z)]
        print(f'  po − {lab}: {min(d):+.4f} .. {max(d):+.4f}')
