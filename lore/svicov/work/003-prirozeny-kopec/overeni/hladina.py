"""Criterion 10: no dry ground below the local reference level on the whole sheet (x -230..430, y -460..500),
outside the fixed channel d <= 8 units. Base grid step 2, a grid shifted by half a step, then step 0.125
around the lowest margins and just outside the channel along the whole axis. Writes mereni/hladina.txt.
The level always belongs to the nearest segment of the axis. Criterion 11 (runoff) is not checked.
Since fix 1a (work/DECISIONS.md) a shallow strip beyond d = 8 may lie below the level; its limits are checked by
pas.py, the counts here include it."""
import sys, math
sys.dont_write_bytecode = True
from model import *
ns = load(); S = ns['SOUTH']
X0, X1, Y0, Y1, D = GRID
CH, TOL = 8.0, 1e-6
lines = []
def P(*a): lines.append(' '.join(str(x) for x in a)); print(lines[-1], flush=True)
def grid(off):
    return [(X0 + off + i * D, Y0 + off + j * D) for j in range(int((Y1 - Y0 - off) / D) + 1)
            for i in range(int((X1 - X0 - off) / D) + 1)]
allrows = []
def run(label, pts_):
    v = sample2(ns, pts_)
    rows = [(r[0] - r[4], p, r[2]) for p, r in zip(pts_, v) if r[2] > CH]
    allrows.extend(rows)
    report(label, rows)
    return rows
def report(label, rows):
    bad = [r for r in rows if r[0] < -TOL]
    m = min(rows)
    P(f'{label}: {len(rows)} vzorků mimo koryto, pod hladinou {len(bad)}; nejmenší rezerva H − L = {m[0]:.2e} u {m[1][0]:.3f};{m[1][1]:.3f} (d = {m[2]:.3f} j.)')
P('Od opravy 1a je za d = 8 povolený mělký pruh pod hladinou (nejvýš 0,105 kroku); meze ověřuje pas.py.')
base = run('základní mřížka, krok 2 j.', grid(0.0))
run('posunutá mřížka o 1 j.', grid(1.0))
low = sorted(allrows)[:60]
far_low = sorted(r for r in allrows if r[2] > 20)[:20]
fine = {(round(p[0] + i / 8, 3), round(p[1] + j / 8, 3)) for _, p, _ in low + far_low
        for i in range(-16, 17) for j in range(-16, 17)}
fine = [p for p in fine if X0 <= p[0] <= X1 and Y0 <= p[1] <= Y1]
run('zahuštění 0,125 j. kolem 60 nejnižších míst a 20 nejnižších dál než 20 j. od osy', fine)
edge = []
for k in range(int((S.s[-1] - S.s[0] - 2) / 0.25) + 1):
    s = S.s[0] + 1 + k * 0.25; c = S.point_at(s); a = S.point_at(s - 0.7); b = S.point_at(s + 0.7)
    t = ((b[0] - a[0]) / math.dist(a, b), (b[1] - a[1]) / math.dist(a, b))
    for sg in (1, -1):
        for d in (8.001, 8.05, 8.25, 9.0, 12.0):
            q = (c[0] - t[1] * sg * d, c[1] + t[0] * sg * d)
            if X0 <= q[0] <= X1 and Y0 <= q[1] <= Y1: edge.append(q)
run('podél celé osy těsně za korytem (d = 8,001 … 12 j., krok 0,25 j.)', edge)
P('\n## oblasti (všechny vzorky dohromady)')
for label, pred in (('sever (y < −380)', lambda x, y: y < -380), ('okolí (−20; −460), poloměr 40 j.', lambda x, y: math.dist((x, y), (-20, -460)) <= 40),
                    ('východ (x ≥ 260, 140 < y)', lambda x, y: x >= 260 and y > 140), ('SV (x ≥ 260, y ≤ 140)', lambda x, y: x >= 260 and y <= 140),
                    ('kraj listu (do 2 j. od hranice)', lambda x, y: min(x - X0, X1 - x, y - Y0, Y1 - y) <= 2)):
    rows = [r for r in allrows if pred(*r[1])]
    report(label, rows)
    far = [r for r in rows if r[2] > 20]
    if far: report('   z toho dál než 20 j. od osy', far)
v = sample2(ns, [(-20.0, -460.0)])[0]
P(f'bod (−20; −460): H {v[0]:.4f}, H0 {v[1]:.4f}, L {v[4]:.4f}, H − L {v[0] - v[4]:.4f}, d {v[2]:.2f} j.')
base0 = [(r[1] - r[4]) for r in sample2(ns, grid(0.0)) if r[2] > CH]
P(f'pro srovnání stav 001 na základní mřížce: pod hladinou {sum(x < -TOL for x in base0)} vzorků, nejnižší H0 − L = {min(base0):.4f}')
open(os.path.join(OUT, 'mereni', 'hladina.txt'), 'w').write('\n'.join(lines) + '\n')
