"""Generate contour lines (vrstevnice) for Svicov plan from a designed height field.
Units: abstract height levels (1 level = 1 contour step). No real metres implied."""
import json, math, os, random, sys

SRC, OUT = sys.argv[1], sys.argv[2]
P = dict(a.split('=') for a in sys.argv[3:])
def par(k, v): return float(P.get(k, v))
if par('hill', 0) and not (par('south', 0) and par('river', 0)):
    sys.exit('chyba: hill=1 vyžaduje současně south=1 a river=1')

# --- key geometry (Excalidraw coords, read from the plan) ---
PATH = [(146, 264), (195.5, 73.5), (240, -110), (210, -237), (97, -263), (43, -52)]
S = (43, -52)                       # summit = end of green path, north of the tower
TOWER_C, TOWER_R = (31, 37), 84
CORE = [(-36, -244), (37, -312), (51, -315), (201, -293), (240, -247), (183, -198),
        (176, -199), (134, -66), (133, 37), (112, 54), (60, 10), (-32, -18), (-81, -48),
        (-99, -116), (-98, -142)]
BAILEY = [(183, -198), (240, -247), (270, -98), (259, -79), (299, -75), (264, 99),
          (227, 82), (219, 73), (171, 65), (137, 48), (133, 40), (134, -66), (176, -195)]

GARDEN = [(140, -58), (147, -53), (199, -137), (185, -194), (181, -197), (139, -61)]
G2 = par('g2', 11)        # height at inner gate
G3 = par('g3', 12.6)      # summit
K_OUT = par('kout', 0.105)  # hill flank steepness (levels per unit)
K_SCARP = par('kscarp', 0.30)
R0 = par('r0', 24); R0B = par('r0b', 40)
K_RIDGE_FLAT = par('kflat', 0.025); K_RIDGE = par('kridge', 0.10)
T = par('t', 0.5)
NOISE = par('noise', 0.35)
HG = par('hg', 11.6); K_GARDEN = par('kgarden', 0.4)
# optional (v3, user 30. 11. 2026): steeper west flank undercut by a wild mountain stream (bystrina) in a gorge.
# Defaults (west=0, river=0) leave the v1/v2 terrain unchanged. The stream course is traced along the foot
# of the west flank (see below), so it follows the terrain; RIVER here is only a placeholder.
WEST = par('west', 0.0); WC = (60, -140)          # extra steepness, full due west of WC
RIVER = [(-140, -470), (-160, -330), (-172, -190), (-176, -60), (-168, 60), (-188, 170), (-250, 250)]
def river_side(p):                                   # > 0 east of the river (castle side), < 0 west of it
    i = min(range(len(RIVER) - 1), key=lambda i: seg_proj(p, RIVER[i], RIVER[i + 1])[1])
    a, b = RIVER[i], RIVER[i + 1]
    return -((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]))

def inside(p, poly):
    x, y = p; c = False
    for i in range(len(poly)):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % len(poly)]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c

def seg_proj(p, a, b):
    ax, ay = a; bx, by = b; dx, dy = bx - ax, by - ay
    L2 = dx * dx + dy * dy
    t = max(0, min(1, ((p[0] - ax) * dx + (p[1] - ay) * dy) / L2))
    qx, qy = ax + t * dx, ay + t * dy
    return t, math.hypot(p[0] - qx, p[1] - qy)

def dist_poly(p, poly):
    if inside(p, poly): return 0.0
    return min(seg_proj(p, poly[i], poly[(i + 1) % len(poly)])[1] for i in range(len(poly)))

# path heights: linear in arc length from start (h=0) to inner gate (G2)
ramp = PATH[:4]
lens = [math.dist(ramp[i], ramp[i + 1]) for i in range(3)]
cum = [0]; [cum.append(cum[-1] + l) for l in lens]
TOT = cum[-1]
GR = G2 - par('gdrop', 0.5)
# extend skeleton downhill below the start so the spur keeps falling
ext_dir = ((ramp[0][0] - ramp[1][0]) / lens[0], (ramp[0][1] - ramp[1][1]) / lens[0])
EXT = (ramp[0][0] + ext_dir[0] * 200, ramp[0][1] + ext_dir[1] * 200)
SKEL = [(EXT, ramp[0], -200 * GR / TOT, 0.0)] + \
       [(ramp[i], ramp[i + 1], cum[i] * GR / TOT, cum[i + 1] * GR / TOT) for i in range(3)]

random.seed(7)
# smooth value noise from a few random sinusoids
WAVES = [(random.uniform(0, 2 * math.pi), random.uniform(40, 110), random.uniform(0, 2 * math.pi))
         for _ in range(5)]
