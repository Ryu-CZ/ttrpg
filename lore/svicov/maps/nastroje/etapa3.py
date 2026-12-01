"""Phase 3 (key version v3, work in progress; proposal, not canon). Runs etapy_vez.py (v2) first.
Executed by draw.py when ETAPY points here.

Task 004. Section 1: the kitchen grows to the north (the old north gable comes down, one room, new gable),
a store against the garden wall reaches to the lone wall by the inner gate.
Section 2: the timber front of Igor's workshop becomes a stone wall with a courtyard door and one high window.
Section 3: a ground-floor entry house ("Přijímna", working name) against the west curtain, between the stair landing
and the tower.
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

PLAN_TITLE = "Svícov – návrh půdorysu v3: etapa 3 (1 jednotka náčrtu = 0,12 m)"
print("e3 kuchyne vnitrek m2", round(KIT3_IN.area * UNIT_M ** 2, 1), "| sklad vnitrek m2", round(SK_IN.area * UNIT_M ** 2, 1),
      "| dilna bez zdi m2", round(WS_IN.difference(WS_WALL).area * UNIT_M ** 2, 1),
      "| prijimna vnitrek m2", round(H_IN.area * UNIT_M ** 2, 1))
