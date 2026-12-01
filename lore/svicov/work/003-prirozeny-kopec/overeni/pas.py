"""Fix 1a, the strip along the channel: H == H0 for d <= 8; beyond it the ground may lie below the local level only
where H0 on the d = 8 edge (same foot on the axis) already does, and by at most 0.105 step. Compared with the frozen
model of kontrola/pred-opravou-1/. Sheet only (x -230..430, y -460..500). Writes mereni/pas.txt and mereni/pas-pod.csv."""
import sys, math, csv
sys.dont_write_bytecode = True
import model
from model import *
CH, TOL, LIMIT, WMAX = 8.0, 1e-6, 0.105, 4.0
X0, X1, Y0, Y1, D = GRID
lines = []
def P(*a): lines.append(' '.join(str(x) for x in a)); print(lines[-1], flush=True)
def on_sheet(p): return X0 <= p[0] <= X1 and Y0 <= p[1] <= Y1
ns = load(); S = ns['SOUTH']; HL = ns['HILL']
def rays(step):
    for k in range(int((S.s[-1] - S.s[0] - 2) / step) + 1):
        s = S.s[0] + 1 + k * step; c = S.point_at(s); a = S.point_at(s - 0.35); b = S.point_at(s + 0.35); l = math.dist(a, b)
        n = (-(b[1] - a[1]) / l, (b[0] - a[0]) / l)
        for sg in (1, -1): yield c, (sg * n[0], sg * n[1])
def points(step, offs):
    out = [(c[0] + n[0] * o, c[1] + n[1] * o) for c, n in rays(step) for o in offs]
    return [p for p in out if on_sheet(p)]
grid2 = [(X0 + i * D / 2, Y0 + j * D / 2) for j in range(int((Y1 - Y0) / D * 2) + 1) for i in range(int((X1 - X0) / D * 2) + 1)]
grid2 = [p for p in grid2 if S.nearest(p)[0] <= 20]

P('## uvnitř koryta (d ≤ 8): H − H0')
inner = points(0.25, [k * 0.25 for k in range(32)] + [7.861, 7.99, 7.999999, 8.0]) + grid2 + [(-29.0, -438.0)]
v = sample2(ns, inner)
rows = [(abs(r[0] - r[1]), p, r[2]) for p, r in zip(inner, v) if r[2] <= CH]
w = max(rows)
P(f'{len(rows)} vzorků: max |H − H0| {w[0]:.2e} u {w[1][0]:.3f};{w[1][1]:.3f} (d = {w[2]:.3f}); nad 1e-6: {sum(r[0] > TOL for r in rows)}')
r = sample2(ns, [(-29.0, -438.0)])[0]
P(f'bod z revize (−29; −438): d {r[2]:.3f}, H − H0 {r[0] - r[1]:+.2e}')

P('\n## za d = 8: vzorky pod místní hladinou (H − L < −1e-6)')
offs = [8.000001, 8.001, 8.01] + [8.0 + k * 0.05 for k in range(1, 101)]
outer = points(0.25, offs) + [p for p in grid2]
v = sample2(ns, outer)
out = [(r[0] - r[4], p, r) for p, r in zip(outer, v) if r[2] > CH]
bad = [t for t in out if t[0] < -TOL]
foot = []
for m, p, r in bad:
    d, s, f = S.nearest(p); k = CH / d
    foot.append((f[0] + (p[0] - f[0]) * k, f[1] + (p[1] - f[1]) * k))
fv = sample2(ns, foot)
edge = [q[1] - q[4] for q in fv]                      # H0 - L on the channel edge of the same foot
P(f'vzorkování: po 0,25 j. podél osy, obě strany, d = 8,000001; 8,001; 8,01; 8,05 … 13 po 0,05; k tomu mřížka 1 j. do d = 20')
P(f'vzorků za d = 8: {len(out)}, pod hladinou: {len(bad)}')
m = min(out)
P(f'nejnižší rezerva H − L = {m[0]:.5f} kroku u {m[1][0]:.3f};{m[1][1]:.3f} (d = {m[2][2]:.6f} j.)')
w = max(bad, key=lambda t: t[2][2])
P(f'největší šířka pásu: {w[2][2] - CH:.3f} j. ({(w[2][2] - CH) * M:.3f} m) u {w[1][0]:.3f};{w[1][1]:.3f} (H − L {w[0]:.2e})')
P(f'pod hladinou, kde H0 na hranici d = 8 pod hladinou neleží (≥ −1e-6): {sum(e >= -TOL for e in edge)}')
P(f'pod hladinou hlouběji než H0 na hranici (H − L < H0hr − L − 1e-6): {sum(t[0] < e - TOL for t, e in zip(bad, edge))}')
P(f'hlouběji než {LIMIT} kroku: {sum(t[0] < -LIMIT for t in out)}')
for lab, far in (('protější strana', True), ('hradní strana', False)):
    part = [t for t in bad if bool(S.far(t[1])) == far]
    if part: P(f'{lab}: {len(part)} vzorků, nejnižší {min(part)[0]:.5f}, největší šířka {max(t[2][2] for t in part) - CH:.3f} j.')