def noise(p):
    s = 0
    for ang, wl, ph in WAVES:
        s += math.sin((p[0] * math.cos(ang) + p[1] * math.sin(ang)) * 2 * math.pi / wl + ph)
    return s / len(WAVES)

def core_term(p):
    hin = G3 - (G3 - G2) * min(math.dist(p, S) / 250.0, 1.3)
    d = min(dist_poly(p, CORE), max(0.0, math.dist(p, TOWER_C) - TOWER_R))
    if d == 0: return hin
    if inside(p, BAILEY): k = K_SCARP
    else:
        k = K_OUT * (1 + 0.25 * noise((p[0] * 0.7, p[1] * 0.7)))
        # shoulder between tower and spur: SE of the tower the flank is gentler
        ang = math.atan2(p[1] - TOWER_C[1], p[0] - TOWER_C[0])
        w = max(0.0, math.cos(ang - math.radians(par('sang', 50))))
        k *= 1 - par('sfac', 0.0) * w ** 2
        if WEST:
            ww = max(0.0, -math.cos(math.atan2(p[1] - WC[1], p[0] - WC[0])))
            k *= 1 + WEST * ww ** 2
    # slightly gentler right under the wall foot, then steep (rock)
    return hin - k * d

def ridge_term(p):
    kf = K_RIDGE_FLAT
    best = -1e9
    for si, (a, b, h0, h1) in enumerate(SKEL):
        t, d = seg_proj(p, a, b)
        cross = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
        r0 = par('r0w', 45) if (si <= 1 and cross < 0) else R0
        h = h0 + (h1 - h0) * t - kf * min(d, r0) - K_RIDGE * max(0, d - r0)
        best = max(best, h)
    return best

def H(p, river=True):
    a, b = core_term(p), ridge_term(p)
    m = max(a, b)
    h = m + T * math.log(math.exp((a - m) / T) + math.exp((b - m) / T))
    # outer bailey floor: level across with the path, drops outside its walls (retaining wall)
    db = dist_poly(p, BAILEY)
    if db < 80:
        best_d, hb = 1e9, 0
        for a_, b_, h0, h1 in SKEL[1:]:
            tt, dd = seg_proj(p, a_, b_)
            if dd < best_d: best_d, hb = dd, h0 + (h1 - h0) * tt - 0.008 * dd
        hb -= par('kbw', 0.13) * db
        m3 = max(h, hb)
        h = m3 + 0.2 * math.log(math.exp((h - m3) / 0.2) + math.exp((hb - m3) / 0.2))
    # garden terrace in the outer bailey, almost at summit level; steep edge = dashed line
    dg = dist_poly(p, GARDEN)
    if dg < 60:
        g = HG - (K_GARDEN * dg if dg > 0 else 0)
        m2 = max(h, g)
        h = m2 + 0.2 * math.log(math.exp((h - m2) / 0.2) + math.exp((g - m2) / 0.2))
    if river and par('river', 0):                      # stream bed below the west cliff
        dr = min(seg_proj(p, RIVER[i], RIVER[i + 1])[1] for i in range(len(RIVER) - 1))
        hr = par('rlev', -7) + par('kbank', 0.25) * dr  # steep banks: only the valley floor is cut
        if river_side(p) < 0:                          # far (west) bank: rises away from the river
            h = par('rlev', -7) + par('kfar', 0.06) * dr
        else:
            m4 = min(h, hr)
            h = m4 - 0.3 * math.log(math.exp(-(h - m4) / 0.3) + math.exp(-(hr - m4) / 0.3))
    return h + noise_term(p)

def noise_term(p):
    in_core = dist_poly(p, CORE) == 0 or math.dist(p, TOWER_C) < TOWER_R
    return 0.0 if in_core else NOISE * noise(p) * min(1, dist_poly(p, CORE) / 60)

