"""Post-process: remove hachures, redraw walls as solid masonry (poché) with slight
irregularity, open gate passages where the green path crosses, add labels."""
import json, math, random, sys

SRC, OUT = sys.argv[1], sys.argv[2]
d = json.load(open(SRC))
els = [e for e in d['elements'] if not e.get('isDeleted')]

PATH = [(146, 264), (195.5, 73.5), (240, -110), (210, -237), (97, -263), (43, -52)]

# ---------- geometry helpers ----------
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def mul(a, k): return (a[0] * k, a[1] * k)
def norm(a):
    l = math.hypot(*a); return (a[0] / l, a[1] / l)
def lnorm(dv): return (-dv[1], dv[0])          # left normal
def dot(a, b): return a[0] * b[0] + a[1] * b[1]
def cross(a, b): return a[0] * b[1] - a[1] * b[0]
def dist_line(p, a, dv): return cross(dv, sub(p, a))   # signed, dv unit
def proj(p, a, dv): return add(a, mul(dv, dot(sub(p, a), dv)))
def intersect(a, da, b, db):
    den = cross(da, db)
    if abs(den) < 1e-9: return add(a, mul(da, dot(sub(b, a), da)))  # parallel
    t = cross(sub(b, a), db) / den
    return add(a, mul(da, t))

# spec -> (point on centreline, unit dir, thickness)
def pair(o1, o2, i1, i2):
    dv = norm(sub(o2, o1))
    s1, s2 = dist_line(i1, o1, dv), dist_line(i2, o1, dv)
    t = abs(s1 + s2) / 2
    n = lnorm(dv); sg = 1 if s1 + s2 > 0 else -1
    return (add(o1, mul(n, sg * t / 2)), dv, t)
def center(p1, p2, t): return (p1, norm(sub(p2, p1)), t)
def face(p1, p2, side, t):
    dv = norm(sub(p2, p1)); sg = 1 if dist_line(side, p1, dv) > 0 else -1
    return (add(p1, mul(lnorm(dv), sg * t / 2)), dv, t)

# ---------- smooth noise for irregular faces ----------
class Noise:
    def __init__(self, seed):
        r = random.Random(seed)
        self.w = [(r.uniform(22, 70), r.uniform(0, 6.3), r.uniform(0.6, 1)) for _ in range(3)] + \
                 [(r.uniform(6, 11), r.uniform(0, 6.3), 0.25)]
    def __call__(self, s):
        return sum(a * math.sin(s * 2 * math.pi / wl + ph) for wl, ph, a in self.w) / 2.2

def soften(spec, target, k=0.35):
    c, dv, t = spec
    return (c, dv, target + k * (t - target))

def noisify(face, nz, amp, sign):
    out = [face[0]]; s = 0.0
    for a, b in zip(face, face[1:]):
        L = math.dist(a, b)
        if L < 1e-6: continue
        dv = norm(sub(b, a)); nl = lnorm(dv)
        steps = max(1, int(L / 2.5))
        for k in range(1, steps + 1):
            q = add(a, mul(sub(b, a), k / steps))
            off = amp * nz(s + L * k / steps) * sign
            out.append(add(q, mul(nl, off)) if k < steps else q)
        s += L
    # perturb the kept vertices too, lightly
    return out

