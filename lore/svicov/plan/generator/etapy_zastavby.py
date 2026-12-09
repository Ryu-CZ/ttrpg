"""Building phases 1-2 inside the core (key version v2; proposal, not canon). Executed by draw.py when ETAPY
points here; runs etapa0.py (v1) first, etapy_vez.py (v3) runs this file. Coordinates in sketch units
(1 unit = 0.12 m), before the x4 scale.

Phase 1: Igor's lean-to between the tower and the east wall (timber), kitchen adjoining it (stone), timber
stair onto the west wall walk, the well restored and deepened with a windlass, a privy (prevet) on the west
curtain. Phase 2: first stand-alone Gothic library along the west curtain wall, on the remnant Romanesque
cross walls: vaulted ground floor, library hall upstairs with windows cut through the curtain wall; stair
turret with a timber superstructure. Main plan = ground floor; inset = library hall floor."""
import os
from shapely.affinity import affine_transform
exec(open(os.path.join(os.path.dirname(os.environ['ETAPY']) or '.', 'etapa0.py')).read())

# ---------- phase 1: kitchen and Igor's lean-to ----------
# Kitchen + workshop run along the east wall from the tower to the middle of the garden wall; a small door
# leads from the kitchen to the garden.
TC_, RX_, RY_ = TOWER
def tower_pt(deg, gap=0.0):
    a = math.radians(deg)
    return (TC_[0] + (RX_ + gap) * math.cos(a), TC_[1] + (RY_ + gap) * math.sin(a))
GW_A, GW_B = (134.0, -66.0), (176.0, -195.0)            # inner face of the wall above the garden
def gw_x(y): return GW_A[0] + (y - GW_A[1]) / (GW_B[1] - GW_A[1]) * (GW_B[0] - GW_A[0])
# kitchen with hall: an elongated building built against the east wall, following its bend above
# the garden (like the library follows the west wall); one room around the only open fire
Y_S, WK, DEP = -58.0, 6.5, 55.0                         # south face (shared wall), wall, depth from the curtain
_gm = (gw_x(-130.5), -130.5)                            # middle of the garden wall = north end
KWL = LineString([(133.0, Y_S), (133.0, -62.0), GW_A, _gm])   # inner face of the curtain wall
_o1, _o2 = KWL.offset_curve(WK), KWL.offset_curve(-WK)
_east = _o1 if _o1.centroid.x > _o2.centroid.x else _o2
_q1, _q2 = KWL.offset_curve(DEP), KWL.offset_curve(-DEP)
_west = _q1 if _q1.centroid.x < _q2.centroid.x else _q2
def _ends(ls):
    c = list(ls.coords); return c if c[0][1] > c[-1][1] else c[::-1]   # south end first
KIT_OUT = Polygon(_ends(_east) + _ends(_west)[::-1]).buffer(0)
KIT_IN = KIT_OUT.buffer(-WK, join_style=2)
X_W = min(x for x, y in _ends(_west) if abs(y - Y_S) < 0.5)            # courtyard face at the shared wall
_cw = LineString(_ends(_west))                                          # courtyard face
def face_open(line, t, hw, sp=None, depth=(-3, WK + 3)):
    """opening across the wall at fraction t of a face line; sp = inner splay half-width"""
    p_ = line.interpolate(t, normalized=True); q_ = line.interpolate(min(1, t + 0.01), normalized=True)
    d_ = (q_.x - p_.x, q_.y - p_.y); l_ = math.hypot(*d_); d_ = (d_[0] / l_, d_[1] / l_)
    n_ = (-d_[1], d_[0])
    if n_[0] < 0: n_ = (-n_[0], -n_[1])                                 # towards the inside (east)
    f = lambda s_, w_: (p_.x + n_[0] * s_ + d_[0] * w_, p_.y + n_[1] * s_ + d_[1] * w_)
    if sp is None:
        return Polygon([f(depth[0], -hw), f(depth[1], -hw), f(depth[1], hw), f(depth[0], hw)])
    return Polygon([f(depth[0], -hw), f(WK * 0.55, -hw), f(depth[1], -sp), f(depth[1], sp), f(WK * 0.55, hw), f(depth[0], hw)])
KIT_DOOR_Y = face_open(_cw, 0.52, 4.5)
def face_frame(line, t):
    p_ = line.interpolate(t, normalized=True); q_ = line.interpolate(min(1, t + 0.01), normalized=True)
    d_ = (q_.x - p_.x, q_.y - p_.y); l_ = math.hypot(*d_); d_ = (d_[0] / l_, d_[1] / l_)
    n_ = (-d_[1], d_[0])
    if n_[0] < 0: n_ = (-n_[0], -n_[1])
    return (p_.x, p_.y), d_, n_
