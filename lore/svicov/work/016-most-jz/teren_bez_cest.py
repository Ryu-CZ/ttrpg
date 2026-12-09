"""016 v3: referenční terén = příroda se skálou (014b po skala.py) BEZ zemních prací cest 014/015.

python teren_bez_cest.py PRACOVNI_SLOZKA VYSTUP.npz
- Zkopíruje model3d do PRACOVNI_SLOZKA/model3d (zbytek repa jako odkazy); model3d v repu se nemění.
- V kopii krajina.py uloží mřížku Z těsně před a po doprava.py (jen hlavní běh, ne reference).
  Export běží jako --teren=014b. Cesta 015 se v tomto režimu nespouští.
- Reference = Z před doprava.py (bez obálky traverzu, bez grade_bed přístupu a vesnice).
  Jen v areálu hradu (x −20…66, y > −14, přechod 4 m) se bere 014b: jádro, předhradí a rampa ke G1,
  tj. hradní stavby, ne přístupová cesta.
- Výstup: X, Y (1 m, x −130…150, y −170…60), Z = reference, Z014b = stav 014b, W = váha 014b.
"""
import os, shutil, subprocess, sys
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
work, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
m3 = work / 'model3d'
if m3.exists(): shutil.rmtree(m3)
m3.mkdir(parents=True)
for p in (REPO / 'model3d').iterdir():
    if p.suffix in ('.blend', '.glb') or p.name in ('out', '__pycache__', '.cache'): continue
    (shutil.copytree if p.is_dir() else shutil.copy2)(p, m3 / p.name)
(m3 / '.cache').mkdir()
for p in REPO.iterdir():
    if p.name != 'model3d' and not (work / p.name).exists(): (work / p.name).symlink_to(p)
k = (m3 / 'krajina.py').read_text()
hook = "exec(Path('cesta_015.py' if cesta_015 else 'doprava.py').read_text())\n"
assert k.count(hook) == 1, 'krajina.py: řádek s doprava.py nenalezen'
dump = "if not reference_only and os.getenv('SVICOV_016_DUMP'): np.savez(os.getenv('SVICOV_016_DUMP')+'_%s.npz',X=xs,Y=ys,Z=Z)\n"
(m3 / 'krajina.py').write_text(k.replace(hook, dump % 'pred' + hook + dump % 'po'))
env = dict(os.environ, SVICOV_TEREN='014b', PYTHONDONTWRITEBYTECODE='1', SVICOV_016_DUMP=str(work / 'z'))
subprocess.run([sys.executable, '-B', 'export.py'], cwd=m3, env=env, check=True, stdout=subprocess.DEVNULL)

def rastr(f, gx, gy):
    d = np.load(f); X, Y, Z = d['X'], d['Y'], d['Z']
    i = np.clip(np.searchsorted(X, gx) - 1, 0, len(X) - 2); j = np.clip(np.searchsorted(Y, gy) - 1, 0, len(Y) - 2)
    u = (gx - X[i]) / (X[i + 1] - X[i]); v = (gy - Y[j]) / (Y[j + 1] - Y[j])
    return (Z[j, i] * (1 - u) + Z[j, i + 1] * u) * (1 - v) + (Z[j + 1, i] * (1 - u) + Z[j + 1, i + 1] * u) * v

xs, ys = np.arange(-130, 151, 1.), np.arange(-170, 61, 1.)
gx, gy = np.meshgrid(xs, ys)
pred, po = rastr(work / 'z_pred.npz', gx, gy), rastr(work / 'z_po.npz', gx, gy)
sm = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
W = sm((gy + 14) / 4 + .5) * sm((gx + 20) / 4 + .5) * sm((66 - gx) / 4 + .5)
Z = pred * (1 - W) + po * W
np.savez_compressed(out, X=xs, Y=ys, Z=Z, Z014b=po, W=W)
d = Z - po
print(f'reference: {out}; |ref − 014b| > 1 m na {np.mean(abs(d) > 1) * 100:.0f} % okna, '
      f'násep cest až {-d.min():.1f} m, odkop až {d.max():.1f} m; (5,−65): ref {Z[105, 135]:.1f}, 014b {po[105, 135]:.1f}')
