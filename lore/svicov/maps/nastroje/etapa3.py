"""Phase 3 (key version v3, work in progress; proposal, not canon). Runs etapy_vez.py (v2) first.
Executed by draw.py when ETAPY points here.

Task 004. Section 1: the kitchen grows to the north (the old north gable comes down, one room, new gable),
a store against the garden wall reaches to the lone wall by the inner gate.
Section 2: the timber front of Igor's workshop becomes a stone wall with a courtyard door and one high window.
Section 3: a ground-floor entry house ("Přijímna", working name) against the west curtain, between the stair landing
and the tower.
Section 4a: upper floor of the library, plan only (dashed outline, pier axes, thickening footprints).
Section 4b: cross-section A-A of the upper floor in its own frame, section mark in the main plan.
Brief: work/004-etapa-3/build-brief.md. Coordinates in sketch units (1 unit = 0.12 m)."""
import os
exec(open(os.path.join(os.path.dirname(os.environ['ETAPY']) or '.', 'etapy_vez.py')).read())

def _largest(g_): return max(getattr(g_, 'geoms', [g_]), key=lambda p_: p_.area)
def _cross(p_, r_, q_, s_):
    """intersection of the lines p + t r and q + u s"""
    t_ = ((q_[0] - p_[0]) * s_[1] - (q_[1] - p_[1]) * s_[0]) / (r_[0] * s_[1] - r_[1] * s_[0])
    return (p_[0] + r_[0] * t_, p_[1] + r_[1] * t_)

# ---------- section 1: kitchen extension ----------
# new north face through the two points of the user's sketch; the side walls continue straight
_NA, _NB = (113.0, -176.0), (165.0, -165.0)
NU = _unit(_NA, _NB); NM = (-NU[1], NU[0])                       # along the gable (east), into the kitchen (south)
_kw0, _ke0 = _ends(_west)[-1], _ends(_east)[-1]                   # old north corners: courtyard, curtain side
K3_NW = _cross(_kw0, GD, _NA, NU)                                  # courtyard face x new north face
K3_NE = _cross(_ke0, GD, _NA, NU)                                  # hidden in the curtain wall
KIT3_OUT = _largest(KIT_OUT.union(Polygon([_kw0, K3_NW, K3_NE, _ke0])))
KIT3_IN = KIT3_OUT.buffer(-WK, join_style=2)
_k3face = LineString([_kw0, K3_NW])                                # new part of the courtyard face
K3_WIN = face_open(_k3face, 0.5, 1.6, 4.0)
def _ng(s_, w_): return (K3_NW[0] + NM[0] * s_ + NU[0] * w_, K3_NW[1] + NM[1] * s_ + NU[1] * w_)
D1_W, D1_HW = 30.0, 4.0                                            # kitchen -> store: centre from the corner, half width
K3_DOOR = Polygon([_ng(-3, D1_W - D1_HW), _ng(WK + 3, D1_W - D1_HW), _ng(WK + 3, D1_W + D1_HW), _ng(-3, D1_W + D1_HW)])
assert K3_WIN.intersection(KIT_OUT).area < 1e-6 and K3_DOOR.intersection(KIT_OUT).area < 1e-6   # new masonry only
KIT_KEEP = KIT.difference(KIT3_IN)                                 # old walls and openings; old north gable removed
KIT_NEW = KIT3_OUT.difference(KIT3_IN).difference(unary_union([K3_WIN, K3_DOOR])).difference(KIT_OUT).difference(MAIN)

# ---------- section 1: store ----------
# between the new gable (south), the lone wall by the inner gate (north) and the curtain (east); only the
# courtyard wall is new, the other three sides are the gable and the Romanesque walls
_sb = (117.0, -229.0)                                              # courtyard face aims here (user's sketch)
SU = _unit(K3_NW, _sb); SN = (-SU[1], SU[0])                       # along the face (north), into the store (east)
_s0 = _along(K3_NW, SU, -6.0)                                      # start inside the kitchen, clipped below
_s1 = _cross(K3_NW, SU, (117.0, -233.0), (1.0, 0.0))              # end inside the lone wall
SK_STRIP = Polygon([_s0, _s1, _along(_s1, SN, WK), _along(_s0, SN, WK)])
SK_FOOT = _largest(Polygon([_s0, _s1, (132.2, -230.9), (145.0, -229.6), (157.8, -227.9), (173.2, -226.2), (176.8, -227.0),
                            (178.0, -196.0), _cross((169.0, 0.0), (0.0, 1.0), _NA, NU)]
                           ).difference(KIT3_OUT).difference(MAIN))
