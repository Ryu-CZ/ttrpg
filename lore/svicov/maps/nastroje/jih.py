"""South river, higher bridge (variant A) and far terrace; used by terrain.py `south=1`.

One numeric geometry for terrain, drawing and measurements: terrain.py computes the final river axis here and
stores it in the terrain file (`svicov_river`, `svicov_south`); etapa0.py draws from those values only.
Coordinates: sketch units before SCALE (x east, y south, 1 unit = 0.12 m). Heights: contour steps
(working estimate 1 step = about 1 m, not canon). Brief: work/001-potok-jih/build-brief.md (proposal, not canon).

The terrain change is limited to (see South.allowed):
  1. the far bank: west of the western stream and south of the southern river (steep bank, then a terrace);
  2. the castle side along the southern river (bank cut, fill of dry hollows below water level), fading to the
     old terrain away from the river and near every castle polygon;
  3. a narrow corridor of the outer road from the main gate to the bridge;
  4. the narrow channel of the western stream (CH_W from the axis, wider only where the old ground lies below
     the bed, i.e. at the north end of the grid): the model bed never rises downstream and stays under the
     reference level. Beyond the channel the castle-side cliff and the far bank are as before.
On the axis both sides give South.bed(s); everywhere outside these areas South.H() returns the old terrain."""
import math

# --- fixed geometry of the brief ---
J0 = (-74.9, 190.0)                                    # joint with the traced western axis
CTRL_BEFORE = [J0, (-58.0, 222.0), (-30.0, 251.0), (0.0, 278.0), (60.0, 301.43456)]
B = (131.44882, 320.0)                                 # bridge centre, fixed point of the axis
CTRL_AFTER = [(215.0, 341.71015), (300.0, 385.0), (420.0, 460.0)]
U = (-0.2514910813, 0.9678596159)                      # along the bridge, towards the village
UNIT_M = 0.12
DECK_LEN, DECK_W, DECK_Z = 14.0 / UNIT_M, 3.0 / UNIT_M, 0.0
ROAD_G = (195.4, 74.8)                                 # outer end of the inner road (etapa0.ROAD[0])
ROAD_END = (98.0, 448.0)
ARROW = ((109.0, 406.0), (98.0, 448.0))                # direction arrow "Voskovice"
LEVEL_FALL = 0.001                                     # fall of the reference water level per unit, from J0

# --- implementation choices within the limits of the brief ---
ROUND_FRAC, ROUND_N = 0.4, 16                          # corner rounding of the southern control polyline
D_BANK = 45.0                                          # far bank: axis -> terrace edge (brief: 30-50 units)
TERRACE_G = 0.0018                                     # terrace fall away from the river, steps/unit (1.5 %)
TERRACE_RISE, TERRACE_RUN = 0.12, 150.0          # the western terrace lies this much higher than at the bridge
FILL_0, FILL_K, FILL_D = 0.25, 0.015, 60.0             # floor of the castle-side valley bottom above water
EASE = 30.0                                            # road: length of the easing before the bridge, units
ROAD_HALF, ROAD_FADE = 14.0, 22.0                      # road corridor: full weight, fade width
KEEP = 16.0                                            # nothing changes this close to the castle polygons
ON_AXIS = 1e-3
CH_W = 8.0                                             # western channel: half width that is reshaped to the bed
CH_FILL = (36.0, 44.0)                                 # ground below the bed is raised fully / not at all
CH_JOIN = 16.0                                         # the channel passes into the southern bank cut over s = 0..16

def add(a, b, k=1.0): return (a[0] + b[0] * k, a[1] + b[1] * k)
def unit(a, b):
    l_ = math.dist(a, b); return ((b[0] - a[0]) / l_, (b[1] - a[1]) / l_)