KIT_WINS = [face_open(_cw, t, 1.6, 4.0) for t in (0.24, 0.8)]
KIT = KIT_OUT.difference(KIT_IN).difference(unary_union([
    KIT_DOOR_Y,                                          # door to the courtyard
    rect(119, Y_S - WK - 1, 127, Y_S + 1),               # door to the workshop
] + KIT_WINS)).difference(MAIN)
# small door through the Romanesque wall from the kitchen to the garden (postern)
_gd = (GW_B[0] - GW_A[0], GW_B[1] - GW_A[1]); _gl = math.hypot(*_gd); GD = (_gd[0] / _gl, _gd[1] / _gl)
GN = (-GD[1], GD[0]) if -GD[1] > 0 else (GD[1], -GD[0])  # outwards (east)
_gc = (gw_x(-100), -100.0)
def gp(s_, n_): return (_gc[0] + GD[0] * s_ + GN[0] * n_, _gc[1] + GD[1] * s_ + GN[1] * n_)
GARDEN_DOOR = Polygon([gp(-3.5, -2), gp(3.5, -2), gp(3.5, 14), gp(-3.5, 14)])
MAIN = MAIN.difference(GARDEN_DOOR)
# timber front of the lean-to: from the kitchen corner to the tower, with a door in the middle
p0 = (X_W + 0.5, Y_S - 0.5)
A_T = min((-30 - k * 0.5 for k in range(120)), key=lambda a_: math.dist(p0, tower_pt(a_)))
p1 = tower_pt(A_T, 0.5)
front = LineString([p0, p1])
TIMBER = front.buffer(1.5, cap_style=2).difference(front.interpolate(0.5, normalized=True).buffer(4.5)).difference(MAIN)
# south end of the workshop: reaches down to the east wall and the tower of variant B (clipped by the masonry);
# (points along the south end, start angle of the tower arc, arc offset from the tower face)
_wc0 = (70.0, 62.0)
_wsb, _wa0, _wgap = [(133.5, 45.0)], math.degrees(math.atan2(_wc0[1] - TC[1], _wc0[0] - TC[0])), -12.0
WORKSHOP = Polygon([(X_W, Y_S), (133.5, Y_S)] + _wsb + [tower_pt(_wa0 - (A_T - _wa0) * -k / 14, _wgap) for k in range(15)])
WS_IN = WORKSHOP.difference(MAIN.buffer(0.1))