_sface = LineString([K3_NW, _sb])
D2_T, D2_HW, V_T = 0.45, 4.5, 0.78                                 # door and high vent along the courtyard face
SK_DOOR = face_open(_sface, D2_T, D2_HW)
SK_VENT = face_open(_sface, V_T, 1.0, 2.5)
SK_WALL = _largest(SK_STRIP.difference(KIT3_OUT).difference(MAIN))
SK_IN = _largest(SK_FOOT.difference(SK_STRIP))
SK = SK_WALL.difference(unary_union([SK_DOOR, SK_VENT]))

NEW_BODIES = [(n_, KIT_KEEP if n_ == 'etapa1-kuchyne' else g_, s_) for n_, g_, s_ in NEW_BODIES]
NEW_BODIES += [("etapa3-kuchyne", KIT_NEW, 'cross'), ("etapa3-sklad", SK, 'cross')]
FOOTPRINT = FOOTPRINT.union(unary_union([KIT3_OUT.difference(MAIN), SK_FOOT, SK_WALL]))
EXTRA_LEGEND.append(("etapa3", 'cross', "etapa 3: nové zdivo (prodloužení kuchyně, sklad)"))

# glazing of the new kitchen window, shutter line of the high vent (dashed: above the cut of the plan)
_g1, _g2 = _k3face.offset_curve(2.5), _k3face.offset_curve(-2.5)
_g3 = (_g1 if _g1.centroid.x > _g2.centroid.x else _g2).intersection(K3_WIN)
L("e3-sklo-kuchyne", list(_g3.coords), sw=1.0)
_vp, _vd, _vn = face_frame(_sface, V_T)
L("e3-vetrani", [(_vp[0] + _vn[0] * 1.5 - _vd[0] * 1.0, _vp[1] + _vn[1] * 1.5 - _vd[1] * 1.0),
                 (_vp[0] + _vn[0] * 1.5 + _vd[0] * 1.0, _vp[1] + _vn[1] * 1.5 + _vd[1] * 1.0)], sw=1.0, style="dashed")
# doors: both open into the store
swing("dv-sklad-kuchyne", _ng(0, D1_W - D1_HW), NU, (-NM[0], -NM[1]), 2 * D1_HW)
_dp2, _dd2, _dn2 = face_frame(_sface, D2_T)
swing("dv-sklad-dvur", (_dp2[0] + _dn2[0] * WK - _dd2[0] * D2_HW, _dp2[1] + _dn2[1] * WK - _dd2[1] * D2_HW), _dd2, _dn2,
      2 * D2_HW)
# roof drainage, rough: both roofs fall from the curtain to the courtyard, one outlet at their joint
_fall = (-GN[0], -GN[1])                                            # square to the garden wall, into the courtyard
OUTLET = (102.0, -173.5)
_o0 = _along(OUTLET, _fall, -49.0)
L("e3-odtok-osa", [_o0, _along(OUTLET, _fall, -2.0)], sw=2.0, color=WATER)
_chevron("e3-odtok-hrot", OUTLET, _fall, 7, WATER, 1.0, closed=True)
L("e3-odtok-vyusteni", list(circle(_along(OUTLET, _fall, 3.0), 2.0, 16).exterior.coords), sw=1.5, color=WATER, closed=True)

# the well label stood where the kitchen now grows: moved below the well
EXTRA_TEXT = [(t_[0], 58.0, -133.0, *t_[3:]) if t_[0] == "e0-studna-t" else t_ for t_ in EXTRA_TEXT]
EXTRA_TEXT += [
    ("e3-sklad-t", 128.0, -215.0, "sklad (etapa 3)", 5, INK),
    ("e3-vetrani-t", 126.0, -224.0, "← větrání nahoře", 3.5, INK),
    ("e3-odtok-t", 75.0, -188.0, "spád obou střech,\nvyústění do dvora", 3.5, WATER),
]

# ---------- section 2: Igor's workshop ----------
# the timber front becomes a stone wall as thick as in section 1: courtyard face from the kitchen corner to the
# tower (on the axis of the old front), thickness inwards; athanor, hearth, chimney and the kitchen door stay
_wk = (X_W, Y_S)                                                   # south corner of the kitchen courtyard face
WU = _unit(_wk, p1); WN = (WU[1], -WU[0])                          # along the front (to the tower), into the workshop
_wface = LineString([_wk, p1])
_w0, _w1 = _along(_wk, WU, -8.0), _along(p1, WU, 8.0)              # both ends overshoot, clipped by the masonry
WS_WALL = _largest(Polygon([_w0, _w1, _along(_w1, WN, WK), _along(_w0, WN, WK)])
                   .difference(rect(_w0[0] - 20, _w0[1] - 20, _w0[0] + 30, Y_S)).difference(KIT3_OUT).difference(MAIN))
D3_T = _wface.project(front.interpolate(0.5, normalized=True), normalized=True)   # today's way in
D3_HW, W3_T = 4.5, 0.18                                            # door half width; window between kitchen and door
WS_DOOR = face_open(_wface, D3_T, D3_HW)
WS_WIN = face_open(_wface, W3_T, 2.0, 4.0)
WS = WS_WALL.difference(unary_union([WS_DOOR, WS_WIN]))

