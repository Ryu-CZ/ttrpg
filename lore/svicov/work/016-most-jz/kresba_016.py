"""016: trasa.png — půdorys (stínovaný terén 014b z paprsku, vrstevnice 5 m) a podélný profil varianty A.
python kresba_016.py RASTR.npz OSA.npy  varianty/A_osa.npy → trasa.png (trasa.svg je mezivýsledek)
"""
import base64, json, subprocess, sys
import numpy as np
D = __file__.rsplit('/', 1)[0]
r = np.load(sys.argv[1]); X, Y, Z = r['X'], r['Y'], r['Z']
A = np.load(sys.argv[2]); s, x, y, z, T0, TL, TR = A.T
S = 3.                                                   # px na metr
W, H = len(X) * S, len(Y) * S
gy, gx = np.gradient(Z); sh = np.clip(.55 + .45 * (gx - gy) / np.hypot(1, np.hypot(gx, gy)) * 1.2, 0, 1)
img = (sh * (.55 + .45 * np.clip((Z + 95) / 100, 0, 1)) * 255)[::-1]
k = np.floor(Z / 5)[::-1]; c = np.zeros_like(k, bool); c[:-1] |= k[:-1] != k[1:]; c[:, :-1] |= k[:, :-1] != k[:, 1:]
img[c] *= .7; img[(Z < -87.5)[::-1]] = 150
tmp = '/tmp/' if False else D + '/.k016'
open(tmp + '.pgm', 'wb').write(b'P5 %d %d 255\n' % (len(X), len(Y)) + img.astype(np.uint8).tobytes())
subprocess.run(['magick', tmp + '.pgm', '-filter', 'triangle', '-resize', '%dx%d!' % (W, H), tmp + '.png'], check=True)
b64 = base64.b64encode(open(tmp + '.png', 'rb').read()).decode()
def P(px, py): return (px - X[0]) * S, (Y[-1] - py) * S
def path(xs, ys): return 'M' + ' L'.join('%.1f,%.1f' % P(a, b) for a, b in zip(xs, ys))
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W+20:.0f}" height="{H+330:.0f}" font-family="DejaVu Sans" font-size="12">',
     '<rect width="100%" height="100%" fill="white"/>', f'<g transform="translate(10,10)"><image width="{W}" height="{H}" href="data:image/png;base64,{b64}"/>']
col = {'B': '#2b6cb0', 'C': '#b7791f', 'D': '#6b46c1'}
for v in 'BCD':
    b = np.array(json.load(open(D + f'/varianty/{v}.json'))['body'])
    o.append(f'<path d="{path(b[:,0], b[:,1])}" fill="none" stroke="{col[v]}" stroke-width="2" stroke-dasharray="5 4"/>')
    o.append('<text x="%.0f" y="%.0f" fill="%s" font-weight="bold">%s</text>' % (*P(*b[len(b) // 3, :2]), col[v], v))
tb = json.load(open(D + '/trasa-body.json')); (wx, wy), (ex, ey) = tb['most']
o.append(f'<path d="{path([wx, ex], [wy, ey])}" stroke="black" stroke-width="7"/><path d="{path([wx, ex], [wy, ey])}" stroke="#d69e2e" stroke-width="4"/>')
o.append(f'<path d="{path(x, y)}" fill="none" stroke="#c53030" stroke-width="4"/>')
for st in range(0, int(s[-1]), 50):
    i = np.searchsorted(s, st); px, py = P(x[i], y[i])
    o.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="3.5" fill="white" stroke="#c53030"/><text x="{px+5:.0f}" y="{py-4:.0f}" font-size="11">{st}</text>')
for lab, (lx, ly) in {'O1': (120, 26), 'O2': (-2, -76), 'most −78': (-75, -72), 'F': (20, -28), 'věž': (0, -2), 'řeka': (-52, -120)}.items():
    px, py = P(lx, ly); o.append(f'<text x="{px:.0f}" y="{py:.0f}" font-weight="bold">{lab}</text>')
tc = P(3.708, -4.404); o.append(f'<circle cx="{tc[0]:.0f}" cy="{tc[1]:.0f}" r="{7.25*S:.0f}" fill="none" stroke="black" stroke-width="2"/>')
o.append(f'<text x="8" y="{H-8:.0f}" font-size="13">016 v2: A červeně (most −78, 2 obraty); čárkovaně B (−74, 3 obr.), C (1 obr., násypy do 17 m), D (−70, 2 obr.).</text>'
     f'<text x="8" y="{H-26:.0f}" font-size="13">Terén 014b paprskem, vrstevnice po 5 m, sever nahoře, čísla = staničení od východní opěry [m].</text></g>')
# profil
px0, py0, pw, ph = 50, H + 30, W - 60, 270
zmin, zmax = -95, 0
def Q(a, b): return px0 + a / s[-1] * pw, py0 + (zmax - b) / (zmax - zmin) * ph
o.append(f'<rect x="{px0}" y="{py0}" width="{pw:.0f}" height="{ph}" fill="#f7fafc" stroke="#999"/>')
for zz in range(-90, 1, 10):
    a, b = Q(0, zz); o.append(f'<line x1="{a:.0f}" x2="{a+pw:.0f}" y1="{b:.0f}" y2="{b:.0f}" stroke="#ddd"/><text x="{a-36:.0f}" y="{b+4:.0f}">{zz}</text>')
for st in range(0, int(s[-1]) + 1, 50):
    a, b = Q(st, zmin); o.append(f'<text x="{a-8:.0f}" y="{b+15:.0f}">{st}</text>')
lo = np.minimum(TL, TR); hi = np.maximum(TL, TR)
o.append('<path d="M' + ' L'.join('%.1f,%.1f' % Q(a, b) for a, b in zip(np.r_[s, s[::-1]], np.r_[lo, hi[::-1]])) + 'Z" fill="#a0aec0" opacity=".6"/>')
o.append('<path d="M' + ' L'.join('%.1f,%.1f' % Q(a, b) for a, b in zip(s, T0)) + '" fill="none" stroke="#4a5568" stroke-width="1.5"/>')
o.append('<path d="M' + ' L'.join('%.1f,%.1f' % Q(a, b) for a, b in zip(s, z)) + '" fill="none" stroke="#c53030" stroke-width="2.5"/>')
o.append(f'<text x="{px0+8}" y="{py0+16}">Profil A: niveleta (červeně), terén 014b na ose (čára) a na hranách lavice ±2 m (plocha)</text>')
o.append('</svg>')
open(D + '/trasa.svg', 'w').write('\n'.join(o))
subprocess.run(['rsvg-convert', '-o', D + '/trasa.png', D + '/trasa.svg'], check=True)
for e in ('.pgm', '.png'): __import__('os').remove(tmp + e)