def build_run(specs, start, end, gates=False, ext=0.0, seed=0, amp=None):
    n = len(specs)
    V = [proj(start, specs[0][0], specs[0][1])]
    V += [intersect(specs[i - 1][0], specs[i - 1][1], specs[i][0], specs[i][1]) for i in range(1, n)]
    V.append(proj(end, specs[-1][0], specs[-1][1]))
    V[0] = add(V[0], mul(specs[0][1], -ext)); V[-1] = add(V[-1], mul(specs[-1][1], ext))
    S = [0.0]
    for i in range(n): S.append(S[-1] + math.dist(V[i], V[i + 1]))
    L = S[-1]
    gaps = []
    if gates:
        for i in range(n):
            for j in range(len(PATH) - 1):
                a, b, c, e = V[i], V[i + 1], PATH[j], PATH[j + 1]
                r, s_ = sub(b, a), sub(e, c); den = cross(r, s_)
                if abs(den) < 1e-9: continue
                t = cross(sub(c, a), s_) / den; u = cross(sub(c, a), r) / den
                if 0 <= t <= 1 and 0 <= u <= 1: gaps.append(S[i] + t * (S[i + 1] - S[i]))
    GW = 11.0
    cuts, pos = [], 0.0
    for g in sorted(gaps): cuts.append((pos, g - GW / 2)); pos = g + GW / 2
    cuts.append((pos, L))
    def seg_of(s): return min(n - 1, max(i for i in range(n) if S[i] <= s + 1e-9))
    def at(s):
        i = seg_of(s); return add(V[i], mul(sub(V[i + 1], V[i]), (s - S[i]) / (S[i + 1] - S[i])))
    polys = []
    for pi, (s0, s1) in enumerate(cuts):
        if s1 - s0 < 1: continue
        i0, i1 = seg_of(s0), seg_of(s1 - 1e-6)
        faces = []
        for sg in (1, -1):
            f = [add(at(s0), mul(lnorm(specs[i0][1]), sg * specs[i0][2] / 2))]
            for k in range(i0 + 1, i1 + 1):
                sa, sb = specs[k - 1], specs[k]
                f.append(intersect(add(sa[0], mul(lnorm(sa[1]), sg * sa[2] / 2)), sa[1],
                                   add(sb[0], mul(lnorm(sb[1]), sg * sb[2] / 2)), sb[1]))
            f.append(add(at(s1), mul(lnorm(specs[i1][1]), sg * specs[i1][2] / 2)))
            tmean = sum(sp[2] for sp in specs) / n
            am = amp if amp is not None else min(0.4, 0.045 * tmean)
            faces.append(noisify(f, Noise(seed * 10 + pi * 2 + (sg > 0)), am, sg))
        polys.append(faces[0] + faces[1][::-1])
    return polys

def clip_half(poly, p, nrm):
    """keep the part of polygon where dot(x-p, nrm) >= 0"""
    out = []
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        da, db = dot(sub(a, p), nrm), dot(sub(b, p), nrm)
        if da >= 0: out.append(a)
        if (da >= 0) != (db >= 0):
            t = da / (da - db); out.append(add(a, mul(sub(b, a), t)))
    return out

