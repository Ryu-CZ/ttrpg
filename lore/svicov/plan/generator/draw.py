"""Svicov plan, professional style: walls as two face lines + hachure fill (Czech castellology
convention, cf. Placek), separate masonry bodies keep their joints, gate passages cut where the
path crosses, rock edge of the garden outcrop, contours clipped under masonry, legend.
Run with the scratchpad venv (shapely)."""
import json, math, random, sys, zlib
from shapely.geometry import Polygon, LineString, Point, MultiPolygon, MultiLineString
from shapely.ops import unary_union, split

SRC, OUT = sys.argv[1], sys.argv[2]
src = open(__file__.replace('draw.py', 'walls.py')).read()
pre = src.split('# ---------- walls (coordinates')[0]
pre = pre.replace("SRC, OUT = sys.argv[1], sys.argv[2]", "").replace("d = json.load(open(SRC))", "") \
         .replace("els = [e for e in d['elements'] if not e.get('isDeleted')]", "")
exec(pre)  # geometry helpers: pair, face, center, soften, build_run, Noise, ...

d = json.load(open(SRC))
ROCK_FACES = d.pop('svicov_rock', [])          # fix 1d: near-vertical faces (sraz.py)
els = [e for e in d['elements'] if not e.get('isDeleted')]

def run(specs, start, end, ext=0.0):
    return [Polygon(p).buffer(0) for p in build_run(specs, start, end, ext=ext, amp=0.0)]

C1, C2, C3 = 9.5, 8.0, 6.5
main = []
main += run([
    soften(pair((-32, -18), (-81, -48), (-27, -25), (-69, -52)), C1),
    soften(pair((-81, -48), (-99, -116), (-70, -52), (-90, -124)), C1),
    soften(pair((-96, -143), (-37, -243), (-90, -124), (-27, -241)), C1),
    soften(pair((-36, -244), (37, -312), (-25, -243), (45, -307)), C1),
    soften(pair((51, -315), (201, -293), (44, -308), (198, -286)), C1),
    face((201, -292), (240, -247), (200, -250), 8.0)], (-24, -14), (240, -247), ext=3)
main += run([
    soften(pair((112, 54), (137, 48), (109, 46), (133, 40)), C2),
    soften(pair((140, 45), (140, -61), (132, 37), (133, -62)), C2),
    soften(pair((139, -61), (183, -197), (134, -66), (176, -195)), C2)], (104.5, 50.5), (180.5, -197.5), ext=2)
main += run([center((180, -197), (237, -242), 7.0)], (180, -197), (237, -242), ext=3)
main += run([center((178, -197), (176.5, -226), 6.0), center((177, -228), (199, -289), 6.0)], (178, -197), (199, -289), ext=2)
stab = []
stab += run([
    soften(pair((257, -78), (299, -75), (255, -73), (293, -69)), C3),
    soften(pair((301, -74), (266, 97), (292, -67), (262, 85)), C3),
    soften(pair((264, 99), (227, 82), (260, 87), (231, 75)), C3),
    center((230, 82), (219, 73), 6.5)], (257, -76), (222, 71), ext=2)
stab += run([soften(pair((234, 5), (250, -58), (240, 8), (256, -57)), C3)], (237, 7), (253, -58))
stab += run([soften(pair((280, -9), (258, -14), (277, -3), (256, -9)), 5.0)], (282, -6), (257, -11))
main += run([pair((-48, -191), (-6, -167), (-51, -188), (-8, -163))], (-50, -190), (-7, -165))
main += run([pair((-25, -240), (18, -215), (-22, -243), (20, -218))], (-24, -242), (19, -217))
main += run([center((117, -233), (175, -226), 3.0)], (117, -233), (176, -226))
GATE = Polygon([(174, 42), (226.5, 51), (230.5, 73.5), (170.5, 65.5)])
TC = (30.9, 36.7)
def ellipse(c, rx, ry, n=180):
    return Polygon([(c[0] + rx * math.cos(2 * math.pi * k / n), c[1] + ry * math.sin(2 * math.pi * k / n)) for k in range(n)])
main.append(ellipse(TC, 80.6, 84.4).difference(ellipse(TC, 70.6, 74.3)))
MAIN = unary_union(main)

