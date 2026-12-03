"""Natural hill and drained valley (task 003); used by terrain.py `hill=1` together with `south=1 river=1`.

The field of task 001 (`H0` = jih.South.H) is the input here, without the former southeast approach in 005.
The South object supplies the river axis, reference level L(s) and bed.
Brief: work/003-prirozeny-kopec/build-brief.md (proposal, not canon). Coordinates: sketch units (x east,
y south, 1 unit = 0.12 m). Heights: contour steps (1 step = about 1 m is a working estimate only).

Layers, in this order (all constants below):
  1. natural land, independent of walls, wall polygons and the tower circle: crown N, its lower flanks, the
     castle-side valley floor (envelope above the river, low ground by the stables);
  2. the western rock and river banks: H0 stays near the water and passes into the natural land;
  3. operational surfaces kept from H0: yard round the well, outer bailey, garden, thresholds;
  4. far bank: a terrace that falls with the valley;
  5. no ground below the reference level outside the narrow channel, except a shallow strip along its edge where
     H0 on the edge already lies below the level (at most 0.105 step);
  6. inner road: one profile that never falls towards the castle and stays within ROAD_MAX of H0;
  7. drainage: priority flood on the grid, only raising, only where a hollow would trap water (capped on the
     open ground of the outer bailey, fix 1c).
  8. sraz.py: rock bluff and spur under the tower, river drawn closer and southeast slope rebuilt in 005.
H(p) = A(p) (layers 1-6, analytic) + bilinear correction of layer 7 (none on the road and in the channel)
+ bilinear difference of layer 8, followed by the local northern grade (008)."""
import heapq, math
from copy import copy
import jih
import sraz
import sever

# --- 1 natural crown (proposal, section "Nove pole kopce") ---
SUMMIT, H_SUMMIT = (43.0, -52.0), 12.6
WIDTH = 200.0                                      # allowed 175-200
K_SOUTH = 0.000032                                 # allowed 0.000025-0.000040
SUP_C, SUP_R, RHO_IN = (55.0, -105.0), (250.0, 340.0), 0.70   # support ellipse: N unchanged inside RHO_IN
FLANK_N, FLANK_E, FLANK_S, FLANK_W = 60.0, 30.0, 14.0, 0.15   # beyond RHO_IN the crown bends down: slope per unit of
#                                                    rho to the north, east/west and south, and the easing
# --- castle-side valley floor ---
ENV_0, ENV_K, ENV_SOFT = 0.5, 0.018, 30.0          # envelope L + 0.5 + 0.018 d; blend of the two river reaches
NIVA_0, NIVA_K, NIVA_D0 = 0.62, 0.0048, 10.0       # low ground by the stables: L + 0.62 .. about 1.5
NIVA_D = (170.0, 245.0)                            # distance from the southern river: full .. none
NIVA_X = (200.0, 255.0)                            # eastwards: none .. full
SMAX_K = 3.0
# --- 2 western rock / river banks ---
ROCK_K = 0.41                                      # natural land stays under the rock face L + 0.41 d' (the old bank)
ROCK_SMOOTH = 14.0                                 # d' = distance to the axis averaged over +-14 units: no kinks
BLEND_D = (8.0, 20.0)                              # H0 -> natural between these distances from the axis (by distance
#                                                    only: the old height of 3-7 steps carried the wall-shaped flank)
CH_W = 8.0                                         # channel: H == H0 up to CH_W (may lie below water)
CH_RAMP = 4.0                                      # temporary: where H0 on the CH_W edge lies below the level, the
#                                                    ground climbs back to the dry field over this distance
# --- 3 operational surfaces (H0) ---
WELL_C = (87.0 - 1.0 / 0.12, -163.0 + 1.0 / 0.12)  # as etapa0.WELL_C
YARD_R, YARD_Q = (60.0, 80.0), (0.7, 1.3)
BAILEY_FADE = 48.0                                  # the difference at the bailey edge dies out over this distance
GARDEN_FADE = (8.0, 30.0)
# thresholds: (name, centre, full radius, outer radius, target: None = H0 at the centre, 'h0' = H0 field)
PADS = (("pata schodu", (-83.34, -117.83), 6.0, 38.0, None),
        ("jizni dvere knihovny", (-55.76, -102.16), 7.0, 32.0, None),
        ("dvere vezicky", (1.98, -237.89), 7.0, 28.0, None),
        ("dvere vezicka - knihovna", (-28.42, -223.59), 5.0, 18.0, None),
        ("dvere dilny", (123.0, -58.0), 7.0, 26.0, None),
        ("dvere pristresku", (68.29, -38.16), 7.0, 24.0, None),
        ("vnitrni brana G1", (213.24, -223.24), 16.0, 45.0, 'h0'),
        ("vnitrni brana G2", (182.52, -243.29), 16.0, 45.0, 'h0'))