def ring(c, rx_o, ry_o, rx_i, ry_i, seed, amp=0.35, n=180):
    no, ni = Noise(seed), Noise(seed + 7)
    per = 2 * math.pi * (rx_o + ry_o) / 2
    outer = [(c[0] + (rx_o + amp * no(per * k / n)) * math.cos(2 * math.pi * k / n),
              c[1] + (ry_o + amp * no(per * k / n)) * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]
    inner = [(c[0] + (rx_i + amp * ni(per * k / n)) * math.cos(-2 * math.pi * k / n),
              c[1] + (ry_i + amp * ni(per * k / n)) * math.sin(-2 * math.pi * k / n)) for k in range(n + 1)]
    return outer + inner

# ---------- walls (coordinates read from the user's plan) ----------
P = []
C1, C2, C3 = 9.5, 8.0, 6.5     # target thickness: core enceinte, core/bailey wall, bailey buildings
P += build_run([
    soften(pair((-32, -18), (-81, -48), (-27, -25), (-69, -52)), C1),
    soften(pair((-81, -48), (-99, -116), (-70, -52), (-90, -124)), C1),
    soften(pair((-96, -143), (-37, -243), (-90, -124), (-27, -241)), C1),
    soften(pair((-36, -244), (37, -312), (-25, -243), (45, -307)), C1),
    soften(pair((51, -315), (201, -293), (44, -308), (198, -286)), C1),
    face((201, -292), (240, -247), (200, -250), 8.0),
], start=(-24, -14), end=(240, -247), ext=3, seed=1)
P += build_run([
    soften(pair((112, 54), (137, 48), (109, 46), (133, 40)), C2),
    soften(pair((140, 45), (140, -61), (132, 37), (133, -62)), C2),
    soften(pair((139, -61), (183, -197), (134, -66), (176, -195)), C2),
], start=(100, 52), end=(180.5, -197.5), ext=2, seed=2)
P += build_run([center((180, -197), (237, -242), 7.0)], start=(180, -197), end=(237, -242),
               ext=3, gates=True, seed=3)
P += build_run([center((178, -197), (176.5, -226), 6.0), center((177, -228), (199, -289), 6.0)],
               start=(178, -197), end=(199, -289), ext=2, gates=True, seed=4)
P += build_run([
    soften(pair((240, -246), (271, -98), (238, -243), (268, -100)), 3.0, 0),
    soften(pair((270, -98), (262, -79), (267, -100), (259, -79)), 3.0, 0),
], start=(239, -247), end=(259, -76), ext=1.5, seed=5, amp=0.15)
P += build_run([
    soften(pair((257, -78), (299, -75), (255, -73), (293, -69)), C3),
    soften(pair((301, -74), (266, 97), (292, -67), (262, 85)), C3),
    soften(pair((264, 99), (227, 82), (260, 87), (231, 75)), C3),
    center((230, 82), (219, 73), 6.5),
], start=(257, -76), end=(222, 71), ext=2, seed=6)
P += build_run([soften(pair((234, 5), (250, -58), (240, 8), (256, -57)), C3)], start=(237, 7), end=(253, -58), seed=7)
P += build_run([soften(pair((280, -9), (258, -14), (277, -3), (256, -9)), 5.0)], start=(282, -6), end=(257, -11), seed=8)
P += build_run([soften(pair((140, 43), (173, 50), (140, 48), (170, 55)), 5.5)], start=(136, 46), end=(172, 52), seed=10)
P += build_run([pair((-48, -191), (-6, -167), (-51, -188), (-8, -163))], start=(-50, -190), end=(-7, -165), seed=11, amp=0.12)
P += build_run([pair((-25, -240), (18, -215), (-22, -243), (20, -218))], start=(-24, -242), end=(19, -217), seed=12, amp=0.12)
P += build_run([center((117, -233), (175, -226), 3.0)], start=(117, -233), end=(176, -226), seed=13, amp=0.1)
# main gatehouse: solid block with a passage along the path
GATE = [(174, 42), (226.5, 51), (230.5, 73.5), (170.5, 65.5)]
pS, pN = (194.3, 69.0), (202.0, 46.8)
gdir = norm(sub(pN, pS)); gn = lnorm(gdir); gm = mul(add(pS, pN), 0.5); HW = 5.5
for sg in (1, -1):
    part = clip_half(GATE, add(gm, mul(gn, sg * HW)), mul(gn, sg))
    # densify + irregular edges
    pts = []
    for i in range(len(part)):
        a_, b_ = part[i], part[(i + 1) % len(part)]
        pts += noisify([a_, b_], Noise(40 + i + (sg > 0) * 10), 0.3, 1)[:-1]
    P.append(pts)
tower = ring((30.9, 36.7), 80.6, 84.4, 70.6, 74.3, seed=20)

# ---------- assemble ----------
WALL_IDS = ('1aun 5oVZ 6taw 78WA 9fZV 9LV5 aey2 aVKT cGfF eRt4 eWV7 F7M9 FnE0 g4AY gTlQ HMcz ihVM j_sy jtG2 '
            'JvHV K9Si lVJg M9uN OnMX pb0Z Pmsw PRmd pzru qe8D QMA_ rzYh T2m5 uCSp uurb vhTj VMV8 vxr3 WpT3 '
            'Xgch yGVS yKm5 3SWm 40xS -4kj 6dso 6Gq0 6uaz 9t_0 afI4 eD0C falh fEix fWOh IUBN JkXZ JLJR jrph '
            'LdiP NSRv RIvs XHXL z1uA 1feA Q_ru').split()
def is_wall(e): return any(e['id'].startswith(w) for w in WALL_IDS)
def is_hachure(e):
    return (e['type'] == 'line' and e['strokeColor'] == '#1e1e1e' and e['strokeWidth'] == 1
            and e['strokeStyle'] == 'solid' and not e['id'].startswith('4tAc'))
removed = [e['id'][:4] for e in els if is_wall(e)]
assert len(removed) == len(WALL_IDS), (len(removed), len(WALL_IDS))
keep = [e for e in els if not is_wall(e) and not is_hachure(e)]

digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
FILL = '#262626'
def poly_el(i, pts, key):
    pts = [(round(x, 2), round(y, 2)) for x, y in pts]; pts.append(pts[0])
    x0, y0 = pts[0]; xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return {"id": f"zdivo-{i}", "type": "line", "x": x0, "y": y0, "width": max(xs) - min(xs),
            "height": max(ys) - min(ys), "angle": 0, "strokeColor": FILL, "backgroundColor": FILL,
            "fillStyle": "solid", "strokeWidth": 0.5, "strokeStyle": "solid", "roughness": 0,
            "opacity": 100, "groupIds": ["zdivo"], "frameId": None, "index": key, "roundness": None,
            "seed": 5000 + i, "version": 1, "versionNonce": 6000 + i, "isDeleted": False,
            "boundElements": [], "updated": 1795995000000, "created": 1795995000000, "link": None,
            "locked": False, "points": [[round(x - x0, 2), round(y - y0, 2)] for x, y in pts],
            "startBinding": None, "endBinding": None, "startArrowhead": None, "endArrowhead": None,
            "polygon": True}
walls = [poly_el(i, p, 'b' + digits[(i + 1) // 62] + digits[(i + 1) % 62]) for i, p in enumerate(P + [tower])]

def txt(i, x, y, s, fs, key, color="#9c6644", angle=0, group="vrstevnice-teren"):
    return {"id": i, "type": "text", "x": x, "y": y, "width": len(s) * fs * 0.55, "height": fs * 1.25,
            "angle": angle, "strokeColor": color, "backgroundColor": "transparent", "fillStyle": "solid",
            "strokeWidth": 1, "strokeStyle": "solid", "roughness": 0, "opacity": 100,
            "groupIds": [group] if group else [], "frameId": None, "index": key, "roundness": None,
            "seed": 9001, "version": 1, "versionNonce": 9002, "isDeleted": False, "boundElements": [],
            "updated": 1795995000000, "created": 1795995000000, "link": None, "locked": False,
            "text": s, "fontSize": fs, "fontFamily": 5, "textAlign": "left", "verticalAlign": "top",
            "containerId": None, "originalText": s, "lineHeight": 1.25, "autoResize": True}

contours = [e for e in keep if e['id'].startswith('vrst-')]
rest = [e for e in keep if not e['id'].startswith('vrst-')]
for e in rest:
    if e['id'].startswith('51chL4'):          # "brána" label: move out of the gatehouse
        e['x'], e['y'], e['angle'] = 150, 60, 0.159
labels = [txt("vrst-vrchol", 50, -78, "▲ vrchol", 9, "a1W"),
          txt("vrst-legenda", -200, 318, "Vrstevnice: návrh terénu, stejný výškový krok (bez měřítka), silnější každá pátá.", 9, "a1X"),
          txt("popis-zahrada", 164, -124, "zahrada", 5.5, "a1Y", color="#1e1e1e", group=None)]
d['elements'] = contours + labels + walls + rest
ix = [e['index'] for e in d['elements']]
assert ix == sorted(ix), 'index order'
json.dump(d, open(OUT, 'w'), ensure_ascii=False, indent=1)
print('walls', len(walls), 'removed old', len(removed), 'total', len(d['elements']))
