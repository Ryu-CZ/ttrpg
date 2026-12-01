"""Fix 1d + 3a, coarse shape: rock bluff under the tower, spur to the south, river drawn closer, new approach road.

Layer on top of the finished field of kopec.py (called H1 here, the state after fix 1a); used with hill=1.
Brief: work/003-prirozeny-kopec/fix-1d.md, fix-3.md and most.md, section "Návrh designera" (proposal, not canon).
Coordinates: sketch units (x east, y south, 1 unit = 0.12 m). Heights: contour steps (about 1 m, estimate).

Inside REGION the ground is rebuilt: heights are fixed on the river bed, on the road and on a few break lines,
and everything between them is the harmonic (Laplace) interpolation on the contour grid. The region edge keeps
H1, so nothing changes outside it. The far bank of the moved river reach is outside the region (south of the
old axis); the strip between the new and the old axis lies at bed height."""
import copy, math
import jih

# --- river: new southern reach J0 .. REJOIN, then the old straight reach to the bridge ---
RIVER_VIA = [(-45.0, 217.0), (-5.0, 239.0), (31.0, 253.0), (78.0, 292.0)]
REJOIN = (102.0, 312.35)
J0_TOWARDS = (-58.0, 222.0)                        # old tangent at J0 (jih.CTRL_BEFORE[1])
BED_HALF = 8.0                                     # fixed bed on each side of the axis (kopec.CH_W)

# --- road Av .. G: corner points from the castle end of the deck, with the radius of the tangent arc ---
ROAD_VIA = [((166.0, 217.0), 40.0), ((201.0, 172.0), 40.0), ((244.0, 125.0), 20.83), ((183.4, 109.40), 20.83)]
ROAD_EASE = 3.0 / jih.UNIT_M                       # from level to the constant grade over the first 3 m
ROAD_HALF = 11.0                                   # fixed road surface on each side of the axis

# --- bluff: (x, y, height); None = H1 at that point (the line fades into the kept ground). CROWN is derived from
# the masonry foot M, see below ---
FOOT = [(-87, 90, None), (-32.3, 97.8, 5.5), (-19, 118.5, 4.6), (23, 129, 4.5), (58.5, 122, 4.6), (84.5, 106.5, 5.6),
        (103, 89, 5.5), (146, 78, None)]
# rounded spur below the foot: two U-shaped lines of nearly one height, the lower one is the edge above the river
# (temporary heights, kept between whole steps so that no contour runs along a line)
SHOULDER = [(-14, 168, 3.5), (-3, 188, 3.5), (12, 202, 3.5), (31, 208, 3.5), (49, 202, 3.5), (63, 188, 3.5),
            (74, 168, 3.5)]
BRINK = [(-74, 160, None), (-50, 178, -0.5), (-24, 197, 0.5), (-2, 214, 1.5), (14, 229, 1.5), (31, 235, 1.5),
         (47, 231, 1.5), (62, 220, 1.5), (76, 205, 1.5), (94, 194, 1.5)]
LINE_HALF = 1.5

def road_axis():
    """polyline Av(castle end) .. G with the corners rounded by tangent arcs"""
    pts = [jih.AN] + [v for v, _ in ROAD_VIA] + [jih.ROAD_G]
    out = [pts[0]]
    for i, (v, r) in enumerate(ROAD_VIA, 1):
        u0, u1 = jih.unit(pts[i - 1], v), jih.unit(v, pts[i + 1])
        turn = math.atan2(u0[0] * u1[1] - u0[1] * u1[0], u0[0] * u1[0] + u0[1] * u1[1])
        t = r * math.tan(abs(turn) / 2)
        a = jih.add(v, u0, -t)
        sg = 1 if turn > 0 else -1
        c = jih.add(a, (-u0[1] * sg, u0[0] * sg), r)
        a0 = math.atan2(a[1] - c[1], a[0] - c[0])
        n = max(2, int(abs(turn) * r / 3.0) + 1)
        out += [(c[0] + r * math.cos(a0 + turn * k / n), c[1] + r * math.sin(a0 + turn * k / n)) for k in range(n + 1)]
    return out + [pts[-1]]

