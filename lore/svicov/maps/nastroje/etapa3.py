"""Phase 3 (key version v3, work in progress; proposal, not canon). Runs etapy_vez.py (v2) first.
Executed by draw.py when ETAPY points here.

Task 004. Section 1: the kitchen grows to the north (the old north gable comes down, one room, new gable),
a store against the garden wall reaches to the lone wall by the inner gate.
Section 2: the timber front of Igor's workshop becomes a stone wall with a courtyard door and one high window.
Section 3: a ground-floor entry house ("Přijímna", working name) against the west curtain, between the stair landing
and the tower.
Section 4a: upper floor of the library, plan only (dashed outline, pier axes, thickening footprints).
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