NEW_BODIES = [b_ for b_ in NEW_BODIES if b_[0] != "etapa1-pristresek"] + [("etapa3-dilna", WS, 'cross')]
FOOTPRINT = FOOTPRINT.union(WS_WALL)
EXTRA_LEGEND = [(i_, s_, "etapa 3: nové zdivo (prodloužení kuchyně, sklad, dílna)") if i_ == "etapa3" else (i_, s_, t_)
                for i_, s_, t_ in EXTRA_LEGEND]

_wg = _wface.parallel_offset(2.5, 'left') if WN == (-WU[1], WU[0]) else _wface.parallel_offset(2.5, 'right')
L("e3-okno-dilna", list(_wg.intersection(WS_WIN).coords), sw=1.0, style="dashed")   # dashed: high window
# courtyard door: opens inwards, hinge on the kitchen side as before, now on the inner face of the wall
EXTRA_LINES = [l_ for l_ in EXTRA_LINES if not l_[0].startswith("dv-pristresek")]
_dp3 = _wface.interpolate(D3_T, normalized=True)
swing("dv-dilna-dvur", (_dp3.x + WN[0] * WK - WU[0] * D3_HW, _dp3.y + WN[1] * WK - WU[1] * D3_HW), WU, WN, 2 * D3_HW)
# roof drainage, rough: one arrow down to the courtyard, outlet beside the door (tower side)
_wfall = (-WN[0], -WN[1])
WS_OUTLET = _along(_along(_wk, WU, 36.0), _wfall, 10.0)
L("e3-odtok-dilna-osa", [_along(WS_OUTLET, _wfall, -38.0), _along(WS_OUTLET, _wfall, -2.0)], sw=2.0, color=WATER)
_chevron("e3-odtok-dilna-hrot", WS_OUTLET, _wfall, 7, WATER, 1.0, closed=True)

EXTRA_TEXT = [(t_[0], t_[1], t_[2], "Igorova dílna\n(etapa 3)", *t_[4:]) if t_[0] == "e1-dilna-t" else t_ for t_ in EXTRA_TEXT]

# ---------- section 3: entry house "Přijímna" ----------
# ground floor under the timber gallery, along _ga0 -> _ga1; s along the gallery, v towards the courtyard (_gp).
# Back side is the curtain face (the house's own roof supports there are not drawn), front and two sides are new.
# The house stops short of the last free section of the gallery before the tower (working length 2 m); the stair,
# the gallery, the curtain and the tower are not touched.
H_S0, H_S1, H_V = 2.0, 45.0, 25.0                                  # north end past the stair head, south end, front face
H_SEG = 2.0 / UNIT_M                                               # assumed free gallery section at the tower
def _gq(s0_, s1_, v0_, v1_): return Polygon([_gp(s0_, v0_), _gp(s1_, v0_), _gp(s1_, v1_), _gp(s0_, v1_)])
H_FOOT_P = _largest(_gq(H_S0, H_S1, -4.0, H_V).difference(MAIN))
H_IN = _largest(H_FOOT_P.intersection(_gq(H_S0 + WK, H_S1 - WK, -4.0, H_V - WK)))
H_DC, H_DHW, H_WC = 17.0, 4.5, 31.0                                # door and window centres along the front
H_DOOR = _gq(H_DC - H_DHW, H_DC + H_DHW, H_V - WK - 3, H_V + 3)
H_WIN = Polygon([_gp(H_WC - 2, H_V + 3), _gp(H_WC - 2, H_V - WK * 0.55), _gp(H_WC - 3, H_V - WK - 3),
                 _gp(H_WC + 3, H_V - WK - 3), _gp(H_WC + 2, H_V - WK * 0.55), _gp(H_WC + 2, H_V + 3)])
H_WALL3 = H_FOOT_P.difference(H_IN)
HOUSE = H_WALL3.difference(unary_union([H_DOOR, H_WIN]))

NEW_BODIES += [("etapa3-prijimna", HOUSE, 'cross')]
FOOTPRINT = FOOTPRINT.union(H_FOOT_P)
EXTRA_LEGEND = [(i_, s_, "etapa 3: nové zdivo (prodloužení kuchyně, sklad, dílna, Přijímna)") if i_ == "etapa3"
                else (i_, s_, t_) for i_, s_, t_ in EXTRA_LEGEND]
L("e3-okno-prijimna", list(LineString([_gp(H_WC - 5, H_V - 2.5), _gp(H_WC + 5, H_V - 2.5)]).intersection(H_WIN).coords),
  sw=1.0)