# --- fix 3a + 3b: outer foot of the masonry M, from the corner at the privy to the gate (downhill = outwards) ---
# copies of generator geometry: tower ring etapa0.py:55-64 (centre draw.py:50), west curtain wall face etapa0.py:62
# and walls.py:127 (run 1), east curtain wall face etapa0.py:63 and walls.py:134 (run 2), entrance wall draw.py:68,
# gatehouse walls.py:168
TC, TR_O = (30.9, 36.7), 7.25 / jih.UNIT_M
WEST_FACE = [(-81.0, -48.0), (-32.0, -18.0)]       # run 1, from the corner towards the ring
# ring sampling (deg, clockwise from east); RING_W splits it so that the points east of it stay as in fix 3a
RING_W, RING_STEP = 150.0, 5.0
EAST_FACE = [(112.0, 54.0), (137.0, 48.0), (139.8, 47.35)]             # up to the entrance wall
ENTR_FACE = [(139.8, 48.2), (171.2, 55.5)]
GATE_FOOT = [(170.5, 65.5), (230.5, 73.5)]         # south face of the gatehouse, cut at the road edge
CROWN_OFF, TOP_OFF = 1.0, 1.0                      # offsets from M: crown line, top edge of the bluff 'sraz'

def _road_dist(p, axis):
    best = 1e9
    for a, b in zip(axis, axis[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]
        u = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
        best = min(best, math.dist(p, (a[0] + u * dx, a[1] + u * dy)))
    return best

def _to_road(line, axis):
    """the polyline up to its first point on the edge of the fixed road surface"""
    out = [line[0]]
    for a, b in zip(line, line[1:]):
        at = lambda m: (a[0] + m * (b[0] - a[0]), a[1] + m * (b[1] - a[1]))
        n = max(1, int(math.dist(a, b)))               # steps of about 1 unit: the road may cross inside a segment
        hit = next((k for k in range(1, n + 1) if _road_dist(at(k / n), axis) <= ROAD_HALF), None)
        if hit is None:
            out.append(b); continue
        lo, hi = (hit - 1) / n, hit / n
        for _ in range(50):
            m = (lo + hi) / 2
            if _road_dist(at(m), axis) > ROAD_HALF: lo = m
            else: hi = m
        return out + [at(lo)]
    raise AssertionError('the line does not reach the road')

def _ring_hit(a, b):
    """first hit of the tower ring by the wall face a-b extended beyond b (as _ext of etapa0.py does)"""
    d = jih.unit(a, b)
    f = (a[0] - TC[0], a[1] - TC[1])
    q = f[0] * d[0] + f[1] * d[1]
    return jih.add(a, d, -q - math.sqrt(q * q - (f[0]**2 + f[1]**2 - TR_O**2)))

def _angle(p):
    return math.degrees(math.atan2(p[1] - TC[1], p[0] - TC[0])) % 360

def _arc(a0, a1):
    """ring points from angle a0 to a1, both ends included, step at most RING_STEP"""
    n = math.ceil(abs(a0 - a1) / RING_STEP)
    angles = [math.radians(a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    return [(TC[0] + TR_O * math.cos(a), TC[1] + TR_O * math.sin(a)) for a in angles]

def masonry_foot():
    # junctions of the two curtain wall faces with the ring (EXT_W and EXT_E of etapa0.py)
    jw = _ring_hit(*WEST_FACE)
    je = _ring_hit(EAST_FACE[1], EAST_FACE[0])
    ring = _arc(_angle(jw), RING_W)[:-1] + _arc(RING_W, _angle(je))
    return _to_road(WEST_FACE[:1] + ring + EAST_FACE + ENTR_FACE + GATE_FOOT, road_axis())

def offset(line, off, step=4.0):
    """the polyline moved `off` to the downhill side (right of the walking direction on screen)"""
    segs = [(a, b, jih.unit(a, b)) for a, b in zip(line, line[1:])]
    cand = []
    for i, (a, b, u) in enumerate(segs):
        nr = (-u[1], u[0])
        if i:
            v = segs[i - 1][2]; m = (-v[1], v[0])
            if v[0] * u[1] - v[1] * u[0] < 0:              # outer corner: arc around the vertex
                a0, a1 = math.atan2(m[1], m[0]), math.atan2(nr[1], nr[0])
                turn = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
                k = max(1, math.ceil(abs(turn) / math.radians(20)))
                cand += [jih.add(a, (math.cos(a0 + turn * t / k), math.sin(a0 + turn * t / k)), off) for t in range(k + 1)]
            else:                                          # inner corner: mitre point
                c = 1 + m[0] * nr[0] + m[1] * nr[1]
                cand.append(jih.add(a, (m[0] + nr[0], m[1] + nr[1]), off / c))
        k = max(1, math.ceil(math.dist(a, b) / step))
        cand += [jih.add(jih.add(a, (b[0] - a[0], b[1] - a[1]), t / k), nr, off) for t in range(k + 1)]
    out = []
    for p in cand:                                         # drop points folded back inside the offset
        near = min(math.dist(p, jih.add(a, u, max(0.0, min(math.dist(a, b), (p[0] - a[0]) * u[0] + (p[1] - a[1]) * u[1]))))
                   for a, b, u in segs)
        if near >= off - 0.03 and (not out or math.dist(out[-1], p) > 0.6): out.append(p)
    return out

M = masonry_foot()
CROWN = [(x, y, None) for x, y in _to_road(offset(M, CROWN_OFF), road_axis())]
LINES = (CROWN, FOOT, SHOULDER, BRINK)
# top edge of 'sraz': M + TOP_OFF from the west end to the corner at the entrance wall
TOP = [(round(x, 3), round(y, 3)) for x, y in offset(M[:M.index(ENTR_FACE[0]) + 2], TOP_OFF) if x <= 139.0]

# --- near-vertical faces drawn as "skalní hrana" (step 2): top edge west -> east (downhill = south) and foot east ->
# west; the two close into a lens, contours end only on it ---
FACES = [
    {'id': 'sraz',                                 # under the tower, contours 5..10
     'top': TOP,
     'foot': [TOP[-1], (126.8, 60), (115, 65.5), (103, 70.5), (96.8, 74.7), (90.4, 86.5), (82.4, 98), (73.3, 110),
              (61.4, 120.3), (46.6, 125.1), (31, 127), (15.2, 126.3), (-0.5, 123), (-12.2, 118), (-19, 108),
              (-22.7, 96.2), (-24.2, 83), TOP[0]]},
    {'id': 'reka',                                 # above the river south-west of the bridge, contours -6..1
     'top': [(-31, 205.5), (-15, 204), (-5, 213), (5, 221.5), (15, 229.8), (25, 233.4), (31, 235), (40, 233.2),
             (50, 230.8), (61, 243)],
     'foot': [(61, 243), (50, 255), (40, 248.8), (31, 243.9), (25, 241.3), (15, 237.5), (5, 234.8), (-5, 229.9),
              (-15, 224.5), (-25, 218), (-31, 205.5)]},
]

# --- rebuilt region: masonry foot (north), western bank, old river axis (south), road shoulder (east) ---
NORTH = [(300, 100), (264, 101), (227, 84), (212, 76), (195.4, 74.8)] + [(x, y) for x, y, _ in CROWN[::-1]]

# western edge from the corner at the privy down the west flank (fix 3b)
WEST = [(-88, -37), (-92, -15), (-92, 10), (-92, 35), (-90, 62), (-87, 90), (-84, 130), (-80, 152), (-74, 170)]
EAST = [(185, 265), (235, 225), (285, 170), (305, 115)]
OMEGA, TOL, MAX_IT = 1.93, 2e-5, 4000

def new_south(old):
    """a copy of the South object with the moved reach; level at J0, at the bridge and below it unchanged"""
    pts = [jih.J0] + RIVER_VIA + [REJOIN]
    tan = [jih.unit(jih.J0, J0_TOWARDS)] + [jih.unit(pts[i - 1], pts[i + 1]) for i in range(1, len(pts) - 1)] \
        + [jih.unit(REJOIN, jih.B)]
    reach = [pts[0]]
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        c = math.dist(p, q)
        for k in range(1, 13):
            t = k / 12
            h = (2 * t**3 - 3 * t**2 + 1, t**3 - 2 * t**2 + t, -2 * t**3 + 3 * t**2, t**3 - t**2)
            reach.append(tuple(round(h[0] * p[j] + h[1] * c * tan[i][j] + h[2] * q[j] + h[3] * c * tan[i + 1][j], 5)
                               for j in (0, 1)))
    S = copy.copy(old)
    S.south = reach + [q for q in old.south if q[0] > REJOIN[0] + 0.5]
    S.axis = S.west + S.south[1:]
    j8, j7 = S.south[-1], jih.CTRL_AFTER[-2]
    S.ext = S.axis + [jih.add(j8, (j8[0] - j7[0], j8[1] - j7[1]), 3.0)]
    j = len(S.west) - 1
    s = list(old.s[:j + 1])
    for i in range(j + 1, len(S.ext)): s.append(s[-1] + math.dist(S.ext[i - 1], S.ext[i]))
    S.s = s
    S.sB = s[S.ext.index((round(jih.B[0], 5), round(jih.B[1], 5)))]
    S.s_end = s[len(S.axis) - 1]
    lb, sb = old.level(old.sB), S.sB
    S.level = lambda v: (S.rlev - (S.rlev - lb) * max(0.0, v) / sb) if v <= sb else lb - jih.LEVEL_FALL * (v - sb)
    return S

class Bluff:
    def __init__(self, t, old, base):
        """t: namespace of terrain.py, old: South of fix 1a, base: H1(p)"""
        self.t, self.old, self.base = t, old, base
        self.S = new_south(old)
        self.road = road_axis()
        cum = [0.0]
        for a, b in zip(self.road, self.road[1:]): cum.append(cum[-1] + math.dist(a, b))
        self.cum, self.L = cum, cum[-1]
        self.zg = old.road_z0
        self.m = self.zg / (self.L - ROAD_EASE / 2)
        old_reach = [q for q in old.south if q[0] < REJOIN[0]]
        self.region = EAST + NORTH + WEST + old_reach + [REJOIN, jih.AN]
        self.lines = [[(x, y, base((x, y)) if z is None else z) for x, y, z in ln] for ln in LINES]
        self.grid = None

    def road_height(self, a):
        """a = distance from the castle end of the deck"""
        if a < ROAD_EASE: return self.m * a * a / (2 * ROAD_EASE)
        return self.m * (min(a, self.L) - ROAD_EASE / 2)

    def _fixed(self, p):
        """prescribed height at p, or None (order: river bed, road, break lines)"""
        d, s, _ = self.S.nearest(p)
        if d <= BED_HALF: return self.S.bed(s)
        best = None
        for i in range(len(self.road) - 1):
            u, e = self.t['seg_proj'](p, self.road[i], self.road[i + 1])
            if e <= ROAD_HALF and (best is None or e < best[0]):
                best = (e, self.cum[i] + u * (self.cum[i + 1] - self.cum[i]))
        if best: return self.road_height(best[1])
        for ln in self.lines:
            for a, b in zip(ln, ln[1:]):
                u, e = self.t['seg_proj'](p, a[:2], b[:2])
                if e <= LINE_HALF and (best is None or e < best[0]): best = (e, a[2] + u * (b[2] - a[2]))
        return best[1] if best else None

    def solve(self, X0, Y0, D, grid):
        """grid[j][i] = H1 on the contour grid; changes it in place and keeps the difference for delta()"""
        ny, nx = len(grid), len(grid[0])
        V = [row[:] for row in grid]
        free, inner = [], []
        for j in range(1, ny - 1):
            y = Y0 + j * D
            for i in range(1, nx - 1):
                p = (X0 + i * D, y)
                if not self.t['inside'](p, self.region): continue
                inner.append((j, i))
                z = self._fixed(p)
                if z is None: free.append((j, i))
                else: V[j][i] = z
        for it in range(MAX_IT):
            big = 0.0
            for j, i in free:
                c = OMEGA * ((V[j - 1][i] + V[j + 1][i] + V[j][i - 1] + V[j][i + 1]) / 4 - V[j][i])
                V[j][i] += c
                if abs(c) > big: big = abs(c)
            if big < TOL: break
        assert big < TOL, 'relaxation did not converge'
        C = [[0.0] * nx for _ in range(ny)]
        for j, i in inner:
            C[j][i] = V[j][i] - grid[j][i]
            grid[j][i] = V[j][i]
        self.grid = (X0, Y0, D, nx, ny, C)
        self.stats = {'inner': len(inner), 'free': len(free), 'iterations': it + 1, 'road_m': self.L * jih.UNIT_M,
                      'grade_max': self.m / jih.UNIT_M, 'grade_mean': self.zg / (self.L * jih.UNIT_M)}
        return grid

    def data(self):
        """values for etapa0.py: moved axis and new outer road (G .. bridge .. Voskovice)"""
        d = self.S.data()
        o = self.old.data()['road']
        d['road'] = [[round(x, 3), round(y, 3)] for x, y in reversed(self.road)] + o[2:]
        return d
