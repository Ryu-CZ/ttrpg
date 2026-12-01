"""Independent samples of H0 (final height field of task 001), review 1 finding 7. The generator is read from git
commit 59a84bf (before task 003), not from the working tree. Writes vzorky-h0.csv next to this file: base grid of
the sheet (step 4 units), points used by the checks and the d = 8 channel edge. Heights in contour steps.
Usage: python3 vzorky-h0.py"""
import contextlib, io, os, sys, math, csv, subprocess, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REV = '59a84bf'
PARAMS = 't=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4 south=1'.split()
def git(path): return subprocess.run(['git', '-C', ROOT, 'show', f'{REV}:./{path}'], check=True, capture_output=True).stdout
with tempfile.TemporaryDirectory() as tmp:
    for name in ('maps/nastroje/terrain.py', 'maps/nastroje/jih.py', 'maps/svicov-tom-plan.excalidraw'):
        open(os.path.join(tmp, os.path.basename(name)), 'wb').write(git(name))
    ns = {'__name__': 'terrain', '__file__': os.path.join(tmp, 'terrain.py')}
    src = open(ns['__file__']).read().split('HF = SOUTH.H if SOUTH else H')[0]
    sys.argv = ['terrain.py', os.path.join(tmp, 'svicov-tom-plan.excalidraw'), os.devnull] + PARAMS
    sys.path.insert(0, tmp)
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, 'terrain.py', 'exec'), ns)
    S = ns['SOUTH']
    pts = [('mrizka', x, y) for y in range(-460, 501, 4) for x in range(-230, 431, 4)]
    pts += [(n, x, y) for n, x, y in (
        ('vrchol', 43.0, -52.0), ('studna', 78.666667, -154.666667), ('brana-G1', 213.24, -223.24),
        ('brana-G2', 182.52, -243.29), ('revize-pas', -29.0, -438.0), ('revize-predhradi', 177.5, -195.5),
        ('pas-nejnize', -135.186, -182.563), ('kontrola-sever', -20.0, -460.0))]
    for k in range(int((S.s[-1] - S.s[0] - 2) / 2) + 1):
        s = S.s[0] + 1 + 2 * k; c = S.point_at(s); a = S.point_at(s - 0.35); b = S.point_at(s + 0.35); l = math.dist(a, b)
        for sg in (1, -1):
            x, y = c[0] - sg * (b[1] - a[1]) / l * 8, c[1] + sg * (b[0] - a[0]) / l * 8
            if -230 <= x <= 430 and -460 <= y <= 500: pts.append(('hrana-d8', round(x, 6), round(y, 6)))
    out = os.path.join(HERE, 'vzorky-h0.csv')
    with open(out, 'w', newline='') as f:
        w = csv.writer(f, delimiter=';'); w.writerow(['skupina', 'x', 'y', 'H0', 'd_od_osy', 'hladina'])
        for n, x, y in pts:
            d, s, _ = S.nearest((x, y))
            w.writerow([n, x, y, f'{S.H((x, y)):.9f}', f'{d:.6f}', f'{S.level(s):.9f}'])
print(f'{len(pts)} vzorků z {REV} -> {out}')