# gate passages: along the path, only at the gates
PATHL = LineString(PATH)
passage = PATHL.buffer(5.5, cap_style=2, join_style=2)
zones = unary_union([Point(198, 58).buffer(22), Point(214, -222).buffer(12), Point(182, -242).buffer(11)])
PASS = passage.intersection(zones)
MAIN = MAIN.difference(PASS)
GATEB = GATE.difference(PASS)
STAB = unary_union(stab)

# entrance wall: only as high as the gate, separate body abutting core wall and gatehouse
ENTR = Polygon([(139.8, 32.7), (174.2, 40.3), (171.2, 55.5), (139.8, 48.2)]).difference(MAIN)
# retaining wall of the outer bailey, top at path level (no cover, only an obstacle)
RET = unary_union(run([
    soften(pair((240, -246), (271, -98), (238, -243), (268, -100)), 3.2, 0),
    soften(pair((270, -98), (262, -79), (267, -100), (259, -79)), 3.2, 0)], (239, -247), (259, -76), ext=1.5)
).difference(MAIN)

# ---------- irregular faces ----------
def perturb_ring(coords, seed, amp, step=2.0):
    pts = list(coords)[:-1]
    # densify
    dense = []
    for a, b in zip(pts, pts[1:] + pts[:1]):
        L = math.dist(a, b); n = max(1, int(L / step))
        for k in range(n): dense.append((a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n))
    nz = Noise(seed); out = []; s = 0.0; N = len(dense)
    for i, p in enumerate(dense):
        a, b = dense[i - 1], dense[(i + 1) % N]
        t = norm(sub(b, a)) if a != b else (1, 0)
        nl = lnorm(t)
        out.append(add(p, mul(nl, amp * nz(s))))
        s += math.dist(p, b)
    return out

def perturb(geom, seed, amp):
    polys = list(geom.geoms) if hasattr(geom, 'geoms') else [geom]
    res = []
    for k, pg in enumerate(polys):
        if pg.area < 1: continue
        ext = perturb_ring(pg.exterior.coords, seed + 31 * k, amp)
        holes = [perturb_ring(h.coords, seed + 31 * k + 7 + j, amp) for j, h in enumerate(pg.interiors)]
        res.append(Polygon(ext, holes).buffer(0))
    return unary_union(res)

MAIN = perturb(MAIN, 100, 0.3)
GATEB = perturb(GATEB, 400, 0.25).difference(MAIN)
STAB = perturb(STAB, 500, 0.25).difference(MAIN).difference(GATEB)
ENTR = perturb(ENTR, 200, 0.25).difference(MAIN).difference(GATEB)
RET = perturb(RET, 300, 0.12).difference(MAIN).difference(STAB)
ALLW = unary_union([MAIN, GATEB, STAB, ENTR, RET])

# ---------- optional building phases (ETAPY=file.py): new bodies, openings, extra lines ----------
import os
NEW_BODIES, EXTRA_LINES, EXTRA_TEXT, EXTRA_LEGEND, FOOTPRINT = [], [], [], [], None
if os.environ.get('ETAPY'):
    exec(open(os.environ['ETAPY']).read())
    if callable(globals().get('FINISH_PLAN')): FINISH_PLAN()      # etapa0.py: legend rows and scale bar last
    ALLW = unary_union([ALLW] + [g for _, g, _ in NEW_BODIES])

# ---------- element factories ----------
digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
NOW = 1796000000000
def base(id_, x, y, w, h, key, group):
    return {"id": id_, "x": x, "y": y, "width": w, "height": h, "angle": 0, "frameId": None,
            "index": key, "seed": zlib.crc32(id_.encode()) % 2**31, "version": 1, "versionNonce": zlib.crc32((id_ + 'v').encode()) % 2**31,
            "isDeleted": False, "boundElements": [], "updated": NOW, "created": NOW, "link": None,
            "locked": False, "groupIds": [group] if group else [], "opacity": 100}