def smooth(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def softmax(a, b, k):
    m = max(a, b); return m + k * math.log(math.exp((a - m) / k) + math.exp((b - m) / k))
def softmin(a, b, k): return -softmax(-a, -b, k)

AN = add(B, U, -DECK_LEN / 2)                          # castle end of the deck
AV = add(B, U, DECK_LEN / 2)                           # village end of the deck
V = (U[1], -U[0])                                      # across the deck (east, downstream)
DECK = [add(AN, V, DECK_W / 2), add(AV, V, DECK_W / 2), add(AV, V, -DECK_W / 2), add(AN, V, -DECK_W / 2)]

# 005: perpendicular to the western reach from (-83.1, 170) to (-79.1, 180).
BRIDGE_005_CENTER = (-79.62, 178.70)
BRIDGE_005_U = unit((0.0, 0.0), (-10.0, 4.0))           # from the castle towards Voskovice
BRIDGE_005_W, BRIDGE_005_Z = 4.4 / UNIT_M, 1.25
# The river crossing is 46 units from the castle end and 61 from the village end.
BRIDGE_005_AN = add(BRIDGE_005_CENTER, BRIDGE_005_U, -46.0)
BRIDGE_005_AV = add(BRIDGE_005_CENTER, BRIDGE_005_U, 61.0)
BRIDGE_005_V = (BRIDGE_005_U[1], -BRIDGE_005_U[0])
BRIDGE_005_DECK = [add(end, BRIDGE_005_V, side * BRIDGE_005_W / 2)
                   for end, side in ((BRIDGE_005_AN, 1), (BRIDGE_005_AV, 1),
                                     (BRIDGE_005_AV, -1), (BRIDGE_005_AN, -1))]

def southern_axis():
    """control polyline J0..J8 with rounded corners; J4-J6 stays straight and B is inserted as a vertex"""
    ctrl = CTRL_BEFORE + CTRL_AFTER
    out = [ctrl[0]]
    for i in range(1, len(ctrl) - 1):
        p, v, n = ctrl[i - 1], ctrl[i], ctrl[i + 1]
        c = ROUND_FRAC * min(math.dist(p, v), math.dist(v, n))
        a, b = add(v, unit(v, p), c), add(v, unit(v, n), c)
        for k in range(ROUND_N + 1):
            t = k / ROUND_N
            out.append(tuple((1 - t) ** 2 * a[j] + 2 * t * (1 - t) * v[j] + t * t * b[j] for j in (0, 1)))
    out.append(ctrl[-1])
    k = next(i for i in range(len(out) - 1) if out[i][0] < B[0] <= out[i + 1][0])
    out.insert(k + 1, B)
    return [(round(x, 5), round(y, 5)) for x, y in out]

class South:
    def __init__(self, t):
        """t: namespace of terrain.py (functions, parameters and the traced RIVER of the old mode)"""
        self.t = t
        old = [(float(x), float(y)) for x, y in t['RIVER']]
        j = next((i for i, q in enumerate(old) if math.dist(q, J0) < 1e-6), None)
        assert j is not None, f'J0 {J0} is not a point of the traced western axis; these coordinates need the current parameters'
        self.west = old[:j + 1]
        self.south = southern_axis()
        self.axis = self.west + self.south[1:]         # drawn axis, north end .. J8
        self._original_axis = self.axis
        j8, j7 = self.south[-1], CTRL_AFTER[-2]
        self.ext = self.axis + [add(j8, (j8[0] - j7[0], j8[1] - j7[1]), 3.0)]    # the valley goes on past J8
        i0 = j
        s = [0.0] * len(self.ext)
        for i in range(i0 + 1, len(self.ext)): s[i] = s[i - 1] + math.dist(self.ext[i - 1], self.ext[i])
        for i in range(i0 - 1, -1, -1): s[i] = s[i + 1] - math.dist(self.ext[i], self.ext[i + 1])
        self.s = s                                     # arc length from J0 (negative on the western part)
        self.sB = s[self.ext.index((round(B[0], 5), round(B[1], 5)))]
        self.s_end = s[len(self.axis) - 1]
        # far side of the river = inside this polygon
        e = self.ext[-1]
        self.farpoly = [(self.ext[0][0], -700.0)] + self.ext + [(e[0], 900.0), (-900.0, 900.0), (-900.0, -700.0)]
        self.rlev = t['par']('rlev', -7)
        self.kbank = t['par']('kbank', 0.25)
        self.bed0 = self.west_bed(J0)
        z = -self.s[0]                                 # western bed sampled every ~2 units: (x, y, height)
        n = int(z / 2) + 1
        self._wb = [(*self.point_at(-z * k / n), self.west_bed(self.point_at(-z * k / n))) for k in range(n + 1)]
        zg = self.H_old(ROAD_G)
        self.road_len = math.dist(ROAD_G, AN)
        self.road_z0, self.road_m = zg, zg / (self.road_len - EASE / 2)

    # --- river ---
    def nearest(self, p):
        """distance to the axis, arc length of the foot point, foot point"""
        best = (1e18, 0.0, None)
        px, py = p
        for i in range(len(self.ext) - 1):
            ax, ay = self.ext[i]; bx, by = self.ext[i + 1]
            dx, dy = bx - ax, by - ay
            u = ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)
            u = 0.0 if u < 0 else 1.0 if u > 1 else u
            qx, qy = ax + u * dx, ay + u * dy
            d2 = (px - qx) ** 2 + (py - qy) ** 2
            if d2 < best[0]: best = (d2, self.s[i] + u * (self.s[i + 1] - self.s[i]), (qx, qy))
        return math.sqrt(best[0]), best[1], best[2]
    def far(self, p): return self.t['inside'](p, self.farpoly)
    def level(self, s):
        """reference water level: constant on the western part, falling from J0"""
        return self.rlev - LEVEL_FALL * max(0.0, s)
    def bed(self, s):
        """model height on the whole axis: never above the reference level, never rising downstream"""
        return min(self.level(s), self.bed0)
    def point_at(self, s):
        for i in range(len(self.ext) - 1):
            if self.s[i + 1] >= s:
                u = max(0.0, (s - self.s[i]) / (self.s[i + 1] - self.s[i]))
                a, b = self.ext[i], self.ext[i + 1]
                return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
        return self.ext[-1]

    # --- terrain ---
    def H_old(self, p): return self.t['H'](p)
    def castle_old(self, p):
        """castle-side branch of the old western stream model, continuous across the axis: H_old picks the
        side by the sign of a cross product, which flips by rounding on and next to the axis"""
        t = self.t; r = t['RIVER']
        n = t['noise_term'](p)
        h = t['H'](p, False) - n
        dr = min(t['seg_proj'](p, r[i], r[i + 1])[1] for i in range(len(r) - 1))
        return softmin(h, self.rlev + self.kbank * dr, 0.3) + n
    def west_bed(self, q):
        """old castle-side value on the western axis (gives the bed at J0 and the shape of the far bank)"""
        return self.castle_old(q)
    def west_field(self, p, d):
        """western bed carried over the far bank: weighted mean of the nearby axis, continuous in p
        (the nearest point itself jumps between meanders and would leave seams)"""
        px, py = p; sw = swv = 0.0
        for x, y, v in self._wb:
            e = math.hypot(px - x, py - y) - d
            if e < 80:
                w = math.exp(-e / 8.0) * (1 - e / 80.0)
                sw += w; swv += w * v
        return swv / sw
    def fill(self, h, d, bed):
        """raise ground lying below the bed next to the western channel (no trapped hollows beside the stream)"""
        if h >= bed: return h
        return h + (bed - h) * (1 - smooth((d - CH_FILL[0]) / (CH_FILL[1] - CH_FILL[0])))
    def far_height(self, p, d, s):
        if s > 0: a = self.bed(s)
        else:                                          # western bank: from the bed on the axis, old shape beyond CH_W
            a = self.bed0 + (self.west_field(p, d) - self.bed0) * smooth(-s / 40.0) * smooth(d / CH_W)
        d_av = DECK_LEN / 2
        # level along the river downstream of the bridge, very gently higher to the west of it (rovnější terén)
        terrace = TERRACE_RISE * smooth((self.sB - s) / TERRACE_RUN) - TERRACE_G * (d - d_av)
        h = a + (terrace - a) * smooth(d / D_BANK)
        return self.fill(h, d, self.bed(s)) if s <= 0 else h
    def castle_region(self, p):
        """0..1: where the castle side may be remodelled along the southern river"""
        x, y = p
        f = max(0.0, min(1.0, x / 250.0))
        y0, y1 = 180 + (40 - 180) * f, 215 + (220 - 215) * f
        r = smooth((y - y0) / (y1 - y0))
        if r <= 0: return 0.0
        return r * smooth((self.castle_dist(p) - KEEP) / 50.0)
    def castle_dist(self, p):
        t = self.t
        return min(t['dist_poly'](p, t['CORE']), t['dist_poly'](p, t['BAILEY']), t['dist_poly'](p, t['GARDEN']),
                   max(0.0, math.dist(p, t['TOWER_C']) - t['TOWER_R']))
    def road_height(self, a):
        """graded road surface G -> castle abutment, a = distance from G: even fall, eased to level at the bridge"""
        L, m = self.road_len, self.road_m
        a = max(0.0, min(L, a))
        if a <= L - EASE: return self.road_z0 - m * a
        u = a - (L - EASE)
        return self.road_z0 - m * (L - EASE) - m * u + m * u * u / (2 * EASE)
    def road_weight(self, p):
        d_ = unit(ROAD_G, AN)
        rx, ry = p[0] - ROAD_G[0], p[1] - ROAD_G[1]
        a, off = rx * d_[0] + ry * d_[1], abs(-rx * d_[1] + ry * d_[0])
        if a <= 0 or a >= self.road_len + 15 or off >= ROAD_HALF + ROAD_FADE: return 0.0, a
        w = (1 - smooth((off - ROAD_HALF) / ROAD_FADE)) * smooth(a / 15.0) * smooth((self.castle_dist(p) - KEEP) / 20.0)
        if a > self.road_len: w *= 1 - smooth((a - self.road_len) / 15.0)
        return w, a
    def castle_bank(self, p, d, s):
        """old terrain, along the southern river remodelled: filled valley floor and bank cut"""
        h = self.H_old(p)
        if s > 0:
            lam = self.castle_region(p) * smooth(s / 25.0)
            if lam > 0:
                n = self.t['noise_term'](p)
                base = self.t['H'](p, False) - n + n * smooth(d / 25.0)
                floor = self.level(s) + FILL_0 + FILL_K * min(d, FILL_D)
                new = softmin(softmax(base, floor, 0.4), self.level(s) + self.kbank * d, 0.3)
                h += (new - h) * lam
        return h
    def west_channel(self, p, d, s):
        """castle side of the western stream: the bed on the axis, the old cliff from CH_W outwards"""
        bed = self.bed(s)
        h = self.fill(self.castle_old(p) if d < CH_W else self.H_old(p), d, bed)
        return bed + (h - bed) * smooth(d / CH_W)
    def south_channel(self, p, d, s, q):
        h = self.castle_bank(p, d, s)
        wc = min(8.0, 0.5 * s)                         # the axis itself carries the bed, no noise dams:
        if d < wc:                                     # shift by the error at the foot, keep the bank slope
            h += (self.bed(s) - self.castle_bank(q, 0.0, s)) * (1 - smooth(d / wc))
        return h
    def castle_height(self, p, d, s, q):
        m = smooth(s / CH_JOIN)                        # 0 western channel .. 1 southern river
        h = self.south_channel(p, d, s, q) if m > 0 else 0.0
        if m < 1: h = (1 - m) * self.west_channel(p, d, s) + m * h
        w, a = self.road_weight(p)
        if w > 0: h += (self.road_height(a) - h) * w
        return h
    def H(self, p):
        d, s, q = self.nearest(p)
        if self.far(p): return self.far_height(p, d, s)
        return self.castle_height(p, d, s, q)
    def allowed(self, p):
        """explicit zone of the terrain change; outside it H(p) == H_old(p)"""
        d, s, _ = self.nearest(p)
        if self.far(p): return True
        if s < CH_JOIN and (d < CH_W or (d < CH_FILL[1] and self.H_old(p) < self.bed(s))): return True
        if s > 0 and (self.castle_region(p) > 0 or d < min(8.0, 0.5 * s)): return True
        return self.road_weight(p)[0] > 0

    # --- map sheet ---
    def clip_extra(self, x, y):
        """southern addition to the contour clip ellipse of terrain.py (north and west stay as before)"""
        if y < 150 or y > 500: return False
        if ((x - 110) / 340.0) ** 4 + ((y - 240) / 265.0) ** 4 <= 1: return True
        return self.nearest((x, y))[0] <= 75

    def data(self):
        """values read by etapa0.py"""
        bridge = {"center": list(B), "u": list(U), "castle_end": list(AN), "village_end": list(AV),
                  "deck": [list(q) for q in DECK], "deck_level": DECK_Z}
        # sraz.new_south replaces the axis on the hill export copy. The original South
        # still feeds the existing terrain corrections and the legacy export.
        if self.axis is not self._original_axis:
            _, station, _ = self.nearest(BRIDGE_005_CENTER)
            bridge = {"center": list(BRIDGE_005_CENTER), "u": list(BRIDGE_005_U),
                      "castle_end": list(BRIDGE_005_AN), "village_end": list(BRIDGE_005_AV),
                      "deck": [list(q) for q in BRIDGE_005_DECK], "deck_level": BRIDGE_005_Z,
                      "water_level": self.level(station)}
        return {"axis": [list(q) for q in self.axis], "j0_index": len(self.west) - 1,
                "s_j0": 0.0, "s_b": self.sB, "s_j8": self.s_end,
                "level": {"j0": self.level(0), "b": self.level(self.sB), "j8": self.level(self.s_end)},
                "bridge": bridge,
                "road": [list(ROAD_G), list(AN), list(B), list(AV), list(ROAD_END)],
                "arrow": [list(q) for q in ARROW]}