# --- 4 far terrace ---
M_NORTH, M_WEST, M_SOUTH, M_EAST = 0.0012, 0.00048, 0.001, 0.0013   # fall per unit: northern part of the western
#                                                    reach, rest of it, level fall (southern reach), below the bridge
NORTH_TO = (-330.0, -230.0)                        # M_NORTH -> M_WEST between these stations
EAST_FROM = 60.0                                   # M_EAST starts this far below the bridge
CROSS_G, CROSS_FAR, CROSS_D = 0.0018, 0.0003, (145.0, 205.0)  # fall away from the river, saturating far from it
WAVE_L, WAVE_AL, WAVE_X, WAVE_AX = 760.0, 0.03, 200.0, 0.012
FAR_BANK = 45.0
# --- 5 dry ground ---
DRY_K, DRY_MAX = 0.004, 0.35
# --- 6 inner road: copy of etapa0.ROAD (asserted there) ---
ROAD_CTL = [(195.4, 74.8), (198.15, 57.9), (202.73773251046714, 44.673030943847984), (209.0, 20.0), (219.0, -20.0),
            (233.0, -95.0), (233.0, -160.0), (223.15782397562612, -210.68675629754026),
            (216.9613810898359, -218.53558395287453), (213.24351535836178, -223.24488054607508),
            (209.52564962688766, -227.95417713927563), (188.16010119219567, -241.2586520290442),
            (182.5159571938169, -243.29424494649228), (176.8718131954381, -245.32983786394036),
            (167.46490653147347, -248.72249272635383), (140.0, -254.0), (108.0, -246.0), (80.0, -215.0),
            (55.0, -168.0), (46.0, -112.0), (42.0, -62.0)]
ROAD_BAND = (8.3, 21.0)                            # about 1 m full, fade to 2.5 m
ROAD_SMOOTH, ROAD_PASSES = 6.0, 6                    # moving average of +-6 units, repeated
ROAD_MAX = 0.14                                    # the profile stays this close to H0 (brief: at most 0.15)
PAD_BAILEY = 6.0                                   # a flat threshold pad dies out this far from the outer bailey
# --- 007: narrow outside-foot masks before drainage ---
# K1 stationing stays on the surveyed curtain axes; these offsets were measured
# on the accepted 1.9 m footing (1 sketch unit = 0.12 m).
FOOT_NW = (((199.39, -293.82), (41.91, -316.93), 7.1),
           ((41.91, -316.93), (-34.11, -246.07), 6.7))
FOOT_W = (-108.086, -131.395)                       # K07/K08, footing on the outside bisector
WEST_NORMAL = (-0.990458, -0.137813)

def frame(p, origin, u):
    x, y = p[0] - origin[0], p[1] - origin[1]
    return (x * u[0] + y * u[1], y * u[0] - x * u[1])

def wall_axis(a, b):
    length = math.dist(a, b)
    return (b[0] - a[0]) / length, (b[1] - a[1]) / length

NW_AXIS = [wall_axis(a, b) for a, b, _ in FOOT_NW]
WEST_TANGENT = (WEST_NORMAL[1], -WEST_NORMAL[0])
W_AXIS = (wall_axis((-34.11, -246.07), (-102.30, -130.59)),
          wall_axis((-102.30, -130.59), (-80.42, -47.30)))

# --- 7 drainage ---
EPS = 0.00012                                      # 0.1 % in steps per unit
FILL_CAP = 0.145                                   # outer bailey off the road: the fill stays this close to H0
FILL_EDGE = 6.0                                    # the cap fades out this far outside the bailey ...
FILL_ROAD = (17.0, ROAD_BAND[1])                   # ... and towards the inner road (none .. full)
# second pass on a finer grid where the field changes faster than the base grid (under walls, at the gates):
# (x0, x1, y0, y1); the window edge is the way out, so the correction is zero there
REFINE_D = 0.25
REFINE = ((130.0, 244.0, 30.0, 96.0), (130.0, 195.0, -215.0, -48.0), (135.0, 192.0, -250.0, -222.0),
          (105.0, 130.0, -70.0, -42.0), (52.0, 74.0, -52.0, -24.0), (0.0, 18.0, -242.0, -222.0),
          (248.0, 296.0, -102.0, -80.0), (250.0, 278.0, 78.0, 102.0), (324.0, 346.0, -112.0, -92.0),
          (-230.0, -218.0, -402.0, -384.0), (-230.0, -218.0, -274.0, -256.0))

def clamp01(t): return 0.0 if t < 0 else 1.0 if t > 1 else t
def smooth(t):
    t = clamp01(t); return t * t * t * (t * (6 * t - 15) + 10)
def step(d, a, b): return smooth((d - a) / (b - a))
def smax(a, b, k):
    """smooth maximum with compact support: equals max(a, b) where they differ by k or more"""
    m = a if a > b else b
    if k <= 0: return m
    e = (k - abs(a - b)) / k
    return m + e * e * k / 4 if e > 0 else m
