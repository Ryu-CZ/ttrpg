"""Control sections (criterion 7): rezy/*.svg + .png + .csv and a location map rezy/poloha.png.
Horizontal metres = sketch units x 0.12; vertical "m" only under the working estimate 1 contour step = 1 m.
Horizontal and vertical drawing scales are equal. Needs rsvg-convert."""
import sys, math, subprocess, textwrap
sys.dont_write_bytecode = True
from model import *
t, S, jih = load()
M = 0.12; R = os.path.join(OUT, 'rezy')
def lerp(a, b, u): return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
def perp(s, d0, d1):
    """cross section at arc length s: from d0 on the castle side to d1 on the far side"""
    c = S.point_at(s); tg = jih.unit(S.point_at(s - 3), S.point_at(s + 3)); n = (-tg[1], tg[0])
    if S.far(jih.add(c, n, 5)): n = (-n[0], -n[1])            # n points to the castle side
    return [jih.add(c, n, d0), jih.add(c, n, -d1)], c
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;')
locs = []
WRAP = 85                                                     # characters per line of the explanations
def cut(key, title, poly, marks=(), level=None, deck=None, old=True, note=''):
    lens = [math.dist(a, b) for a, b in zip(poly, poly[1:])]; total = sum(lens)
    def at(a):
        for (p, q), L in zip(zip(poly, poly[1:]), lens):
            if a <= L + 1e-9: return lerp(p, q, a / L)
            a -= L
        return poly[-1]
    n = int(total) + 1
    aa = [total * k / n for k in range(n + 1)]
    new = [(a * M, S.H(at(a))) for a in aa]; base = [(a * M, t['H'](at(a))) for a in aa]
    with open(f'{R}/{key}.csv', 'w') as f:
        f.write('vzdalenost_m;x;y;povrch_novy;povrch_dosavadni;referencni_hladina_nejblizsiho_bodu_osy\n')
        for (m, h), (_, o), a in zip(new, base, aa):
            p = at(a); f.write(f'{m:.3f};{p[0]:.2f};{p[1]:.2f};{h:.4f};{o:.4f};{S.level(S.nearest(p)[1]):.4f}\n')
    hs = [h for _, h in new] + ([h for _, h in base] if old else []) + ([level] if level is not None else []) + ([0] if deck else [])
    lo, hi = math.floor(min(hs)) - 2, math.ceil(max(hs)) + 3
    px = min(40.0, 1500 / (total * M), 800 / (hi - lo)); x0, y0 = 90, 90
    sub = textwrap.wrap('výšky ve vrstevnicových krocích (≈ m jen při pracovním převodu 1 krok = 1 m); vodorovně i svisle stejné měřítko', WRAP)
    leg = 'hnědě nový povrch modelu' + (', šedě čárkovaně dosavadní' if old else '') + (f', modře tečkovaně referenční hladina v ose {level:.3f} (rozsah vody neurčen)' if level is not None else '') + (', černě mostovka' if deck else '')
    foot = textwrap.wrap(leg, WRAP) + textwrap.wrap(note, WRAP)
    y0 += 20 * (len(sub) - 1)                                   # text lines move the graph down, its scale stays
    W, Ht = int(max(total * M * px + 130, 960)), int((hi - lo) * px + y0 + 75 + 20 * len(foot))
    X = lambda m: x0 + m * px; Y = lambda h: y0 + (hi - h) * px
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Ht}" font-family="sans-serif" font-size="15"><rect width="100%" height="100%" fill="white"/>',
         f'<text x="20" y="30" font-size="20">{esc(title)}</text>'] + [
         f'<text x="20" y="{55 + 20 * i}" fill="#555">{esc(v)}</text>' for i, v in enumerate(sub)]
    stepv = 1 if px > 25 else 2 if px > 12 else 5
    for h in range(lo - lo % stepv, hi + 1, stepv):
        if h < lo: continue
        o.append(f'<line x1="{x0}" y1="{Y(h)}" x2="{X(total*M)}" y2="{Y(h)}" stroke="#ddd"/><text x="{x0-8}" y="{Y(h)+5}" text-anchor="end">{h}</text>')
    stepm = 2 if total * M < 25 else 5
    for m in range(0, int(total * M) + 1, stepm):
        o.append(f'<line x1="{X(m)}" y1="{Y(lo)}" x2="{X(m)}" y2="{Y(lo)+6}" stroke="#000"/><text x="{X(m)}" y="{Y(lo)+24}" text-anchor="middle">{m} m</text>')
    line = lambda pts_, style: o.append(f'<polyline fill="none" {style} points="' + ' '.join(f'{X(m):.1f},{Y(h):.1f}' for m, h in pts_) + '"/>')
    if old: line(base, 'stroke="#999" stroke-width="1.5" stroke-dasharray="6,5"')
    if level is not None: line([(0, level), (total * M, level)], 'stroke="#1971c2" stroke-width="1.2" stroke-dasharray="2,4"')
    line(new, 'stroke="#9c6644" stroke-width="3"')
    if deck:
        line([(deck[0] * M, 0), (deck[1] * M, 0)], 'stroke="#000" stroke-width="5"')
        o.append(f'<text x="{X((deck[0]+deck[1])/2*M)}" y="{Y(0)-10}" text-anchor="middle">mostovka 0,00 (14 m); konstrukce a dno pod ní neurčeny</text>')
    for a, txt in marks:
        m = a * M; h = S.H(at(a))
        o.append(f'<line x1="{X(m)}" y1="{y0}" x2="{X(m)}" y2="{Y(lo)}" stroke="#c00" stroke-width="0.8" stroke-dasharray="3,3"/><text x="{X(m)+3}" y="{y0+14+(marks.index((a,txt))%3)*18}" fill="#c00">{esc(txt)} ({h:.2f})</text>')
    o += [f'<text x="20" y="{Y(lo) + 55 + 20 * i}">{esc(v)}</text>' for i, v in enumerate(foot)]
    o.append('</svg>')
    open(f'{R}/{key}.svg', 'w').write('\n'.join(o))
    subprocess.run(['rsvg-convert', f'{R}/{key}.svg', '-o', f'{R}/{key}.png'], check=True)
    locs.append((key[0].upper(), poly))
    print(key, f'délka {total*M:.2f} m, povrch {min(h for _,h in new):.2f} .. {max(h for _,h in new):.2f}')