swing("dv-prijimna", _gp(H_DC - H_DHW, H_V - WK), _gd, (-_gn[0], -_gn[1]), 2 * H_DHW)
# lean-to roof, rough: one arrow from the curtain to the courtyard, outlet beside the door (tower side)
H_OUTLET = _gp(36.0, H_V + 9.0)
L("e3-odtok-prijimna-osa", [_gp(36.0, 6.0), _along(H_OUTLET, _gn, -2.0)], sw=2.0, color=WATER)
_chevron("e3-odtok-prijimna-hrot", H_OUTLET, _gn, 7, WATER, 1.0, closed=True)
EXTRA_TEXT.append(("e3-prijimna-t", -30.0, -77.0, "Přijímna\n(etapa 3)", 5, INK))

# ---------- section 4a: upper floor of the library, plan only ----------
# Outline (dashed, above the cut) set back from the faces of the walls below, pier axes and the footprints of the
# thickening under the pier feet. Drawing proposal, no structural calculation; the hall, its windows and the curtain
# are not touched. (u, v) as in etapy_zastavby.py.
LF_SET_Y, LF_SET_W = 0.7 / UNIT_M, 0.4 / UNIT_M                    # setback: courtyard face (v=62), curtain outer face
LF_SET_S = 0.7 / UNIT_M                                            # south end behind the gable face (u=E_GABLE)
def _uv(p_): return ((p_[0] - O[0]) * T[0] + (p_[1] - O[1]) * T[1], (p_[0] - O[0]) * N[0] + (p_[1] - O[1]) * N[1])
def _curtain_v(u_):
    """(outer, inner) face of the west curtain at u"""
    g_ = LineString([P(u_, -30), P(u_, 8)]).intersection(MAIN)
    vv_ = [_uv(c_)[1] for p_ in getattr(g_, 'geoms', [g_]) for c_ in p_.coords]
    return min(vv_), max(vv_)
# outer face of the curtain along the library: straight line fitted to the drawn (slightly uneven) face
_us = [8.0 + 5.0 * k_ for k_ in range(24)]
_vs = [_curtain_v(u_)[0] for u_ in _us]
_um, _vm = sum(_us) / len(_us), sum(_vs) / len(_vs)
_k = sum((u_ - _um) * (v_ - _vm) for u_, v_ in zip(_us, _vs)) / sum((u_ - _um) ** 2 for u_ in _us)
def lf_west(u_): return _vm + _k * (u_ - _um) + LF_SET_W           # upper floor, west face
LF_V_Y = 62 - LF_SET_Y                                             # upper floor, courtyard face
LF_U0, LF_U1 = 0.0, E_GABLE - LF_SET_S                             # north: flush with the north gable line
LF_POLY = UV([(LF_U0, lf_west(LF_U0)), (LF_U1, lf_west(LF_U1)), (LF_U1, LF_V_Y), (LF_U0, LF_V_Y)])
LF_LINE = LF_POLY.exterior.difference(uoct(TUR_C, TUR_R))          # the outline butts against the stair turret
# pier axes: courtyard over the buttresses; west only in solid masonry between the curtain windows
LF_AX_Y = BAYS[1:-1]
LF_AX_W = [33.1] + BAYS[2:-1]                                      # u=34 is too close to the reveal of window 2
_rev_w = unary_union([win_out(c_) for c_ in WIN_U]).intersection(MAIN)
_rev_y = unary_union([win_yard(c_) for c_ in CENT])
assert all(LineString([P(u_, -25), P(u_, 8)]).distance(_rev_w) >= 0.3 / UNIT_M for u_ in LF_AX_W)
assert all(LineString([P(u_, 50), P(u_, 77)]).distance(_rev_y) >= 0.3 / UNIT_M for u_ in LF_AX_Y)
# thickening, working size: courtyard 0.9 m wide x 0.6 m in front of the buttress;
# west 0.6 m along the wall x 0.9 m inwards from the inner face (the solid field at the first axis is narrow)
LF_PAD_Y = [urect(u_ - 3.75, 70, u_ + 3.75, 70 + 0.6 / UNIT_M) for u_ in LF_AX_Y]
LF_PAD_W = [urect(u_ - 2.5, _curtain_v(u_)[1] - 3, u_ + 2.5, _curtain_v(u_)[1] + 0.9 / UNIT_M).difference(MAIN)
            for u_ in LF_AX_W]
NEW_BODIES += [("etapa3-priloz-dvur", unary_union(LF_PAD_Y), 'cross'),
               ("etapa3-priloz-zapad", unary_union(LF_PAD_W), 'cross')]
FOOTPRINT = FOOTPRINT.union(unary_union(LF_PAD_Y + LF_PAD_W))
EXTRA_LEGEND = [(i_, s_, "etapa 3: nové zdivo (prodloužení kuchyně, sklad, dílna, Přijímna, zesílení knihovny)")
                if i_ == "etapa3" else (i_, s_, t_) for i_, s_, t_ in EXTRA_LEGEND]
