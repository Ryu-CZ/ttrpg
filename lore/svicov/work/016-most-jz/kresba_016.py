"""016 hrubý návrh: trasa.png — půdorys (čistý terén bez zemních prací cest, vrstevnice 5 m) a profil
surových lomových tras z hledání. python kresba_016.py varianty/ref_bez_cest.npz V1 V2 V3 → trasa.png"""
import base64, json, subprocess, sys
import numpy as np
D = __file__.rsplit('/', 1)[0]
r = np.load(sys.argv[1]); X, Y, Z = r['X'], r['Y'], r['Z']
mi = (X >= -100) & (X <= 150); mj = (Y >= -130) & (Y <= 50); X, Y, Z = X[mi], Y[mj], Z[np.ix_(mj, mi)]
S = 3.; W, H = len(X) * S, len(Y) * S
gy, gx = np.gradient(Z); sh = np.clip(.55 + .45 * (gx - gy) / np.hypot(1, np.hypot(gx, gy)) * 1.2, 0, 1)
img = (sh * (.55 + .45 * np.clip((Z + 95) / 100, 0, 1)) * 255)[::-1]
k = np.floor(Z / 5)[::-1]; c = np.zeros_like(k, bool); c[:-1] |= k[:-1] != k[1:]; c[:, :-1] |= k[:, :-1] != k[:, 1:]
img[c] *= .65; img[(Z < -87.5)[::-1]] = 150
t = D + '/.k016'
open(t + '.pgm', 'wb').write(b'P5 %d %d 255\n' % (len(X), len(Y)) + img.astype(np.uint8).tobytes())
subprocess.run(['magick', t + '.pgm', '-filter', 'triangle', '-resize', '%dx%d!' % (W, H), t + '.png'], check=True)
b64 = base64.b64encode(open(t + '.png', 'rb').read()).decode()
def P(a, b): return (a - X[0]) * S, (Y[-1] - b) * S
PH = 300; o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W+20:.0f}" height="{H+PH+90:.0f}" font-family="DejaVu Sans" font-size="12">',
     '<rect width="100%" height="100%" fill="white"/>', f'<g transform="translate(10,10)"><image width="{W}" height="{H}" href="data:image/png;base64,{b64}"/>']
col = ['#c53030', '#2b6cb0', '#6b46c1']; V = [np.array(json.load(open(D + f'/varianty/{v}.json'))['body']) for v in sys.argv[2:]]
for n, (v, b) in enumerate(zip(sys.argv[2:], V)):
    o.append(f'<path d="M' + ' L'.join('%.1f,%.1f' % P(*p) for p in b[:, :2]) + f'" fill="none" stroke="{col[n]}" stroke-width="3" stroke-opacity=".85"/>')
    o.append('<text x="%.0f" y="%.0f" fill="%s" font-weight="bold" font-size="15">%s</text>' % (*P(*b[len(b) // 4, :2]), col[n], v))
    xw = b[0, 0] - np.arange(0, 80); tw = np.interp(xw, X, Z[np.searchsorted(Y, b[0, 1])]); w = xw[np.argmax(tw < b[0, 2] - .01)] if (tw < b[0, 2]).any() else b[0, 0]
    o.append('<path d="M%.1f,%.1f L%.1f,%.1f" stroke="#d69e2e" stroke-width="5"/>' % (*P(w - 64 if w == b[0, 0] else w, b[0, 1]), *P(*b[0, :2])))
o.append('<circle cx="%.0f" cy="%.0f" r="5" fill="yellow" stroke="black"/>' % P(17.88, -23.95))
for lab, (lx, ly) in {'F': (21, -27), 'věž': (0, -2), 'předhradí': (40, 20), 'řeka': (-75, -110), 'most (žlutě)': (-95, -70)}.items():
    o.append('<text x="%.0f" y="%.0f" font-weight="bold">%s</text>' % (*P(lx, ly), lab))
tc = P(3.708, -4.404); o.append(f'<circle cx="{tc[0]:.0f}" cy="{tc[1]:.0f}" r="{7.25*S:.0f}" fill="none" stroke="black" stroke-width="2"/>')
o.append(f'<text x="8" y="{H-10:.0f}">Čistý terén (skála, bez zemních prací cest 014/015), vrstevnice 5 m, sever nahoře, 1 px = {1/S:.2f} m.</text>')
px0, py0, pw, zmin, zmax = 50, H + 40, W - 60, -95, 0; smax = max(np.r_[0, np.cumsum(np.hypot(*np.diff(b[:, :2], axis=0).T))][-1] for b in V)
def Q(s, z): return px0 + s / smax * pw, py0 + (zmax - z) / (zmax - zmin) * PH
for zz in range(zmin + 5, zmax + 1, 10):
    a, bq = Q(0, zz); o.append(f'<line x1="{a}" y1="{bq}" x2="{px0+pw}" y2="{bq}" stroke="#ccc"/><text x="{a-40}" y="{bq+4}" font-size="11">{zz}</text>')
for ss in range(0, int(smax) + 1, 50):
    a, bq = Q(ss, zmin); o.append(f'<text x="{a-8}" y="{bq+14}" font-size="11">{ss}</text>')
for n, b in enumerate(V):
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(b[:, :2], axis=0).T))]
    o.append(f'<path d="M' + ' L'.join('%.1f,%.1f' % Q(a, zz) for a, zz in zip(s, b[:, 3])) + f'" fill="none" stroke="{col[n]}" stroke-width="1" stroke-dasharray="3 3"/>')
    o.append(f'<path d="M' + ' L'.join('%.1f,%.1f' % Q(a, zz) for a, zz in zip(s, b[:, 2])) + f'" fill="none" stroke="{col[n]}" stroke-width="2.5"/>')
o.append(f'<text x="{px0}" y="{py0+PH+32}">Profil: plně niveleta, čárkovaně terén pod osou; staničení od východní opěry mostu [m], výška vůči nádvoří [m].</text></g></svg>')
open(t + '.svg', 'w').write('\n'.join(o))
subprocess.run(['rsvg-convert', t + '.svg', '-o', D + '/trasa.png'], check=True)
for e in ('.pgm', '.png', '.svg'): __import__('os').remove(t + e)