def line_el(id_, pts, key, group, color="#1e1e1e", sw=1.0, fill=None, style="solid", opacity=100, closed=False, data=None, solid=False):
    pts = [(round(x, 2), round(y, 2)) for x, y in pts]
    if closed and pts[0] != pts[-1]: pts.append(pts[0])
    x0, y0 = pts[0]; xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    e = base(id_, x0, y0, max(xs) - min(xs), max(ys) - min(ys), key, group)
    e.update({"type": "line", "strokeColor": color, "backgroundColor": fill or "transparent",
              "fillStyle": "hachure" if fill and not solid else "solid", "strokeWidth": sw, "strokeStyle": style,
              "roughness": 0, "opacity": opacity, "roundness": None,
              "points": [[round(x - x0, 2), round(y - y0, 2)] for x, y in pts],
              "startBinding": None, "endBinding": None, "startArrowhead": None, "endArrowhead": None,
              "polygon": bool(closed)})
    if data: e["customData"] = data
    return e
def text_el(id_, x, y, s, fs, key, group=None, color="#1e1e1e", angle=0):
    # TEXT_FIT (set by phase files): box fits all lines; without it Excalidraw shows only the first line
    rows = s.split('\n') if globals().get('TEXT_FIT') else [s]
    e = base(id_, x, y, max(map(len, rows)) * fs * 0.55, fs * 1.25 * len(rows), key, group)
    e.update({"type": "text", "angle": angle, "strokeColor": color, "backgroundColor": "transparent",
              "fillStyle": "solid", "strokeWidth": 1, "strokeStyle": "solid", "roughness": 0,
              "roundness": None, "text": s, "fontSize": fs, "fontFamily": 5, "textAlign": "left",
              "verticalAlign": "top", "containerId": None, "originalText": s, "lineHeight": 1.25,
              "autoResize": True})
    return e