# the same outline and axes in the main plan and in the inset with the hall
for _pre, _cv in (("e3", lambda q_: q_), ("v-e3", lambda q_: (lambda a_: I(*a_))(_uv(q_)))):
    for j_, part_ in enumerate(getattr(LF_LINE, 'geoms', [LF_LINE])):
        L(f"{_pre}-patro-obrys-{j_}", [_cv(c_) for c_ in part_.coords], sw=3.0, style="dashed")
    # in the inset the axes stop at the walls (no lines across the lecterns), no thickening is drawn at hall level
    _in = _pre == "e3"
    _axes = [(u_, LF_V_Y - 6 if _in else 53.0, 77.0 if _in else 72.0) for u_ in LF_AX_Y]
    _axes += [(u_, lf_west(u_) - 6, _curtain_v(u_)[1] + (0.9 / UNIT_M + 3 if _in else 1.0)) for u_ in LF_AX_W]
    for j_, (u_, v0_, v1_) in enumerate(_axes):
        L(f"{_pre}-patro-osa-{j_}", [_cv(P(u_, v0_)), _cv(P(u_, v1_))], sw=1.0)
        _end = v1_ if j_ < len(LF_AX_Y) else v0_                    # marker on the outside of the building
        _mk = (u_, _end + (1.5 if j_ < len(LF_AX_Y) else -1.5))
        L(f"{_pre}-patro-osa-znak-{j_}", [_cv(c_) for c_ in circle(P(*_mk), 1.5, 12).exterior.coords], sw=1.0, closed=True)
EXTRA_TEXT += [
    ("e3-patro-t", 2.0, -103.0, "patro knihovny\n+8,6 m (etapa 3)", 5, INK),
    ("v-e3-patro-t", *I(8, 66), "patro knihovny\n+8,6 m (etapa 3)", 3.5, INK),
]
# the library label stood where the fourth courtyard axis now ends: moved to the south-east
EXTRA_TEXT = [(t_[0], 2.0, -126.0, *t_[3:]) if t_[0] == "e2-knihovna-t" else t_ for t_ in EXTRA_TEXT]
# ---------- section 4b: upper floor of the library, cross-section A-A ----------
# Cut at the 4th pier axis (courtyard and west axes coincide, solid masonry on both sides, widest clearance from the
# reveals), looking north: curtain left, courtyard right. Rv(v, h): v as in the plan (sketch units), h in metres.
# Existing heights: H_* of etapy_zastavby.py. Everything marked LS_* is an assumption of the drawing proposal.
LS_U = LF_AX_Y[3]
assert abs(LS_U - LF_AX_W[3]) < 1e-9
_co, _ci = _curtain_v(LS_U)                                        # curtain: outer and inner face
_uw, _uy = lf_west(LS_U), LF_V_Y                                   # outer faces of the upper walls (4a)
def _m(metres_): return metres_ / UNIT_M
LS_T, LS_CLEAR, LS_PITCH, LS_OV = _m(0.6), 3.0, 50.0, 0.4          # upper wall, clear height, roof pitch, eaves overhang
LS_FOUND = -1.0                                                    # drawn depth of the courtyard-side masonry
LS_FL1 = 3.8                                                       # hall floor (height mark of the v2 elevation)
LS_FL2 = H_EAVE                                                    # new floor = today's eaves, crown of the library wall
LS_TIE0 = LS_FL2 + LS_CLEAR                                        # crown of the upper walls
LS_TIE1 = LS_TIE0 + 0.25
LS_B0, LS_B1 = LS_FL2 - 0.4, LS_FL2 - 0.1                          # floor beam (pockets above the window apex)
_tan = math.tan(math.radians(LS_PITCH))
LS_VM = (_uw + _uy) / 2
LS_RIDGE = LS_TIE1 + (_uy - _uw) / 2 * UNIT_M * _tan
LS_EAVE = LS_TIE1 - LS_OV * _tan
LS_IY = _uy - LS_T                                                 # inner face of the upper courtyard wall
LS_BW, LS_BY = _ci - _m(0.25), LS_IY + _m(0.35)                    # ends of the floor beam
assert LS_B0 > H_APEX and abs((_uw + LS_T) - LS_BW) < 0.5 and _uw + LS_T <= _ci and LS_IY < 53

LSX0, LSY0, LSX1, LSY1 = FX0, FY1 + 14, FX1, FY1 + 264             # frame below the library inset of phase 2
RX0, RY0 = FX0 + 142.0, LSY0 + 184.0                               # x of v = 0, y of courtyard level
def Rv(v_, h_): return (RX0 + v_, RY0 - h_ * M1)
def Rp(pts_): return Polygon([Rv(*p_) for p_ in pts_])
def Rr(v0_, h0_, v1_, h1_): return Rp([(v0_, h0_), (v1_, h0_), (v1_, h1_), (v0_, h1_)])
FOOTPRINT = FOOTPRINT.union(rect(LSX0, LSY0, LSX1, LSY1))
L("r-ramec", [(LSX0, LSY0), (LSX1, LSY0), (LSX1, LSY1), (LSX0, LSY1)], sw=1.0, closed=True)