# --- grid + marching squares ---
X0, X1, Y0, Y1, D = -230, 430, -460, 500 if par('south', 0) else 340, 2
nx, ny = int((X1 - X0) / D) + 1, int((Y1 - Y0) / D) + 1
if par('river', 0):
    # trace the foot of the west flank: walk west from the core until the ground falls to the stream level
    RLEV, foot = par('rlev', -7), []
    for y in range(int(par('ry0', -430)), int(par('ry1', 190)) + 1, 10):
        x = 40.0
        while x > -225 and H((x, y), False) > RLEV + par('rfoot', 1.5): x -= 1.0
        foot.append([x - par('roff', 3), y])
    for _ in range(3):                                 # smooth the traced line
        foot = [foot[0]] + [[(foot[i - 1][0] + 2 * foot[i][0] + foot[i + 1][0]) / 4, foot[i][1]] for i in range(1, len(foot) - 1)] + [foot[-1]]
    rng = random.Random(11)                            # small irregular bends of a torrent
    RIVER = [(round(x + par('rmea', 3.5) * math.sin(y * 2 * math.pi / 55 + 1.3) + rng.uniform(-1.2, 1.2), 1), y) for x, y in foot]
    x1, y1 = RIVER[-1]                                 # south end: turn west, out of the map above the legend
    RIVER = [(RIVER[0][0] + 6, RIVER[0][1] - 60)] + RIVER + [(x1 - 25, y1 + 18), (x1 - 70, y1 + 30), (x1 - 130, y1 + 36), (x1 - 220, y1 + 40)]
    print('stream x range', min(q[0] for q in RIVER), max(q[0] for q in RIVER))
# optional (south=1, user 30. 11. 2026): the river turns round the south side and flows off to the south-east,
# higher bridge, flatter far terrace; geometry and terrain change are in jih.py
SOUTH = None
if par('south', 0):
    assert par('river', 0), 'south=1 needs river=1'
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    sys.dont_write_bytecode = True                   # no __pycache__ in the project
    import jih
    SOUTH = jih.South(globals())
    print('south: axis from J0 %.2f units, to bridge %.2f; level J0 %.4f B %.4f J8 %.4f' % (
        SOUTH.s_end, SOUTH.sB, SOUTH.level(0), SOUTH.level(SOUTH.sB), SOUTH.level(SOUTH.s_end)))
# optional (hill=1, user 30. 11. 2026): natural hill independent of the walls and a drained valley; the river,
# bridge and roads of south=1 are computed above from the old field and stay as they are (kopec.py)
HILL = None
if par('hill', 0):
    import kopec
    HILL = kopec.Hill(globals(), SOUTH)
HF = HILL.H if HILL else SOUTH.H if SOUTH else H
grid = HILL.solve(X0, X1, Y0, Y1, D) if HILL else [[HF((X0 + i * D, Y0 + j * D)) for i in range(nx)] for j in range(ny)]
if HILL:
    st = HILL.stats
    print('hill: drainage correction raised %d of %d nodes, %d above 0.01 step, largest %.4f at (%g, %g)' % (
        st['raised_nodes'], st['nodes'], st['over_0_01'], *st['max']))
    for w in st['fine']:
        print('hill: fine pass %s raised %d nodes, largest %.4f at (%g, %g)' % (w['window'], w['raised'], *w['max']))

# clip: contours only within an ellipse covering the hachured area
CX, CY, RX, RY = 110, -60, 330, 400
def in_clip(x, y):
    if ((x - CX) / RX) ** 2 + ((y - CY) / RY) ** 2 <= 1: return True
    return bool(SOUTH) and SOUTH.clip_extra(x, y)

def contour(level):
    segs = []
    for j in range(ny - 1):
        for i in range(nx - 1):
            v = [grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]]
            c = [(X0 + i * D, Y0 + j * D), (X0 + (i + 1) * D, Y0 + j * D),
                 (X0 + (i + 1) * D, Y0 + (j + 1) * D), (X0 + i * D, Y0 + (j + 1) * D)]
            pts = []
            for k in range(4):
                a, b = v[k], v[(k + 1) % 4]
                if (a < level) != (b < level):
                    t = (level - a) / (b - a)
                    pts.append((round(c[k][0] + t * (c[(k + 1) % 4][0] - c[k][0]), 4),
                                round(c[k][1] + t * (c[(k + 1) % 4][1] - c[k][1]), 4)))
            if len(pts) == 2: segs.append(tuple(pts))
            elif len(pts) == 4: segs += [(pts[0], pts[1]), (pts[2], pts[3])]
    # chain
    adj = {}
    for s in segs:
        for q in s: adj.setdefault(q, []).append(s)
    used = set(); lines = []
    for s in segs:
        if s in used: continue
        used.add(s); line = [s[0], s[1]]
        for end in (1, 0):
            while True:
                q = line[-1] if end else line[0]
                nxt = [t for t in adj[q] if t not in used]
                if not nxt: break
                t = nxt[0]; used.add(t)
                r = t[1] if t[0] == q else t[0]
                if end: line.append(r)
                else: line.insert(0, r)
        lines.append(line)
    return lines

def clip_split(line):
    out, cur = [], []
    for q in line:
        if in_clip(*q): cur.append(q)
        else:
            if len(cur) > 3: out.append(cur)
            cur = []
    if len(cur) > 3: out.append(cur)
    return out