# A: western gorge, y = -140, from the far side to the courtyard wall
poly = [(-230.0, -140.0), (-60.0, -140.0)]
foot = min(((x / 10, t['H']((x / 10, -140))) for x in range(-1800, -1100) if S.nearest((x / 10, -140))[0] < 0.3), key=lambda q: S.nearest((q[0], -140))[0])[0]
cut('a-zapadni-rokle', 'A  Západní rokle, y = -140 (od západu k hradbě)', poly, marks=[(foot + 230, 'osa řeky'), (foot + 230 - 46, 'hrana terasy')],
    level=S.level(0), note='Hradní strana je od 0,96 m od osy shodná s dosavadním modelem; mění se úzké koryto a protější strana.')
# B: southern bank at J3
sj = S.nearest((0.0, 278.0))[1]
poly, c = perp(sj, 130, 150)
cut('b-jizni-breh-j3', 'B  Jižní břeh u J3, kolmo na osu (vlevo hradní strana, vpravo protější)', poly,
    marks=[(130, 'osa řeky'), (175, 'hrana terasy')], level=S.level(sj))
# C: road axis
road = [jih.ROAD_G, jih.AN, jih.B, jih.AV, jih.ROAD_END]
L1 = math.dist(road[0], road[1]); L2 = L1 + jih.DECK_LEN
cut('c-cesta-most', 'C  Osa cesty G - Aₙ - B - Aᵥ - (98; 448)', road, marks=[(0, 'G'), (L1, 'Aₙ'), (L1 + jih.DECK_LEN / 2, 'B'), (L2, 'Aᵥ')],
    level=S.level(S.sB), deck=(L1, L2), note='Pod mostovkou hnědá čára = model terénu v ose mostu (není to zaměřené dno).')
# D: terrace, perpendicular to the river 120 units upstream of the bridge
st = S.sB - 120
poly, c = perp(st, 0, 175)
cut('d-terasa-kolmo-na-reku', 'D  Příčný profil horní terasy, kolmo na osu 14 m nad mostem proti proudu', poly,
    marks=[(0, 'osa řeky'), (jih.D_BANK, 'hrana terasy')], level=S.level(st))
# E: terrace across the road, 20 units beyond the village abutment
c = jih.add(jih.AV, jih.U, 20)
poly = [jih.add(c, jih.V, -150), jih.add(c, jih.V, 150)]
cut('e-terasa-pres-cestu', 'E  Horní terasa napříč cestou, 2,4 m za Aᵥ (od západu k východu)', poly, marks=[(150, 'cesta')], old=True)
# location map
d = json.load(open(os.path.join(ROOT, V1)))
env = dict(os.environ, RS='0.5')
subprocess.run([sys.executable, '-I', os.path.join(TOOLS, 'render.py'), os.path.join(ROOT, V1), f'{R}/poloha.png'], check=True)
s = open(f'{R}/poloha.svg').read().replace('</svg>', '')
for k, poly in locs:
    p = ' '.join(f'{4*x},{4*y}' for x, y in poly)
    s += f'<polyline points="{p}" fill="none" stroke="#e03131" stroke-width="7" stroke-dasharray="24,10"/>'
    q = poly[0] if k != 'C' else poly[-1]
    s += f'<text x="{4*q[0]-45}" y="{4*q[1]+(50 if k=="C" else 0)}" font-size="60" font-family="sans-serif" fill="#e03131">{k}</text>'
open(f'{R}/poloha.svg', 'w').write(s + '</svg>')
subprocess.run(['rsvg-convert', '-w', '1400', f'{R}/poloha.svg', '-o', f'{R}/poloha.png'], check=True)