_pkw = Rr(LS_BW, LS_B0, _ci, LS_B1)
_pky = Rr(LS_IY, LS_B0, LS_BY, LS_B1)
_pad_w = Rr(_ci, H_FOOT, _ci + _m(0.9), H_WALL)                    # west thickening: foundation to the pier foot
_n = 24
_va = (_ci + 53) / 2
_vault = Rp([(_va - (53 - _ci) / 2 * math.cos(math.pi * k_ / _n), 1.8 + 1.6 * math.sin(math.pi * k_ / _n))
             for k_ in range(_n + 1)] + [(53, LS_FL1), (_ci, LS_FL1)])
_vmid = (LS_IY + 53) / 2                                           # leader point of the widened crown
NEW_BODIES += [
    ("rez4b-hradba", Rr(_co, H_FOOT, _ci, H_WALL), 'empty'),
    ("rez4b-nadezdeni", Rr(_uw, H_WALL, _ci, H_EAVE).difference(_pkw), 'solid'),   # outer face assumed
    ("rez4b-zed-dvur", Rr(53, LS_FOUND, 62, H_EAVE).difference(_pky), 'solid'),
    ("rez4b-operak", Rp([(62, LS_FOUND), (70, LS_FOUND), (70, 6.2), (62, H_WALL)]), 'solid'),   # height assumed
    ("rez4b-klenba", _vault.difference(_pad_w), 'solid'),
    ("rez4b-priloz-zapad", _pad_w, 'cross'),
    ("rez4b-priloz-dvur", Rp([(70, LS_FOUND), (70 + _m(0.6), LS_FOUND), (70 + _m(0.6), 5.4), (70, 6.0)]), 'cross'),
    # inward widening of the courtyard crown: carries the 0.22 m of the upper wall that overhangs the inner face
    ("rez4b-koruna", Rp([(53, 7.95), (53, LS_FL2), (LS_IY, LS_FL2), (LS_IY, 8.1)]).difference(_pky), 'cross'),
    ("rez4b-horni-zapad", Rr(_uw, LS_FL2, _uw + LS_T, LS_TIE0), 'cross'),
    ("rez4b-horni-dvur", Rr(LS_IY, LS_FL2, _uy, LS_TIE0), 'cross'),
    ("rez4b-pilir-dvur", Rp([(_uy, LS_FL2), (_uy + _m(0.5), LS_FL2), (_uy + _m(0.5), 10.9), (_uy, 11.3)]), 'cross'),
    # west pier: stepped foot from the lower crown (+7) up to the upper wall
    ("rez4b-pilir-zapad", Rp([(_uw, H_WALL), (_co, H_WALL), (_co, 7.7), (_uw - _m(0.32), 7.8), (_uw - _m(0.32), 8.5),
                              (_uw - _m(0.25), LS_FL2), (_uw - _m(0.25), 10.9), (_uw, 11.3)]), 'cross'),
]
def _RL(id_, pts_, **kw_): L(id_, [Rv(*p_) for p_ in pts_], **kw_)
def _rbox(id_, v0_, h0_, v1_, h1_):
    _RL(id_, [(v0_, h0_), (v1_, h0_), (v1_, h1_), (v0_, h1_)], sw=1.0, closed=True, fill="#ffffff")
_rbox("r-podlaha-patra", _uw + LS_T, LS_B1, LS_IY, LS_FL2)
_rbox("r-tram", LS_BW, LS_B0, LS_BY, LS_B1)
# roof: rafters, collar, king post, tie beam on the crown of the upper walls
_rbox("r-vazny-tram", _uw, LS_TIE0, _uy, LS_TIE1)
_RL("r-krokve", [(_uw - _m(LS_OV), LS_EAVE), (LS_VM, LS_RIDGE), (_uy + _m(LS_OV), LS_EAVE)], sw=2.5)
LS_HC = LS_TIE1 + 0.6 * (LS_RIDGE - LS_TIE1)
_hw = _m((LS_RIDGE - LS_HC - 0.15) / _tan)
_rbox("r-sloupek", LS_VM - _m(0.08), LS_TIE1, LS_VM + _m(0.08), LS_RIDGE - 0.2)
_rbox("r-hambalek", LS_VM - _hw, LS_HC, LS_VM + _hw, LS_HC + 0.15)
# hall windows beyond the cut: dashed outline only (courtyard side: heights assumed equal to the curtain windows)
_RL("r-okno-zapad", [(_co, H_SILL), (_ci, H_SILL), (_ci, H_APEX), (_uw, H_APEX), (_uw, H_WALL), (_co, H_WALL)],
    sw=1.0, style="dashed", closed=True)