class Keys:
    def __init__(self, prefix): self.p, self.n = prefix, 0
    def __call__(self):
        self.n += 1
        if self.n % 62 == 0: self.n += 1
        if self.n >= 62 * 62:                  # past two digits: go on after 'zz' (sorts between 'b0zz' and 'b2')
            m_ = self.n - 62 * 62
            return self.p + digits[61] * 2 + digits[m_ // 62] + digits[m_ % 62]
        return self.p + digits[self.n // 62] + digits[self.n % 62]

# ---------- contours clipped under masonry ----------
kc = Keys(globals().get('CONTOUR_KEYS', 'a'))   # phase files with many contours: 'a0' (< 'a2' labels)
out_contours = []
mask = ALLW.buffer(0.4)
if FOOTPRINT is not None: mask = mask.union(FOOTPRINT)
for f in ROCK_FACES:                              # fix 3a2: the bluff 'sraz' is shown by its contours only
    if f['id'] != 'sraz': mask = mask.union(Polygon(f['top'] + f['foot']))
for e in els:
    if not e['id'].startswith('vrst-') or e['type'] != 'line': continue
    pts = [(e['x'] + p[0], e['y'] + p[1]) for p in e['points']]
    if len(pts) < 2: continue
    g = LineString(pts).difference(mask)
    parts = list(g.geoms) if hasattr(g, 'geoms') else [g]
    for j, part in enumerate(parts):
        if part.is_empty or part.length < 2: continue
        ne = line_el(f"{e['id']}-{j}", list(part.coords), kc(), "vrstevnice-teren", color="#9c6644",
                     sw=1, opacity=e['opacity'], data=e.get('customData'))
        out_contours.append(ne)

# ---------- masonry: hachure fill pieces (no holes) + face outlines ----------
kw = Keys('b0')
def fill_pieces(geom):
    polys = list(geom.geoms) if hasattr(geom, 'geoms') else [geom]
    res = []
    for pg in polys:
        if pg.is_empty or pg.area < 0.5: continue
        if len(pg.interiors) == 0: res.append(pg); continue
        # cut through each hole with a vertical line so pieces have no holes
        pieces = [pg]
        for h in pg.interiors:
            cx = Polygon(h).centroid.x
            cut = LineString([(cx, pg.bounds[1] - 5), (cx, pg.bounds[3] + 5)])
            nxt = []
            for q in pieces:
                nxt += list(split(q, cut).geoms) if q.intersects(cut) else [q]
            pieces = nxt
        res += fill_pieces(MultiPolygon([q for q in pieces if q.geom_type == 'Polygon']))
    return res

wall_els = []
HATCH_GAP, HATCH_ANG = 2.1, math.radians(45)
def hatch_lines(geom, ang=None):
    """explicit 45-degree hatch segments clipped to geom"""
    minx, miny, maxx, maxy = geom.bounds
    cx, cy = (minx + maxx) / 2, (miny + maxy) / 2
    R = math.hypot(maxx - minx, maxy - miny) / 2 + 2
    a_ = HATCH_ANG if ang is None else ang
    dv = (math.cos(a_), -math.sin(a_)); nv = (-dv[1], dv[0])
    segs = []
    k = -int(R / HATCH_GAP) - 1
    while k * HATCH_GAP <= R:
        o = (cx + nv[0] * k * HATCH_GAP, cy + nv[1] * k * HATCH_GAP)
        ln = LineString([(o[0] - dv[0] * R, o[1] - dv[1] * R), (o[0] + dv[0] * R, o[1] + dv[1] * R)])
        g = ln.intersection(geom.buffer(-0.3))
        for part in (g.geoms if hasattr(g, 'geoms') else [g]):
            if part.geom_type == 'LineString' and part.length > 0.6:
                segs.append(list(part.coords))
        k += 1
    return segs
BODIES = (("zdivo", MAIN, 1.0, False), ("zdivo-brana", GATEB, 1.0, True), ("zdivo-vstup", ENTR, 1.0, True),
          ("zdivo-staje", STAB, 1.0, True), ("zdivo-operna", RET, 0.8, True))
RUINS = os.environ.get('ETAPY', '').endswith('etapa0.py')   # etapa 0: z brány a stájí zbyly jen rozvaliny
if RUINS:
    _rng = random.Random(7)
    for name, geom, sw, hatched in BODIES[1:]:
        for i, pg in enumerate(getattr(geom, 'geoms', [geom])):
            if pg.is_empty or pg.area < 0.5: continue
            wall_els.append(line_el(f"{name}-zaklad-{i}", list(pg.exterior.coords), kw(), "zdivo", sw=0.5, style="dashed", closed=True))
            ring = pg.exterior
            gaps = unary_union([ring.interpolate(_rng.random() * ring.length).buffer(_rng.uniform(5, 11)) for _ in range(int(ring.length / 28))])
            left = pg.difference(gaps)
            for j, q in enumerate(getattr(left, 'geoms', [left])):
                if q.is_empty or q.area < 6: continue
                wall_els.append(line_el(f"{name}-zbytek-{i}-{j}", list(q.exterior.coords), kw(), "zdivo", sw=1.0, closed=True))
            for k in range(int(ring.length / 12)):                 # suť podél zdi
                c = ring.interpolate(_rng.random() * ring.length)
                x, y, r = c.x + _rng.uniform(-5, 5), c.y + _rng.uniform(-5, 5), _rng.uniform(0.8, 2.0)
                pts = [(x + r * math.cos(a) * _rng.uniform(.6, 1.3), y + r * math.sin(a) * _rng.uniform(.6, 1.3)) for a in (0, 1.3, 2.5, 3.8, 5.1)]
                wall_els.append(line_el(f"{name}-sut-{i}-{k}", pts, kw(), "zdivo", sw=0.5, closed=True))
for name, geom, sw, hatched in (BODIES[:1] if RUINS else BODIES):
    for i, seg in enumerate(hatch_lines(geom) if hatched else []):
        wall_els.append(line_el(f"{name}-srafa-{i}", seg, kw(), "zdivo", sw=0.5))
    polys = list(geom.geoms) if hasattr(geom, 'geoms') else [geom]
    for i, pg in enumerate(polys):
        if pg.is_empty or pg.area < 0.5: continue
        for j, ring_ in enumerate([pg.exterior] + list(pg.interiors)):
            wall_els.append(line_el(f"{name}-lic-{i}-{j}", list(ring_.coords), kw(), "zdivo",
                                    sw=sw, closed=True))
GOTH_FILL = "#868e96"
def body_style(name, geom, style, sw=1.0):
    """style: empty | h45 | h0 | h135 | cross | solid | timber"""
    out = []
    if style == 'solid':
        for i, pg in enumerate(fill_pieces(geom)):
            out.append(line_el(f"{name}-vypln-{i}", list(pg.exterior.coords), kw(), "zdivo", color="transparent",
                               sw=0.5, fill=GOTH_FILL, solid=True, closed=True))
    angs = {'h45': [45], 'h0': [0], 'h135': [135], 'cross': [45, 135]}.get(style, [])
    for a in angs:
        for i, seg in enumerate(hatch_lines(geom, math.radians(a))):
            out.append(line_el(f"{name}-srafa-{a}-{i}", seg, kw(), "zdivo", sw=0.5))
    polys = list(geom.geoms) if hasattr(geom, 'geoms') else [geom]
    for i, pg in enumerate(polys):
        if pg.is_empty or pg.area < 0.5: continue
        for j, ring_ in enumerate([pg.exterior] + list(pg.interiors)):
            out.append(line_el(f"{name}-lic-{i}-{j}", list(ring_.coords), kw(), "zdivo", sw=sw, closed=True,
                               style="dashed" if style == 'timber' else "solid"))
    return out
for name, geom, style in NEW_BODIES:
    wall_els += body_style(name, geom, style)
for (id_, pts, sw, style, color, closed, fill) in EXTRA_LINES:
    wall_els.append(line_el(id_, pts, kw(), "etapy", color=color, sw=sw, style=style, closed=closed,
                            fill=fill, solid=bool(fill)))

# ---------- rock edge of the garden outcrop ----------
kr = Keys('b2')
rock = []
def rock_edge(name, edge, seed, foot=None):
    """scalloped edge with strokes down the face; with foot (polyline) the strokes span the face, long and short"""
    rng = random.Random(seed)
    el = LineString(edge); L = el.length
    # scalloped edge line (bumps facing downhill = to the right of the walking direction on screen)
    pts = []; s = 0.0
    while s < L:
        w = rng.uniform(3.5, 7.0); s1 = min(L, s + w)
        a = el.interpolate(s); b = el.interpolate(s1)
        tv = norm((b.x - a.x, b.y - a.y)) if s1 > s else (1, 0)
        nr = (-tv[1], tv[0])  # normal towards the downhill side
        hgt = rng.uniform(0.8, 1.8)
        for k in range(0, 7):
            u = k / 6; q = el.interpolate(s + (s1 - s) * u)
            bump = math.sin(math.pi * u) * hgt
            pts.append((q.x + nr[0] * bump, q.y + nr[1] * bump))
        s = s1
    rock.append(line_el(f"skala-hrana{name}", pts, kr(), "skala", sw=0.8))
    # short irregular strokes down the rock face
    s = 2.0; k = 0                    # k: every other stroke on a high face is long
    if foot is not None:             # stroke from the edge towards the matching point of the foot (same length share)
        fl = LineString(foot[::-1])
        while s < L - 2:
            a = el.interpolate(s); b = fl.interpolate(fl.length * s / L)
            d = norm((b.x - a.x, b.y - a.y)); tv = (-d[1], d[0])
            t = 1.0 if k % 2 == 0 else rng.uniform(0.35, 0.6)
            p0 = (a.x + d[0] * 1.8, a.y + d[1] * 1.8)
            p2 = (a.x + (b.x - a.x) * t, a.y + (b.y - a.y) * t)
            j = rng.uniform(-1, 1)
            p1 = ((p0[0] + p2[0]) / 2 + tv[0] * j, (p0[1] + p2[1]) / 2 + tv[1] * j)
            if math.dist((a.x, a.y), p2) > 3.0:
                rock.append(line_el(f"skala-srafa{name}-{int(s)}", [p0, p1, p2], kr(), "skala", sw=0.5))
            s += rng.uniform(2.6, 3.6); k += 1
        return
    while s < L - 2:
        a = el.interpolate(s); b = el.interpolate(min(L, s + 0.5))
        tv = norm((b.x - a.x, b.y - a.y)); nr = (-tv[1], tv[0])
        ln = rng.uniform(3, 7.5)
        p0 = (a.x + nr[0] * 2.0, a.y + nr[1] * 2.0)
        p1 = (p0[0] + nr[0] * ln * 0.5 + tv[0] * rng.uniform(-1, 1), p0[1] + nr[1] * ln * 0.5 + tv[1] * rng.uniform(-1, 1))
        p2 = (p0[0] + nr[0] * ln + tv[0] * rng.uniform(-1.5, 1.5), p0[1] + nr[1] * ln + tv[1] * rng.uniform(-1.5, 1.5))
        rock.append(line_el(f"skala-srafa{name}-{int(s)}", [p0, p1, p2], kr(), "skala", sw=0.5))
        s += rng.uniform(3.0, 6.0)
rock_edge('', [(147, -53), (199, -137), (185, -194)], 5)             # garden outcrop
for n, f in enumerate(ROCK_FACES):
    if f['id'] != 'sraz': rock_edge(f"-{f['id']}", f['top'], 11 + n, f['foot'])
if globals().get('NO_ROCK'): rock = []                # skály ukazují vrstevnice z modelu

# ---------- keep the rest of the user's plan ----------
DROP = ('hCgN', 'yXnF', 'AV9Y', 'Gnii', '4tAc') + tuple(globals().get('DROP_EXTRA', ()))   # phase files may replace user elements
wsrc = src[src.index("WALL_IDS = ("):]
WALL_IDS = eval(wsrc[wsrc.index('('):wsrc.index(".split()")]).split()
def is_hachure(e):
    return (e['type'] == 'line' and e['strokeColor'] == '#1e1e1e' and e['strokeWidth'] == 1
            and e['strokeStyle'] == 'solid' and not e['id'].startswith('4tAc'))
rest = []
for e in els:
    if any(e['id'].startswith(w) for w in WALL_IDS) or is_hachure(e): continue
    if e['id'].startswith('vrst-') or e['id'].startswith('zdivo') or e['id'].startswith('popis-'): continue
    if any(e['id'].startswith(p) for p in DROP): continue
    if e['id'].startswith('51chL4'): e['x'], e['y'], e['angle'] = 147, 60, 0.21
    e.update(globals().get('LABEL_MOVE', {}).get(e['id'], {}))     # phase files may move labels of the sketch
    if RUINS and e['type'] == 'text':
        if e['text'] == 'brána': continue
        if e['text'] == 'stáje': e = dict(e, text='ruiny stájí', originalText='ruiny stájí', fontSize=e['fontSize'] * .7)
    rest.append(e)

# ---------- labels and legend ----------
kl = Keys('a2')
_vx, _vy, _vt = globals().get("VRCHOL", (50, -78, "▲ vrchol"))
_gx, _gy, _gfs = globals().get("GARDEN_LABEL", (160, -122, 5.5))
labels = [*([] if globals().get('NO_ROCK') else [text_el("vrst-vrchol", _vx, _vy, _vt, 9, kl(), "vrstevnice-teren", "#9c6644")]),
          text_el("popis-zahrada", _gx, _gy, "zahrada", _gfs, kl())]
LX, LY = globals().get('LEGEND_ANCHOR', (-200, 262))     # phase files may move the legend
lg = "legenda"
labels.append(text_el("leg-titul", LX, LY - 28, globals().get("PLAN_TITLE", "Svícov – návrh půdorysu (bez měřítka)"), 9, kl(), lg))
sw_ = Polygon([(LX, LY), (LX + 22, LY), (LX + 22, LY + 7), (LX, LY + 7)])
labels.append(line_el("leg-zdivo-l", list(sw_.exterior.coords), kl(), lg, sw=1.0, closed=True))
labels.append(text_el("leg-zdivo-t", LX + 28, LY - 1, "původní románská stavba", 7, kl(), lg))
sw2 = Polygon([(LX, LY - 12), (LX + 22, LY - 12), (LX + 22, LY - 5), (LX, LY - 5)])
for i, seg in enumerate([] if RUINS else hatch_lines(sw2)):
    labels.append(line_el(f"leg-mladsi-s{i}", seg, kl(), lg, sw=0.5))
labels.append(line_el("leg-mladsi-l", list(sw2.exterior.coords), kl(), lg, sw=1.0, closed=True,
                      style="dashed" if RUINS else "solid"))
labels.append(text_el("leg-mladsi-t", LX + 28, LY - 13, "rozvaliny (zbytky stájí a zdi)" if RUINS else "mladší zdivo (brána, stáje, opěrná zeď)", 7, kl(), lg))
if not globals().get('NO_ROCK'): labels.append(line_el("leg-skala", [(LX + k * 22 / 12, LY + 16 + 1.2 * math.sin(math.pi * (k % 4) / 4)) for k in range(13)], kl(), lg, sw=0.8))
for k in range(0 if globals().get('NO_ROCK') else 4):
    labels.append(line_el(f"leg-skala-s{k}", [(LX + 3 + k * 5.5, LY + 18), (LX + 3.5 + k * 5.5, LY + 23)], kl(), lg, sw=0.5))
if not globals().get('NO_ROCK'): labels.append(text_el("leg-skala-t", LX + 28, LY + 13, "skalní hrana", 7, kl(), lg))
labels.append(line_el("leg-vrst", [(LX, LY + 32), (LX + 22, LY + 32)], kl(), lg, color="#9c6644", sw=1, opacity=85))
labels.append(text_el("leg-vrst-t", LX + 28, LY + 27, "vrstevnice (stejný výškový krok, silnější každá pátá)", 7, kl(), lg))
labels.append(line_el("leg-cesta", [(LX, LY + 44), (LX + 22, LY + 44)], kl(), lg, color="#2f9e44", sw=2, style="dotted"))
labels.append(text_el("leg-cesta-t", LX + 28, LY + 39, "cesta", 7, kl(), lg))
for k, (lid, style, txt) in enumerate(EXTRA_LEGEND):
    yy = LY + 51 + 12 * k
    box = Polygon([(LX, yy), (LX + 22, yy), (LX + 22, yy + 7), (LX, yy + 7)])
    for e in body_style(f"leg-{lid}", box, style): labels.append(dict(e, index=kl()))
    labels.append(text_el(f"leg-{lid}-t", LX + 28, yy - 1, txt, 7, kl(), lg))
for (id_, x, y, s_, fs, color) in EXTRA_TEXT:
    labels.append(text_el(id_, x, y, s_, fs, kl(), None, color))

d['elements'] = out_contours + labels + wall_els + rock + rest
for _id in globals().get('TOP_TEXT', ()):               # phase files: labels drawn above the lines
    _e = next(e for e in d['elements'] if e['id'] == _id)
    d['elements'].remove(_e); _e['index'] = d['elements'][-1]['index'] + 'V'; d['elements'].append(_e)
# ---------- scale the whole drawing for finer detail ----------
import os
SC = float(os.environ.get('SCALE', 4))
def width_for(e):
    i = e['id']
    if i.startswith('vrst-') and e['type'] == 'line':
        lv = (e.get('customData') or {}).get('vyska')
        return 3.0 if (lv is not None and lv % 5 == 0) else 1.5
    if '-srafa-' in i or i.startswith('leg-mladsi-s'): return 1.5
    if i.startswith('zdivo-operna-lic'): return 2.0
    if '-vypln-' in i: return 0.5
    if (e.get('customData') or {}).get('sw') is not None: return e['customData']['sw']
    if '-lic-' in i or i in ('leg-zdivo-l', 'leg-mladsi-l'): return 3.0
    if i.startswith('skala-hrana') or i == 'leg-skala': return 2.0
    if i.startswith('skala-srafa') or i.startswith('leg-skala-s'): return 1.5
    if i.startswith('leg-vrst'): return 1.5
    if e['type'] == 'line' and e['strokeColor'] == '#2f9e44': return 4.0
    return None
for e in d['elements']:
    for k in ('x', 'y', 'width', 'height'): e[k] = round(e[k] * SC, 2)
    if 'points' in e: e['points'] = [[round(px * SC, 2), round(py * SC, 2)] for px, py in e['points']]
    if e['type'] == 'text': e['fontSize'] = round(e['fontSize'] * SC, 2)
    w = width_for(e)
    if w is not None: e['strokeWidth'] = w
if callable(globals().get('POST_LAYOUT')) and not os.environ.get('BEZ_ROZLOZENI'): POST_LAYOUT(d['elements'])
ix = [e['index'] for e in d['elements']]
assert ix == sorted(ix), [(a, b) for a, b in zip(ix, ix[1:]) if a > b][:5]
assert len(set(e['id'] for e in d['elements'])) == len(d['elements']), 'dup ids'
json.dump(d, open(OUT, 'w'), ensure_ascii=False, indent=1)
print('contours', len(out_contours), 'walls', len(wall_els), 'rock', len(rock), 'rest', len(rest), 'total', len(d['elements']))