P(f'rozsah: x {min(t[1][0] for t in bad):.1f} až {max(t[1][0] for t in bad):.1f}, y {min(t[1][1] for t in bad):.1f} až {max(t[1][1] for t in bad):.1f}')
P(f'vzorků za d = 12 pod hladinou: {sum(t[2][2] > CH + WMAX for t in bad)}')
with open(os.path.join(OUT, 'mereni', 'pas-pod.csv'), 'w', newline='') as f:
    c = csv.writer(f, delimiter=';'); c.writerow(['x', 'y', 'd', 'H_minus_L', 'H0_minus_L_na_d8'])
    c.writerows([f'{t[1][0]:.3f}', f'{t[1][1]:.3f}', f'{t[2][2]:.6f}', f'{t[0]:.6f}', f'{e:.6f}'] for t, e in zip(bad, edge))

P('\n## spojitost na d = 8 a d = 12 (rozdíl H při ± 1e-5 j., krok 0,25 j.)')
for off in (8.0, 12.0):
    a = [(c[0] + n[0] * (off - 1e-5), c[1] + n[1] * (off - 1e-5)) for c, n in rays(0.25)]
    b = [(c[0] + n[0] * (off + 1e-5), c[1] + n[1] * (off + 1e-5)) for c, n in rays(0.25)]
    va, vb = sample2(ns, a), sample2(ns, b)
    k = max((k for k in range(len(a)) if on_sheet(a[k])), key=lambda k: abs(va[k][0] - vb[k][0]))
    P(f'd = {off:g}: největší rozdíl {abs(va[k][0] - vb[k][0]):.2e} u {a[k][0]:.3f};{a[k][1]:.3f}')
al = [S.point_at(S.s[0] + 1 + k * 0.25) for k in range(int((S.s[-1] - S.s[0] - 2) / 0.25))]
cr = []
for c, n in rays(0.5):
    q = [(c[0] + n[0] * (8 + k * 0.05), c[1] + n[1] * (8 + k * 0.05)) for k in range(101)]
    if on_sheet(q[0]) and on_sheet(q[-1]): cr.append(q)
def steps(m_ns):
    v = sample2(m_ns, [p for q in cr for p in q]); best = (0.0, None)
    for i, q in enumerate(cr):
        for k in range(100):
            j = i * 101 + k; g = abs(v[j + 1][0] - v[j][0]) / 0.05
            if g > best[0]: best = (g, q[k])
    return best
new_steps = steps(ns)

P('\n## proti stavu před opravou (kontrola/pred-opravou-1)')
g1 = [(X0 + i * D, Y0 + j * D) for j in range(int((Y1 - Y0) / D) + 1) for i in range(int((X1 - X0) / D) + 1)]
cmp_pts = g1 + points(0.5, [4 + k * 0.25 for k in range(49)])
new = sample2(ns, cmp_pts)
corr = max((abs(HL.correction(p)), p) for p in outer + inner)
corr_stats = (HL.stats['raised_nodes'], HL.stats['max'][0])
model.TOOLS = os.path.join(OUT, 'kontrola', 'pred-opravou-1', 'nastroje')
old_ns = model.load()
old = sample2(old_ns, cmp_pts)
P(f'H0 shodné: max rozdíl {max(abs(a[1] - b[1]) for a, b in zip(new, old)):.2e}')
for lab, pred in (('d ≤ 6', lambda d: d <= 6), ('6 < d ≤ 8', lambda d: 6 < d <= 8), ('8 < d ≤ 12', lambda d: 8 < d <= 12), ('d > 12', lambda d: d > 12)):
    part = [(a[0] - b[0], p) for a, b, p in zip(new, old, cmp_pts) if pred(a[2])]
    lo, hi = min(part), max(part)
    P(f'{lab}: {len(part)} vzorků, H nové − staré {lo[0]:+.5f} ({lo[1][0]:.2f};{lo[1][1]:.2f}) až {hi[0]:+.5f} ({hi[1][0]:.2f};{hi[1][1]:.2f}); změněných > 1e-6: {sum(abs(x[0]) > TOL for x in part)}')
o = steps(old_ns)
P(f'největší sklon napříč pásem d 8–13 (krok 0,05 j.), krok/j.: před {o[0]:.4f} u {o[1][0]:.1f};{o[1][1]:.1f}, nyní {new_steps[0]:.4f} u {new_steps[1][0]:.1f};{new_steps[1][1]:.1f}')
P(f'odtoková korekce v pásu do d = 20: max {corr[0]:.2e} u {corr[1][0]:.2f};{corr[1][1]:.2f}; na celé mřížce zvednuto uzlů {corr_stats[0]}, max {corr_stats[1]:.3f} (před opravou {old_ns["HILL"].stats["raised_nodes"]}, {old_ns["HILL"].stats["max"][0]:.3f})')
open(os.path.join(OUT, 'mereni', 'pas.txt'), 'w').write('\n'.join(lines) + '\n')