def smin(a, b, k): return -smax(-a, -b, k)
def chaikin(pts, it=4):
    for _ in range(it):
        out = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            out += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]), (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
        pts = out + [pts[-1]]
    return pts

class Line:
    """polyline with arc length; nearest() = (distance, arc length of the foot)"""
    def __init__(self, pts, s0=None):
        self.p = [tuple(q) for q in pts]
        if s0 is None:
            s0 = [0.0]
            for a, b in zip(self.p, self.p[1:]): s0.append(s0[-1] + math.dist(a, b))
        self.s = s0
        self.seg = []
        for i in range(len(self.p) - 1):
            ax, ay = self.p[i]; bx, by = self.p[i + 1]
            dx, dy = bx - ax, by - ay
            if dx * dx + dy * dy > 0: self.seg.append((ax, ay, dx, dy, dx * dx + dy * dy, self.s[i], self.s[i + 1] - self.s[i]))
    def nearest(self, p):
        px, py = p; best = 1e30; sb = 0.0
        for ax, ay, dx, dy, l2, s, ds in self.seg:
            u = ((px - ax) * dx + (py - ay) * dy) / l2
            u = 0.0 if u < 0 else 1.0 if u > 1 else u
            ex, ey = px - ax - u * dx, py - ay - u * dy
            d2 = ex * ex + ey * ey
            if d2 < best: best, sb = d2, s + u * ds
        return math.sqrt(best), sb

class HillBluff(sraz.Bluff):
    def _fixed(self, p):
        # The 003 alignment is still exported until K4. Only the replacement road may fix terrain heights.
        if self.road[0] == jih.AN:
            return self._line_height(p, self.lines)
        return super()._fixed(p)


class Hill:
    def __init__(self, t, south):
        """t: namespace of terrain.py, south: its jih.South"""
        self.t = t
        # The south-only terrain still uses the former bridge and approach.
        self.S = S = copy(south)
        S.road_weight = lambda p: (0.0, 0.0)
        j = len(S.west) - 1
        self.west = Line(S.ext[:j + 1], S.s[:j + 1])
        self.sth = Line(S.ext[j:], S.s[j:])
        # samples of the axis for the smooth along-valley coordinate of the far bank
        n = int((S.s[-1] - S.s[0]) / 2.0)
        self.samples = [(*S.point_at(S.s[0] + (S.s[-1] - S.s[0]) * k / n), S.s[0] + (S.s[-1] - S.s[0]) * k / n) for k in range(n + 1)]
        self._tables()
        self.terrace_datum = S.nearest(jih.AV)[0]  # preserve the terrace height datum from 003
        self.road = Line(chaikin(ROAD_CTL))
        self._road_profile()
        self.pads = [(c, r0, r1, S.H(c) if z is None else None) for _, c, r0, r1, z in PADS]
        self.corr = None
        self.bluff = None
        self.north_final = False
        self._edge = None
        self.foot_enabled = not t['par']('hradby_old', 0)
        # axis averaged along its length, for the rock face only
        pts = []
        m = int(ROCK_SMOOTH / 2.0)
        for i in range(len(self.samples)):
            part = self.samples[max(0, i - m): i + m + 1]
            pts.append((sum(q[0] for q in part) / len(part), sum(q[1] for q in part) / len(part)))
        self.soft_axis = Line(pts)

    # ---------- 4: far terrace ----------
    def m_long(self, s):
        sB = self.S.sB
        return (M_NORTH + (M_WEST - M_NORTH) * step(s, *NORTH_TO) + (M_SOUTH - M_WEST) * step(s, -40, 40)
                + (M_EAST - M_SOUTH) * step(s - sB, EAST_FROM, EAST_FROM + 80))
    def _tables(self):
        S = self.S
        # T_long(s) = -integral of m from sB; midpoint rule on a fixed 1-unit lattice around sB
        lo, hi = int(S.s[0] - S.sB) - 2, int(S.s[-1] - S.sB) + 2
        tab = {0: 0.0}
        for k in range(1, hi + 1): tab[k] = tab[k - 1] - self.m_long(S.sB + k - 0.5)
        for k in range(-1, lo - 1, -1): tab[k] = tab[k + 1] + self.m_long(S.sB + k + 0.5)
        self._tl, self._lo, self._hi = tab, lo, hi
        # cross fall as a function of the distance from the axis
        cr = [0.0]
        for k in range(1, 1101):
            c = CROSS_G + (CROSS_FAR - CROSS_G) * step(k - 0.5, *CROSS_D)
            cr.append(cr[-1] + c)
        self._cr = cr
    def T_long(self, s):
        u = min(max(s - self.S.sB, self._lo), self._hi - 1e-9)
        k = math.floor(u); f = u - k
        return self._tl[k] + (self._tl[k + 1] - self._tl[k]) * f
    def cross_fall(self, d):
        def at(x):
            k = min(int(x), len(self._cr) - 2); f = x - k
            return self._cr[k] + (self._cr[k + 1] - self._cr[k]) * f
        return at(d) - at(self.terrace_datum)
    def s_smooth(self, p, d):
        """along-valley coordinate without seams between meanders: weighted mean of the nearby axis"""
        px, py = p; lam = max(3.0, 0.22 * d); cut = d + 9 * lam
        sw = swv = 0.0
        for x, y, s in self.samples:
            e2 = (px - x) * (px - x) + (py - y) * (py - y)
            if e2 > cut * cut: continue
            w = math.exp(-(math.sqrt(e2) - d) / lam)
            sw += w; swv += w * s
        return swv / sw
    def terrace(self, p, d):
        s = self.s_smooth(p, d)
        damp = step(d, FAR_BANK, FAR_BANK + 50)
        wave = WAVE_AL * math.sin(2 * math.pi * (s - self.S.sB) / WAVE_L) + WAVE_AX * math.sin(2 * math.pi * (d - self.terrace_datum) / WAVE_X)
        return self.T_long(s) - self.cross_fall(d) + damp * wave
    def far_field(self, p, d, s, h0):
        t0 = 0.12 * self.t_old_smooth((self.S.sB - s) / 150.0) - 0.0018 * (d - 14.0 / 0.12 / 2)   # terrace term of jih.py
        w = step(d, CH_W, FAR_BANK)
        if w <= 0: return h0
        return h0 + (self.terrace(p, d) - t0) * w
    @staticmethod
    def t_old_smooth(t):
        t = clamp01(t); return t * t * (3 - 2 * t)

    # ---------- 1: natural land on the castle side ----------
    @staticmethod
    def crown(p, width=WIDTH, k_south=K_SOUTH):
        x, y = p
        dy = y - SUMMIT[1]
        u = (x - (SUMMIT[0] - 0.09 * dy)) / width
        r = math.sqrt((x - SUMMIT[0]) ** 2 + dy * dy + 64.0) - 8.0
        return H_SUMMIT - 0.0064 * r - 0.4 * u * u - 4 * u ** 4 - k_south * max(0.0, dy) ** 2
    @staticmethod
    def rho(p): return math.hypot((p[0] - SUP_C[0]) / SUP_R[0], (p[1] - SUP_C[1]) / SUP_R[1])
    def hill_land(self, p):
        r = self.rho(p); e = r - RHO_IN
        drop = 0.0
        if e > 0:
            c = (p[1] - SUP_C[1]) / SUP_R[1] / r           # -1 north .. +1 south
            k = FLANK_E + (FLANK_N - FLANK_E) * min(c, 0.0) ** 2 + (FLANK_S - FLANK_E) * max(c, 0.0) ** 2
            drop = k * (e * e / (2 * FLANK_W) if e < FLANK_W else e - FLANK_W / 2)
        return self.crown(p) - drop
    def valley_floor(self, p):
        """envelope above the river and the low ground by the stables"""
        dw, _ = self.west.nearest(p); ds, ss = self.sth.nearest(p)
        m = min(dw, ds)
        ww, ws = math.exp(-(dw - m) / ENV_SOFT), math.exp(-(ds - m) / ENV_SOFT)
        d = m - ENV_SOFT * math.log(ww + ws)                       # soft minimum of the two reaches
        lw, ls = self.S.level(0.0), self.S.level(ss)
        lev = (ww * lw + ws * ls) / (ww + ws)
        env = lev + ENV_0 + ENV_K * max(d, 0.0)
        wn = step(p[0], *NIVA_X) * (1 - step(ds, *NIVA_D))
        if wn > 0:
            e = max(0.0, ds - NIVA_D0)
            low = ls + NIVA_0 + NIVA_K * (e * e / 40.0 if e < 20 else e - 10.0)
            env += (low - env) * wn
        return env
    def natural(self, p): return smax(self.hill_land(p), self.valley_floor(p), SMAX_K)

    # ---------- 2, 3: castle side ----------
    def castle_field(self, p, d, s, h0):
        if d <= CH_W: return h0
        L = self.S.level(s)
        nat = self.natural(p)
        if d < 80: nat = smin(nat, L + ROCK_K * self.soft_axis.nearest(p)[0], 1.0)
        h = self.yard(p, h0 + (nat - h0) * step(d, *BLEND_D), h0)
        # operational surfaces: outer bailey and garden keep H0
        t = self.t
        if -20 < p[0] < 380 and -320 < p[1] < 170:
            db = t['dist_poly'](p, t['BAILEY'])
            if db <= 0: h = h0
            elif db < BAILEY_FADE: h += self._edge_difference(p, db) * (1 - step(db, 0.0, BAILEY_FADE))
            dg = t['dist_poly'](p, t['GARDEN'])
            h += (h0 - h) * (1 - step(dg, *GARDEN_FADE))
        return self.yard(p, h, h0)                       # the inner yard keeps H0 exactly, also after the edges
    def yard(self, p, h, h0):
        q = math.hypot((p[0] - WELL_C[0]) / YARD_R[0], (p[1] - WELL_C[1]) / YARD_R[1])
        return h + (h0 - h) * (1 - step(q, *YARD_Q))
    def _edge_difference(self, p, db):
        """H0 minus the natural land on the bailey edge, carried outwards as a smooth weighted mean of the nearby
        edge points (no wall-shaped drop of the old model is carried along)"""
        if self._edge is None:
            B = self.t['BAILEY']; out = []
            for a, b in zip(B, B[1:] + B[:1]):
                n = max(1, int(math.dist(a, b)))
                for k in range(n):
                    q = (a[0] + (b[0] - a[0]) * (k + 0.5) / n, a[1] + (b[1] - a[1]) * (k + 0.5) / n)
                    d, s, _ = self.S.nearest(q); h0 = self.S.H(q)
                    out.append((q[0], q[1], h0 - self.yard(q, self.natural(q), h0)))
            self._edge = out
        lam = 0.4 + 0.3 * db
        sw = swv = 0.0
        for x, y, v in self._edge:
            e = math.hypot(p[0] - x, p[1] - y) - db
            if e < 9 * lam:
                w = math.exp(-e / lam); sw += w; swv += w * v
        return swv / sw
    def operational(self, p, h, h0):
        for c, r0, r1, z in self.pads:
            r = math.dist(p, c)
            if r >= r1: continue
            w = 1 - step(r, r0, r1)
            if z is not None and -20 < p[0] < 380 and -320 < p[1] < 170:    # outer bailey and garden stay as they are
                w *= step(self.t['dist_poly'](p, self.t['BAILEY']), 0.0, PAD_BAILEY)
            h += ((h0 if z is None else z) - h) * w
        return h

    def pre_road(self, p):
        """layers 1-5"""
        S = self.S
        d, s, foot = S.nearest(p)
        h0 = S.H(p)
        if d <= CH_W: return h0
        L = S.level(s)
        far = S.far(p)
        h = self.far_field(p, d, s, h0) if far else self.castle_field(p, d, s, h0)
        h = self.operational(p, h, h0)
        m = min(DRY_K * (d - CH_W), DRY_MAX)
        h = smax(h, L + m, min(0.3, m))
        if d < CH_W + CH_RAMP:                     # keep the ground continuous with H0 on the channel edge
            k = CH_W / d                           # the edge point of the same foot: same station, same level
            low = L - S.H((foot[0] + (p[0] - foot[0]) * k, foot[1] + (p[1] - foot[1]) * k))
            if low > 0: h -= low * (1 - step(d, CH_W, CH_W + CH_RAMP))
        return h

    # ---------- 6: inner road ----------
    def _road_profile(self):
        ln = self.road; total = ln.s[-1]
        n = int(total / 0.25) + 1
        self._rs = total / n
        z, top = [], -1e9
        for k in range(n + 1):
            a = self._rs * k
            z.append(self.S.H(self._on(ln, a)))
        self.road_old = z
        # corridor around H0 that a never falling profile can follow: lo and hi are themselves never falling
        lo, top = [], z[0]
        for v in z:
            top = max(top, v - ROAD_MAX); lo.append(top)
        hi, bot = [0.0] * (n + 1), z[-1]
        for k in range(n, -1, -1):
            bot = min(bot, z[k] + ROAD_MAX); hi[k] = bot
        assert all(a <= b for a, b in zip(lo, hi)), 'H0 falls by more than 2 ROAD_MAX along the road'
        w = int(ROAD_SMOOTH / self._rs)
        out = list(z)
        for _ in range(ROAD_PASSES):
            acc = [0.0]
            for v in out: acc.append(acc[-1] + v)
            avg = []
            for k in range(n + 1):
                h = min(w, k, n - k)                 # symmetric window shrinking at the ends keeps them exact
                avg.append((acc[k + h + 1] - acc[k - h]) / (2 * h + 1))
            top = -1e9
            for k in range(n + 1):
                top = max(top, avg[k]); out[k] = min(max(top, lo[k]), hi[k])
        out[0], out[-1] = z[0], z[-1]
        assert all(a <= b for a, b in zip(out, out[1:])), 'road profile falls'
        self.road_new = out
    @staticmethod
    def _on(ln, a):
        for i in range(len(ln.p) - 1):
            if ln.s[i + 1] >= a:
                u = (a - ln.s[i]) / ((ln.s[i + 1] - ln.s[i]) or 1.0)
                p, q = ln.p[i], ln.p[i + 1]
                return (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u)
        return ln.p[-1]
    def road_height(self, a):
        x = min(max(a / self._rs, 0.0), len(self.road_new) - 1 - 1e-9)
        k = int(x); f = x - k
        return self.road_new[k] + (self.road_new[k + 1] - self.road_new[k]) * f

    def road_weight(self, p):
        """(0..1: how fully the inner road shapes the ground here, arc length of the nearest road point)"""
        if not (-20 < p[0] < 270 and -290 < p[1] < 100): return 0.0, 0.0
        off, a = self.road.nearest(p)
        if off >= ROAD_BAND[1] or a <= 0: return 0.0, a
        (ex, ey), (fx, fy) = self.road.p[-2], self.road.p[-1]
        beyond = ((p[0] - fx) * (fx - ex) + (p[1] - fy) * (fy - ey)) / math.dist((ex, ey), (fx, fy))
        w = (1 - step(off, *ROAD_BAND)) * step(a, 0.0, 12.0)   # fade towards the threshold at G
        if a > self.road.s[-1] - 1.0: w *= 1 - step(beyond, 0.0, 9.0)   # the summit stays as it is
        return w, a
    def pre_foot(self, p):
        """layers 1–6, before the local wall-foot adjustment."""
        h = self.pre_road(p)
        w, a = self.road_weight(p)
        if w > 0: h += (self.road_height(a) - h) * w
        return h

    def foot_weights(self, p):
        # Tight bounding boxes keep the unaffected field on the old code path.
        x, y = p
        if -190 < x < 245 and -435 < y < -163:
            s, d1 = frame(p, FOOT_NW[0][0], NW_AXIS[0])
            t, d2 = frame(p, FOOT_NW[1][0], NW_AXIS[1])
            d1 -= FOOT_NW[0][2]
            d2 -= FOOT_NW[1][2]
            d = smax(d1, d2, 24.0)
            w = step(s, 1, 84) * (1 - step(t, 78, 159))
            w *= step(d, 6.1, 7.7) * (1 - step(d, 50, 84))
            w *= 1 - step(y, -225, -163)
            if w > 0:
                return w, d, 0.0, 0.0, 0.0
        if -185 < x < -65 and -216 < y < -49:
            v, d = frame(p, FOOT_W, WEST_TANGENT)
            # Test both sides of the footing, not the plane through the apex:
            # the wall falls away from the bisector as one moves along either flank.
            outside = max(frame(p, FOOT_W, u)[1] for u in W_AXIS)
            w = step(outside, 0.65, 1.8) * (1 - step(d, 19, 33))
            w *= 1 - step(abs(v), 28, 62)
            if w > 0:
                return 0.0, 0.0, w, v, d
        return 0.0, 0.0, 0.0, 0.0, 0.0

    def A(self, p):
        """Analytic field including local footing work, before priority flood."""
        h = self.pre_foot(p)
        if not self.foot_enabled:
            return h
        wn, dn, ww, vw, dw = self.foot_weights(p)
        if not (wn or ww):
            return h
        water = step(self.S.nearest(p)[0], CH_W + CH_RAMP, CH_W + 2 * CH_RAMP)
        if not water:
            return h
        if any(math.dist(p, c) < (r0 if ww and i == 0 else r1)
               for i, (c, r0, r1, _) in enumerate(self.pads)):
            return h
        if wn:
            # Envelope of a continuous sloping cut, blended back into the hill.
            # Apply a shallow grade correction directly instead of switching
            # between two surfaces with different tangential gradients.
            cut = -1.50 * math.expm1(-max(dn - 1.5, 0.0) / 10.0) * (1 - step(dn, 24, 83))
            # The +10 surface is a separate, fixed shoulder. Limit the cut
            # continuously on both sides: it and its first derivative go to
            # zero at +10, and the cut cannot cross that level from above.
            gap = abs(h - 10.0)
            limit = gap * gap / (gap + 0.08)
            return h - limit * math.tanh(cut * wn * water / limit) if limit else h
        # Solve the inverse displacement per height. Tapering against the
        # resulting level keeps adjacent contours in order at the band edges.
        shift = 3.0 * vw * vw / (vw * vw + 81.0) * ww * water
        if not shift or h >= 10 or h <= -2:
            return h
        lo = h
        hi = self.pre_foot((p[0] - WEST_NORMAL[0] * shift, p[1] - WEST_NORMAL[1] * shift))
        if hi <= lo:
            return h
        for _ in range(10):
            z = (lo + hi) / 2
            d = shift * step(z, -2, 0.8) * (1 - step(z, 7.0, 10.0))
            q = (p[0] - WEST_NORMAL[0] * d, p[1] - WEST_NORMAL[1] * d)
            if self.pre_foot(q) > z:
                lo = z
            else:
                hi = z
        return (lo + hi) / 2

    # ---------- 7: drainage ----------
    @staticmethod
    def _flood(A, start, D):
        """priority flood over the four neighbours: raises A (grid) so that every node reaches a start node along
        grid edges without rising (the surface is linear along an edge, so the path holds between the nodes)"""
        ny, nx = len(A), len(A[0])
        F = [[None] * nx for _ in range(ny)]
        heap = []
        for j, i in start:
            F[j][i] = A[j][i]; heap.append((A[j][i], j, i))
        heapq.heapify(heap)
        while heap:
            z, j, i = heapq.heappop(heap)
            for v, u in ((j - 1, i), (j + 1, i), (j, i - 1), (j, i + 1)):
                if not (0 <= v < ny and 0 <= u < nx) or F[v][u] is not None: continue
                F[v][u] = max(A[v][u], z + EPS * D)
                heapq.heappush(heap, (F[v][u], v, u))
        return F
    def solve(self, X0, X1, Y0, Y1, D):
        """grid of the final field; hollows are raised by a priority flood that starts in the channel only
        (the sheet edge is not an outlet), then once more in the REFINE windows. Returns grid[j][i]."""
        nx, ny = int((X1 - X0) / D) + 1, int((Y1 - Y0) / D) + 1
        A = [[self.A((X0 + i * D, Y0 + j * D)) for i in range(nx)] for j in range(ny)]
        start = [(j, i) for j in range(ny) for i in range(nx) if self.S.nearest((X0 + i * D, Y0 + j * D))[0] <= CH_W]
        assert start, 'no channel node on the grid'
        F = self._flood(A, start, D)
        C = [[F[j][i] - A[j][i] for i in range(nx)] for j in range(ny)]
        self.corr = [(X0, Y0, D, nx, ny, C)]
        cells = [(C[j][i], X0 + i * D, Y0 + j * D) for j in range(ny) for i in range(nx) if C[j][i] > 1e-9]
        self.stats = {'raised_nodes': len(cells), 'nodes': nx * ny,
                      'over_0_01': sum(c[0] > 0.01 for c in cells), 'max': max(cells) if cells else (0.0, 0, 0), 'fine': []}
        sheet = lambda x, y: x in (X0, X1) or y in (Y0, Y1)
        for wx0, wx1, wy0, wy1 in REFINE:
            d = REFINE_D
            wnx, wny = int(round((wx1 - wx0) / d)) + 1, int(round((wy1 - wy0) / d)) + 1
            B = [[self.H((wx0 + i * d, wy0 + j * d)) for i in range(wnx)] for j in range(wny)]
            edge = [(j, i) for j in range(wny) for i in range(wnx)
                    if (j in (0, wny - 1) or i in (0, wnx - 1)) and not sheet(wx0 + i * d, wy0 + j * d)]
            G = self._flood(B, edge, d)
            W = [[G[j][i] - B[j][i] for i in range(wnx)] for j in range(wny)]
            self.corr.append((wx0, wy0, d, wnx, wny, W))
            up = [(W[j][i], wx0 + i * d, wy0 + j * d) for j in range(wny) for i in range(wnx) if W[j][i] > 1e-9]
            self.stats['fine'].append({'window': (wx0, wx1, wy0, wy1), 'raised': len(up), 'max': max(up) if up else (0.0, 0, 0)})
        G1 = [[A[j][i] + self.correction((X0 + i * D, Y0 + j * D)) for i in range(nx)] for j in range(ny)]
        # 8: fix 1d (sraz.py) rebuilds the ground under the tower on top of this field
        self.bluff = HillBluff(self.t, self.S, lambda p: self.A(p) + self.correction(p))
        field = self.bluff.solve(X0, Y0, D, G1)
        self.north_final = True
        self.north_base = field
        return [[self.north_grade(z, (X0+i*D, Y0+j*D)) for i, z in enumerate(row)]
                 for j, row in enumerate(field)]

    def north_grade(self, h, p):
        return sever.grade(h, p, *FOOT_NW, NW_AXIS, frame,
                           lambda q: self.bluff.S.nearest(q)[0], self.bluff.S.far)
    @staticmethod
    def _at(grid, p):
        """bilinear value of one correction grid, zero outside it"""
        X0, Y0, D, nx, ny, C = grid
        x, y = (p[0] - X0) / D, (p[1] - Y0) / D
        if not (0 <= x <= nx - 1 and 0 <= y <= ny - 1): return 0.0
        i, j = min(int(x), nx - 2), min(int(y), ny - 2); fx, fy = x - i, y - j
        return (C[j][i] * (1 - fx) * (1 - fy) + C[j][i + 1] * fx * (1 - fy)
                + C[j + 1][i] * (1 - fx) * fy + C[j + 1][i + 1] * fx * fy)
    def correction(self, p):
        c = sum(self._at(g, p) for g in self.corr)
        if not c: return 0.0
        c *= step(self.S.nearest(p)[0], CH_W, CH_W + CH_RAMP)       # nothing in the channel: bilinear cells reach in
        c *= 1 - self.road_weight(p)[0]                             # the road keeps its never falling profile
        return self._cap_fill(p, c)
    def _cap_fill(self, p, c):
        """fix 1c: no drainage fill above FILL_CAP on the working ground of the outer bailey (a shallow hollow
        that stays there is accepted)"""
        if c <= 0 or not (-20 < p[0] < 380 and -320 < p[1] < 170): return c
        db = self.t['dist_poly'](p, self.t['BAILEY'])
        if db >= FILL_EDGE: return c
        w = (1 - step(db, 0.0, FILL_EDGE)) * step(self.road.nearest(p)[0], *FILL_ROAD)
        if w <= 0: return c
        over = self.A(p) + c - self.S.H(p) - FILL_CAP
        return c - min(c, over) * w if over > 0 else c
    def H(self, p):
        h = self.A(p) + self.correction(p)
        if self.bluff and self.bluff.grid:
            h += self._at(self.bluff.grid, p)
        return self.north_grade(h, p) if self.north_final else h

    # ---------- values read by the drawing ----------
    def data(self, ns_lines):
        """ns_lines: {name: [(station, x, y), ...]} -> heights of the final field relative to the building datum"""
        z_ref = self.S.H(WELL_C)
        return {"z_ref": z_ref, "road_ctl": [list(q) for q in ROAD_CTL],
                "profiles": {k: [[st, x, y, self.H((x, y))] for st, x, y in v] for k, v in ns_lines.items()},
                "curtain_ground": self.curtain_ground(z_ref)}

    def curtain_ground(self, z_ref):
        """Local tile for sampling the actual wall faces in the drawing (sketch units).
        Draw.py's phase geometry supplies the section axes, not a second copy in the terrain."""
        x0, y0, d = -131, -320, 0.5
        rows = [[round(self.H((x0 + d*i, y0 + d*j)) - z_ref, 3) for i in range(321)]
                for j in range(645)]
        return [x0, y0, d, rows]

# ---------- lines of the two construction views in v2 (same geometry as etapy_*.py, asserted there) ----------
LIB_O = (-27.0, -241.0)                            # etapy_zastavby.O
_l = math.hypot(-63.0, 117.0)
LIB_T = (-63.0 / _l, 117.0 / _l)                   # etapy_zastavby.T
WEST_FACE = [(2.0, -277.5), (-36.0, -244.0), (-96.0, -143.0), (-98.0, -142.0), (-99.0, -116.0), (-81.0, -48.0), (-32.0, -18.0)]
FACE_OUT = 1.5                                     # sample just outside the outer face of the curtain
def library_line(u0=-24.0, u1=170.0, du=2.0):
    """(u, x, y) along the outer face of the west curtain; u = coordinate of the library elevation"""
    pts = []
    for a, b in zip(WEST_FACE, WEST_FACE[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]; l_ = math.hypot(dx, dy)
        n = (-dy / l_, dx / l_)                    # outwards (west) for a line running south
        if n[0] > 0: n = (-n[0], -n[1])
        for k in range(65):
            q = (a[0] + dx * k / 64 + n[0] * FACE_OUT, a[1] + dy * k / 64 + n[1] * FACE_OUT)
            u = (q[0] - LIB_O[0]) * LIB_T[0] + (q[1] - LIB_O[1]) * LIB_T[1]
            if not pts or u > pts[-1][0] + 1e-6: pts.append((u, q[0], q[1]))
    n = int(round((u1 - u0) / du))
    out = []
    for k in range(n + 1):
        u = u0 + (u1 - u0) * k / n
        if u <= pts[0][0]: i = 0
        elif u >= pts[-1][0]: i = len(pts) - 2
        else: i = next(i for i in range(len(pts) - 1) if pts[i + 1][0] >= u)
        a, b = pts[i], pts[i + 1]; f = (u - a[0]) / (b[0] - a[0])
        out.append((round(u, 4), a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f))
    return out
TOWER_C = (30.9, 36.7)                             # draw.TC
_pd = (-9.005078106524891, -8.662521451339765)     # etapa0.PD (door on the outer face)
_r = math.dist(_pd, TOWER_C)
TOWER_RD = ((TOWER_C[0] - _pd[0]) / _r, (TOWER_C[1] - _pd[1]) / _r)
def tower_line(x0=-14.25, x1=9.25, dx=0.25):
    """(x in metres, X, Y) along the radial axis of the raised entrance, as drawn in the section"""
    n = int(round((x1 - x0) / dx))
    return [(x0 + k * dx, TOWER_C[0] + TOWER_RD[0] * (x0 + k * dx) / 0.12, TOWER_C[1] + TOWER_RD[1] * (x0 + k * dx) / 0.12) for k in range(n + 1)]
