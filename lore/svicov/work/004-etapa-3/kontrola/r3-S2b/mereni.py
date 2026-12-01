"""S2b check: arcade arches of the view w and heights in B-B. Run from maps/nastroje: m_s2b.py <terrain> <tmp dir>"""
import contextlib, io, math, os, runpy, sys
os.environ['ETAPY'] = 'etapa3.py'
TER, TMP = sys.argv[1], sys.argv[2]
sys.argv = ['draw.py', TER, os.path.join(TMP, 'v3.excalidraw')]
with contextlib.redirect_stdout(io.StringIO()): V = runpy.run_path(os.path.abspath('draw.py'))
a, b = V['LQ_ARCH'][1]; pts = V['_warch'](a, b)[1:-1]; m = (a + b) / 2; spr, apx = V['LQ_SPR'], V['LQ_APX']
left = pts[:len(pts) // 2 + 1]
def circle3(p, q, r):
    (ax, ay), (bx, by), (cx, cy) = p, q, r
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax*ax + ay*ay) * (by - cy) + (bx*bx + by*by) * (cy - ay) + (cx*cx + cy*cy) * (ay - by)) / d
    uy = ((ax*ax + ay*ay) * (cx - bx) + (bx*bx + by*by) * (ax - cx) + (cx*cx + cy*cy) * (bx - ax)) / d
    return ux, uy
cx, cy = circle3(left[0], left[len(left) // 2], left[-1]); R = math.dist((cx, cy), left[0])
print('svetlost', round(b - a, 3), '| patka', round(left[0][1], 3), '| hrot', round(left[-1][1], 3))
print('stred leveho oblouku: od osy', round(cx - m, 4), 'm, vyska', round(cy, 4), '| R', round(R, 4),
      '| max odchylka od kruznice', round(max(abs(math.dist((cx, cy), p) - R) for p in left), 6))
print('zlom v hrotu', round(2 * math.degrees(math.asin((cx - m) / R)), 1), 'deg')
h = (b - a) / 2
def height(inset): return spr + math.sqrt(R * R - (inset - h - (cx - m)) ** 2)
half = V['LQ_PW'] / 2; but = (V['LQ_WBUT'][1][0][1] - V['LQ_WBUT'][1][0][0]) / 2
print('viditelny zacatek za operakem', round(height(but - half), 3))
print('od ostenI do vysky 2,0 m', round(h + (cx - m) - math.sqrt(R * R - (2.0 - spr) ** 2), 3), 'm')
Qv, M1, k = V['Qv'], V['M1'], V['QK']; y0 = Qv(0, 0)[1]
L = {l[0]: l[1] for l in V['EXTRA_LINES']}
for i in ('q-klenba', 'q-pilir', 'q-pilir-patka'):
    hs = [(y0 - y) / (M1 * k) for x, y in L[i]]; print(i, round(min(hs), 3), round(max(hs), 3))
bd = [g for n, g, s in V['NEW_BODIES'] if n == 'rez5b-zed-dvur'][0].bounds
print('dvorni zed rez od', round((y0 - bd[3]) / (M1 * k), 3), '| tram mezipatra od', V['LQ_MB0'])
print('koty:', [t[3] for t in V['EXTRA_TEXT'] if t[0].startswith(('q-kota-t', 'w-kota-t')) and ('oblouk' in t[3])])