_RL("r-okno-dvur", [(53, H_SILL), (62, H_SILL), (62, H_APEX), (53, H_APEX)], sw=1.0, style="dashed", closed=True)
for _nm, _a, _b in (("zapad", _co, _ci), ("dvur", 53, 62)):
    _RL(f"r-okno-{_nm}-patka", [(_a, H_SPRING), (_b, H_SPRING)], sw=0.8, style="dashed")
# floor, ground and foundations
_RL("r-podlaha-prizemi", [(_ci + _m(0.9), 0.0), (53, 0.0)])
LS_GW = GE(LS_U) if HILL else H_FOOT                               # terrain at the outer face of the curtain
_RL("r-teren-zapad", [(_co - 20, LS_GW), (_co, LS_GW)])
_RL("r-teren-dvur", [(70 + _m(0.6), 0.0), (94, 0.0)])
for _i in range(5):
    for _nm, _v, _h in (("z", _co - 17 + 4 * _i, LS_GW), ("d", 79 + 3.5 * _i, 0.0)):
        _RL(f"r-teren-{_nm}-s{_i}", [(_v, _h), (_v - 3, _h - 0.4)], sw=0.8)
_RL("r-zaklad-zapad", [(_co - 2, H_FOOT - 0.25), (_ci + _m(0.9) + 2, H_FOOT - 0.25)], sw=1.0, style="dashed")
_RL("r-zaklad-dvur", [(51, LS_FOUND - 0.25), (70 + _m(0.6) + 2, LS_FOUND - 0.25)], sw=1.0, style="dashed")
# height marks
def _kc(x_): return f"{x_:+.1f}".replace('.', ',').replace('-', '−')
for _i, (_h, _t) in enumerate(((0.0, "±0 nádvoří"), (LS_FL1, f"{_kc(LS_FL1)} podlaha sálu"),
                               (H_WALL, f"{_kc(H_WALL)} koruna hradby"), (H_APEX, f"{_kc(H_APEX)} hrot oken sálu"),
                               (LS_FL2, f"{_kc(LS_FL2)} podlaha patra"), (LS_TIE0, f"{_kc(LS_TIE0)} koruna horní zdi"),
                               (LS_RIDGE, f"{_kc(LS_RIDGE)} hřeben"))):
    _RL(f"r-kota-{_i}", [(-50, _h), (-40, _h)], sw=1.0)
    EXTRA_TEXT.append((f"r-kota-t{_i}", *Rv(-52 - len(_t) * 3.2 * 0.55, _h + 0.28), _t, 3.2, INK))
# labels with leaders: (id, v, h of the text's top left corner, text, leader or None)
for _id, _v, _h, _t, _lead in (
        ("krov", 92, 16.4, "vázaný sedlový krov: krokve, hambalek,\nsloupek, vazný trám; šindel, sklon 50°",
         [(90, 16.1), (LS_VM + _m((LS_RIDGE - 14.9) / _tan) + 0.5, 14.9)]),
        ("okap", 92, 12.7, f"okap {_kc(LS_EAVE)} (přesah 0,4 m)", [(90, 12.4), (_uy + _m(LS_OV) + 0.8, LS_EAVE)]),
        ("pata-d", 92, 10.5, "pata pilíře na koruně knihovní zdi +8,6:\nuložení 0,88 m z 1,08 m (pilíř a horní zeď)",
         [(90, 9.9), (_uy + _m(0.35), 8.75)]),
        ("operak", 92, 5.6, "opěrák etapy 2 (výška předpoklad)\na příložka 0,6 m (etapa 3)", [(90, 5.0), (73, 4.6)]),
        ("zaklad", 92, -1.2, "založení: hloubka a šířka neověřeny", [(90, -1.4), (70 + _m(0.6) + 3, LS_FOUND - 0.25)]),
        ("pata-z", -90, 15.3, "stupňovaná pata pilíře na koruně\nhradby +7,0: rozšíření 0,42 m",
         [(-30, 14.2), (_co + 0.8, 7.45)]),
        ("koruna", 7, 7.75, "koruna rozšířená dovnitř\no 0,22 m (návrh)", [(45, 7.45), (_vmid + 0.3, 8.07)]),
        ("tram", 8, 10.7, "nové patro,\nsvětlá výška 3,0 m\nstropní trám 8,2–8,5", None),
        ("sal", 13, 6.0, "sál (etapa 2)\nokna za řezem čárkovaně", None),
        ("prizemi", 18, 1.4, "přízemí, klenutý pas\n(tvar předpoklad)", None),
        ("priloz-z", 8, -1.4, "← zesílení 0,9 m (etapa 3)", None),
        ("hradba", -33, 2.5, "hradba", None),
        ("nadvori", 80, 1.1, "nádvoří", None),
        ("teren", _co - 37, LS_GW - 0.55, f"terén u líce {_kc(LS_GW)}", None)):
    EXTRA_TEXT.append((f"r-t-{_id}", *Rv(_v, _h), _t, 3.2, INK))
    if _lead: _RL(f"r-odkaz-{_id}", _lead, sw=0.6)