def chaikin(pts, it=2):
    closed = pts[0] == pts[-1]
    for _ in range(it):
        n = []
        if not closed: n.append(pts[0])
        for a, b in zip(pts, pts[1:]):
            n += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]),
                  (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
        if closed: n.append(n[0])
        else: n.append(pts[-1])
        pts = n
    return pts

def rdp(pts, eps):
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]
    dmax, idx = -1, 0
    for i in range(1, len(pts) - 1):
        d = seg_proj(pts[i], a, b)[1] if a != b else math.dist(pts[i], a)
        if d > dmax: dmax, idx = d, i
    if dmax > eps: return rdp(pts[:idx + 1], eps)[:-1] + rdp(pts[idx:], eps)
    return [a, b]

# --- path profile check ---
prof = []
for i in range(len(PATH) - 1):
    for k in range(20):
        t = k / 20; p = (PATH[i][0] + t * (PATH[i + 1][0] - PATH[i][0]), PATH[i][1] + t * (PATH[i + 1][1] - PATH[i][1]))
        prof.append(round(HF(p), 2))
prof.append(round(HF(PATH[-1]), 2))
drops = [(i, prof[i], prof[i + 1]) for i in range(len(prof) - 1) if prof[i + 1] < prof[i] - 0.02]
print('path profile:', prof[::5])
print('downhill steps on path:', drops)

lo = math.floor(min(min(r) for r in grid))
levels = [L for L in range(max(lo, int(par('lmin', -4))), int(math.floor(G3)) + 1)]
d = json.load(open(SRC))
GID = 'vrstevnice-teren'
new = []; n = 0
digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
def key(n): return 'a' + digits[n // 61] + digits[1 + n % 61]
for L in levels:
    for line in contour(L + 0.0):
        for part in clip_split(line):
            pts = rdp(chaikin(part), 0.6)
            if len(pts) < 2: continue
            x0, y0 = pts[0]
            xs = [q[0] for q in pts]; ys = [q[1] for q in pts]
            major = (L % 5 == 0)
            new.append({
                "id": f"vrst-{L}-{n}", "type": "line", "x": x0, "y": y0,
                "width": max(xs) - min(xs), "height": max(ys) - min(ys), "angle": 0,
                "strokeColor": "#9c6644", "backgroundColor": "transparent", "fillStyle": "solid",
                "strokeWidth": 1, "strokeStyle": "solid", "roughness": 0,
                "opacity": 85 if major else 55, "groupIds": [GID], "frameId": None,
                "index": key(n), "roundness": None, "seed": 1000 + n, "version": 1,
                "versionNonce": 2000 + n, "isDeleted": False, "boundElements": [],
                "updated": 1795990000000, "created": 1795990000000, "link": None,
                "locked": False,
                "points": [[round(q[0] - x0, 2), round(q[1] - y0, 2)] for q in pts],
                "startBinding": None, "endBinding": None, "startArrowhead": None,
                "endArrowhead": None, "polygon": False, "customData": {"vyska": L}})
            n += 1
print('levels', levels[0], '..', levels[-1], 'lines', n)
d['elements'] = new + d['elements']
if par('river', 0): d['svicov_river'] = RIVER       # read (and removed) by etapa0.py
if SOUTH:                                            # read (and removed) by etapa0.py
    d['svicov_south'] = SOUTH.data(); d['svicov_river'] = d['svicov_south']['axis']
if HILL:                                             # read (and removed) by etapa0.py
    print('hill: bluff %(inner)d nodes (%(free)d free), %(iterations)d iterations; road %(road_m).2f m, grade mean %(grade_mean).4f, design max %(grade_max).4f' % HILL.bluff.stats)
    d['svicov_south'] = HILL.bluff.data(); d['svicov_river'] = d['svicov_south']['axis']
    d['svicov_rock'] = kopec.sraz.FACES              # read (and removed) by draw.py
    d['svicov_hill'] = HILL.data({'knihovna': kopec.library_line(), 'vez': kopec.tower_line()})
    # Exact grid subset for stage-4 sections, including the amended north flank.
    x0, x1, y0, y1 = kopec.sever.BOUNDS
    i0, i1 = math.floor((x0-X0)/D), math.ceil((x1-X0)/D)
    j0, j1 = math.floor((y0-Y0)/D), math.ceil((y1-Y0)/D)
    d['svicov_hill']['north_ground'] = [X0+i0*D, Y0+j0*D, D,
                                      [row[i0:i1+1] for row in grid[j0:j1+1]]]
json.dump(d, open(OUT, 'w'), ensure_ascii=False, indent=1)