# ---------- phase 2: library along the west curtain wall ----------
O = (-27.0, -241.0)                       # inner face of the curtain wall at the NW corner
_t = (-63.0, 117.0); _l = math.hypot(*_t)
T = (_t[0] / _l, _t[1] / _l)              # along the wall, towards the tower
N = (T[1], -T[0])                         # into the courtyard
if N[0] < 0: N = (-N[0], -N[1])
def P(u, v): return (O[0] + T[0] * u + N[0] * v, O[1] + T[1] * u + N[1] * v)
def UV(pts): return Polygon([P(u, v) for u, v in pts])
def urect(u0, v0, u1, v1): return UV([(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
# bay lines; 55.5 sits on the remnant cross wall; the south gable ends at the bend of the curtain wall
_bend = (-90.0, -124.0)
E_GABLE = T[0] * (_bend[0] - O[0]) + T[1] * (_bend[1] - O[1])     # u of the bend (outer face of the gable)
GT = 9.0
UL = E_GABLE - GT                          # inner face of the south gable
BAYS = [5, 30.25, 55.5] + [55.5 + (UL - 55.5) * k / 3 for k in (1, 2, 3)]
CENT = [(a + b) / 2 for a, b in zip(BAYS, BAYS[1:])]
# windows in the curtain wall: the first one moved clear of the stair turret
WIN_U = [max(CENT[0], 22.0)] + CENT[1:]
# stair turret (user's sketch, 30. 11. 2026): centred on the north gable, half inside the library,
# tight in the corner of the west and north-west curtain walls (cuts into them a little). Upstairs a
# small superstructure stands partly on the curtain wall: a small tower and a future way onto the wall walk.
TUR_R, TUR_r = 15.0, 10.5
_nw = (70.0, -64.0); _nl = math.hypot(*_nw); NWD = (_nw[0] / _nl, _nw[1] / _nl)      # along the NW wall
_bs = (N[0] + NWD[0], N[1] + NWD[1]); _bl = math.hypot(*_bs); BIS = (_bs[0] / _bl, _bs[1] / _bl)
_half = math.acos(N[0] * NWD[0] + N[1] * NWD[1]) / 2
TUR_C = (0.0, 11.5)                       # (u, v): on the north gable; stair well just clear of both curtain walls
BIS_UV = (T[0] * BIS[0] + T[1] * BIS[1], N[0] * BIS[0] + N[1] * BIS[1])
BIS_PV = (-BIS_UV[1], BIS_UV[0])
def tq(s_, w_): return (TUR_C[0] + BIS_UV[0] * s_ + BIS_PV[0] * w_, TUR_C[1] + BIS_UV[1] * s_ + BIS_PV[1] * w_)
def uoct(c, r):
    return UV([(c[0] + r * math.cos(math.pi / 8 + k * math.pi / 4), c[1] + r * math.sin(math.pi / 8 + k * math.pi / 4)) for k in range(8)])
def ucirc(c, r, n=40):
    return UV([(c[0] + r * math.cos(2 * math.pi * k / n), c[1] + r * math.sin(2 * math.pi * k / n)) for k in range(n)])

LIB_SHELL = unary_union([
    urect(-1, 53, E_GABLE, 62),           # courtyard wall
    urect(UL, -3, E_GABLE, 62),           # south gable
    urect(0, -3, 5, 53),                  # lining of the remnant north gable
    *[urect(c - 4, 62, c + 4, 70) for c in BAYS[1:-1]],         # buttresses
    UV([(E_GABLE - 4, 62), (E_GABLE, 58), (E_GABLE + 7.5, 65.5), (E_GABLE + 3.5, 69.5)]),   # corner buttress
    uoct(TUR_C, TUR_R),                   # stair turret
]).difference(ucirc(TUR_C, TUR_r))
def win_out(c):   # window through the curtain wall: straight outside, splayed inside
    return UV([(c - 4.5, -30), (c + 4.5, -30), (c + 4.5, -5), (c + 7.5, 0.8), (c - 7.5, 0.8), (c - 4.5, -5)])
def win_yard(c, hw=4.5, sp=7.5, st=58):
    return UV([(c - hw, 75), (c + hw, 75), (c + hw, st), (c + sp, 52.2), (c - sp, 52.2), (c - hw, st)])
STAIR_DOOR = urect(TUR_r - 1, TUR_C[1] - 4.5, TUR_R + 3, TUR_C[1] + 4.5)   # turret -> library hall (both floors)
TUR_DOOR = UV([tq(TUR_r - 1, -4.5), tq(TUR_R + 3, -4.5), tq(TUR_R + 3, 4.5), tq(TUR_r - 1, 4.5)])   # to the courtyard
_MAIN_E1 = MAIN
# the turret replaces the end of the remnant cross wall; the curtain walls stay, the turret is built into them
MAIN = MAIN.difference(ucirc(TUR_C, TUR_r)).difference(uoct(TUR_C, TUR_R).intersection(urect(-7, 2.5, 1.5, 60)))
# the middle remnant cross wall was pulled down when the library was built (user decision 30. 11. 2026)
MAIN = MAIN.difference(urect(46, 0.25, 64, 60))
# ground-floor door in the south gable (the gable has a window upstairs)
SOUTH_DOOR = urect(UL - 1, 36, E_GABLE + 1, 45)
LIB_GROUND = LIB_SHELL.difference(unary_union(
    [STAIR_DOOR, TUR_DOOR, SOUTH_DOOR] + [win_yard(c, 1.0, 3.0, 59) for c in CENT])).difference(MAIN)
LIB_UPPER = LIB_SHELL.difference(unary_union(
    [STAIR_DOOR, UV([(E_GABLE + 10, 21.5), (E_GABLE + 10, 31.5), (UL - 0.8, 34.5), (UL - 0.8, 18.5)])] +
    [win_yard(c) for c in CENT]))

NEW_BODIES += [("etapa1-kuchyne", KIT, 'h0'), ("etapa1-pristresek", TIMBER, 'timber'),
               ("etapa2-knihovna", LIB_GROUND, 'solid')]
FOOTPRINT = FOOTPRINT.union(unary_union([KIT_OUT.difference(MAIN), WORKSHOP,
                                         urect(0, 0, E_GABLE, 62), uoct(TUR_C, TUR_R)]))
# kitchen hearth with hood, flue in the shared wall, athanor back to back in the workshop (proposal)
YW = Y_S - WK                                            # kitchen side of the shared wall
L("e1-krb", [(99, YW - 8), (113, YW - 8), (113, YW), (99, YW)], closed=True)
L("e1-digestor", [(95, YW - 14), (117, YW - 14), (117, YW), (95, YW)], style="dashed", closed=True)
L("e1-komin", [(103, YW + 1), (109, YW + 1), (109, Y_S - 1), (103, Y_S - 1)], closed=True, fill="#1e1e1e")
L("e1-athanor", list(circle((106, Y_S + 9), 5).exterior.coords), closed=True)
L("e1-pec-kour", [(106, Y_S + 4), (106, Y_S - 1)], sw=1.0, style="dashed")
_g1, _g2 = _cw.offset_curve(2.5), _cw.offset_curve(-2.5)
_gl_ = _g1 if _g1.centroid.x > _g2.centroid.x else _g2
for j, w_ in enumerate(KIT_WINS):
    g_ = _gl_.intersection(w_)
    if not g_.is_empty and g_.geom_type == 'LineString':
        L(f"e1-sklo-{j}", list(g_.coords), sw=1.0)
L("e1-branka-prah", [gp(-3.5, 0.5), gp(3.5, 0.5)], sw=1.0)
# ground-floor vaults of the library (dashed diagonals), rooms split by the remnant cross wall
for k, (a, b) in enumerate(zip(BAYS, BAYS[1:])):
    for j, (p_, q_) in enumerate((((a, 0.5), (b, 52.5)), ((a, 52.5), (b, 0.5)))):
        g_ = LineString([P(*p_), P(*q_)]).difference(uoct(TUR_C, TUR_R))     # vault stops at the turret
        for m, part in enumerate(g_.geoms if hasattr(g_, 'geoms') else [g_]):
            if part.length > 2: L(f"e2-klenba-{k}{'ab'[j]}{m}", list(part.coords), style="dashed")
for k, b in enumerate(BAYS[1:-1]):
    L(f"e2-pas-{k}", [P(b, 0.5), P(b, 52.5)], style="dashed")
# glazing of the ground-floor slit windows
for k, c in enumerate(CENT):
    L(f"e2-sklo-{k}", [P(c - 1.0, 60.5), P(c + 1.0, 60.5)], sw=1.0)
# spiral stair: newel + treads
L("e2-vreteno", [P(TUR_C[0] + 1.6 * math.cos(2 * math.pi * k / 16), TUR_C[1] + 1.6 * math.sin(2 * math.pi * k / 16)) for k in range(17)], closed=True)
for k in range(10):
    a = 2 * math.pi * k / 10
    L(f"e2-stupen-{k}", [P(TUR_C[0] + 1.6 * math.cos(a), TUR_C[1] + 1.6 * math.sin(a)),
                         P(TUR_C[0] + TUR_r * math.cos(a), TUR_C[1] + TUR_r * math.sin(a))], sw=1.0)

EXTRA_TEXT += [
    ("e1-kuchyne-t", KIT_IN.centroid.x - 12, KIT_IN.centroid.y - 14, "kuchyně a síň\n(etapa 1)", 5, INK),
    ("e1-krb-t", 97, YW - 21, "krb, společný komín", 3.5, INK),
    ("e1-dilna-t", 99, -22, "Igorova dílna\n(přístřešek)", 4, INK),
    ("e1-athanor-t", 96, Y_S + 20, "pec (athanor)", 3.5, INK),
    ("e1-branka-t", *gp(-9, -27), "dvířka\ndo zahrady", 3.5, INK),
    ("e2-knihovna-t", *P(72, 82), "knihovna (etapa 2)\npřízemí klenuté,\nsál v patře", 5, INK),
    ("e2-vez-t", *P(TUR_C[0] - 24, TUR_C[1] + 26), "schodišťová věžička\n(nadstavba na hradbě\nviz pohled vpravo dole)", 4, INK),
]

# ---------- inset: library hall floor (plan turned upright, not mirrored) + outside elevation ----------
# Plan part: rotated by about 28 degrees so the library stands upright: north end up, curtain wall left,
# courtyard right, exactly as in the main plan. Mapping (u, v) -> (IX + v, IY + u).
INSET_DX = 252.0 if SOUTH else 0.0                      # south=1: the whole inset moves east, off the river
FX0, FY0, FX1, FY1 = 213.0 + INSET_DX, 112.0, 590.0 + INSET_DX, 382.0         # inset frame
IX, IY = 270.0 + INSET_DX, 200.0
TO_INSET = [N[0], N[1], T[0], T[1], IX - (N[0] * O[0] + N[1] * O[1]), IY - (T[0] * O[0] + T[1] * O[1])]
def I(u, v): return (IX + v, IY + u)
_nwu = (T[0] * NWD[0] + T[1] * NWD[1], N[0] * NWD[0] + N[1] * NWD[1])        # NW wall direction in (u, v)
if _nwu[0] > 0: _nwu = (-_nwu[0], -_nwu[1])
_nwo = (-_nwu[1], _nwu[0]) if -_nwu[1] < 0 else (_nwu[1], -_nwu[0])         # outward (away from courtyard)
def _nwp(s_, t_): return (_nwu[0] * s_ + _nwo[0] * t_, _nwu[1] * s_ + _nwo[1] * t_)
NW_STUB = UV([_nwp(-2, -1.5), _nwp(30, -1.5), _nwp(30, 14), _nwp(-2, 14)])  # straight-cut piece of the NW wall
zone = unary_union([urect(-8, -25, E_GABLE + 8, 0.6), urect(-6, -3, 3, 56), NW_STUB])
wall_old = MAIN.intersection(zone).difference(unary_union([win_out(c) for c in WIN_U]))
NEW_BODIES += [("vyrez-hradba", affine_transform(wall_old, TO_INSET), 'empty'),
               ("vyrez-knihovna", affine_transform(LIB_UPPER.difference(MAIN), TO_INSET), 'solid')]
FOOTPRINT = FOOTPRINT.union(rect(FX0, FY0, FX1, FY1))
L("v-ramec", [(FX0, FY0), (FX1, FY0), (FX1, FY1), (FX0, FY1)], sw=1.0, closed=True)
for k, c in enumerate(WIN_U):         # glazing lines
    for j, vv in enumerate((-6.5, -5.5)):
        L(f"v-sklo-h-{k}-{j}", [I(c - 4.5, vv), I(c + 4.5, vv)], sw=1.0)
for k, c in enumerate(CENT):
    for j, vv in enumerate((59.5, 60.5)):
        L(f"v-sklo-n-{k}-{j}", [I(c - 4.5, vv), I(c + 4.5, vv)], sw=1.0)
for j, uu in enumerate((UL + 4.5, UL + 5.5)):
    L(f"v-sklo-s-{j}", [I(uu, 21.5), I(uu, 31.5)], sw=1.0)
# lecterns at the piers between windows (lectern system, cf. Clark 1901), central aisle
k = 0
for c in BAYS[1:-1]:
    for v0, v1 in ((1, 20), (33, 52)):
        L(f"v-pult-{k}", [I(c - 2.5, v0), I(c + 2.5, v0), I(c + 2.5, v1), I(c - 2.5, v1)], sw=1.0, closed=True, fill="#e9ecef")
        k += 1
L("v-vreteno", [I(TUR_C[0] + 1.6 * math.cos(2 * math.pi * k / 16), TUR_C[1] + 1.6 * math.sin(2 * math.pi * k / 16)) for k in range(17)], closed=True)
for k in range(10):
    a = 2 * math.pi * k / 10
    L(f"v-stupen-{k}", [I(TUR_C[0] + 1.6 * math.cos(a), TUR_C[1] + 1.6 * math.sin(a)),
                        I(TUR_C[0] + TUR_r * math.cos(a), TUR_C[1] + TUR_r * math.sin(a))], sw=1.0)
SBX2, SBY2 = 225.0 + INSET_DX, 368.0                    # scale bar of the inset (5 m)
L("v-meritko", [(SBX2, SBY2), (SBX2 + 5 * M1, SBY2)], sw=2.0)
for k in range(6):
    L(f"v-meritko-{k}", [(SBX2 + M1 * k, SBY2 - 2.5), (SBX2 + M1 * k, SBY2 + 2.5)], sw=1.0)

# Elevation from outside onto the curtain wall with the library (looking at the wall from the slope).
# Heights are a working assumption: vaulted ground floor, hall floor +3.8 m, curtain wall top +7 m,
# Gothic heightening of the wall to the eaves +8.6 m, roof pitch about 55 degrees.
EX0, EY0 = 415.0 + INSET_DX, 300.0                      # x of u = 0, y of courtyard level
def Ev(u, h): return (EX0 + u, EY0 - h * M1)
H_FOOT, H_WALL, H_EAVE, H_RIDGE = -2.5, 7.0, 8.6, 14.6
H_SILL, H_SPRING, H_APEX = 4.8, 7.1, 7.9
U0, U1 = -18.0, E_GABLE + 30.0
def lancet(c, w=0.95):
    hw = w * M1 / 2
    return Polygon([Ev(c - hw, H_SILL), Ev(c + hw, H_SILL), Ev(c + hw, H_SPRING), Ev(c, H_APEX), Ev(c - hw, H_SPRING)])
WINS_E = unary_union([lancet(c) for c in WIN_U])
ROM_E = Polygon([Ev(U0, H_FOOT), Ev(U1, H_FOOT), Ev(U1, H_WALL), Ev(U0, H_WALL)])
merl = []                                               # merlons on the parts not covered by the library
for x0, x1 in ((E_GABLE + 2, U1),):
    m = x0
    while m + 0.9 * M1 <= x1:
        merl.append(Polygon([Ev(m, H_WALL), Ev(m + 0.9 * M1, H_WALL), Ev(m + 0.9 * M1, H_WALL + 1.0), Ev(m, H_WALL + 1.0)]))
        m += 1.8 * M1
ROM_E = unary_union([ROM_E] + merl).difference(WINS_E)
if CURTAIN_VIEWS:
    def _lib_toe(u):
        v = curtain_face(lambda v: P(u, v), -35, 10)
        assert v is not None, u
        return v
    def GE(u):
        if U0 <= u <= U1:
            v = _lib_toe(u)
        else:
            end, step = (U0, 1) if u < U0 else (U1, -1)
            w = _lib_toe(end)
            v = w + (u-end) * (_lib_toe(end+step)-w)/step
        return curtain_height(P(u, v))
    def _lib_line(a, b):
        n = math.ceil(b-a)
        return [(u, GE(u)) for u in (a+(b-a)*i/n for i in range(n+1))]
    _lib_ground = _lib_line(U0, U1)
    def GE_LINE(a, b):
        assert a <= U0 < U1 <= b
        return _lib_line(a, U0)[:-1] + _lib_ground + _lib_line(U1, b)[1:]
    ROM_E = unary_union([Polygon([Ev(u, h) for u, h in _lib_ground] +
                                 [Ev(U1, H_WALL), Ev(U0, H_WALL)])] + merl).difference(WINS_E)
    if CURTAIN_PROFILE == "prikos":
        L("p-hradba-prikos", [Ev(u, TALUS_TOP) for u in (U0, U1)], sw=0.8)
        L("p-prikos-odkaz", [Ev(U0 - 12, TALUS_TOP), Ev(U0, TALUS_TOP)], sw=0.6)
        EXTRA_TEXT.append(("p-prikos-popis", *Ev(U0 - 41, TALUS_TOP + 0.25), "příkos do +2,50", 3.2, INK))
    else:
        for k, edge in enumerate((0.0, -CURTAIN_COVER_DROP)):
            L(f"p-rimsa-spodni-{k}", [Ev(u, 2.5+edge) for u in (U0, U1)], sw=0.8)
            L(f"p-rimsa-horni-{k}", [Ev(u, h+edge) for u, h in
                                    [(U0, 5), (TUR_C[0], 5), (TUR_C[0], 4.5),
                                     (E_GABLE, 4.5), (E_GABLE, 5), (U1, 5)]], sw=0.8)
        EXTRA_TEXT.append(("p-rimsa-popis", *Ev(U0 - 4, H_FOOT - 2.35),
                           "Římsy: +2,5 a +5,0; pod okny +4,5 m", 3.2, INK))
elif HILL:    # the wall is visible down to the terrain at its outer face (same field and datum as the plan)
    GE, GE_LINE = ground('knihovna')
    ROM_E = Polygon([Ev(u, h) for u, h in GE_LINE(U0, U1)] + [Ev(U1, H_WALL), Ev(U0, H_WALL)])
    ROM_E = ROM_E.intersection(Polygon([Ev(U0, H_FOOT), Ev(U1, H_FOOT), Ev(U1, H_WALL), Ev(U0, H_WALL)]))  # no masonry below the original foot
    ROM_E = unary_union([ROM_E] + merl).difference(WINS_E)
GOT_E = Polygon([Ev(TUR_C[0], H_WALL), Ev(E_GABLE, H_WALL), Ev(E_GABLE, H_EAVE), Ev(TUR_C[0], H_EAVE)])
NEW_BODIES += [("pohled-hradba", ROM_E, 'empty'), ("pohled-nadezdeni", GOT_E.difference(WINS_E), 'solid')]
for k, c in enumerate(WIN_U):                           # outline + mullion of each lancet window
    L(f"p-okno-{k}", list(lancet(c).exterior.coords), sw=2.0, closed=True)
    L(f"p-okno-sloupek-{k}", [Ev(c, H_SILL), Ev(c, H_SPRING + 0.3)], sw=1.0)
# roof of the library (long side), tiles as thin courses
L("p-strecha", [Ev(TUR_C[0], H_EAVE), Ev(E_GABLE, H_EAVE), Ev(E_GABLE, H_RIDGE), Ev(TUR_C[0], H_RIDGE)], sw=2.0, closed=True, fill="#ffffff")
for k in range(1, 10):
    hh = H_EAVE + (H_RIDGE - H_EAVE) * k / 10
    L(f"p-strecha-s{k}", [Ev(TUR_C[0], hh), Ev(E_GABLE, hh)], sw=0.8)
# stair turret above the wall, drawn after the roof so it stands in front of the library's north end
TW = TUR_R * math.cos(math.pi / 8)                      # half width of the octagon seen from the side
if CURTAIN_PROFILE == "prikos":
    # Stage 2 has no later upper-storey piers; the turret masks the north end.
    _cover_h = library_cover_band("p", Ev, 0, E_GABLE, WINS_E, [(0, TW)])
    _cover_u = (WIN_U[2] + WIN_U[3]) / 2
    L("p-kryti-odkaz", [Ev(_cover_u, 4.65), Ev(_cover_u, _cover_h)], sw=0.6)
    EXTRA_TEXT.append(("p-kryti-popis", *Ev(_cover_u - 18, 4.6), "krytí 60° na koruně", 3.2, INK))
# masonry shaft to +8 m, timber superstructure on beams with braces, boarded, shingled tent roof with
# bell-cast eaves and a finial, like the main tower (user 30. 11. 2026)
H_SUP0, H_SUP1, H_TOP = 8.0, 13.2, 15.8
CXT, SW_ = -1.0, TW + 2.5
EW_, KW_, H_KINK = SW_ + 3.5, SW_ + 1.2, H_SUP1 + 0.45
L("p-vez-drik", [Ev(-TW, H_WALL), Ev(TW, H_WALL), Ev(TW, H_SUP0), Ev(-TW, H_SUP0)], sw=2.0, closed=True, fill="#ffffff")
for nm, sg in (("l", -1), ("p", 1)):
    L(f"p-vez-kosnik-{nm}", [Ev(sg * TW, H_SUP0 - 0.9), Ev(CXT + sg * (SW_ - 0.5), H_SUP0)], sw=1.0)
L("p-vez-tram", [Ev(CXT - SW_ - 1, H_SUP0), Ev(CXT + SW_ + 1, H_SUP0), Ev(CXT + SW_ + 1, H_SUP0 + 0.3), Ev(CXT - SW_ - 1, H_SUP0 + 0.3)], sw=1.5, closed=True, fill="#ffffff")
L("p-vez-nadstavba", [Ev(CXT - SW_, H_SUP0 + 0.3), Ev(CXT + SW_, H_SUP0 + 0.3), Ev(CXT + SW_, H_SUP1), Ev(CXT - SW_, H_SUP1)], sw=2.0, closed=True, fill="#ffffff")
for k in range(1, int(2 * SW_ / 3) + 1):                     # vertical boards
    if CXT - SW_ + 3 * k < CXT + SW_ - 1:
        L(f"p-vez-prkno-{k}", [Ev(CXT - SW_ + 3 * k, H_SUP0 + 0.3), Ev(CXT - SW_ + 3 * k, H_SUP1)], sw=0.6)
for k, cx in enumerate((CXT - 7, CXT + 7)):
    L(f"p-vez-okno-{k}", [Ev(cx - 1.8, 10.0), Ev(cx + 1.8, 10.0), Ev(cx + 1.8, 11.8), Ev(cx - 1.8, 11.8)], sw=1.0, closed=True, fill="#ffffff")
L("p-vez-strecha", [Ev(CXT - EW_, H_SUP1), Ev(CXT - KW_, H_KINK), Ev(CXT, H_TOP), Ev(CXT + KW_, H_KINK), Ev(CXT + EW_, H_SUP1)], sw=2.0, closed=True, fill="#ffffff")
for k in range(1, 7):
    hh = H_SUP1 + (H_TOP - H_SUP1) * k / 7
    hw = EW_ + (KW_ - EW_) * (hh - H_SUP1) / (H_KINK - H_SUP1) if hh <= H_KINK else KW_ * (H_TOP - hh) / (H_TOP - H_KINK)
    L(f"p-vez-strecha-s{k}", [Ev(CXT - hw, hh), Ev(CXT + hw, hh)], sw=0.8)
L("p-vez-makovice-tyc", [Ev(CXT, H_TOP), Ev(CXT, H_TOP + 1.0)], sw=1.5)
L("p-vez-makovice", list(circle(Ev(CXT, H_TOP + 0.55), 0.3 * M1, 16).exterior.coords), sw=1.0, closed=True, fill="#ffffff")
H_TOP += 1.4                                                 # label above the finial
# terrain at the foot of the wall
if HILL:
    L("p-teren", [Ev(u, h) for u, h in GE_LINE(U0 - 6, U1 + 6)], sw=1.5)
else:
    L("p-teren", [Ev(U0 - 6, H_FOOT - 0.4), Ev(U0, H_FOOT), Ev(U1, H_FOOT), Ev(U1 + 6, H_FOOT - 0.6)], sw=1.5)
for k in range(int((U1 - U0) / 6) + 1):
    x_ = U0 + 6 * k
    h_ = GE(x_) if HILL else H_FOOT
    if HILL and GE(x_ - 3) < h_ - 0.45: continue                # too steep here: the stroke would end in the air
    L(f"p-teren-s{k}", [Ev(x_, h_), Ev(x_ - 3, h_ - 0.45)], sw=0.8)
# height marks on the left
for k, (hh, t_) in enumerate(((0.0, "±0 nádvoří"), (3.8, "+3,8 podlaha sálu"), (H_WALL, "+7 koruna hradby"), (H_EAVE, "+8,6 římsa"))):
    L(f"p-kota-{k}", [Ev(U0 - 12, hh), Ev(U0 - 2, hh)], sw=1.0)
    EXTRA_TEXT.append((f"p-kota-t{k}", *Ev(U0 - 13 - len(t_) * 3.2 * 0.55, hh + 0.5), t_, 3.2, INK))

EXTRA_TEXT += [
    ("v-titul", FX0 + 6, FY0 + 4, "Knihovna, etapa 2: sál v patře a pohled zvenčí", 6, INK),
    ("v-plan-t", FX0 + 6, FY0 + 16, "půdorys sálu, natočený o 28° (strany jako v plánu)", 3.6, INK),
    ("v-hradba-t", *I(70, -40), "hradba", 4, INK),
    ("v-nadvori-t", *I(70, 72), "nádvoří", 4, INK),
    ("v-pulty-t", *I(E_GABLE + 8, -38), "pulty mezi okny,\nulička uprostřed", 3.5, INK),
    ("v-schody-t", *I(-36, 22), "věžička", 3.5, INK),
    ("v-meritko-t", SBX2 + 5 * M1 + 3, SBY2 - 2.5, "5 m", 3.5, INK),
    ("p-titul", EX0 - 66, FY0 + 16, "pohled zvenčí na hradbu s knihovnou (výšky odhadem)", 3.6, INK),
    ("p-okna-t", *Ev(CENT[1] + 2, H_SILL - 1.4), "okna sálu proražená do staré hradby a nadezdění", 3.5, INK),
    ("p-nadezd-t", *Ev(CENT[3] - 4, H_EAVE + 0.15), "gotické nadezdění", 3.2, INK),
    ("p-vez-t", *Ev(-34, H_TOP + 0.8), "nadstavba věžičky na hradbě:\nvstup na ochoz", 3.5, INK),
    ("p-sever-t", *Ev(U0 - 4, H_FOOT - 1.6), "← k severozápadnímu rohu", 3.2, INK),
    ("p-jih-t", *Ev(U1 - 34, H_FOOT - 1.6), "ke zlomu hradby →", 3.2, INK),
]
EXTRA_LEGEND = [("etapa1", 'h0', "etapa 1: kuchyně (zděná)"),
                ("drevo", 'timber', "etapa 1: dřevo (Igorův přístřešek, schody a ochoz k věži, prevét, rumpál)"),
                ("etapa2", 'solid', "etapa 2: gotická knihovna")]

PLAN_TITLE = "Svícov – půdorys v2: etapy 1–2 (1 jednotka náčrtu = 0,12 m)"
print("kuchyne vnitrek m2", round(KIT_IN.area * UNIT_M ** 2, 1), "| dilna vnitrek m2", round(WS_IN.area * UNIT_M ** 2, 1),
      "| sal m2", round((UL - 5) * 53 * UNIT_M ** 2, 1), "| sal", round((UL - 5) * UNIT_M, 1), "x", round(53 * UNIT_M, 1), "m")

# ---------- door swings (leaf + quarter arc) in the main plan and the inset ----------
def swing(id_, hinge, along, into, w, conv=lambda q: q):
    """hinge point, unit vector along the wall towards the free jamb, unit vector into the room"""
    pts = []
    for k in range(9):
        a_ = math.pi / 2 * k / 8
        pts.append(conv((hinge[0] + w * (along[0] * math.cos(a_) + into[0] * math.sin(a_)),
                         hinge[1] + w * (along[1] * math.cos(a_) + into[1] * math.sin(a_)))))
    L(id_ + "-oblouk", pts, sw=1.0)
    L(id_ + "-kridlo", [conv(hinge), pts[-1]], sw=1.5)
def uvv(d): return (T[0] * d[0] + N[0] * d[1], T[1] * d[0] + N[1] * d[1])      # (u, v) direction -> xy
# library: south gable door (opens inwards), turret -> hall, turret -> courtyard (opens outwards)
swing("dv-jih", P(UL, 36), uvv((0, 1)), uvv((-1, 0)), 9)
swing("dv-vez-sal", P(TUR_R + 1, TUR_C[1] - 4.5), uvv((0, 1)), uvv((1, 0)), 9)
_bt = P(*tq(TUR_R + 1, -4.5)); swing("dv-vez-dvur", _bt, uvv(BIS_PV), uvv(BIS_UV), 9)
# kitchen: courtyard door, door to the workshop, garden postern; workshop front door
_kp, _kd, _kn = face_frame(_cw, 0.52)
_kh = (_kp[0] + _kn[0] * WK - _kd[0] * 4.5, _kp[1] + _kn[1] * WK - _kd[1] * 4.5)
swing("dv-kuchyne", _kh, _kd, _kn, 9)
swing("dv-dilna", (119.0, Y_S), (1.0, 0.0), (0.0, 1.0), 8)
swing("dv-zahrada", gp(-3.5, 0), GD, (-GN[0], -GN[1]), 7)
_fc = front.interpolate(0.5, normalized=True); _fd = (p1[0] - p0[0], p1[1] - p0[1]); _fl = math.hypot(*_fd); _fd = (_fd[0] / _fl, _fd[1] / _fl)
_fn = (-_fd[1], _fd[0]); _wc = WORKSHOP.centroid
if (_wc.x - _fc.x) * _fn[0] + (_wc.y - _fc.y) * _fn[1] < 0: _fn = (-_fn[0], -_fn[1])
swing("dv-pristresek", (_fc.x - _fd[0] * 4.5, _fc.y - _fd[1] * 4.5), _fd, _fn, 8)
# inset (hall floor): turret -> hall door
swing("v-dv-vez-sal", (TUR_R + 1, TUR_C[1] - 4.5), (0, 1), (1, 0), 9, conv=lambda q: I(*q))
EXTRA_TEXT.append(("v-stit-okno-t", *I(E_GABLE + 3, 36), "okno ve štítu", 3.2, INK))

# ---------- phase 1: timber stair from the courtyard onto the west wall walk ----------
_sa, _sb = (-70.0, -52.0), (-90.0, -124.0)                         # inner face of the curtain wall
_sd = _unit(_sa, _sb); _sn = (-_sd[1], _sd[0])
if _sn[0] < 0: _sn = (-_sn[0], -_sn[1])                            # towards the courtyard
def _sp(s_, v_): return (_sa[0] + _sd[0] * s_ + _sn[0] * v_, _sa[1] + _sd[1] * s_ + _sn[1] * v_)
ST0, ST1, SV0, SV1 = 6.0, 64.0, 0.6, 0.6 + 1.0 / UNIT_M             # 7 m long, 1 m wide
STAIR = Polygon([_sp(ST0, SV0), _sp(ST1, SV0), _sp(ST1, SV1), _sp(ST0, SV1)]).difference(MAIN)
NEW_BODIES += [("etapa1-schody", STAIR, 'timber')]
for k in range(1, 24):
    s_ = ST0 + (ST1 - ST0) * k / 24
    L(f"e1-schod-{k}", [_sp(s_, SV0 + 0.4), _sp(s_, SV1 - 0.4)], sw=0.8)
FOOTPRINT = FOOTPRINT.union(STAIR)
# the stair rises south, towards the tower: arrow from the foot (north) to the landing at the bend
_ar0, _ar1 = _sp(ST1 - 3, (SV0 + SV1) / 2), _sp(ST0 + 3, (SV0 + SV1) / 2)
L("e1-schody-sipka", [_ar0, _ar1], sw=0.8)
for sg, nm in ((-1, "l"), (1, "p")):
    L(f"e1-schody-sipka-{nm}", [_sp(ST0 + 7, (SV0 + SV1) / 2 + sg * 2.2), _ar1], sw=0.8)

# ---------- phase 1: timber gallery from the stair landing to the tower door at +7 m ----------
# User 30. 11. 2026: the entrance stays on the first floor (+7); the stair along the west curtain leads to a
# timber gallery that ends at the tower door (not round the tower). It can be taken down for defence; the
# mechanism is not drawn. Drawing proposal: a renewed piece of the old inner timber wall walk, 1.2 m wide,
# on beams in putlog holes with struts.
GAL_W = 1.2 / UNIT_M
_ga0, _ga1 = (-69.0, -52.0), (-27.0, -25.0)                       # inner face of the curtain, bend -> tower
_gd = _unit(_ga0, _ga1); _gn = (_gd[1], -_gd[0])                  # towards the courtyard (north-east)
def _gp(s_, v_): return (_ga0[0] + _gd[0] * s_ + _gn[0] * v_, _ga0[1] + _gd[1] * s_ + _gn[1] * v_)
_gwalk = Polygon([_gp(-10, 0), _gp(90, 0), _gp(90, 0.6 + GAL_W), _gp(-10, 0.6 + GAL_W)])
_gall = _gwalk.difference(MAIN).difference(ellipse(TC, TR_O, TR_O))
GALLERY = max(getattr(_gall, 'geoms', [_gall]), key=lambda g: g.area)
NEW_BODIES += [("etapa1-ochoz-vez", GALLERY, 'timber')]
FOOTPRINT = FOOTPRINT.union(GALLERY)

# ---------- phase 1: the well of the ruin restored and deepened, with a timber windlass (user 30. 11. 2026) ----------
_wp = WR_O + 2.5
for sg, nm in ((-1, "l"), (1, "p")):
    _px = WELL_C[0] + sg * _wp
    L(f"e1-rumpal-sloup-{nm}", [(_px - 1.2, WELL_C[1] - 1.2), (_px + 1.2, WELL_C[1] - 1.2), (_px + 1.2, WELL_C[1] + 1.2), (_px - 1.2, WELL_C[1] + 1.2)], sw=1.0, style="dashed", closed=True)
L("e1-rumpal-val", [(WELL_C[0] - _wp + 1.2, WELL_C[1]), (WELL_C[0] + _wp - 1.2, WELL_C[1])], sw=1.0, style="dashed")
L("e1-rumpal-klika", [(WELL_C[0] + _wp + 1.2, WELL_C[1]), (WELL_C[0] + _wp + 4.0, WELL_C[1]), (WELL_C[0] + _wp + 4.0, WELL_C[1] + 2.5)], sw=1.0)

# ---------- phase 1: privy (prevet), timber oriel on stone corbels on the west curtain, from the wall walk ----------
# User 30. 11. 2026: latrines as prevet / oriel; the west flank is the steepest, the stream below cut it.
# Placement opposite the timber stair is a proposal: over the cliff, away from the garden, the road and the gate.
_pa, _pb = (-81.0, -48.0), (-99.0, -116.0)                         # outer face of the west curtain
_pdir = _unit(_pa, _pb); _pout = (_pdir[1], -_pdir[0])
if _pout[0] > 0: _pout = (-_pout[0], -_pout[1])                    # away from the courtyard (west)
_pc = _along(_pa, _pdir, 0.5 * math.dist(_pa, _pb))
def _pv(s_, o_): return (_pc[0] + _pdir[0] * s_ + _pout[0] * o_, _pc[1] + _pdir[1] * s_ + _pout[1] * o_)
PW_, PO_ = 0.6 / UNIT_M, 1.0 / UNIT_M                              # 1.2 m along the wall, 1 m out
PREVET = Polygon([_pv(-PW_, 0), _pv(PW_, 0), _pv(PW_, PO_), _pv(-PW_, PO_)]).difference(MAIN)
NEW_BODIES += [("etapa1-prevet", PREVET, 'timber')]
L("e1-prevet-sedatko", list(circle(_pv(0, PO_ * 0.55), 1.6, 16).exterior.coords), sw=0.8, closed=True)
FOOTPRINT = FOOTPRINT.union(PREVET)

EXTRA_TEXT = [t for t in EXTRA_TEXT if t[0] not in ("e0-studna-t", "e0-vstup-t")]   # phase-1 labels
EXTRA_TEXT += [
    ("e1-schody-t", *_sp(30, SV1 + 6), "dřevěné schody\nk ochozu a věži\n(etapa 1)", 4, INK),
    ("e0-vstup-t", _lv[0] + 4, _lv[1] - 38, "vstup do věže +7 m\nz dřevěného ochozu\n(etapa 1)", 4, INK),
    ("e1-prevet-t", _pv(0, PO_)[0] + (29 if HILL else -27), _pv(0, PO_)[1] + (-21 if HILL else 5), "prevét\nz ochozu\n(etapa 1)", 4, INK),
    ("e0-studna-t", WELL_C[0] + WR_O + 11, WELL_C[1] - 17, "studna z ruiny,\nobnovená\na prohloubená\nv etapě 1,\ns rumpálem", 4, INK),
]
if SOUTH:   # all lines of the labels are visible now: nudge two of them off the road and the kitchen wall
    _NUDGE = {"e2-knihovna-t": (-10.0, 0.0), "e0-studna-t": (0.0, -6.0)}
    EXTRA_TEXT = [(t[0], t[1] + _NUDGE.get(t[0], (0, 0))[0], t[2] + _NUDGE.get(t[0], (0, 0))[1], *t[3:]) for t in EXTRA_TEXT]

# samotná etapa 1 (plan/etapy.py): bez knihovny a věžičky, příčná zeď ještě stojí
if os.environ.get('JEN_ETAPA1'):
    MAIN = _MAIN_E1
    _p2 = ('e2-', 'etapa2', 'dv-jih', 'dv-vez')
    NEW_BODIES[:] = [x for x in NEW_BODIES if not x[0].startswith(_p2)]
    EXTRA_LINES[:] = [x for x in EXTRA_LINES if not x[0].startswith(_p2)]
    EXTRA_TEXT[:] = [x for x in EXTRA_TEXT if not x[0].startswith(_p2)]
    EXTRA_LEGEND[:] = [x for x in EXTRA_LEGEND if x[0] != 'etapa2']