EXTRA_TEXT += [
    ("r-titul", LSX0 + 6, LSY0 + 4, "Knihovna, etapa 3 (návrh): příčný řez", 6, INK),
    ("r-podtitul", LSX0 + 6, LSY0 + 15,
     "řez A–A v ose 4. pilíře (12,13 m od severozápadního rohu), pohled k severu: vlevo hradba, vpravo nádvoří", 3.6, INK),
    ("r-pozn", LSX0 + 6, RY0 + 37,
     "Předpoklady (návrh, bez statického výpočtu): horní zeď 0,6 m, světlá výška patra 3,0 m, sklon 50°, přesah 0,4 m;\n"
     "pilíře vyložené 0,5 m (dvůr) a 0,40–0,25 m (hradba). Tvar klenby, výška opěráku, líc gotického nadezdění,\n"
     "dvorní okna a hloubka založení nejsou v generátoru určené. Odvodnění není zakreslené.", 3.2, INK),
]
LSBX, LSBY = LSX1 - 60.0, LSY1 - 9.0                               # scale bar of the section (5 m)
L("r-meritko", [(LSBX, LSBY), (LSBX + 5 * M1, LSBY)], sw=2.0)
for _i in range(6):
    L(f"r-meritko-{_i}", [(LSBX + M1 * _i, LSBY - 2.5), (LSBX + M1 * _i, LSBY + 2.5)], sw=1.0)
EXTRA_TEXT.append(("r-meritko-t", LSBX + 5 * M1 + 3, LSBY - 2.5, "5 m", 3.5, INK))
# section mark A-A in the main plan: end strokes outside the building, arrows to the north (viewing direction)
_north = (-T[0], -T[1])
# (stroke, arrow, letter): west letter beyond the stroke; courtyard letter south of it, clear of the library label
for _nm, _v0, _v1, _end, _tp in (("z", -30.0, -21.0, -30.0, (LS_U - 3, -36.0)), ("d", 81.0, 87.0, 81.0, (LS_U + 5, 84.0))):
    L(f"e3-rez-A-{_nm}", [P(LS_U, _v0), P(LS_U, _v1)], sw=4.0)
    L(f"e3-rez-A-{_nm}-sipka", [P(LS_U, _end), P(LS_U - 7, _end)], sw=1.5)
    _chevron(f"e3-rez-A-{_nm}-hrot", P(LS_U - 10, _end), _north, 4.5, INK, 1.0, closed=True)
    _ax, _ay = P(*_tp)
    EXTRA_TEXT.append((f"e3-rez-A-{_nm}-t", _ax - 2.0, _ay - 4.0, "A", 6, INK))
EXTRA_TEXT = [(t_[0], 4.5, *t_[2:]) if t_[0] == "e2-knihovna-t" else t_ for t_ in EXTRA_TEXT]   # beside the mark
assert abs(lf_west(LS_U) - _uw) < 1e-9                              # the fitted west face is unchanged
print("rez A-A u", round(LS_U, 2), "| hradba v", round(_co, 2), round(_ci, 2), "| horni lice v", round(_uw, 2), round(_uy, 2),
      "| koruna", round(LS_TIE0, 2), "okap", round(LS_EAVE, 2), "hreben", round(LS_RIDGE, 2), "| teren", round(LS_GW, 2))

_finish_v2 = FINISH_PLAN
def FINISH_PLAN():
    """legend row of the dashed outline, between the style rows and the line rows of etapa0.py"""
    x_, y_ = LEGEND_ANCHOR[0], LEGEND_ANCHOR[1] + 51 + 12 * len(EXTRA_LEGEND)
    EXTRA_LEGEND.append(None); _finish_v2(); EXTRA_LEGEND.pop()
    L("leg-patro", [(x_, y_ + 3.5), (x_ + 22, y_ + 3.5)], sw=3.0, style="dashed")
    EXTRA_TEXT.append(("leg-patro-t", x_ + 28, y_ - 1, "patro knihovny (etapa 3), obrys", 7, INK))

PLAN_TITLE = "Svícov – návrh půdorysu v3: etapa 3 (1 jednotka náčrtu = 0,12 m)"
print("e3 kuchyne vnitrek m2", round(KIT3_IN.area * UNIT_M ** 2, 1), "| sklad vnitrek m2", round(SK_IN.area * UNIT_M ** 2, 1),
      "| dilna bez zdi m2", round(WS_IN.difference(WS_WALL).area * UNIT_M ** 2, 1),
      "| prijimna vnitrek m2", round(H_IN.area * UNIT_M ** 2, 1))
