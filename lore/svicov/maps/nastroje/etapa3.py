"""Phase 3 (key version v3, work in progress; proposal, not canon). Runs etapy_vez.py (v2) first.
Executed by draw.py when ETAPY points here.

Task 004. Section 1: the kitchen grows to the north (the old north gable comes down, one room, new gable),
a store against the garden wall reaches to the lone wall by the inner gate.
Section 2: the timber front of Igor's workshop becomes a stone wall with a courtyard door and one high window.
Section 3: the entry house (Rychta, formerly working name Přijímna) over the whole face between the library and the workshop: front
wall, gable and annex, stair in the wedge, cross wall with stove and chimney, the +7 level (dashed), labels.
Section 4a: upper floor of the library, plan only (dashed outline, pier axes, thickening footprints).
Section 4b: cross-section A-A of the upper floor in its own frame, section mark in the main plan.
Fix of 4b: the upper floor ends in a north gable clear of the stair turret, the turret superstructure is raised above
the new ridge, a door and a short landing join them, longitudinal sketch of the north end in its own frame.
Section 4c: the courtyard facade with the upper floor, seen from the courtyard, in its own frame.
Section 5a: north-west wing, plan only (dashed upper floor, inner support along the curtain, open arcade below,
lockable door in the back wall straight onto the wall walk, +7 m).
Section 5b: north-west wing, cross-section B-B and view from the courtyard in two frames, section mark in the main plan.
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
# centres given as u of the library system (task 004, H1e: both moved towards the kitchen, clear of the entry house),
# converted to fractions of the courtyard face
_wu0, _wu1 = ((p_[0] - O[0]) * T[0] + (p_[1] - O[1]) * T[1] for p_ in _wface.coords)
D3_T, W3_T = ((u_ - _wu0) / (_wu1 - _wu0) for u_ in (127.0, 116.5))   # courtyard door; window between kitchen and door
D3_HW = 0.45 / UNIT_M                                              # door half width (0.9 m clear)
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
# roof drainage, rough: one arrow down to the courtyard, through the pier between window and door, so that it ends
# in the courtyard north of the entry house (HR-4)
_wfall = (-WN[0], -WN[1])
_wo = _wface.interpolate((121.5 - _wu0) / (_wu1 - _wu0), normalized=True)
WS_OUTLET = _along((_wo.x, _wo.y), _wfall, 12.0)
L("e3-odtok-dilna-osa", [_along(WS_OUTLET, _wfall, -34.0), _along(WS_OUTLET, _wfall, -2.0)], sw=2.0, color=WATER)
_chevron("e3-odtok-dilna-hrot", WS_OUTLET, _wfall, 7, WATER, 1.0, closed=True)

EXTRA_TEXT = [(t_[0], t_[1], t_[2], "Igorova dílna\n(etapa 3)", *t_[4:]) if t_[0] == "e1-dilna-t" else t_ for t_ in EXTRA_TEXT]

# ---------- section 3: entry house Rychta ----------
# House over the whole face between the library and the workshop (variant V2, lower; navrh-r2.md 1 and 5). (u, v) as
# in etapy_zastavby.py. Bounded by the plane of the library's south gable (u = E_GABLE), the curtain, the tower and
# the courtyard face of the workshop; the only new outer wall is the front to the courtyard.
DU_FR1, DU_V0 = E_GABLE + WK, 58.0                                 # inner face of the front wall, its north end
_du_w0, _du_w1 = _along(_wk, WU, -60.0), _along(p1, WU, 60.0)      # courtyard face of the workshop, extended
DU_FOOT = Polygon([P(E_GABLE, -3), (-75.0, -50.0), (-29.5, -21.5), TC, _du_w1, _du_w0]  # west edge in the curtain
                  ).intersection(urect(E_GABLE, -6, 300, 250)
                  ).intersection(Polygon([_du_w0, _du_w1, _along(_du_w1, WN, -250), _along(_du_w0, WN, -250)]))
DU_FOOT = _largest(DU_FOOT.difference(MAIN.buffer(0)).difference(ellipse(TC, TR_O, TR_O)).difference(LIB_SHELL))
DU_FRONT = DU_FOOT.intersection(urect(E_GABLE, DU_V0, DU_FR1, 250))                # two parts: both sides of the
                                                                   # corner buttress, built against it
# gable of the main house (0.6 m, front to curtain); south of it the annex runs on to the workshop
DU_GV, DU_GT = 109.0, 0.6 / UNIT_M                                 # axis and thickness of the gable wall
DU_GV0, DU_GV1 = DU_GV - DU_GT / 2, DU_GV + DU_GT / 2
DU_GABLE = _largest(DU_FOOT.intersection(urect(DU_FR1 - 0.01, DU_GV0, 250, DU_GV1)))
DU_DOORS = (("dv-dum-hlavni", 70.0, 79.0, 79.0), ("dv-dum-pristavek", 148.0, 157.0, 157.0))     # v0, v1, hinge v
DU_BODY = unary_union([DU_FRONT, DU_GABLE]).difference(
    unary_union([urect(E_GABLE - 1, v0_, DU_FR1 + 0.1, v1_) for _, v0_, v1_, _h in DU_DOORS]))
for id_, v0_, v1_, vh_ in DU_DOORS:                                # both open inwards
    swing(id_, P(DU_FR1, vh_), uvv((0, -1 if vh_ == v1_ else 1)), uvv((1, 0)), v1_ - v0_)
# door in the gable to the removable footbridge, +7 (above the cut: dashed), on the axis of the timber gallery
DU_BDW = 0.9 / UNIT_M
_du_ax = LineString([_gp(-10, 0.6 + GAL_W / 2), _gp(90, 0.6 + GAL_W / 2)])
DU_BDU = _du_ax.intersection(LineString([P(E_GABLE, DU_GV), P(250, DU_GV)]))
DU_BDU = T[0] * (DU_BDU.x - O[0]) + T[1] * (DU_BDU.y - O[1])       # u of the gallery axis in the gable
L("e3-dum-dvere-lavka", [P(DU_BDU + du_, v_) for du_, v_ in (                  # sticks out of both faces: legible
    (-DU_BDW / 2, DU_GV0 - 2), (DU_BDW / 2, DU_GV0 - 2), (DU_BDW / 2, DU_GV1 + 2), (-DU_BDW / 2, DU_GV1 + 2))],
  sw=2.0, style="dashed", closed=True)
# two-flight stair in the wedge, instead of the timber stair of phase 1 (v3 only). (s, v) of that stair (_sp):
# s = 0 at the bend of the curtain, growing towards the library gable. Solid: first flight; dashed: above the cut.
NEW_BODIES = [b_ for b_ in NEW_BODIES if b_[0] != "etapa1-schody"]
EXTRA_LINES = [l_ for l_ in EXTRA_LINES if not l_[0].startswith("e1-schod")]
EXTRA_TEXT = [t_ for t_ in EXTRA_TEXT if t_[0] != "e1-schody-t"]
DU_SW = 1.0 / UNIT_M                                               # flight width
DU_S0, DU_S1, DU_S2, DU_S3 = 8.0, 40.0, 49.0, 12.0                 # foot, landing from - to, head of the 2nd flight
DU_SVA, DU_SVB, DU_SVC = SV0, SV0 + DU_SW, SV0 + 2 * DU_SW         # 0.6 | 8.93 | 17.3
def _du_sq(s0_, s1_, v0_, v1_): return [_sp(s0_, v0_), _sp(s1_, v0_), _sp(s1_, v1_), _sp(s0_, v1_)]
DU_FL1 = Polygon(_du_sq(DU_S0, DU_S1, DU_SVA, DU_SVB))             # +-0 -> +3.8
DU_LAND = Polygon(_du_sq(DU_S1, DU_S2, DU_SVA, DU_SVC))            # landing +3.8
DU_FL2 = Polygon(_du_sq(DU_S1, DU_S3, DU_SVB, DU_SVC))             # +3.8 -> +7.0
for nm_, s0_, s1_, v0_, v1_, n_, st_ in (("1", DU_S0, DU_S1, DU_SVA, DU_SVB, 16, "solid"),
                                         ("2", DU_S1, DU_S3, DU_SVB, DU_SVC, 14, "dashed")):
    L(f"e3-dum-rameno{nm_}", _du_sq(s0_, s1_, v0_, v1_), sw=1.5, style=st_, closed=True)
    for k_ in range(1, n_):
        s_ = s0_ + (s1_ - s0_) * k_ / n_
        L(f"e3-dum-rameno{nm_}-stupen-{k_}", [_sp(s_, v0_), _sp(s_, v1_)], sw=0.8, style=st_)
    # arrow upwards, along the middle of the flight
    dir_ = (_sd[0], _sd[1]) if s1_ > s0_ else (-_sd[0], -_sd[1])
    a0_, a1_ = _sp(s0_ + (3 if s1_ > s0_ else -3), (v0_ + v1_) / 2), _sp(s1_ - (3 if s1_ > s0_ else -3), (v0_ + v1_) / 2)
    L(f"e3-dum-rameno{nm_}-sipka", [a0_, a1_], sw=1.0)
    _chevron(f"e3-dum-rameno{nm_}-sipka-hrot", a1_, dir_, 5, INK, 1.0)
L("e3-dum-podesta", _du_sq(DU_S1, DU_S2, DU_SVA, DU_SVC), sw=1.5, style="dashed", closed=True)
# tiled stove (phase 3 only, to be removed later): cross wall hall / parlour (ground floor), chimney on the hall side
# against the curtain (own footing, not bonded), stove in the parlour right behind the wall, fed from the hall
DU_PV, DU_PT = 86.0, 0.5 / UNIT_M                                  # axis and thickness of the cross wall
DU_PV0, DU_PV1 = DU_PV - DU_PT / 2, DU_PV + DU_PT / 2
def _du_face_u(v0_, v1_):
    """u of the curtain face, the nearest one over v0..v1: nothing placed against it cuts into the curtain"""
    return min(LineString([P(DU_FR1, v_), P(250, v_)]).intersection(DU_FOOT).length for v_ in
               (v0_ + (v1_ - v0_) * k_ / 8 for k_ in range(9))) + DU_FR1
DU_CHV0, DU_CHV1 = 79.5, 79.5 + 0.75 / UNIT_M                      # 0.75 m along the curtain, 0.6 m from it
_du_cu = _du_face_u(DU_CHV0, DU_CHV1)
DU_CHIM = urect(_du_cu - 0.6 / UNIT_M, DU_CHV0, _du_cu, DU_CHV1)
DU_STW = 1.1 / UNIT_M                                              # stove 1.1 x 1.1 m
_du_su = _du_face_u(DU_PV1, DU_PV1 + DU_STW)
DU_STOVE = urect(_du_su - DU_STW, DU_PV1, _du_su, DU_PV1 + DU_STW)
DU_FDW = 0.4 / UNIT_M                                              # feeding hole (assumed 0.4 m), tight beside the
_du_fd1 = _du_cu - 0.6 / UNIT_M                                    # chimney face, so the smoke goes into the flue
DU_FEED = urect(_du_fd1 - DU_FDW, DU_PV0 - 0.1, _du_fd1, DU_PV1 + 0.1)
DU_CROSS = DU_FOOT.intersection(urect(DU_FR1 - 0.01, DU_PV0, 250, DU_PV1)).difference(unary_union([DU_CHIM, DU_FEED]))
DU_BODY = unary_union([DU_BODY, DU_CROSS])
def _du_chimney(id_, c_):
    """chimney mark: outline with the flue; c_ = four corners"""
    mx_, my_ = sum(q_[0] for q_ in c_) / 4, sum(q_[1] for q_ in c_) / 4
    L(id_, c_, sw=1.5, closed=True, fill="#ffffff")
    L(id_ + "-pruduch", [(mx_ + (x_ - mx_) * 0.5, my_ + (y_ - my_) * 0.5) for x_, y_ in c_], sw=1.0, closed=True,
      fill=INK)
_du_chimney("e3-dum-komin", list(DU_CHIM.exterior.coords)[:4])
L("e3-dum-kamna", list(DU_STOVE.exterior.coords), sw=1.5, closed=True)
L("e3-dum-kamna-vnitrek", list(DU_STOVE.buffer(-1.5, join_style=2).exterior.coords), sw=0.8, closed=True)
_du_finish = FINISH_PLAN
def FINISH_PLAN():
    """legend row of the chimney mark, before the line rows of etapa0.py"""
    x_, y_ = LEGEND_ANCHOR[0], LEGEND_ANCHOR[1] + 51 + 12 * len(EXTRA_LEGEND)
    EXTRA_LEGEND.append(None); _du_finish(); EXTRA_LEGEND.pop()
    _du_chimney("leg-komin", [(x_ + 6, y_), (x_ + 16, y_), (x_ + 16, y_ + 7), (x_ + 6, y_ + 7)])
    EXTRA_TEXT.append(("leg-komin-t", x_ + 28, y_ - 1, "komín (etapa 3)", 7, INK))

# level +7.0, above the cut (dashed): the timber gallery of phase 1 becomes an inner corridor along the curtain from the
# stair head to the gable, then a removable footbridge to the tower door; a balcony over the 1st flight to the privy
NEW_BODIES = [b_ for b_ in NEW_BODIES if b_[0] != "etapa1-ochoz-vez"]
DU_CW, DU_CW0 = 1.2 / UNIT_M, 0.75                                 # width; offset from the face lines (clear of face)
DU_CHEAD = DU_S3 - DU_SW                                           # 1.0 m of floor at the stair head
_du_cc = DU_CW0 + DU_CW / 2                                        # axis offset
def _du_gs(v_, w_):
    """s along the gallery line (_gp) of the point with offset w_ and plan coordinate v_"""
    a_, b_ = _uvp(_gp(0.0, w_)), _uvp(_gp(100.0, w_))
    return 100.0 * (v_ - a_[1]) / (b_[1] - a_[1])
def _uvp(q_): return (T[0] * (q_[0] - O[0]) + T[1] * (q_[1] - O[1]), N[0] * (q_[0] - O[0]) + N[1] * (q_[1] - O[1]))
DU_JOG, DU_JOGL = 0.6 / UNIT_M, 1.5 / UNIT_M                       # round the chimney: 0.6 m into the house, 1.5 m long
_du_jv = (DU_CHV0 + DU_CHV1) / 2
_du_j0, _du_j1 = _du_gs(_du_jv - DU_JOGL / 2, _du_cc + DU_JOG), _du_gs(_du_jv + DU_JOGL / 2, _du_cc + DU_JOG)
DU_CAXIS = LineString([
    _sp(DU_S3, _du_cc), _cross(_sp(0.0, _du_cc), _sd, _gp(0.0, _du_cc), _gd),           # along the north segment, bend
    _gp(_du_j0 - DU_JOG, _du_cc), _gp(_du_j0, _du_cc + DU_JOG), _gp(_du_j1, _du_cc + DU_JOG),
    _gp(_du_j1 + DU_JOG, _du_cc), _gp(_du_gs(DU_GV1, _du_cc), _du_cc)])
DU_CORR = _largest(unary_union([
    DU_CAXIS.buffer(DU_CW / 2, cap_style=2, join_style=2),
    Polygon(_du_sq(DU_CHEAD, DU_S3, DU_CW0, DU_SVC))]).intersection(urect(E_GABLE, -6, 250, DU_GV0)))
DU_BALC = Polygon(_du_sq(DU_S3, 36.0, DU_SVA, DU_SVA + DU_SW))     # balcony +7.0 to the privy
_du_ba = P(DU_BDU, DU_GV1)                                         # footbridge: from the gable door to the tower door
_du_bd = _unit(_du_ba, PD)
DU_BAXIS = LineString([_du_ba, PD])
DU_BRIDGE = _largest(LineString([_along(_du_ba, _du_bd, -DU_CW), _along(PD, _du_bd, DU_CW)])
                     .buffer(DU_CW / 2, cap_style=2).intersection(urect(E_GABLE, DU_GV1, 250, 200))
                     .difference(ellipse(TC, TR_O, TR_O)))
for id_, g_ in (("e3-dum-chodba", DU_CORR), ("e3-dum-pavlac", DU_BALC), ("e3-dum-lavka", DU_BRIDGE)):
    L(id_, list(g_.exterior.coords), sw=2.5, style="dashed", closed=True)
# labels of the house (public map: nothing for the DM only)
EXTRA_LEGEND = [(i_, s_, "etapa 1: dřevo (prevét, rumpál)") if i_ == "drevo" else (i_, s_, t_)
                for i_, s_, t_ in EXTRA_LEGEND]
EXTRA_TEXT = [t_ for t_ in EXTRA_TEXT if t_[0] != "e0-vstup-t"]       # "from the timber gallery": no longer true
EXTRA_TEXT = [(t_[0], -113.2 if HILL else -116.4, -97.1, "prevét\n(etapa 1)", *t_[4:]) if t_[0] == "e1-prevet-t" else t_ for t_ in EXTRA_TEXT]
EXTRA_TEXT += [
    ("e3-prijimna-t", -53.1, -70.4, "Rychta\n(etapa 3)", 4.5, INK),       # in the main house (HR-4)
    ("e3-pristavek-t", 8.7, -48.0, "přístavek,\nsklad", 4, INK),
    ("e3-sin-t", -40.7, -76.5, "síň", 4, INK),
    ("e3-jizba-t", -19.2, -63.7, "jizba", 4, INK),
    ("e3-kamna-t", -27.7, -49.9, "kamna", 3.5, INK),
    ("e3-lavka-t", -9.8, -34.4, "lávka do\nvěže +7", 3.5, INK),
    ("e3-dvere-sal-t", -83.7, -111.7, "dveře do\nsálu +3,8", 3, INK),
]
# summit: the marker stays where "vrchol ▲" drew it in Excalidraw (width of "vrchol " from measured labels), the word
# moves up-left beside it into the free courtyard, clear of the new front wall and with no line between (HR-4). The trailing space widens the text box.
VRCHOL = (34.3, -78, "▲ ")
EXTRA_TEXT.append(("e3-vrchol-t", 3.2, -88.5, "vrchol", 9, "#9c6644"))
L("e3-lavka-odkaz", [(-8.0, -24.8), (DU_BAXIS.interpolate(0.5, normalized=True).x, DU_BAXIS.interpolate(0.5, normalized=True).y)],
  sw=0.8)
L("e3-dvere-sal-odkaz", [(-69.8, -112.3), P(E_GABLE, 26.5)], sw=0.8)   # former gable window, axis v = 26.5

NEW_BODIES += [("etapa3-prijimna", DU_BODY, 'cross')]
FOOTPRINT = FOOTPRINT.union(DU_FOOT)
EXTRA_LEGEND = [(i_, s_, "etapa 3: nové zdivo (prodloužení kuchyně, sklad, dílna, Rychta)") if i_ == "etapa3"
                else (i_, s_, t_) for i_, s_, t_ in EXTRA_LEGEND]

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
# north (fix of 4b): own gable 0.3 m south of the eaves of the turret superstructure; no roof overhang over the gable
LF_U0 = math.ceil((CXT + EW_ + 0.3 / UNIT_M) * 10) / 10
LF_U1 = E_GABLE - LF_SET_S
LF_GT = 0.6 / UNIT_M                                               # thickness of the north gable (as the upper walls)
LF_DV, LF_DW = TUR_C[1], 0.9 / UNIT_M                              # door in the gable: on the turret axis, width
LF_DH = 2.05                        # door height in metres (R1-1b-1: wing door +7.0, gable door +8.6, both 2.05)
LF_POLY = UV([(LF_U0, lf_west(LF_U0)), (LF_U1, lf_west(LF_U1)), (LF_U1, LF_V_Y), (LF_U0, LF_V_Y)])
LF_LINE = LF_POLY.exterior
assert LF_POLY.distance(uoct(TUR_C, TUR_R)) > 0
# pier axes: courtyard over the buttresses; west only in solid masonry between the curtain windows
LF_AX_Y = BAYS[1:-1]
LF_AX_W = [33.1] + BAYS[2:-1]                                      # u=34 is too close to the reveal of window 2
_rev_w = unary_union([win_out(c_) for c_ in WIN_U]).intersection(MAIN)
_rev_y = unary_union([win_yard(c_) for c_ in CENT])
assert all(LineString([P(u_, -25), P(u_, 8)]).distance(_rev_w) >= 0.3 / UNIT_M for u_ in LF_AX_W)
assert all(LineString([P(u_, 50), P(u_, 77)]).distance(_rev_y) >= 0.3 / UNIT_M for u_ in LF_AX_Y)
assert min(LF_AX_Y + LF_AX_W) - (LF_U0 + LF_GT) >= 0.3 / UNIT_M    # no pier axis within 0.3 m of the north gable
# thickening, working size: courtyard 0.9 m wide x 0.6 m in front of the buttress;
# west 0.6 m along the wall x 0.9 m inwards from the inner face (the solid field at the first axis is narrow)
LF_PAD_Y = [urect(u_ - 3.75, 70, u_ + 3.75, 70 + 0.6 / UNIT_M) for u_ in LF_AX_Y]
LF_PAD_W = [urect(u_ - 2.5, _curtain_v(u_)[1] - 3, u_ + 2.5, _curtain_v(u_)[1] + 0.9 / UNIT_M).difference(MAIN)
            for u_ in LF_AX_W]
NEW_BODIES += [("etapa3-priloz-dvur", unary_union(LF_PAD_Y), 'cross'),
               ("etapa3-priloz-zapad", unary_union(LF_PAD_W), 'cross')]
FOOTPRINT = FOOTPRINT.union(unary_union(LF_PAD_Y + LF_PAD_W))
EXTRA_LEGEND = [(i_, s_, "etapa 3: nové zdivo (prodloužení kuchyně, sklad, dílna, Rychta, zesílení knihovny)")
                if i_ == "etapa3" else (i_, s_, t_) for i_, s_, t_ in EXTRA_LEGEND]
# the same outline and axes in the main plan and in the inset with the hall
for _pre, _cv in (("e3", lambda q_: q_), ("v-e3", lambda q_: (lambda a_: I(*a_))(_uv(q_)))):
    for j_, part_ in enumerate(getattr(LF_LINE, 'geoms', [LF_LINE])):
        L(f"{_pre}-patro-obrys-{j_}", [_cv(c_) for c_ in part_.coords], sw=3.0, style="dashed")
    # north gable with the door (both above the cut: dashed) and the landing from the turret superstructure
    _d0, _d1 = LF_DV - LF_DW / 2, LF_DV + LF_DW / 2
    for _nm, _v0, _v1 in (("z", lf_west(LF_U0 + LF_GT), _d0), ("d", _d1, LF_V_Y)):
        L(f"{_pre}-patro-stit-{_nm}", [_cv(P(*q_)) for q_ in ((LF_U0, _v0), (LF_U0 + LF_GT, _v0), (LF_U0 + LF_GT, _v1),
                                                           (LF_U0, _v1))], sw=1.0, style="dashed", closed=True)
    L(f"{_pre}-patro-podesta", [_cv(P(*q_)) for q_ in ((CXT + SW_, _d0), (LF_U0, _d0), (LF_U0, _d1), (CXT + SW_, _d1))],
      sw=0.8, style="dashed", closed=True)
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
    ("v-e3-stit-t", *I(38, 8.5), "severní štít patra,\ndveře z věžičky", 3.5, INK),
]
# review 1, R1-7: that label stands in the hall, clear of the masonry; a leader up the aisle points to the gable
L("v-e3-stit-odkaz", [I(36, 26.5), I(LF_U0 + LF_GT, 26.5)], sw=0.6)
# the library label stood where the fourth courtyard axis now ends: moved to the south-east
EXTRA_TEXT = [(t_[0], 2.0, -126.0, *t_[3:]) if t_[0] == "e2-knihovna-t" else t_ for t_ in EXTRA_TEXT]
# review 1, R1-8: the turret label points to the view that shows its present form, the older inset is dated
_R18 = {"e2-vez-t": "schodišťová věžička\nviz pohled z nádvoří\nSZ křídlo, etapa 3",
        "v-titul": "Knihovna, stav etapy 2: sál v patře a pohled zvenčí"}
assert set(_R18) <= {t_[0] for t_ in EXTRA_TEXT}
EXTRA_TEXT = [(t_[0], t_[1], t_[2], _R18.get(t_[0], t_[3]), *t_[4:]) for t_ in EXTRA_TEXT]

# review 1, R1-6a: the strip of the hall that the set-back upper floor leaves open north of its gable (u 0 .. LF_U0,
# the same width as the upper floor) gets its own lower lean-to roof; plan only: outline of the strip without the
# turret shaft. Heights and fall are drawn by R1-6b. Proposal, not canon.
R16_POLY = UV([(0.0, lf_west(0.0)), (LF_U0, lf_west(LF_U0)), (LF_U0, LF_V_Y), (0.0, LF_V_Y)]
              ).difference(uoct(TUR_C, TUR_R))
for _pre, _cv in (("e3", lambda q_: q_), ("v-e3", lambda q_: (lambda a_: I(*a_))(_uv(q_)))):
    for j_, part_ in enumerate(getattr(R16_POLY, 'geoms', [R16_POLY])):
        L(f"{_pre}-pult-obrys-{j_}", [_cv(c_) for c_ in part_.exterior.coords], sw=1.5, style="dotted", closed=True)
_r16_finish = FINISH_PLAN
def FINISH_PLAN():
    """legend row of the lean-to outline, before the rows of the earlier sections"""
    x_, y_ = LEGEND_ANCHOR[0], LEGEND_ANCHOR[1] + 51 + 12 * len(EXTRA_LEGEND)
    EXTRA_LEGEND.append(None); _r16_finish(); EXTRA_LEGEND.pop()
    L("leg-pult", [(x_, y_ + 3.5), (x_ + 22, y_ + 3.5)], sw=1.5, style="dotted")
    EXTRA_TEXT.append(("leg-pult-t", x_ + 28, y_ - 1, "nižší pult nad sálem za štítem (etapa 3), obrys", 7, INK))
print("R1-6a: pruh u 0..", LF_U0, "| plocha m2", round(R16_POLY.area * UNIT_M ** 2, 2), "| casti",
      len(getattr(R16_POLY, 'geoms', [R16_POLY])))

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
_ra_wall, _ra_toe = (curtain_section(Rv, lambda v: P(LS_U, v), _co, _ci, H_FOOT, H_WALL, 4.5)
                     if CURTAIN_VIEWS else (Rr(_co, H_FOOT, _ci, H_WALL), _co))
if CURTAIN_PROFILE == "prikos":
    # A–A cuts a pier; the inset shows the crown between piers at 3× the section scale.
    _dx, _dy = LSX0 + 25, LSY0 + 172
    _dz = 3 * M1
    _shelf = (_uw - _co) * UNIT_M
    _rise = curtain_cover(_co, _uw, H_WALL)[2][1] - H_WALL

    def _detail(name, pts, **style):
        L("r-kryti-" + name, [(_dx + x * _dz, _dy - h * _dz) for x, h in pts], **style)

    _detail("koruna", [(0, -0.25), (0, 0), (1.1, 0)], sw=1.1)
    _detail("nadezdeni", [(_shelf, 0), (_shelf, 1.0), (1.1, 1.0)], sw=1.1)
    _detail("trojuhelnik", [(0, 0), (_shelf, 0), (_shelf, _rise)],
            sw=1.1, closed=True, color="#000000", fill=COVER_FILL)
    _detail("kota-s", [(0, -0.29), (0, -0.17), (0, -0.23),
                       (_shelf, -0.23), (_shelf, -0.17), (_shelf, -0.29)], sw=0.6)
    _detail("kota-v", [(-0.15, 0), (-0.25, 0), (-0.2, 0),
                       (-0.2, _rise), (-0.25, _rise), (-0.15, _rise)], sw=0.6)
    EXTRA_TEXT += [
        ("r-kryti-titul", LSX0 + 9, LSY0 + 134, "Detail: krytí koruny", 3.6, INK),
        ("r-kryti-popis", LSX0 + 9, LSY0 + 139, "Mezi pilíři · zvětšeno 3× · sklon 60°", 3.2, INK),
        ("r-kryti-kota-s-t", _dx - 1, _dy + 8.5, "0,42 m", 3.2, INK),
        ("r-kryti-kota-v-t", _dx - 18, _dy - _rise * _dz / 2 - 2, "0,72 m", 3.2, INK),
        ("r-kryti-nadezdeni-t", _dx + _dz * 0.53, _dy - _dz * 0.82, "nadezdění", 3.2, INK),
        ("r-kryti-koruna-t", _dx + _dz * 0.57, _dy + 2, "koruna", 3.2, INK),
    ]
    _cx, _cy = Rv((_co + _uw) / 2, H_WALL + 0.36)          # ring around the coping itself
    _cr = 11
    _ox, _oy = Rv(_co, H_WALL - 0.12)
    L("r-kryti-krouzek", circle((_cx, _cy), _cr, 32).exterior.coords, sw=0.75, closed=True)
    L("r-kryti-odkaz", [(_cx - _cr * 0.8, _cy + _cr * 0.6), (_ox - 14, _oy + 2.5),
                       (LSX0 + 13, _oy + 2.5), (LSX0 + 13, LSY0 + 132)], sw=0.6)
NEW_BODIES += [
    ("rez4b-hradba", _ra_wall, 'empty'),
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
# turret superstructure, raised (fix of 4b): top of its roof at least 1.0 m above the highest point of the new ridge
def lf_ridge(u_): return LS_TIE1 + (_uy - lf_west(u_)) / 2 * UNIT_M * _tan
assert (H_SUP0, H_SUP1) == (8.0, 13.2) and abs(H_TOP - 1.4 - 15.8) < 1e-9 and abs(EW_ - (TW + 6.0)) < 1e-9
LS_RMAX = max(lf_ridge(LF_U0), lf_ridge(LF_U1))
VT_TOP = math.ceil((LS_RMAX + 1.0) * 10) / 10
VT_UP = VT_TOP - (H_TOP - 1.4)                                     # the walls grow, the roof keeps its shape
VT_EAVE = H_SUP1 + VT_UP
VT_KINK = VT_EAVE + (H_KINK - H_SUP1)
def vt_roof(c_): return [(c_ - EW_, VT_EAVE), (c_ - KW_, VT_KINK), (c_, VT_TOP), (c_ + KW_, VT_KINK), (c_ + EW_, VT_EAVE)]
# visible beyond the cut above the roof; width across assumed equal to the one along the wall, axis v of the turret
_vt = Polygon([(LF_DV - SW_, H_SUP0 + 0.3), (LF_DV + SW_, H_SUP0 + 0.3), (LF_DV + SW_, VT_EAVE)] + vt_roof(LF_DV)[::-1]
              + [(LF_DV - SW_, VT_EAVE)])
_under = Polygon([(_uw - _m(LS_OV), H_FOOT), (_uw - _m(LS_OV), LS_EAVE), (LS_VM, LS_RIDGE), (_uy + _m(LS_OV), LS_EAVE),
                  (_uy + _m(LS_OV), H_FOOT)])
_vis = _vt.difference(_under)
for _j, _g in enumerate(getattr(_vis, 'geoms', [_vis])):
    _RL(f"r-vez-{_j}", list(_g.exterior.coords), sw=1.0, style="dashed", closed=True)
_RL("r-vez-makovice-tyc", [(LF_DV, VT_TOP), (LF_DV, VT_TOP + 1.0)], sw=1.5)
L("r-vez-makovice", list(circle(Rv(LF_DV, VT_TOP + 0.55), 0.3 * M1, 16).exterior.coords), sw=1.0, closed=True, fill="#ffffff")
# floor, ground and foundations
_RL("r-podlaha-prizemi", [(_ci + _m(0.9), 0.0), (53, 0.0)])
LS_GW = GE(LS_U) if HILL else H_FOOT                               # terrain at the outer face of the curtain
if CURTAIN_VIEWS:
    _ra_line = curtain_ground_line(lambda v: P(LS_U, v), _ra_toe - 6.5, _ra_toe)
    LS_GW = _ra_line[-1][1]
    _RL("r-teren-zapad", _ra_line, sw=1.5)
    curtain_dimensions("r", Rv, _co, _ci, _ra_toe, 4.5, -3.25,
                       z_toe=curtain_height(P(LS_U, _ra_toe)))
else:
    _RL("r-teren-zapad", [(_co - 20, LS_GW), (_co, LS_GW)])
_RL("r-teren-dvur", [(70 + _m(0.6), 0.0), (94, 0.0)])
for _i in range(5):
    for _nm, _v, _h in (("z", _co - 17 + 4 * _i, LS_GW), ("d", 79 + 3.5 * _i, 0.0)):
        if not (CURTAIN_VIEWS and _nm == "z"):
            _RL(f"r-teren-{_nm}-s{_i}", [(_v, _h), (_v - 3, _h - 0.4)], sw=0.8)
_RL("r-zaklad-zapad", [(_co - (0 if CURTAIN_VIEWS else 2), H_FOOT - 0.25), (_ci + _m(0.9) + 2, H_FOOT - 0.25)], sw=1.0, style="dashed")
_RL("r-zaklad-dvur", [(51, LS_FOUND - 0.25), (70 + _m(0.6) + 2, LS_FOUND - 0.25)], sw=1.0, style="dashed")
# height marks
def _kc(x_): return f"{x_:+.1f}".replace('.', ',').replace('-', '−')
for _i, (_h, _t) in enumerate(((0.0, "±0 nádvoří"), (LS_FL1, f"{_kc(LS_FL1)} podlaha sálu"),
                               (H_WALL, f"{_kc(H_WALL)} koruna hradby"), (H_APEX, f"{_kc(H_APEX)} hrot oken sálu"),
                               (LS_FL2, f"{_kc(LS_FL2)} podlaha patra"), (LS_TIE0, f"{_kc(LS_TIE0)} koruna horní zdi"),
                               (LS_RIDGE, f"{_kc(LS_RIDGE)} hřeben"),
                               (VT_TOP, f"{_kc(VT_TOP)} vrchol věžičky (za řezem)"))):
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
        ("pata-z", -90, 15.3,
         "pata pilíře se šikmými ústupky (do 0,10 m)\nna koruně +7,0: rozšíření 0,42 m"
         if CURTAIN_PROFILE == "prikos" else "stupňovaná pata pilíře na koruně\nhradby +7,0: rozšíření 0,42 m",
         [(-30, 14.2), (_co + 0.8, 7.45)]),
        ("koruna", 7, 7.75, "koruna rozšířená dovnitř\no 0,22 m", [(45, 7.45), (_vmid + 0.3, 8.07)]),
        ("tram", 8, 10.7, "nové patro,\nsvětlá výška 3,0 m\nstropní trám 8,2–8,5", None),
        ("sal", 13, 6.0, "sál (etapa 2)\nokna za řezem čárkovaně", None),
        ("prizemi", 18, 1.4, "přízemí, klenutý pas\n(tvar předpoklad)", None),
        ("priloz-z", 8, -1.4, "← zesílení 0,9 m (etapa 3)", None),
        ("hradba", -53 if CURTAIN_VIEWS else -33, 1.65 if CURTAIN_VIEWS else 2.5, "hradba", None),
        ("nadvori", 80, 1.1, "nádvoří", None),
        ("teren", _co - 37, LS_GW - 0.55, f"terén u líce {_kc(LS_GW)}", None)):
    EXTRA_TEXT.append((f"r-t-{_id}", *Rv(_v, _h), _t, 3.2, INK))
    if _lead: _RL(f"r-odkaz-{_id}", _lead, sw=0.6)
EXTRA_TEXT += [
    ("r-titul", LSX0 + 6, LSY0 + 4, "Knihovna, etapa 3: příčný řez", 6, INK),
    ("r-podtitul", LSX0 + 6, LSY0 + 15,
     "řez A–A v ose 4. pilíře (12,13 m od severozápadního rohu), pohled k severu: vlevo hradba, vpravo nádvoří", 3.6, INK),
    ("r-pozn", LSX0 + 6, RY0 + 37,
     "Předpoklady (bez statického výpočtu): horní zeď 0,6 m, světlá výška patra 3,0 m, sklon 50°, přesah 0,4 m;\n"
     "pilíře vyložené 0,5 m (dvůr) a 0,40–0,25 m (hradba). Tvar klenby, výška opěráku, líc gotického nadezdění,\n"
     "dvorní okna a hloubka založení zatím nejsou určené. Odvodnění není zakreslené.", 3.2, INK),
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
EXTRA_TEXT = [(t_[0], 4.0, -132.0, *t_[3:]) if t_[0] == "e2-knihovna-t" else t_ for t_ in EXTRA_TEXT]
assert abs(lf_west(LS_U) - _uw) < 1e-9                              # the fitted west face is unchanged
print("rez A-A u", round(LS_U, 2), "| hradba v", round(_co, 2), round(_ci, 2), "| horni lice v", round(_uw, 2), round(_uy, 2),
      "| koruna", round(LS_TIE0, 2), "okap", round(LS_EAVE, 2), "hreben", round(LS_RIDGE, 2), "| teren", round(LS_GW, 2))

# ---------- fix of 4b: longitudinal sketch of the north end, seen from outside (north left, as the v2 elevation) ----------
NSX0, NSY0, NSX1, NSY1 = FX0, LSY1 + 14, FX1, LSY1 + 289
NK = 2.0                                                           # twice the scale of the section
NX0, NH0 = FX0 + 150.0, 6.0                                        # x of u = 0; lowest drawn height
def Nv(u_, h_): return (NX0 + u_ * NK, NSY1 - 38 - (h_ - NH0) * M1 * NK)
FOOTPRINT = FOOTPRINT.union(rect(NSX0, NSY0, NSX1, NSY1))
L("s-ramec", [(NSX0, NSY0), (NSX1, NSY0), (NSX1, NSY1), (NSX0, NSY1)], sw=1.0, closed=True)
def _NL(id_, pts_, **kw_): L(id_, [Nv(*p_) for p_ in pts_], **kw_)
def _nbox(id_, u0_, h0_, u1_, h1_, sw=1.5, **kw_):
    _NL(id_, [(u0_, h0_), (u1_, h0_), (u1_, h1_), (u0_, h1_)], sw=sw, closed=True, **kw_)
NU0, NU1 = -30.0, 62.0                                             # drawn stretch of u
_NL("s-hradba", [(NU0, H_WALL), (NU1, H_WALL)], sw=2.0)
_nbox("s-nadezdeni", TUR_C[0], H_WALL, NU1, H_EAVE, fill="#ffffff")
_nbox("s-drik", -TW, NH0, TW, H_SUP0, sw=2.0, fill="#ffffff")
for _j, _u in enumerate([u_ for u_ in LF_AX_W if u_ + 2.5 <= NU1]):    # west piers: foot on the +7 crown
    _NL(f"s-pilir-{_j}", [(_u - 2.5, H_WALL), (_u - 2.5, 11.1), (_u, 11.3), (_u + 2.5, 11.1), (_u + 2.5, H_WALL)],
        sw=1.0, closed=True, fill="#ffffff")
if CURTAIN_PROFILE == "prikos":
    # Use the same lancets as F, cropped to the visible area above the crown.
    _window_clip = Polygon([Nv(u, h) for u, h in [(0, H_WALL), (NU1, H_WALL), (NU1, H_EAVE), (0, H_EAVE)]])
    _s_wins = [Polygon([Nv(x - EX0, (EY0 - y) / M1) for x, y in lancet(u).exterior.coords])
               .intersection(_window_clip) for u in WIN_U if 0 < u < NU1]
    _cover_h = library_cover_band("s", Nv, 0, NU1, unary_union(_s_wins),
                                  [(0, TW), *[(u - 2.5, u + 2.5) for u in LF_AX_W]])
    for _j, _win in enumerate(_s_wins):
        L(f"s-okno-horni-{_j}", _win.exterior.coords, sw=0.75, closed=True, fill="#ffffff")
    _cover_u = (WIN_U[0] + LF_AX_W[0]) / 2
    _NL("s-kryti-odkaz", [(_cover_u, 6.65), (_cover_u, _cover_h)], sw=0.6)
    EXTRA_TEXT.append(("s-kryti-popis", *Nv(_cover_u - 10, 6.6), "krytí 60° na koruně", 3.2, INK))
_nbox("s-tram", CXT - SW_ - 1, H_SUP0, CXT + SW_ + 1, H_SUP0 + 0.3, fill="#ffffff")
for _nm, _sg in (("l", -1), ("p", 1)):
    _NL(f"s-kosnik-{_nm}", [(_sg * TW, H_SUP0 - 0.9), (CXT + _sg * (SW_ - 0.5), H_SUP0)], sw=1.0)
_nbox("s-nadstavba", CXT - SW_, H_SUP0 + 0.3, CXT + SW_, VT_EAVE, sw=2.0, fill="#ffffff")
_NL("s-vez-strecha", vt_roof(CXT), sw=2.0, closed=True, fill="#ffffff")
_NL("s-vez-makovice-tyc", [(CXT, VT_TOP), (CXT, VT_TOP + 1.0)], sw=1.5)
L("s-vez-makovice", list(circle(Nv(CXT, VT_TOP + 0.55), 0.3 * M1 * NK, 16).exterior.coords), sw=1.0, closed=True,
  fill="#ffffff")
# upper floor: wall, roof (ridge rising slightly to the south), gable 0.6 m with the door (hidden: dashed)
_NL("s-horni-zed", [(NU1, H_EAVE), (LF_U0, H_EAVE), (LF_U0, LS_EAVE), (NU1, LS_EAVE)], sw=2.0)
_NL("s-strecha", [(LF_U0, LS_EAVE), (LF_U0, lf_ridge(LF_U0)), (NU1, lf_ridge(NU1)), (NU1, LS_EAVE)], sw=2.0,
    closed=True, fill="#ffffff")
_NL("s-stit-lic", [(LF_U0 + LF_GT, H_EAVE), (LF_U0 + LF_GT, lf_ridge(LF_U0 + LF_GT))], sw=0.8, style="dashed")
_nbox("s-dvere", LF_U0, H_EAVE, LF_U0 + LF_GT, H_EAVE + LF_DH, sw=1.0, style="dashed")
_nbox("s-podesta", CXT + SW_, H_SUP0 + 0.3, LF_U0, H_SUP0 + 0.45, sw=1.0, fill="#ffffff")
_NL("s-odstup", [(CXT + EW_, VT_EAVE), (LF_U0, VT_EAVE)], sw=0.8)
_NL("s-uroven-podlahy", [(NU0, H_EAVE), (LF_U0, H_EAVE)], sw=0.6, style="dashed")
# height marks and labels
for _id, _h, _ty, _t, _to in (("drik", H_SUP0, 7.35, f"{_kc(H_SUP0)} dřík věžičky", -TW),
                              ("ochoz", H_SUP0 + 0.3, 8.25, f"{_kc(H_SUP0 + 0.3)} podlaha nadstavby", CXT - SW_),
                              ("podlaha", H_EAVE, 9.15, f"{_kc(H_EAVE)} podlaha patra", NU0),
                              ("vrchol", VT_TOP, VT_TOP, f"{_kc(VT_TOP)} nový vrchol věžičky", CXT)):
    _x = Nv(NU0, 0)[0] - 4
    L(f"s-kota-{_id}", [(_x, Nv(0, _ty)[1]), (_x + 4, Nv(0, _ty)[1]), Nv(_to, _h)], sw=0.6)
    EXTRA_TEXT.append((f"s-kota-t-{_id}", _x - len(_t) * 3.2 * 0.55 - 3, Nv(0, _ty)[1] - 2.0, _t, 3.2, INK))
for _id, _ty, _t, _to in (
        ("hreben", 16.9, f"hřeben {_kc(lf_ridge(LF_U0))} u štítu,\nnejvýš {_kc(LS_RMAX)} u jižního konce",
         (45.0, lf_ridge(45.0))),
        ("odstup", 14.7, f"okap nadstavby → štít {(LF_U0 - CXT - EW_) * UNIT_M:.2f} m\n"
         f"těleso → štít {(LF_U0 - CXT - SW_) * UNIT_M:.2f} m".replace('.', ','), ((CXT + EW_ + LF_U0) / 2, VT_EAVE)),
        ("stit", 13.2, "severní štít patra, zeď 0,6 m",
         (LF_U0, 12.6)),
        ("okap", 11.7, f"okap {_kc(LS_EAVE)}", (NU1, LS_EAVE)),
        ("dvere", 10.2, f"dveře do patra {_kc(H_EAVE)}:\n0,9 × 2,05 m ve štítu, do +10,65", (LF_U0 + LF_GT, 9.7)),
        ("podesta", 7.5, "podesta ve výšce +8,45,\nu obou dveří stupeň 0,15 m", ((CXT + SW_ + LF_U0) / 2, H_SUP0 + 0.3))):
    _x = Nv(NU1, 0)[0] + 12
    L(f"s-odkaz-{_id}", [(_x - 2, Nv(0, _ty)[1]), Nv(*_to)], sw=0.6)
    EXTRA_TEXT.append((f"s-t-{_id}", _x, Nv(0, _ty)[1] - 2.0, _t, 3.2, INK))
EXTRA_TEXT += [
    ("s-titul", NSX0 + 6, NSY0 + 4, "Severní konec patra a věžička: podélný náčrt", 6, INK),
    ("s-podtitul", NSX0 + 6, NSY0 + 15, "pohled od hradby zvenčí: vlevo sever, vpravo jih; patro pokračuje doprava", 3.6, INK),
    ("s-pozn", NSX0 + 6, NSY1 - 17,
     "Náčrt bez statického výpočtu. Podepření štítu a podesty ani zastřešení pruhu sálu severně od štítu\n"
     "nejsou vyřešené. Okna sálu a nadstavby nejsou zakreslená.", 3.2, INK),
]
SNBX, SNBY = NSX1 - 60.0, NSY1 - 25.0                              # scale bar (2 m)
L("s-meritko", [(SNBX, SNBY), (SNBX + 2 * M1 * NK, SNBY)], sw=2.0)
for _i in range(3):
    L(f"s-meritko-{_i}", [(SNBX + M1 * NK * _i, SNBY - 2.5), (SNBX + M1 * NK * _i, SNBY + 2.5)], sw=1.0)
EXTRA_TEXT.append(("s-meritko-t", SNBX + 2 * M1 * NK + 3, SNBY - 2.5, "2 m", 3.5, INK))
print("oprava 4b: stit u", LF_U0, "=", round(LF_U0 * UNIT_M, 2), "m | hreben max", round(LS_RMAX, 3), "| vez", VT_TOP,
      "| nadstavba steny do", round(VT_EAVE, 2))

# ---------- review 1, R1-6b: lean-to behind the north gable, local section at the footbridge and the longitudinal sketch ----------
# Master's decision (1. 12. 2026), proposal, not canon: the lean-to falls across the hall from the curtain (+9.15) to
# the courtyard (+8.65), ends at the walls of the turret superstructure, sheet metal (lead or copper, low pitch is an
# assumption). Under the footbridge (u CXT+SW_ .. LF_U0) a lowered sheet gutter falls the same way (+8.29 to +8.09)
# and leaves through the courtyard wall as a spout, clear of the wall walk and the turret.
R16_U0, R16_U1 = CXT + SW_, LF_U0                                  # the gutter band under the footbridge
R16_HW, R16_HY, R16_GW, R16_GY = 9.15, 8.65, 8.29, 8.09            # lean-to and gutter: at the curtain, at the courtyard
R16_US = 16.4                      # u of the local section: under the bridge, beside the curtain window (u >= 17.5)
R16_BV0, R16_BV1 = LF_DV - SW_, LF_DV + SW_                        # superstructure across (assumed square, as in 4b)
R16_LV0, R16_LV1 = LF_DV - LF_DW / 2, LF_DV + LF_DW / 2            # footbridge
R16_SP = 62 + _m(0.4)                                              # tip of the spout
_r16w, _r16i = lf_west(R16_US), _curtain_v(R16_US)[1]
_r16o = _curtain_v(R16_US)[0]
def r16_roof(v_): return R16_HW + (R16_HY - R16_HW) * (v_ - _r16w) / (LF_V_Y - _r16w)
def r16_gut(v_): return R16_GW + (R16_GY - R16_GW) * (v_ - _r16w) / (62 - _r16w)
R16_PITCH = math.degrees(math.atan((R16_HW - R16_HY) / ((LF_V_Y - _r16w) * UNIT_M)))
R16_GPITCH = math.degrees(math.atan((R16_GW - R16_GY) / ((62 - _r16w) * UNIT_M)))
assert max(r16_gut(R16_LV0), r16_gut(R16_LV1)) < H_SUP0 + 0.3 and H_APEX < R16_GY   # under the bridge, over the windows
USX0, USY0, USX1, USY1 = FX1 + 14, FY0, FX1 + 14 + (FX1 - FX0), FY1       # free field above the section B-B
assert USY1 < LSY0
FOOTPRINT = FOOTPRINT.union(rect(USX0, USY0, USX1, USY1))
L("u-ramec", [(USX0, USY0), (USX1, USY0), (USX1, USY1), (USX0, USY1)], sw=1.0, closed=True)
UK, UH0 = 2.0, 3.5                                                 # twice the scale of A-A; lowest drawn height
def Uv(v_, h_): return (USX0 + 122.0 + v_ * UK, USY1 - 50.0 - (h_ - UH0) * M1 * UK)
def _Up(pts_): return Polygon([Uv(*q_) for q_ in pts_])
def _UL(id_, pts_, **kw_): L(id_, [Uv(*q_) for q_ in pts_], **kw_)
def _r16_win(c_, v0_, v1_):
    """opening of the hall window centred at u = c_ where the cut crosses it (arch height straight between spring and apex)"""
    off_ = abs(R16_US - c_)
    if off_ >= 4.5: return Polygon()
    return _Up([(v0_, H_SILL), (v1_, H_SILL), (v1_, H_SPRING + (H_APEX - H_SPRING) * (1 - off_ / 4.5)),
                (v0_, H_SPRING + (H_APEX - H_SPRING) * (1 - off_ / 4.5))])
_r16_ww = unary_union([_r16_win(c_, _r16o - 1, _r16i + 1) for c_ in WIN_U])
_r16_wy = unary_union([_r16_win(c_, 52, 63) for c_ in CENT])
_r16_slot = _Up([(52, r16_gut(52) - 0.04), (63, r16_gut(63) - 0.04), (63, r16_gut(63) + 0.12), (52, r16_gut(52) + 0.12)])
if CURTAIN_VIEWS:
    _r16_wall, _r16_toe = curtain_section(Uv, lambda v: P(R16_US, v), _r16o, _r16i, H_FOOT, H_WALL, 4.5, clip=UH0)
    curtain_dimensions("u", Uv, _r16o, _r16i, _r16_toe, 4.5,
                       z_toe=curtain_height(P(R16_US, _r16_toe)))
else:
    _r16_wall = _Up([(_r16o, UH0), (_r16i, UH0), (_r16i, H_WALL), (_r16o, H_WALL)])
NEW_BODIES += [
    ("rez16-hradba", _r16_wall.difference(_r16_ww), 'empty'),
    ("rez16-nadezdeni", _Up([(_r16w, H_WALL), (_r16i, H_WALL), (_r16i, r16_gut(_r16i)), (_r16w, r16_gut(_r16w))]
                            ).difference(_r16_ww), 'solid'),
    *([("rez16-kryti", _Up(curtain_cover(_r16o, _r16w, H_WALL)), 'solid')]
      if CURTAIN_PROFILE == "prikos" else []),
    ("rez16-zed-dvur", _Up([(53, UH0), (62, UH0), (62, H_EAVE), (53, H_EAVE)]
                           ).difference(unary_union([_r16_wy, _r16_slot])), 'solid'),
    ("rez16-lavka", _Up([(R16_LV0, H_SUP0 + 0.3), (R16_LV1, H_SUP0 + 0.3), (R16_LV1, H_SUP0 + 0.45),
                         (R16_LV0, H_SUP0 + 0.45)]), 'empty'),
]
_UL("u-zlab", [(_r16w, r16_gut(_r16w)), (62, R16_GY), (R16_SP, R16_GY - 0.02)], sw=2.5)
# beyond the cut (looking north): the faces between gutter and lean-to (side flashings), ending at the superstructure
for _nm, _a, _b in (("hradba", _r16w, R16_BV0), ("dvur", R16_BV1, LF_V_Y)):
    _UL(f"u-lem-{_nm}", [(_a, r16_gut(_a)), (_a, r16_roof(_a)), (_b, r16_roof(_b)), (_b, r16_gut(_b))], sw=1.0)
    _UL(f"u-pult-{_nm}", [(_a, r16_roof(_a)), (_b, r16_roof(_b))], sw=2.5)
UHT = 10.9                                                         # the superstructure is broken off here
_UL("u-nadstavba", [(R16_BV0, UHT), (R16_BV0, H_SUP0 + 0.3), (R16_BV1, H_SUP0 + 0.3), (R16_BV1, UHT)], sw=1.5)
_uc = (R16_BV0 + R16_BV1) / 2
_UL("u-nadstavba-zlom", [(R16_BV0, UHT), (_uc - 3, UHT), (_uc - 1, UHT + 0.18), (_uc + 1, UHT - 0.18), (_uc + 3, UHT),
                         (R16_BV1, UHT)], sw=1.0)
_UL("u-tram", [(_r16i, H_SUP0), (R16_BV1 + 1, H_SUP0), (R16_BV1 + 1, H_SUP0 + 0.3), (R16_BV1, H_SUP0 + 0.3)],
    sw=1.0)                                                         # beyond the cut: starts at the cut raising
for _j, _v in enumerate((58.5, 56.5)):                             # glazing line of the cut hall window
    _UL(f"u-okno-{_j}", [(_v, H_SILL), (_v, H_SPRING + (H_APEX - H_SPRING) * (1 - abs(R16_US - CENT[0]) / 4.5))], sw=0.6)
_UL("u-profil", [(R16_LV0, H_SUP0 + 0.45), (R16_LV0, H_SUP0 + 2.45), (R16_LV1, H_SUP0 + 2.45), (R16_LV1, H_SUP0 + 0.45)],
    sw=0.8, style="dashed")
_UL("u-podlaha-salu", [(_r16i, 3.8), (53, 3.8)])
# height marks: curtain side left, courtyard side right
for _id, _h, _ty, _t, _to in (("pult-h", R16_HW, 10.0, "+9,15 pult u hradby", _r16w),
                              ("lavka", H_SUP0 + 0.45, 9.35, "+8,30 až +8,45 lávka", R16_LV0),
                              ("zlab-h", R16_GW, 8.1, "+8,29 žlab u hradby", _r16w),
                              ("hradba", H_WALL, 7.0, "+7,0 koruna hradby", _r16o),
                              ("sal", 3.8, 3.8, "+3,8 podlaha sálu", _r16o)):
    _x = Uv(-22, 0)[0]
    L(f"u-kota-{_id}", [(_x, Uv(0, _ty)[1]), (_x + 4, Uv(0, _ty)[1]), Uv(_to, _h)], sw=0.6)
    EXTRA_TEXT.append((f"u-kota-t-{_id}", _x - len(_t) * 3.2 * 0.55 - 3, Uv(0, _ty)[1] - 2.0, _t, 3.2, INK))
for _id, _ty, _t, _to in (
        ("nadstavba", 11.2, "nadstavba věžičky za řezem", (R16_BV1 - 2, 10.8)),
        ("profil", 10.5, "průchozí profil lávky 0,9 × 2,0 m", (R16_LV1, 10.2)),
        ("pult", 9.8, f"nižší pult: olověný nebo měděný plech,\nsklon {R16_PITCH:.1f}° (předpoklad)".replace('.', ','),
         (45.0, r16_roof(45.0))),
        ("pult-d", 8.85, "+8,65 pult u dvora", (LF_V_Y, R16_HY)),
        ("lem", 8.35, "boční lemy mimo průchozí profil", (50.0, (r16_roof(50.0) + r16_gut(50.0)) / 2)),
        ("chrlic", 7.65, "+8,09 žlab, chrlič skrz dvorní zeď", (R16_SP - 1, R16_GY - 0.02)),
        ("zed", 6.0, "dvorní zeď +8,6,\nv řezu okno sálu", (58.5, 6.0))):
    _x = Uv(80, 0)[0]
    L(f"u-odkaz-{_id}", [(_x - 2, Uv(0, _ty)[1]), Uv(*_to)], sw=0.6)
    EXTRA_TEXT.append((f"u-t-{_id}", _x, Uv(0, _ty)[1] - 2.0, _t, 3.2, INK))
EXTRA_TEXT += [
    ("u-t-hradba", *Uv(_r16o - 15, 5.6), "hradba", 3.2, INK),
    ("u-t-sal", *Uv(18, 5.6), "sál (etapa 2)", 3.2, INK),
    ("u-t-nadvori", *Uv(68, 4.4), "nádvoří", 3.2, INK),
    ("u-titul", USX0 + 6, USY0 + 4, "Knihovna, etapa 3: řez za severním štítem", 6, INK),
    ("u-podtitul", USX0 + 6, USY0 + 15,
     f"napříč pruhem sálu pod lávkou, {R16_US * UNIT_M:.1f} m od severozápadního rohu, pohled k severu: vlevo hradba, "
     .replace('.', ',') + "vpravo nádvoří", 3.6, INK),
    ("u-pozn", USX0 + 6, USY1 - 30,
     "Předpoklady (bez statického výpočtu): plech na nízkém sklonu (pult " + f"{R16_PITCH:.1f}°, žlab "
     f"{R16_GPITCH:.1f}°);\n".replace('.', ',') +
     "podepření pultu nad hradbou, uložení žlabu, chrlič a okraj koruny dvorní zdi pod okapem neřešeny.\n"
     "Dveře ve štítu a výstup z věžičky nejsou v tomto řezu.", 3.2, INK),
]
USBX, USBY = USX1 - 45.0, USY1 - 8.0                               # scale bar (1 m)
L("u-meritko", [(USBX, USBY), (USBX + M1 * UK, USBY)], sw=2.0)
for _i in range(2):
    L(f"u-meritko-{_i}", [(USBX + M1 * UK * _i, USBY - 2.5), (USBX + M1 * UK * _i, USBY + 2.5)], sw=1.0)
EXTRA_TEXT.append(("u-meritko-t", USBX + M1 * UK + 3, USBY - 2.5, "1 m", 3.5, INK))
# longitudinal sketch (seen from the curtain): upper edge of the lean-to, the gutter under the bridge, side flashings
# from the curtain the lean-to north of the bridge lies behind the superstructure: hidden, dashed
_NL("s-pult-skryty", [(0.0, H_EAVE), (0.0, R16_HW), (R16_U0, R16_HW)], sw=1.0, style="dashed")
_NL("s-pult", [(R16_U0, R16_HW), (R16_U0, R16_GW), (R16_U1, R16_GW), (R16_U1, R16_HW)], sw=2.0)
for _id, _ty, _t, _to in (("pult", 9.0, "nižší pult +9,15 (u dvora +8,65),\nplech, spád ke dvoru", (5.0, R16_HW)),
                          ("zlab", 6.4, "žlab pod lávkou +8,29 → +8,09,\nchrlič do dvora, viz řez u lávky",
                           (R16_U0 + 0.6, R16_GW))):
    _x = Nv(NU1, 0)[0] + 12
    L(f"s-odkaz-{_id}", [(_x - 2, Nv(0, _ty)[1]), Nv(*_to)], sw=0.6)
    EXTRA_TEXT.append((f"s-t-{_id}", _x, Nv(0, _ty)[1] - 2.0, _t, 3.2, INK))
_S16 = ("Náčrt bez statického výpočtu. Podepření štítu a podesty není vyřešené. Pruh sálu severně od štítu kryje\n"
        "nižší pult z plechu (předpoklad). " +
        ("Krytí přerušují okna sálu, zakreslená jen nad +7,0 m; okna nadstavby vynechána."
         if CURTAIN_PROFILE == "prikos" else "Okna sálu a nadstavby nejsou zakreslená."))
assert "s-pozn" in {t_[0] for t_ in EXTRA_TEXT}
EXTRA_TEXT = [(t_[0], t_[1], t_[2], _S16, *t_[4:]) if t_[0] == "s-pozn" else t_ for t_ in EXTRA_TEXT]
print("R1-6b: rez u", R16_US, "| pult u", round(_r16w, 2), "..", round(LF_V_Y, 2), "sklon", round(R16_PITCH, 2),
      "| zlab sklon", round(R16_GPITCH, 2), "| zlab pod lavkou", round(r16_gut(R16_LV0), 3), round(r16_gut(R16_LV1), 3),
      "| chrlic nad hrotem oken", round(R16_GY - 0.04 - H_APEX, 2))

# ---------- section 4c: the courtyard facade with the upper floor, seen from the courtyard ----------
# Looking from the courtyard: south (the gable) left, north (the turret) right. Cv(u, h): u as in the plan, h in metres.
# Heights of the upper floor, roof, turret, door and landing are those of 4b and its fix; pier axes those of 4a.
# Everything marked LC_* is an assumption of this view.
LC_PW = 5.0                                                        # pier width along the wall (as in the 4b sketch)
LC_WW = _m(0.7)                                                    # upper windows: width
LC_SILL, LC_SPRING, LC_APEX = 9.5, 10.5, 11.1                      # upper windows: heights
LC_WIN = CENT[1:]                                                  # one per field, over the hall windows
assert LC_APEX < LS_EAVE < LS_TIE0
assert all(u_ - LC_WW / 2 > a_ + LC_PW / 2 for u_, a_ in zip(LC_WIN, LF_AX_Y))
assert all(u_ + LC_WW / 2 < b_ - LC_PW / 2 for u_, b_ in zip(LC_WIN, LF_AX_Y[1:] + [LF_U1 - LS_T + LC_PW / 2]))
CSX0, CSY0, CSX1, CSY1 = FX0, NSY1 + 14, FX1, NSY1 + 324
CK = 1.5                                                           # 1.5 x the scale of the section
CX0, CGY = FX0 + 280.0, CSY0 + 270.0                               # x of u = 0, y of courtyard level
def Cv(u_, h_): return (CX0 - u_ * CK, CGY - h_ * M1 * CK)
def Cp(pts_): return Polygon([Cv(*p_) for p_ in pts_])
def Cr(u0_, h0_, u1_, h1_): return Cp([(u0_, h0_), (u1_, h0_), (u1_, h1_), (u0_, h1_)])
def _CL(id_, pts_, **kw_): L(id_, [Cv(*p_) for p_ in pts_], **kw_)
def _cbox(id_, u0_, h0_, u1_, h1_, sw=1.5, **kw_):
    _CL(id_, [(u0_, h0_), (u1_, h0_), (u1_, h1_), (u0_, h1_)], sw=sw, closed=True, **kw_)
def _clancet(c_, w_, sill_, spring_, apex_):
    return [(c_ - w_ / 2, sill_), (c_ + w_ / 2, sill_), (c_ + w_ / 2, spring_), (c_, apex_), (c_ - w_ / 2, spring_)]
FOOTPRINT = FOOTPRINT.union(rect(CSX0, CSY0, CSX1, CSY1))
L("c-ramec", [(CSX0, CSY0), (CSX1, CSY0), (CSX1, CSY1), (CSX0, CSY1)], sw=1.0, closed=True)
LC_U0 = -1.0                                                       # north end of the courtyard wall (LIB_SHELL)
LC_HALL_W = 9.0                                                    # hall windows at the courtyard face (win_yard)
_c_hw = unary_union([Cp(_clancet(c_, LC_HALL_W, H_SILL, H_SPRING, H_APEX)) for c_ in CENT])
# buttresses of phase 2 (head 6.2-7.0 as assumed in 4b), the south corner one, thickening of phase 3 in front
_c_but = [Cp([(u_ - 4, 0), (u_ + 4, 0), (u_ + 4, H_WALL), (u_ - 4, H_WALL)]) for u_ in LF_AX_Y]
_c_corner = Cr(E_GABLE - 4, 0, E_GABLE + 7.5, H_WALL)
_c_pad = [Cr(u_ - 3.75, 0, u_ + 3.75, 6.0) for u_ in LF_AX_Y]
_c_pier = [Cr(u_ - LC_PW / 2, LS_FL2, u_ + LC_PW / 2, 11.3) for u_ in LF_AX_Y]
_c_uw = unary_union([Cp(_clancet(c_, LC_WW, LC_SILL, LC_SPRING, LC_APEX)) for c_ in LC_WIN])
NEW_BODIES += [
    ("pohled4c-zed", Cr(LC_U0, 0, E_GABLE, H_EAVE).difference(unary_union([_c_hw, _c_corner] + _c_but)), 'solid'),
    ("pohled4c-operaky", unary_union(_c_but + [_c_corner]).difference(unary_union(_c_pad)), 'solid'),
    ("pohled4c-priloz", unary_union(_c_pad), 'cross'),
    ("pohled4c-patro", Cr(LF_U0, LS_FL2, LF_U1, LS_EAVE).difference(unary_union([_c_uw] + _c_pier)), 'cross'),
    ("pohled4c-pilire", unary_union(_c_pier), 'cross'),
]
for k_, c_ in enumerate(CENT):
    _CL(f"c-okno-sal-{k_}", _clancet(c_, LC_HALL_W, H_SILL, H_SPRING, H_APEX), sw=2.0, closed=True)
    _CL(f"c-okno-sal-sloupek-{k_}", [(c_, H_SILL), (c_, H_SPRING + 0.3)], sw=1.0)
for k_, u_ in enumerate(LF_AX_Y):
    _CL(f"c-operak-hlava-{k_}", [(u_ - 4, 6.2), (u_ + 4, 6.2)], sw=1.0)
    _CL(f"c-priloz-hlava-{k_}", [(u_ - 3.75, 5.4), (u_ + 3.75, 5.4)], sw=1.0)
    _cbox(f"c-pilir-{k_}", u_ - LC_PW / 2, LS_FL2, u_ + LC_PW / 2, 11.3, sw=2.0)
    _CL(f"c-pilir-hlava-{k_}", [(u_ - LC_PW / 2, 10.9), (u_ + LC_PW / 2, 10.9)], sw=1.0)
    _CL(f"c-osa-{k_}", [(u_, -0.15), (u_, -0.6)], sw=1.0)
    _lab = f"{k_ + 1}"
    EXTRA_TEXT.append((f"c-osa-t{k_}", Cv(u_, -0.72)[0] - 1.0, Cv(u_, -0.72)[1], _lab, 3.2, INK))
_CL("c-operak-hlava-roh", [(E_GABLE - 4, 6.2), (E_GABLE + 7.5, 6.2)], sw=1.0)
for k_, c_ in enumerate(LC_WIN):
    _CL(f"c-okno-patro-{k_}", _clancet(c_, LC_WW, LC_SILL, LC_SPRING, LC_APEX), sw=1.5, closed=True, fill="#ffffff")
_CL("c-rimsa", [(LC_U0, H_EAVE), (E_GABLE, H_EAVE)], sw=2.0)
# upper floor ends and the saddle roof (heights of 4b)
_CL("c-patro-stit", [(LF_U0, H_EAVE), (LF_U0, LS_EAVE)], sw=2.0)
_CL("c-patro-jih", [(LF_U1, H_EAVE), (LF_U1, LS_EAVE)], sw=2.0)
_CL("c-strecha", [(LF_U0, LS_EAVE), (LF_U0, lf_ridge(LF_U0)), (LF_U1, lf_ridge(LF_U1)), (LF_U1, LS_EAVE)], sw=2.0,
    closed=True, fill="#ffffff")
for k_ in range(1, 10):
    _f = k_ / 10
    _CL(f"c-strecha-s{k_}", [(LF_U0, LS_EAVE + (lf_ridge(LF_U0) - LS_EAVE) * _f),
                             (LF_U1, LS_EAVE + (lf_ridge(LF_U1) - LS_EAVE) * _f)], sw=0.8)
# south gable window: seen edge-on inside the gable wall, heights assumed as the other hall windows
_cbox("c-jizni-okno", UL, H_SILL, E_GABLE, H_APEX, sw=1.0, style="dashed")
_CL("c-jizni-sklo", [(UL + 4.5, H_SILL), (UL + 4.5, H_APEX)], sw=1.0, style="dashed")
# stair turret behind the north end: only what the courtyard wall does not hide
_c_hide = Polygon([(LC_U0, -3), (E_GABLE, -3), (E_GABLE, H_EAVE), (LC_U0, H_EAVE)])
def _cvis(id_, poly_, **kw_):
    g_ = poly_.difference(_c_hide)
    for j_, q_ in enumerate(getattr(g_, 'geoms', [g_])):
        _CL(f"{id_}-{j_}", list(q_.exterior.coords), closed=True, **kw_)
def _uh(u0_, h0_, u1_, h1_): return Polygon([(u0_, h0_), (u1_, h0_), (u1_, h1_), (u0_, h1_)])
_cvis("c-vez-drik", _uh(-TW, 0.0, TW, H_SUP0), sw=2.0, fill="#ffffff")
_CL("c-vez-kosnik", [(-TW, H_SUP0 - 0.9), (CXT - (SW_ - 0.5), H_SUP0)], sw=1.0)
_cvis("c-vez-tram", _uh(CXT - SW_ - 1, H_SUP0, CXT + SW_ + 1, H_SUP0 + 0.3), sw=1.5, fill="#ffffff")
_cvis("c-vez-nadstavba", _uh(CXT - SW_, H_SUP0 + 0.3, CXT + SW_, VT_EAVE), sw=2.0, fill="#ffffff")
for k_ in range(1, int(2 * SW_ / 3) + 1):
    _u = CXT - SW_ + 3 * k_
    if _u < CXT + SW_ - 1:
        _CL(f"c-vez-prkno-{k_}", [(_u, H_EAVE if _u > LC_U0 else H_SUP0 + 0.3), (_u, VT_EAVE)], sw=0.6)
_CL("c-vez-strecha", vt_roof(CXT), sw=2.0, closed=True, fill="#ffffff")
for k_ in range(1, 7):
    _h = VT_EAVE + (VT_TOP - VT_EAVE) * k_ / 7
    _hw2 = EW_ + (KW_ - EW_) * (_h - VT_EAVE) / (VT_KINK - VT_EAVE) if _h <= VT_KINK else \
        KW_ * (VT_TOP - _h) / (VT_TOP - VT_KINK)
    _CL(f"c-vez-strecha-s{k_}", [(CXT - _hw2, _h), (CXT + _hw2, _h)], sw=0.8)
_CL("c-vez-makovice-tyc", [(CXT, VT_TOP), (CXT, VT_TOP + 1.0)], sw=1.5)
L("c-vez-makovice", list(circle(Cv(CXT, VT_TOP + 0.55), 0.3 * M1 * CK, 16).exterior.coords), sw=1.0, closed=True,
  fill="#ffffff")
# door in the gable (edge-on) and the landing with a step at each door (both hidden: dashed)
_cbox("c-dvere", LF_U0, H_EAVE, LF_U0 + LF_GT, H_EAVE + LF_DH, sw=1.5, style="dashed", fill="#ffffff")
_cbox("c-podesta", CXT + SW_, H_SUP0 + 0.3, LF_U0, H_SUP0 + 0.45, sw=1.0, style="dashed", fill="#ffffff")
_CL("c-stupne", [(CXT + SW_, H_SUP0 + 0.3), (CXT + SW_, H_SUP0 + 0.45), (LF_U0, H_SUP0 + 0.45), (LF_U0, H_EAVE),
                 (LF_U0 + LF_GT, H_EAVE)], sw=1.5, style="dashed")
# gap between the eaves of the superstructure and the gable
_CL("c-mezera", [(CXT + EW_, VT_EAVE), (LF_U0, VT_EAVE)], sw=1.0)
_gm = (CXT + EW_ + LF_U0) / 2
_CL("c-mezera-odkaz", [(_gm, VT_EAVE), (_gm, 17.75), (_gm + 5, 17.75)], sw=0.6)
EXTRA_TEXT.append(("c-t-mezera", *Cv(76, 18.1), f"mezera okap nadstavby → štít {(LF_U0 - CXT - EW_) * UNIT_M:.2f} m"
                   .replace('.', ','), 3.2, INK))
_CL("c-nadvori", [(E_GABLE + 14, 0.0), (-26, 0.0)], sw=2.0)
# height marks on the left (south): (id, h, h of the text, text)
for _id, _h, _ty, _t in (("nadvori", 0.0, 0.0, "±0 nádvoří"), ("sal", LS_FL1, LS_FL1, f"{_kc(LS_FL1)} podlaha sálu"),
                         ("hrot", H_APEX, 7.6, f"{_kc(H_APEX)} hrot oken sálu"),
                         ("podlaha", LS_FL2, 8.8, f"{_kc(LS_FL2)} podlaha patra"),
                         ("okap", LS_EAVE, 10.85, f"{_kc(LS_EAVE)} okap"),
                         ("koruna", LS_TIE0, 12.15, f"{_kc(LS_TIE0)} koruna (skrytá)"),
                         ("hreben", lf_ridge(LF_U1), lf_ridge(LF_U1), f"{_kc(lf_ridge(LF_U1))} hřeben")):
    _x = CSX0 + 48
    L(f"c-kota-{_id}", [(_x, Cv(0, _ty)[1]), (_x + 5, Cv(0, _ty)[1]), (_x + 10, Cv(0, _h)[1])], sw=0.6)
    EXTRA_TEXT.append((f"c-kota-t-{_id}", _x - len(_t) * 3.2 * 0.55 - 2, Cv(0, _ty)[1] - 2.0, _t, 3.2, INK))
_CL("c-koruna-skryta", [(LF_U0, LS_TIE0), (LF_U1, LS_TIE0)], sw=0.6, style="dashed")
# labels: (id, x, h of the text's top, text, leader in (u, h) or None); south ones left, north ones right
_xr = CSX0 + 316
_ur = (CX0 - (_xr - 3.5)) / CK                                    # R1-7: north leaders stop 3.5 units short of the text
for _id, _x, _h, _t, _lead in (
        ("jih", CSX0 + 5, 14.6, "jižní konec patra 0,70 m\nza čelem štítu", [(135, 13.6), (LF_U1, 12.4)]),
        ("jokno", CSX0 + 5, 6.4, "jižní štítové\nokno z boku,\npod patrem", [(143, 5.5), (UL + 4.5, 6.0)]),
        ("vrchol", Cv(-14, 0)[0], 18.3, f"{_kc(VT_TOP)} vrchol věžičky", [(-13, 18.0), (CXT, VT_TOP)]),
        ("dvere", _xr, 7.2, "dveře ve štítu\n0,9 × 2,05 m, +8,6\n(z boku, skryté)", [(_ur, 7.0), (LF_U0 + 2.5, 9.9)]),
        # rows ordered so that the three leaders do not cross
        ("sever", _xr, 5.0, "severní štít patra;\ndál k věžičce\nbez patra",
         [(_ur, 4.8), (9, H_EAVE)]),
        ("podesta", _xr, 2.4, "podesta +8,45,\nstupně 0,15 m\nz +8,3 na +8,6\n(za zdí)",
         [(_ur, 2.2), ((CXT + SW_ + LF_U0) / 2, H_SUP0 + 0.4)])):
    EXTRA_TEXT.append((f"c-t-{_id}", _x, Cv(0, _h)[1], _t, 3.2, INK))
    if _lead: _CL(f"c-odkaz-{_id}", _lead, sw=0.6)
EXTRA_TEXT += [
    ("c-titul", CSX0 + 6, CSY0 + 4, "Knihovna, etapa 3: pohled z nádvoří", 6, INK),
    ("c-podtitul", CSX0 + 6, CSY0 + 15,
     "dvorní fasáda: vlevo jih, vpravo sever; čísla pod terénem označují osy pilířů", 3.6, INK),
    ("c-pozn", CSX0 + 6, CSY1 - 25,
     "Předpoklady: pilíře široké 0,6 m; okna patra 0,7 m, parapet +9,5, hrot +11,1; dvorní okna sálu a jižní okno\n"
     "ve výškách oken v hradbě; opěráky +6,2 až +7,0 (i nárožní). Nekresleno: přízemní otvory, severozápadní hradba\n"
     "a dveře před věžičkou, okna nadstavby, odvodnění.", 3.2, INK),
]
CSBX, CSBY = CSX1 - 60.0, CSY1 - 31.0                              # scale bar (2 m)
L("c-meritko", [(CSBX, CSBY), (CSBX + 2 * M1 * CK, CSBY)], sw=2.0)
for _i in range(3):
    L(f"c-meritko-{_i}", [(CSBX + M1 * CK * _i, CSBY - 2.5), (CSBX + M1 * CK * _i, CSBY + 2.5)], sw=1.0)
EXTRA_TEXT.append(("c-meritko-t", CSBX + 2 * M1 * CK + 3, CSBY - 2.5, "2 m", 3.5, INK))
print("4c: okna patra u", [round(u_, 2) for u_ in LC_WIN], "| osy", [round(u_, 2) for u_ in LF_AX_Y])

# ---------- review 1, R1-6c: the lean-to and the gutter spout in the courtyard view and in the plan ----------
# From the courtyard the lean-to rises from its eaves (+8.65) to the superstructure wall; its side flashing ends it at the
# gutter band. The gutter lies behind the crown of the courtyard wall; only its spout shows, in the middle of the band,
# above the apex of the hall window, clear of the wall walk (other side of the library) and of the turret.
R16_SU = round((R16_U0 + R16_U1) / 2, 1)
_c_ht = r16_roof(R16_BV1)                                          # height where the lean-to meets the superstructure
_CL("c-pult", [(0.0, R16_HY), (R16_U0, R16_HY), (R16_U0, _c_ht), (0.0, _c_ht)], sw=1.5, closed=True, fill="#ffffff")
_cbox("c-chrlic", R16_SU - 1.2, R16_GY - 0.04, R16_SU + 1.2, R16_GY + 0.14, sw=2.0, fill="#ffffff")
for _id, _h, _t, _lead in (
        ("pult", 10.2, "nižší pult za štítem,\nplech, spád ke dvoru", [(_ur, 9.95), (2.0, (R16_HY + _c_ht) / 2)]),
        ("chrlic", 0.7, "chrlič žlabu +8,09,\nmimo ochoz a věžičku", [(_ur, 0.55), (R16_SU - 0.4, R16_GY - 0.04)])):
    EXTRA_TEXT.append((f"c-t-{_id}", _xr, Cv(0, _h)[1], _t, 3.2, INK))
    _CL(f"c-odkaz-{_id}", _lead, sw=0.6)
_C16 = ("Předpoklady: pilíře široké 0,6 m; okna patra 0,7 m, parapet +9,5, hrot +11,1; dvorní okna sálu a jižní okno\n"
        "ve výškách oken v hradbě; opěráky +6,2 až +7,0 (i nárožní); pult z plechu a chrlič (předpoklad). Nekresleno:\n"
        "přízemní otvory, severozápadní hradba a dveře před věžičkou, okna nadstavby, ostatní odvodnění.")
assert "c-pozn" in {t_[0] for t_ in EXTRA_TEXT}
EXTRA_TEXT = [(t_[0], t_[1], t_[2], _C16, *t_[4:]) if t_[0] == "c-pozn" else t_ for t_ in EXTRA_TEXT]
# the outlet in the main plan, drawn like the other roof outlets
L("e3-odtok-pult-osa", [P(R16_SU, LF_V_Y), P(R16_SU, R16_SP + 5.0)], sw=2.0, color=WATER)
_chevron("e3-odtok-pult-hrot", P(R16_SU, R16_SP + 7.0), (N[0], N[1]), 5, WATER, 1.0, closed=True)
print("R1-6c: pult v pohledu", R16_HY, "..", round(_c_ht, 3), "| chrlic u", R16_SU, "| hrot sipky v", round(R16_SP + 7.0, 1))

# ---------- section 5a: north-west wing, plan only ----------
# Upper floor (+7, dashed outline) from the stair turret along the NW curtain to its tip and on along the north wall to
# the courtyard line of the user's sketch; ground floor = open arcade (working variant, not decided by the user).
# The wall walk stays on the curtain crown: the wing rests on its own inner support beside the curtain.
# Drawing proposal, no structural calculation; curtain, turret, library and well are not touched.
LW_SUP = _m(0.5)                                                   # inner support = bearing of the wall-side wing wall
LW_PIL = _m(0.6)                                                   # arcade pier, square
LW_WT = _m(0.5)                                                    # upper end wall towards the turret
LW_DW, LW_JAMB = _m(0.9), _m(0.35)                                 # door onto the wall walk: width, jamb
def _inner_face(a_, b_, f0_, f1_):
    """straight line fitted to the drawn courtyard face of a curtain stretch a-b (sketch points of that face);
    returns point, direction, normal into the courtyard"""
    d_ = _unit(a_, b_); n_ = (-d_[1], d_[0])                        # to the right of travel on screen = courtyard
    l_ = math.dist(a_, b_); xs_, ys_ = [], []
    for k_ in range(41):
        s_ = l_ * (f0_ + (f1_ - f0_) * k_ / 40); q_ = _along(a_, d_, s_)
        g_ = LineString([_along(q_, n_, -12), _along(q_, n_, 6)]).intersection(MAIN)
        xs_.append(s_)
        ys_.append(max((c_[0] - q_[0]) * n_[0] + (c_[1] - q_[1]) * n_[1]
                       for p_ in getattr(g_, 'geoms', [g_]) for c_ in p_.coords))
    xm_, ym_ = sum(xs_) / 41, sum(ys_) / 41
    k_ = sum((x_ - xm_) * (y_ - ym_) for x_, y_ in zip(xs_, ys_)) / sum((x_ - xm_) ** 2 for x_ in xs_)
    p0_ = _along(_along(a_, d_, 0.0), n_, ym_ - k_ * xm_)
    p1_ = _along(_along(a_, d_, l_), n_, ym_ + k_ * (l_ - xm_))
    d2_ = _unit(p0_, p1_)
    return p0_, d2_, (-d2_[1], d2_[0])
LW_NWP, LW_NWD, LW_NWN = _inner_face((-25.0, -243.0), (45.0, -307.0), 0.25, 0.85)       # NW curtain
LW_NP, LW_ND, LW_NN = _inner_face((44.0, -308.0), (198.0, -286.0), 0.08, 0.45)          # north curtain
_ca, _cb = (22.0, -216.0), (102.0, -298.0)                          # courtyard line of the user's sketch
LW_CD = _unit(_ca, _cb); LW_CN = (LW_CD[1], -LW_CD[0])              # along the arcade (north-east), into the wing
_ra, _rb = (-22.0, -243.0), (20.0, -218.0)                          # north face of the remnant cross wall (library end)
_rd = _unit(_ra, _rb)
LW_TIP = _cross(LW_NWP, LW_NWD, LW_NP, LW_ND)                       # bend of the curtain = NW tip
LW_E = _cross(_ca, LW_CD, LW_NP, LW_ND)                             # end: courtyard line x north curtain
LW_S = _cross(_ca, LW_CD, _ra, _rd)                                 # start: courtyard line x library end
_lw_w = _cross(LW_NWP, LW_NWD, _ra, _rd)
LW_BASE = Polygon([LW_S, LW_E, LW_TIP, _lw_w])
# clear of the turret superstructure: octagon 0.3 m outside its eaves (same gap as the library gable, fix of 4b)
LW_A = EW_ + _m(0.3)                                                # apothem around (CXT, TUR_C[1])
LW_CLEAR = uoct((CXT, TUR_C[1]), LW_A / math.cos(math.pi / 8))
LW_OUT = _largest(LW_BASE.difference(LW_CLEAR).difference(MAIN))     # upper floor, +7 m
# support: strip along both curtain faces under the wing (1.5 units into the wall, then clipped by it)
def _strip(p_, d_, n_, s0_, s1_, w_):
    return Polygon([_along(_along(p_, d_, s_), n_, v_) for s_, v_ in ((s0_, -1.5), (s1_, -1.5), (s1_, w_), (s0_, w_))])
_lw_l1, _lw_l2 = math.dist(LW_NWP, LW_TIP), math.dist(LW_NP, LW_E)
_lw_band = unary_union([_strip(LW_NWP, LW_NWD, LW_NWN, -5.0, _lw_l1 + 5.0, LW_SUP),
                        _strip(LW_NP, LW_ND, LW_NN, math.dist(LW_NP, LW_TIP) * -1.0 - 5.0, _lw_l2 + 8.0, LW_SUP)])
_lw_lim = LW_BASE.buffer(2.0, join_style=2).intersection(Polygon([LW_S, LW_E, _along(LW_E, LW_CN, 60), _along(LW_S, LW_CN, 60)]))
LW_SUPP = _largest(_lw_band.intersection(_lw_lim).difference(MAIN).difference(LW_CLEAR))
# arcade piers: outer face on the courtyard line; first against the library end, last against the support
def _pier(t_):
    q_ = _along(LW_S, LW_CD, t_)
    return Polygon([_along(_along(q_, LW_CD, a_), LW_CN, b_)
                    for a_, b_ in ((-LW_PIL / 2, 0), (LW_PIL / 2, 0), (LW_PIL / 2, LW_PIL), (-LW_PIL / 2, LW_PIL))])
_lw_lib = Polygon([_along(_ra, _rd, -60), _along(_ra, _rd, 90), (60.0, -150.0), (-80.0, -230.0)])   # library side
_lw_hard = unary_union([MAIN, LW_SUPP])
_lw_len = math.dist(LW_S, LW_E)
LW_T0 = next(k_ * 0.05 for k_ in range(4000) if _pier(k_ * 0.05).intersection(unary_union([_lw_lib, MAIN])).area < 1e-3)
LW_T1 = next(_lw_len - k_ * 0.05 for k_ in range(4000)
             if _pier(_lw_len - k_ * 0.05).intersection(_lw_hard).area < 1e-3
             and _pier(_lw_len - k_ * 0.05).within(LW_BASE.buffer(0.05)))
LW_BAY = (UL - 5) / (len(BAYS) - 1)                                 # mean bay of the library hall
LW_N = round((LW_T1 - LW_T0) / LW_BAY)
LW_AX = [LW_T0 + (LW_T1 - LW_T0) * k_ / LW_N for k_ in range(LW_N + 1)]
LW_PIERS = [_pier(t_) for t_ in LW_AX]
# buttresses into the courtyard on the pier axes, form of the library (LIB_SHELL block + thickening LF_PAD_Y):
# block 8 x 8 units on the courtyard line, 7.5 x 5 in front of it (task 004, H2a); (t, b): along / into the wing
def _lwr(t0_, b0_, t1_, b1_):
    return Polygon([_along(_along(LW_S, LW_CD, t_), LW_CN, b_) for t_, b_ in ((t0_, b0_), (t1_, b0_), (t1_, b1_), (t0_, b1_))])
_lw_but = [unary_union([_lwr(t_ - 4, -8, t_ + 4, 0.01), _lwr(t_ - 3.75, -13, t_ + 3.75, -7.99)]) for t_ in LW_AX]
# no slots left at the two ends: the first one is bonded to the library corner, the last one is carried at the depth of
# its block to the north curtain as a corner buttress, including the wedge towards the inner support
_lw_old = unary_union([MAIN, LIB_SHELL, LW_SUPP])
def _bond(box_, to_):
    return unary_union([p_ for p_ in getattr(box_.difference(_lw_old), 'geoms', [box_.difference(_lw_old)])
                        if p_.distance(to_) < 0.05])
_lw_end = [_bond(_lwr(LW_AX[0] - 7.0, -0.01, LW_AX[0] - LW_PIL / 2 + 0.01, LW_PIL), _lw_but[0]),
           _bond(_lwr(LW_AX[-1], -8, LW_AX[-1] + 25.0, LW_PIL), _lw_but[-1])]
LW_BUTT = unary_union(_lw_but + _lw_end).difference(_lw_old)
NEW_BODIES += [("etapa3-szk-podpora", LW_SUPP, 'cross'),
               ("etapa3-szk-pilire", unary_union(LW_PIERS + [LW_BUTT]), 'cross')]
FOOTPRINT = FOOTPRINT.union(unary_union([LW_SUPP, LW_BUTT] + LW_PIERS))
EXTRA_LEGEND = [(i_, s_, "etapa 3: nové zdivo (kuchyně, sklad, dílna, Rychta, zesílení knihovny, SZ křídlo)")
                if i_ == "etapa3" else (i_, s_, t_) for i_, s_, t_ in EXTRA_LEGEND]
# upper floor: outline and end wall on the diagonal face towards the turret
L("e3-szk-obrys", list(LW_OUT.exterior.coords), sw=3.0, style="dashed", closed=True)
_dn = (-math.sqrt(0.5), math.sqrt(0.5)); _dt = (math.sqrt(0.5), math.sqrt(0.5))   # (u, v): out of the turret, along face
_dh = LW_A * math.tan(math.pi / 8)                                  # half length of that face
def _dq(n_, t_): return (CXT + _dn[0] * n_ + _dt[0] * t_, TUR_C[1] + _dn[1] * n_ + _dt[1] * t_)
L("e3-szk-celo", [P(*_dq(*q_)) for q_ in ((LW_A, -_dh), (LW_A + LW_WT, -_dh), (LW_A + LW_WT, _dh), (LW_A, _dh))],
  sw=1.0, style="dashed", closed=True)
# lockable door in the back wall (on the inner support), floor level = crown = wall walk (+7 m): as close to the turret
# as the start of the support and one jamb allow; (s, n): along the NW curtain, into the courtyard from its inner face
def _nwq(s_, n_): return _along(_along(LW_NWP, LW_NWD, s_), LW_NWN, n_)
_g = LineString([_nwq(-20.0, LW_SUP - 0.05), _nwq(150.0, LW_SUP - 0.05)]).intersection(LW_SUPP)
LW_S_SUP = min((c_[0] - LW_NWP[0]) * LW_NWD[0] + (c_[1] - LW_NWP[1]) * LW_NWD[1]
               for p_ in getattr(_g, 'geoms', [_g]) for c_ in p_.coords)          # support start at its inner face
LW_DS0 = LW_S_SUP + LW_JAMB
LW_DS1 = LW_DS0 + LW_DW
L("e3-szk-dv-otvor", [_nwq(LW_DS0, 0.0), _nwq(LW_DS1, 0.0), _nwq(LW_DS1, LW_SUP), _nwq(LW_DS0, LW_SUP)], sw=1.5,
  style="dashed", closed=True, fill="#ffffff")                     # opening at +7, the support below stays solid
swing("e3-szk-dv", _nwq(LW_DS0, LW_SUP), LW_NWD, LW_NWN, LW_DW)       # opens into the wing
EXTRA_LINES[-2:] = [(*l_[:3], "dashed", *l_[4:]) for l_ in EXTRA_LINES[-2:]]        # above the cut
EXTRA_TEXT.append(("e3-szk-dv-t", 24.0, -276.0, "zamykací dveře\nna ochoz +7", 3.5, INK))
L("e3-szk-dv-odkaz", [(23.0, -273.0), _nwq((LW_DS0 + LW_DS1) / 2, LW_SUP / 2)], sw=0.6)
EXTRA_TEXT = [(t_[0], 37.5, -223.5, *t_[3:]) if t_[0] == "e2-vez-t" else t_ for t_ in EXTRA_TEXT]   # clear of buttresses
EXTRA_TEXT.append(("e3-szk-t", 40.0, -295.0, "SZ křídlo,\npodloubí\n(etapa 3)", 5, INK))
# review 1, R1-1c: door from the turret shaft to the mezzanine (+3.8), on the shaft face towards the wing; the passage
# into the wing runs under the upper end wall, about 1.1 m from that face. Above the cut: dashed, no masonry erased
# (the courtyard door of the ground floor lies partly under it). (s, w): out of the shaft axis, along the face
LW_MDW, LW_MDH = _m(0.9), 2.05                                      # clear width (units), clear height (m)
def _md(s_, w_): return P(TUR_C[0] + _dn[0] * s_ + _dt[0] * w_, TUR_C[1] + _dn[1] * s_ + _dt[1] * w_)
LW_MD = Polygon([_md(a_, b_ * LW_MDW / 2) for a_, b_ in ((TUR_r - 1, -1), (TUR_R + 1, -1), (TUR_R + 1, 1), (TUR_r - 1, 1))]
                ).intersection(uoct(TUR_C, TUR_R).difference(ucirc(TUR_C, TUR_r)))
L("e3-szk-dvm-otvor", list(LW_MD.exterior.coords), sw=1.5, style="dashed", closed=True)
swing("e3-szk-dvm", _md(TW, -LW_MDW / 2), uvv(_dt), uvv(_dn), LW_MDW)   # opens into the passage, hinged on the support side
EXTRA_LINES[-2:] = [(*l_[:3], "dashed", *l_[4:]) for l_ in EXTRA_LINES[-2:]]
# review 1, R1-2: the wing is closed towards the turret: light infills 0.5 m (LW_WT) across the two openings beside the
# end wall, from the mezzanine (+3.8) up to the roof; above the cut: dashed. They follow the two oblique sides of the
# clearance octagon and are mitred to the end wall. Support side: on the turret side of that line (the leaf of the door
# onto the wall walk sweeps right along it); library side: on the wing side of it, under the roof
_lw_celo = Polygon([P(*_dq(*q_)) for q_ in ((LW_A, -_dh), (LW_A + LW_WT, -_dh), (LW_A + LW_WT, _dh), (LW_A, _dh))])
def _lw_fill(sg_, side_):
    """sg: -1 support side, 1 library side; side: -1 towards the turret, 1 into the wing; points (n, t) as in _dq"""
    r_, k_ = math.sqrt(0.5), math.sqrt(2.0)
    c_ = (LW_A, sg_ * _dh)                                          # corner of the end wall
    o_ = (side_ * r_ * LW_WT, side_ * sg_ * r_ * LW_WT)             # across the infill
    e_ = (c_[0] - r_ * 20.0, c_[1] + sg_ * r_ * 20.0)               # beyond the opening, clipped by the masonry
    far_ = (c_[0] + o_[0], c_[1] + o_[1])
    mitre_ = ([c_, far_, (LW_A, sg_ * (_dh - LW_WT * k_))] if side_ < 0 else
              [c_, (LW_A + LW_WT, sg_ * _dh), (LW_A + LW_WT, sg_ * (_dh + LW_WT * (k_ - 1))), far_])
    g_ = unary_union([Polygon([P(*_dq(*q_)) for q_ in pts_]).buffer(0.005, join_style=2)
                      for pts_ in ([c_, e_, (e_[0] + o_[0], e_[1] + o_[1]), far_], mitre_)]
                     ).difference(unary_union([MAIN, LW_SUPP, LIB_SHELL, _lw_celo]))
    return unary_union([p_ for p_ in getattr(g_, 'geoms', [g_]) if p_.distance(Point(P(*_dq(*c_)))) < 0.1])
LW_FILLS = [_lw_fill(-1, -1), _lw_fill(1, 1)]
_lw_sw = {l_[0]: l_[1] for l_ in EXTRA_LINES if l_[0].startswith("e3-szk-dv")}
for _nm, _f, _to in (("a", LW_FILLS[0], LW_SUPP), ("b", LW_FILLS[1], MAIN)):
    assert _f.geom_type == "Polygon" and _f.distance(_lw_celo) < 0.02 and _f.distance(_to) < 0.02    # no gap left
    for _d in ("e3-szk-dv", "e3-szk-dvm"):                          # both door leaves clear by 0.01 m at least
        assert Polygon([_lw_sw[_d + "-kridlo"][0]] + _lw_sw[_d + "-oblouk"]).distance(_f) >= _m(0.01)
    L(f"e3-szk-vypln-{_nm}", list(_f.exterior.coords), sw=1.0, style="dashed", closed=True)
print("5a: obrys", [(round(x_, 1), round(y_, 1)) for x_, y_ in LW_OUT.exterior.coords][:-1], "| pilire", LW_N + 1,
      "roztec m", round((LW_T1 - LW_T0) / LW_N * UNIT_M, 2))

# ---------- section 5b: north-west wing, cross-section B-B and view from the courtyard ----------
# Upper floor = crown of the curtain = wall walk (+7 m, master's decision, proposal). Lean-to roof falling to the
# courtyard: high edge over the back wall on the inner support, no overhang over the walk. Everything marked LQ_* is
# an assumption of the drawing proposal; the existing heights are H_* of etapy_zastavby.py.
LQ_T = 0.6                                                         # upper courtyard wall (m)
LQ_FL = H_WALL                                                     # upper floor
LQ_CR = LQ_FL + 3.0                                                # clear height 3.0 -> crown of the courtyard wall
LQ_TIE1 = LQ_CR + 0.25                                             # tie beam on the crown
LQ_PITCH, LQ_OV = 30.0, 0.4                                        # roof pitch, eaves overhang (m)
LQ_B0, LQ_B1 = LQ_FL - 0.4, LQ_FL - 0.1                            # floor beam
LQ_SPR, LQ_APX = 1.8, 3.4                                          # arcade: springing (library vault, 4b) and apex
LQ_VAPX = 3.4                                                      # crown of the groin vault (springing as the arches)
LQ_MFL, LQ_MB0, LQ_MB1 = 3.8, 3.4, 3.7                             # mezzanine floor (= library hall floor), its beam
LQ_MSILL, LQ_MSPR, LQ_MAPX = 4.8, 5.8, 6.3                         # mezzanine windows, width as the upper ones
LQ_WSILL, LQ_WSPR, LQ_WAPX, LQ_WW = 8.0, 9.0, 9.5, 0.7             # upper windows
LQ_FOUND = -1.0                                                    # drawn depth of the new foundations
_qtan = math.tan(math.radians(LQ_PITCH))
LQ_EAVE = LQ_TIE1 - LQ_OV * _qtan
assert LQ_APX <= LQ_VAPX <= LQ_MB0 < LQ_MB1 < LQ_MFL < LQ_MSILL < LQ_MSPR < LQ_MAPX < LQ_B0
assert LQ_APX == LQ_VAPX                                           # one height mark in B-B for both
assert LQ_WAPX < LQ_EAVE and LQ_FL + LF_DH < LQ_CR
def lq_td(p_):
    """(t along the arcade from LW_S, d from the courtyard line into the wing), metres"""
    dx_, dy_ = p_[0] - LW_S[0], p_[1] - LW_S[1]
    return ((dx_ * LW_CD[0] + dy_ * LW_CD[1]) * UNIT_M, (dx_ * LW_CN[0] + dy_ * LW_CN[1]) * UNIT_M)
def lq_h(d_): return LQ_TIE1 + d_ * _qtan                           # roof plane (underside)
# roof footprint: upper floor and the eaves strip on the courtyard side, never over the curtain
_ov = _m(LQ_OV)
_qstrip = Polygon([_along(_along(LW_S, LW_CD, a_), LW_CN, b_) for a_, b_ in
                   ((0.0, 0.5), (_lw_len + 12.0, 0.5), (_lw_len + 12.0, -_ov), (0.0, -_ov))])
# review 2, R2-3: the support-side infill stands on the turret side of the floor outline: the roof covers all of it, in
# the plan (outline of the wing drawn around it) and in the view (silhouette); under the eaves of the superstructure
_qfill = LW_FILLS[0].buffer(0.02, join_style=2)
LQ_ROOF = _largest(unary_union([LW_OUT, _largest(_qstrip.difference(MAIN)), _qfill]).difference(MAIN))
_qlem = LQ_ROOF.difference(unary_union([LW_OUT, _qstrip]))
_qout = _largest(unary_union([LW_OUT, _qfill]).difference(MAIN))
assert LW_FILLS[0].difference(LQ_ROOF).area < 1e-3 and LW_FILLS[0].difference(_qout).area < 1e-3
assert LQ_ROOF.intersection(uoct((CXT, TUR_C[1]), SW_ / math.cos(math.pi / 8))).area < 1e-6    # clear of its body
assert max(lq_h(lq_td(c_)[1]) for c_ in _qlem.convex_hull.exterior.coords) < VT_EAVE            # below its eaves
assert "e3-szk-obrys" in {l_[0] for l_ in EXTRA_LINES}
EXTRA_LINES[:] = [(l_[0], list(_qout.exterior.coords), *l_[2:]) if l_[0] == "e3-szk-obrys" else l_ for l_ in EXTRA_LINES]
print("R2-3: vypln a mimo strechu m2", round(LW_FILLS[0].difference(LQ_ROOF).area * UNIT_M ** 2, 4), "| pridano m2",
      round(_qlem.area * UNIT_M ** 2, 2), "| od telesa nadstavby m", round(_qlem.distance(uoct((CXT, TUR_C[1]),
      SW_ / math.cos(math.pi / 8))) * UNIT_M, 3), "| strecha nad lemem max", round(max(lq_h(lq_td(c_)[1])
      for c_ in _qlem.convex_hull.exterior.coords), 3), "| okap nadstavby", VT_EAVE)
LQ_HTOP = max(lq_h(lq_td(c_)[1]) for c_ in LQ_ROOF.exterior.coords)

# --- section B-B: square to the NW curtain through the middle of the 2nd arcade field, looking north-east ---
LQ_FIELD = 1                                                       # between piers 2 and 3
LQ_TM = (LW_AX[LQ_FIELD] + LW_AX[LQ_FIELD + 1]) / 2
_qm = _along(_along(LW_S, LW_CD, LQ_TM), LW_CN, LW_PIL / 2)
LQ_S = (_qm[0] - LW_NWP[0]) * LW_NWD[0] + (_qm[1] - LW_NWP[1]) * LW_NWD[1]
def _qn(c_): return (c_[0] - LW_NWP[0]) * LW_NWN[0] + (c_[1] - LW_NWP[1]) * LW_NWN[1]
_g = LineString([_nwq(LQ_S, -25.0), _nwq(LQ_S, 8.0)]).intersection(MAIN)
_vv = [_qn(c_) for p_ in getattr(_g, 'geoms', [_g]) for c_ in p_.coords]
LQ_CO, LQ_CI = min(_vv), max(_vv)                                   # curtain faces at the section (units)
LQ_NY = _qn(_cross(_nwq(LQ_S, 0.0), LW_NWN, LW_S, LW_CD))          # courtyard face of the arcade (units)
_qcos = LW_NWN[0] * -LW_CN[0] + LW_NWN[1] * -LW_CN[1]
LQ_NYI = LQ_NY - LW_PIL / _qcos                                    # inner face of the arcade wall
def lq_hn(n_): return lq_h(lq_td(_nwq(LQ_S, n_))[1])                # roof height at n (units) of the section
# review 1, R1-3: the cut runs through the windows of this field (view w: pentagons on the axis of the field); their
# opening in B-B is the pentagon taken at the position along the arcade that the section plane has on each wall face
LQ_QWC = sum(lq_td(LW_PIERS[k_].centroid.coords[0])[0] for k_ in (LQ_FIELD, LQ_FIELD + 1)) / 2
def lq_qwin(sill_, spring_, apex_):
    """(n, h) polygon of the window opening in the courtyard wall of the section"""
    t_ = lambda n_: lq_td(_nwq(LQ_S, n_))[0]
    t0_, t1_ = t_(LQ_NYI), t_(LQ_NY)
    assert max(abs(t0_ - LQ_QWC), abs(t1_ - LQ_QWC)) < LQ_WW / 2   # both faces are cut inside the window
    ns_ = [LQ_NYI, LQ_NY]
    if (t0_ - LQ_QWC) * (t1_ - LQ_QWC) < 0:                        # the apex falls inside the wall
        ns_.insert(1, LQ_NYI + (LQ_NY - LQ_NYI) * (LQ_QWC - t0_) / (t1_ - t0_))
    top_ = [(n_, apex_ - (apex_ - spring_) * abs(t_(n_) - LQ_QWC) / (LQ_WW / 2)) for n_ in ns_]
    return [(LQ_NYI, sill_), (LQ_NY, sill_)] + top_[::-1]
assert LW_DS1 < LQ_S - _m(0.5) and abs(LQ_CI) < 0.5
QSX0, QSY0 = FX1 + 14, LSY0
QSX1, QSY1 = QSX0 + (FX1 - FX0), QSY0 + 390
QK = 2.0                                                           # twice the scale of section A-A
QX0, QGY = QSX0 + 150.0, QSY0 + 272.0                              # x of n = 0 (curtain face), y of courtyard level
def Qv(n_, h_): return (QX0 + n_ * QK, QGY - h_ * M1 * QK)
def Qp(pts_): return Polygon([Qv(*p_) for p_ in pts_])
def Qr(n0_, h0_, n1_, h1_): return Qp([(n0_, h0_), (n1_, h0_), (n1_, h1_), (n0_, h1_)])
def _QL(id_, pts_, **kw_): L(id_, [Qv(*p_) for p_ in pts_], **kw_)
def _qbox(id_, n0_, h0_, n1_, h1_, sw=1.0, **kw_):
    _QL(id_, [(n0_, h0_), (n1_, h0_), (n1_, h1_), (n0_, h1_)], sw=sw, closed=True, **kw_)
FOOTPRINT = FOOTPRINT.union(rect(QSX0, QSY0, QSX1, QSY1))
L("q-ramec", [(QSX0, QSY0), (QSX1, QSY0), (QSX1, QSY1), (QSX0, QSY1)], sw=1.0, closed=True)
LQ_BN0, LQ_BN1 = LQ_CI + _m(0.25), LQ_NYI + _m(0.35)               # ends of the floor beam
LQ_BW = LW_SUP                                                     # back wall: inner face = inner face of the support
_qpk = unary_union([Qr(LQ_BN0, LQ_B0, LW_SUP, LQ_B1), Qr(LQ_NYI, LQ_B0, LQ_BN1, LQ_B1),
                    Qr(LQ_BN0, LQ_CR, LW_SUP, LQ_TIE1),
                    Qr(LQ_BN0, LQ_MB0, LW_SUP, LQ_MB1), Qr(LQ_NYI, LQ_MB0, LQ_BN1, LQ_MB1)])
_qback = Qp([(LQ_CI, LQ_FL), (LQ_BW, LQ_FL), (LQ_BW, lq_hn(LQ_BW)), (LQ_CI, lq_hn(LQ_CI))])
if CURTAIN_VIEWS:
    _qb_xy = lambda n: _nwq(LQ_S, n)
    _qb_wall, _qb_toe = curtain_section(Qv, _qb_xy, LQ_CO, LQ_CI, H_FOOT, H_WALL, 5.0)
    _QL("q-teren-vne", curtain_ground_line(_qb_xy, _qb_toe - 17, _qb_toe), sw=1.5)
    curtain_dimensions("q", Qv, LQ_CO, LQ_CI, _qb_toe, 5.0, -3.25,
                       z_toe=curtain_height(_qb_xy(_qb_toe)))
else:
    _qb_wall = Qr(LQ_CO, H_FOOT, LQ_CI, H_WALL)
NEW_BODIES += [
    ("rez5b-hradba", _qb_wall, 'empty'),
    ("rez5b-podpora", Qr(LQ_CI, LQ_FOUND, LW_SUP, LQ_FL).difference(_qpk), 'cross'),
    ("rez5b-zadni-zed", _qback.difference(_qpk), 'cross'),
    ("rez5b-zed-dvur", Qr(LQ_NYI, LQ_APX, LQ_NY, LQ_CR).difference(unary_union(
        [_qpk, Qp(lq_qwin(LQ_WSILL, LQ_WSPR, LQ_WAPX)), Qp(lq_qwin(LQ_MSILL, LQ_MSPR, LQ_MAPX))])), 'cross'),
]
# floor, tie beam, roof (rafter, wall plate, post under a middle purlin)
_qbox("q-tram", LQ_BN0, LQ_B0, LQ_BN1, LQ_B1, fill="#ffffff")
_qbox("q-podlaha-patra", LW_SUP, LQ_B1, LQ_NYI, LQ_FL, fill="#ffffff")
_qbox("q-vazny-tram", LQ_BN0, LQ_CR, LQ_NY, LQ_TIE1, fill="#ffffff")
_QL("q-krokev", [(LQ_CI, lq_hn(LQ_CI)), (LQ_NY + _ov, lq_hn(LQ_NY + _ov))], sw=3.0)
LQ_PN = (LW_SUP + LQ_NYI) / 2
_qbox("q-sloupek", LQ_PN - _m(0.08), LQ_TIE1, LQ_PN + _m(0.08), lq_hn(LQ_PN) - 0.25, fill="#ffffff")
_qbox("q-vaznice", LQ_PN - _m(0.1), lq_hn(LQ_PN) - 0.25, LQ_PN + _m(0.1), lq_hn(LQ_PN + _m(0.1)), fill="#ffffff")
# mezzanine floor and the groin vault of the arcade below it
_qbox("q-mez-tram", LQ_BN0, LQ_MB0, LQ_BN1, LQ_MB1, fill="#ffffff")
_qbox("q-podlaha-mez", LW_SUP, LQ_MB1, LQ_NYI, LQ_MFL, fill="#ffffff")
_QL("q-klenba", [(LW_SUP + (LQ_NYI - LW_SUP) * k_ / 32, LQ_SPR + (LQ_VAPX - LQ_SPR) * math.sin(math.pi * k_ / 32))
                 for k_ in range(33)], sw=2.0)
# buttress on the next pier, beyond the cut (dashed): depths of the plan 5a (block 8, thickening in front up to 13
# units out of the courtyard line), heads as at the library (4b, 4c)
LQ_BUT1, LQ_BUT2 = LQ_NY + 8 / _qcos, LQ_NY + 13 / _qcos
_QL("q-operak", [(LQ_NY, H_WALL), (LQ_BUT1, 6.2), (LQ_BUT1, 0.0)], sw=1.2, style="dashed")
_QL("q-operak-priloz", [(LQ_BUT1, 6.0), (LQ_BUT2, 5.4), (LQ_BUT2, 0.0)], sw=1.2, style="dashed")
# pier beyond the cut (dashed), springing of the arch, its foundation
_QL("q-pilir", [(LQ_NYI, 0.0), (LQ_NYI, LQ_APX), (LQ_NY, LQ_APX), (LQ_NY, 0.0)], sw=1.2, style="dashed")
_QL("q-pilir-patka", [(LQ_NYI, LQ_SPR), (LQ_NY, LQ_SPR)], sw=0.8, style="dashed")
_QL("q-pilir-zaklad", [(LQ_NYI, 0.0), (LQ_NYI, LQ_FOUND), (LQ_NY, LQ_FOUND), (LQ_NY, 0.0)], sw=0.8, style="dashed")
# merlons: height from the v2 elevation, thickness not given by the generator
_QL("q-cimburi", [(LQ_CO, H_WALL), (LQ_CO, H_WALL + 1.0)], sw=1.2, style="dashed")
_QL("q-cimburi-hlava", [(LQ_CO, H_WALL + 1.0), (LQ_CO + 2.0, H_WALL + 1.0)], sw=1.2, style="dashed")
# ground and foundations
_QL("q-podlaha-prizemi", [(LW_SUP, 0.0), (LQ_NYI, 0.0)])
_QL("q-nadvori", [(LQ_NY, 0.0), (LQ_BUT2 + 7, 0.0)], sw=2.0)
for _i in range(2):
    _n = LQ_BUT2 + 3 + 3.5 * _i
    _QL(f"q-nadvori-s{_i}", [(_n, 0.0), (_n - 2.5, -0.35)], sw=0.8)
_QL("q-zaklad-podpora", [(LQ_CI - 1, LQ_FOUND - 0.25), (LW_SUP + 2, LQ_FOUND - 0.25)], sw=1.0, style="dashed")
_QL("q-zaklad-hradba", [(LQ_CO - 2, H_FOOT - 0.25), (LQ_CI + 2, H_FOOT - 0.25)], sw=1.0, style="dashed")
# clear width of the walk
_QL("q-koruna-kota", [(LQ_CO, H_WALL + 1.35), (LQ_CI, H_WALL + 1.35)], sw=0.6)
for _nm, _n in (("a", LQ_CO), ("b", LQ_CI)):
    _QL(f"q-koruna-kota-{_nm}", [(_n, H_WALL + 1.2), (_n, H_WALL + 1.5)], sw=0.6)
# height marks on the left: (h, h of the text, text)
def _kc2(x_): return f"{x_:+.2f}".replace('.', ',').replace('-', '−')
for _i, (_h, _ty, _t) in enumerate((
        (0.0, 0.0, "±0 nádvoří"), (LQ_SPR, LQ_SPR, f"{_kc(LQ_SPR)} pata oblouků a klenby"),
        (LQ_APX, LQ_APX, f"{_kc(LQ_APX)} vrchol oblouků a klenby"),
        (LQ_MFL, 3.95, f"{_kc(LQ_MFL)} podlaha mezipatra"), (LQ_MSILL, LQ_MSILL, f"{_kc(LQ_MSILL)} parapet okna"),
        (LQ_MAPX, 6.25, f"{_kc(LQ_MAPX)} hrot okna"), (LQ_FL, 6.75, f"{_kc(LQ_FL)} podlaha patra"),
        (H_WALL, 7.35, f"{_kc(H_WALL)} koruna hradby = ochoz"),
        (LQ_CR, 9.85, f"{_kc(LQ_CR)} koruna dvorní zdi"), (LQ_EAVE, 10.6, f"{_kc2(LQ_EAVE)} okap"),
        (lq_hn(LQ_CI), lq_hn(LQ_CI), f"{_kc2(lq_hn(LQ_CI))} horní hrana střechy"))):
    _x = QSX0 + 100
    L(f"q-kota-{_i}", [(_x, Qv(0, _ty)[1]), (_x + 5, Qv(0, _ty)[1]), (_x + 12, Qv(0, _h)[1])], sw=0.6)
    EXTRA_TEXT.append((f"q-kota-t{_i}", _x - len(_t) * 3.2 * 0.55 - 2, Qv(0, _ty)[1] - 2.0, _t, 3.2, INK))
# labels: (id, x, h of the text's top, text, leader or None); right column with leaders, the rest placed in the section
_xr = QSX0 + 292                                                   # right of the buttress
for _id, _x, _h, _t, _lead in (
        ("strecha", _xr, 13.9, "pultová střecha, šindel, 30°,\nspád do nádvoří",
         (13.6, Qv(LW_SUP + 14, lq_hn(LW_SUP + 14)))),
        ("okap", _xr, 11.1, f"okap, přesah {LQ_OV:.1f} m".replace('.', ','),
         (10.8, Qv(LQ_NY + _ov, LQ_EAVE))),
        ("zdd", _xr, 8.9, "horní zeď ke dvoru 0,6 m", (8.6, Qv(LQ_NY - 1, 7.55))),
        ("tram", _xr, 7.3, f"trámy a podlahy\n{_kc(LQ_B0)[1:]}–{_kc(LQ_FL)[1:]} a {_kc(LQ_MB0)[1:]}–{_kc(LQ_MFL)[1:]}",
         (7.0, Qv(LQ_NY - 2, 6.75))),
        ("okno-mez", _xr, 6.35, "okno mezipatra\n0,7 m", (6.15, Qv(LQ_NY - 1, 5.6))),
        ("operak", _xr, 5.0, "opěrák za řezem\n(čárkovaně)\n0,96 + 0,60 m,\nhlavy +6,2/7,0\na +5,4",
         (4.4, Qv(LQ_BUT2 - 1, 4.4))),
        ("pilir", _xr, 3.2, "pilíř 0,6 m za řezem\n(čárkovaně), otevřené\npodloubí", (2.8, Qv(LQ_NY - 1, 2.6))),
        ("zaklad", _xr, -1.3, "založení neověřeno", (-1.5, Qv(LQ_NY, LQ_FOUND))),
        ("patro", Qv(12, 0)[0], 8.9, "patro,\nsvětlá výška 3,0 m", None),
        ("mezipatro", Qv(12, 0)[0], 5.9, "mezipatro,\nsvětlá výška 2,8 m", None),
        ("podloubi", Qv(15, 0)[0], 2.55, "podloubí,\nkřížová klenba", None),
        ("nadvori", Qv(LQ_BUT2 + 1, 0)[0], 0.8, "nádvoří", None)):
    EXTRA_TEXT.append((f"q-t-{_id}", _x, Qv(0, _h)[1], _t, 3.2, INK))
    if _lead: L(f"q-odkaz-{_id}", [(_xr - 3, Qv(0, _lead[0])[1]), _lead[1]], sw=0.6)
for _id, _y, _t, _n, _h in (
        ("ochoz", 9.45, f"ochoz {(LQ_CI - LQ_CO) * UNIT_M:.2f} m\nbez střechy".replace('.', ','),
         (LQ_CO + LQ_CI) / 2, H_WALL + 1.35),
        ("cimburi", 8.6, "cimbuří do +8,0\n(tloušťka neurčená)", LQ_CO, H_WALL + 0.8),
        ("zadni", 5.8, "zadní zeď 0,5 m\nna vnitřní podpoře\n0,5 m", LQ_CI + 1.0, 5.3),
        ("hradba", 0.9, "hradba", None, None)):
    _x = QSX0 + 62
    EXTRA_TEXT.append((f"q-t-{_id}", _x, Qv(0, _y)[1], _t, 3.2, INK))
    if _n is not None:
        L(f"q-odkaz-{_id}", [(_x + len(max(_t.split('\n'), key=len)) * 3.2 * 0.55 + 2, Qv(0, _y)[1] + 3), Qv(_n, _h)], sw=0.6)
EXTRA_TEXT += [
    ("q-titul", QSX0 + 6, QSY0 + 4, "SZ křídlo, etapa 3: příčný řez", 6, INK),
    ("q-podtitul", QSX0 + 6, QSY0 + 15,
     "řez B–B kolmo na SZ hradbu v ose pole mezi 2. a 3. pilířem, pohled k severovýchodu: vlevo hradba, vpravo nádvoří",
     3.2, INK),
    ("q-pozn", QSX0 + 6, QGY + 70,
     "Předpoklady (bez statického výpočtu): horní zeď 0,6 m, zadní zeď 0,5 m, světlá výška patra 3,0 m, pultová\n"
     "střecha 30°, přesah 0,4 m, trámy, sloupek s vaznicí, oblouky a klenba +1,8 až +3,4. "
     + ("Založení neověřeno.\nTerén vně: profil modelu. " if CURTAIN_VIEWS else "Založení a terén vně\nSZ hradby nejsou určené. ")
     + "Dveře na ochoz leží před řezem u věžičky (půdorys, pohled). Odvodnění není zakreslené.", 3.2, INK),
]
QSBX, QSBY = QSX1 - 60.0, QSY1 - 14.0                              # scale bar (2 m)
L("q-meritko", [(QSBX, QSBY), (QSBX + 2 * M1 * QK, QSBY)], sw=2.0)
for _i in range(3):
    L(f"q-meritko-{_i}", [(QSBX + M1 * QK * _i, QSBY - 2.5), (QSBX + M1 * QK * _i, QSBY + 2.5)], sw=1.0)
EXTRA_TEXT.append(("q-meritko-t", QSBX + 2 * M1 * QK + 3, QSBY - 2.5, "2 m", 3.5, INK))
# section mark B-B in the main plan: end strokes outside the wing and the curtain, arrows to the north-east
for _nm, _n0, _n1, _end, _tn, _ts in (("z", LQ_CO - 11.0, LQ_CO - 3.0, LQ_CO - 11.0, LQ_CO - 17.0, 0.0),
                                      ("d", LQ_NY + 15.0, LQ_NY + 22.0, LQ_NY + 22.0, LQ_NY + 23.0, 12.0)):
    L(f"e3-rez-B-{_nm}", [_nwq(LQ_S, _n0), _nwq(LQ_S, _n1)], sw=4.0)
    L(f"e3-rez-B-{_nm}-sipka", [_nwq(LQ_S, _end), _nwq(LQ_S + 7, _end)], sw=1.5)
    _chevron(f"e3-rez-B-{_nm}-hrot", _nwq(LQ_S + 10, _end), LW_NWD, 4.5, INK, 1.0, closed=True)
    _bx, _by = _nwq(LQ_S + _ts, _tn)
    EXTRA_TEXT.append((f"e3-rez-B-{_nm}-t", _bx - 2.0, _by - 4.0, "B", 6, INK))

# --- view from the courtyard, square to the arcade: south-west (library, turret) left, north-east (tip) right ---
WSY0 = QSY1 + 14
WSX0, WSX1, WSY1 = QSX0, QSX1, WSY0 + 340
LQ_VK = 1.5
WX0, WGY = WSX0 + 150.0, WSY0 + 285.0                              # x of t = 0, y of courtyard level
def Wv(t_, h_): return (WX0 + t_ * M1 * LQ_VK, WGY - h_ * M1 * LQ_VK)
def Wp(pts_): return Polygon([Wv(*p_) for p_ in pts_])
def Wr(t0_, h0_, t1_, h1_): return Wp([(t0_, h0_), (t1_, h0_), (t1_, h1_), (t0_, h1_)])
def _WL(id_, pts_, **kw_): L(id_, [Wv(*p_) for p_ in pts_], **kw_)
FOOTPRINT = FOOTPRINT.union(rect(WSX0, WSY0, WSX1, WSY1))
L("w-ramec", [(WSX0, WSY0), (WSX1, WSY0), (WSX1, WSY1), (WSX0, WSY1)], sw=1.0, closed=True)
LQ_PT = [lq_td((p_.centroid.x, p_.centroid.y))[0] for p_ in LW_PIERS]      # pier axes from the plan (m)
LQ_PW = LW_PIL * UNIT_M
LQ_LEN = _lw_len * UNIT_M
def _warch(a_, b_, n_=16):
    """pointed arch opening between the pier faces a and b"""
    h_, r_ = (b_ - a_) / 2, LQ_APX - LQ_SPR
    c_ = (r_ * r_ - h_ * h_) / (2 * h_); R_ = c_ + h_; m_ = (a_ + b_) / 2
    top_ = math.atan2(r_, -c_)                                     # left arc: centre (m + c, spring)
    left_ = [(m_ + c_ + R_ * math.cos(math.pi - (math.pi - top_) * k_ / n_),
              LQ_SPR + R_ * math.sin(math.pi - (math.pi - top_) * k_ / n_)) for k_ in range(n_ + 1)]
    return [(a_, 0.0)] + left_ + [(2 * m_ - t_, y_) for t_, y_ in left_[::-1][1:]] + [(b_, 0.0)]
LQ_ARCH = [(a_ + LQ_PW / 2, b_ - LQ_PW / 2) for a_, b_ in zip(LQ_PT, LQ_PT[1:])]
LQ_WINT = [(a_ + b_) / 2 for a_, b_ in zip(LQ_PT, LQ_PT[1:])]
_w_arch = unary_union([Wp(_warch(a_, b_)) for a_, b_ in LQ_ARCH])
_w_win = unary_union([Wp([(c_ - LQ_WW / 2, LQ_WSILL), (c_ + LQ_WW / 2, LQ_WSILL), (c_ + LQ_WW / 2, LQ_WSPR),
                          (c_, LQ_WAPX), (c_ - LQ_WW / 2, LQ_WSPR)]) for c_ in LQ_WINT])
_w_mwin = unary_union([Wp(_clancet(c_, LQ_WW, LQ_MSILL, LQ_MSPR, LQ_MAPX)) for c_ in LQ_WINT])
# buttresses in front of the piers: widths from the plan 5a (the front face of the block at 7.9 and of the thickening at
# 12.9 units out of the courtyard line; the last block runs on to the curtain), heads as in view 4c
def _wspan(k_, b_):
    t_ = LW_AX[k_]
    g_ = LW_BUTT.intersection(_lwr(t_ - 12, b_ - 0.05, t_ + (30 if k_ == len(LW_AX) - 1 else 12), b_ + 0.05))
    ts_ = [lq_td(c_)[0] for p_ in getattr(g_, 'geoms', [g_]) for c_ in p_.exterior.coords]
    return min(ts_), max(ts_)
LQ_WBUT = [(_wspan(k_, -7.9), _wspan(k_, -12.9)) for k_ in range(len(LW_AX))]
_w_pad = unary_union([Wr(p_[0], 0.0, p_[1], 6.0) for _b, p_ in LQ_WBUT])
_w_blk = unary_union([Wr(b_[0], 0.0, b_[1], H_WALL) for b_, _p in LQ_WBUT])
_w_but = unary_union([_w_blk, _w_pad])
assert _w_but.intersection(unary_union([_w_win, _w_mwin])).area < 1e-6      # no window behind a buttress
_w_front = Wr(0.0, 0.0, LQ_LEN, LQ_EAVE).difference(unary_union([_w_arch, _w_win, _w_mwin, _w_but]))
# roof silhouette: highest point of the roof over each t
_qtd = Polygon([lq_td(c_) for c_ in LQ_ROOF.exterior.coords])
LQ_T0, LQ_T1 = _qtd.bounds[0], _qtd.bounds[2]
_ts = sorted(set([LQ_T0 + (LQ_T1 - LQ_T0) * k_ / 200 for k_ in range(201)] + [c_[0] for c_ in _qtd.exterior.coords]))
_prof = []
for _t in _ts:
    _g = LineString([(min(max(_t, LQ_T0 + 1e-6), LQ_T1 - 1e-6), -9.0),
                     (min(max(_t, LQ_T0 + 1e-6), LQ_T1 - 1e-6), 15.0)]).intersection(_qtd)
    if not _g.is_empty: _prof.append((_t, max(LQ_EAVE, lq_h(_g.bounds[3]))))
_prof = list(LineString(_prof).simplify(0.02).coords)
LQ_PROF = _prof
_w_roof = Wp([(_prof[0][0], LQ_EAVE)] + _prof + [(_prof[-1][0], LQ_EAVE)])
_w_end = Wr(LQ_T0, LQ_MFL, 0.0, LQ_EAVE)             # closed end, library side: upper end walls and the infill from +3.8
NEW_BODIES += [("pohled5b-zed", _w_front, 'cross'), ("pohled5b-operaky", _w_blk.difference(_w_pad), 'cross'),
               ("pohled5b-priloz", _w_pad, 'cross')]
_g = LineString([Wv(*p_) for p_ in ((0.0, LQ_MFL), (LQ_T0, LQ_MFL), (LQ_T0, LQ_EAVE), (0.0, LQ_EAVE))]).difference(
    _w_but.buffer(0.01))                                             # R1-2: down to the mezzanine, behind the buttress
for _j, _q in enumerate(getattr(_g, 'geoms', [_g])):
    if _q.length > 0.5: L(f"w-celo-knihovna-{_j}", list(_q.coords), sw=1.5)
_xs = [lq_td(c_)[0] for c_ in LW_FILLS[1].exterior.coords]
assert abs(min(_xs) - LQ_T0) < 0.02                                  # the library-side infill is the outline drawn here
for _kk, (_a, _b) in enumerate(LQ_ARCH):                              # jambs and arch feet are behind the buttresses
    _g = LineString([Wv(*p_) for p_ in _warch(_a, _b)]).difference(_w_but.buffer(0.01))
    for _j, _q in enumerate(getattr(_g, 'geoms', [_g])):
        if _q.length > 0.5: L(f"w-oblouk-{_kk}-{_j}", list(_q.coords), sw=2.0)
for _kk, _c in enumerate(LQ_WINT):
    _WL(f"w-okno-mez-{_kk}", _clancet(_c, LQ_WW, LQ_MSILL, LQ_MSPR, LQ_MAPX), sw=1.5, closed=True, fill="#ffffff")
for _kk, (_blk, _pad) in enumerate(LQ_WBUT):
    _WL(f"w-operak-hlava-{_kk}", [(_blk[0], 6.2), (_blk[1], 6.2)], sw=1.0)
    _WL(f"w-priloz-hlava-{_kk}", [(_pad[0], 5.4), (_pad[1], 5.4)], sw=1.0)
for _kk, _c in enumerate(LQ_WINT):
    _WL(f"w-okno-{_kk}", [(_c - LQ_WW / 2, LQ_WSILL), (_c + LQ_WW / 2, LQ_WSILL), (_c + LQ_WW / 2, LQ_WSPR),
                         (_c, LQ_WAPX), (_c - LQ_WW / 2, LQ_WSPR)], sw=1.5, closed=True, fill="#ffffff")
for _kk, _t in enumerate(LQ_PT):
    _WL(f"w-osa-{_kk}", [(_t, -0.15), (_t, -0.6)], sw=1.0)
    EXTRA_TEXT.append((f"w-osa-t{_kk}", Wv(_t, -0.72)[0] - 3.0, Wv(_t, -0.72)[1], f"P{_kk + 1}", 3.2, INK))
_WL("w-konec", [(LQ_LEN, H_WALL), (LQ_LEN, LQ_EAVE)], sw=2.0)          # below +7 behind the corner buttress
assert LQ_WBUT[-1][0][1] > LQ_LEN
_WL("w-strecha", [(_prof[0][0], LQ_EAVE)] + _prof + [(_prof[-1][0], LQ_EAVE)], sw=2.0, closed=True, fill="#ffffff")
for _kk in range(1, 8):                                              # shingle courses below the silhouette
    _h = LQ_EAVE + (LQ_HTOP - LQ_EAVE) * _kk / 8
    _g = Wp([(_prof[0][0], LQ_EAVE)] + _prof + [(_prof[-1][0], LQ_EAVE)]).intersection(LineString(
        [Wv(LQ_T0 - 1, _h), Wv(LQ_T1 + 1, _h)]))
    for _j, _q in enumerate(getattr(_g, 'geoms', [_g])):
        if not _q.is_empty: L(f"w-strecha-s{_kk}-{_j}", list(_q.coords), sw=0.8)
# wall walk and the door of point 0: behind the wing, dashed; the walk solid where it shows beyond the north-east end
_WL("w-ochoz-skryty", [(0.0, H_WALL), (LQ_LEN, H_WALL)], sw=1.8, style="dashed")
_WL("w-ochoz-sv", [(LQ_LEN, H_WALL), (LQ_LEN + 1.6, H_WALL)], sw=2.0)
LQ_DT = sorted(lq_td(_nwq(s_, 0.0))[0] for s_ in (LW_DS0, LW_DS1))
_WL("w-dvere", [(LQ_DT[0], LQ_FL), (LQ_DT[0], LQ_FL + LF_DH), (LQ_DT[1], LQ_FL + LF_DH), (LQ_DT[1], LQ_FL)], sw=2.0,
    style="dashed")
# stair turret behind the library end: only what the wing does not hide (library in front of it not drawn)
LQ_TS = lq_td(P(*TUR_C))[0]                                         # axis of the shaft
LQ_TN = lq_td(P(CXT, TUR_C[1]))[0]                                  # axis of the superstructure
_tw, _sw, _ew, _kw = (x_ * UNIT_M for x_ in (TW, SW_, EW_, KW_))
_w_hide = unary_union([Wr(0.0, 0.0, LQ_LEN, LQ_EAVE).difference(_w_arch), _w_end, _w_roof, _w_but])
def _wvis(id_, pts_, **kw_):
    g_ = Wp(pts_).difference(_w_hide)
    for j_, q_ in enumerate(getattr(g_, 'geoms', [g_])):
        if q_.area > 0.5: L(f"{id_}-{j_}", list(q_.exterior.coords), closed=True, **kw_)
def _wline(id_, pts_, **kw_):
    g_ = LineString([Wv(*p_) for p_ in pts_]).difference(_w_hide.buffer(0.01))
    for j_, q_ in enumerate(getattr(g_, 'geoms', [g_])):
        if q_.length > 0.5: L(f"{id_}-{j_}", list(q_.coords), **kw_)
_wvis("w-vez-drik", [(LQ_TS - _tw, 0.0), (LQ_TS + _tw, 0.0), (LQ_TS + _tw, H_SUP0), (LQ_TS - _tw, H_SUP0)], sw=2.0,
      fill="#ffffff")
for _sg, _nm in ((-1, "l"), (1, "p")):
    _wline(f"w-vez-kosnik-{_nm}", [(LQ_TS + _sg * _tw, H_SUP0 - 0.9),
                                   (LQ_TN + _sg * (_sw - 0.5 * UNIT_M), H_SUP0)], sw=1.0)
_wvis("w-vez-tram", [(LQ_TN - _sw - UNIT_M, H_SUP0), (LQ_TN + _sw + UNIT_M, H_SUP0),
                     (LQ_TN + _sw + UNIT_M, H_SUP0 + 0.3), (LQ_TN - _sw - UNIT_M, H_SUP0 + 0.3)], sw=1.5, fill="#ffffff")
_wvis("w-vez-nadstavba", [(LQ_TN - _sw, H_SUP0 + 0.3), (LQ_TN + _sw, H_SUP0 + 0.3), (LQ_TN + _sw, VT_EAVE),
                          (LQ_TN - _sw, VT_EAVE)], sw=2.0, fill="#ffffff")
for _kk in range(1, int(2 * _sw / (3 * UNIT_M)) + 1):
    _t = LQ_TN - _sw + 3 * UNIT_M * _kk
    if _t < LQ_TN + _sw - UNIT_M: _wline(f"w-vez-prkno-{_kk}", [(_t, H_SUP0 + 0.3), (_t, VT_EAVE)], sw=0.6)
_wr = [(LQ_TN - _ew, VT_EAVE), (LQ_TN - _kw, VT_KINK), (LQ_TN, VT_TOP), (LQ_TN + _kw, VT_KINK), (LQ_TN + _ew, VT_EAVE)]
_wvis("w-vez-strecha", _wr, sw=2.0, fill="#ffffff")
for _kk in range(1, 7):
    _h = VT_EAVE + (VT_TOP - VT_EAVE) * _kk / 7
    _hw3 = _ew + (_kw - _ew) * (_h - VT_EAVE) / (VT_KINK - VT_EAVE) if _h <= VT_KINK else \
        _kw * (VT_TOP - _h) / (VT_TOP - VT_KINK)
    _wline(f"w-vez-strecha-s{_kk}", [(LQ_TN - _hw3, _h), (LQ_TN + _hw3, _h)], sw=0.8)
_WL("w-vez-makovice-tyc", [(LQ_TN, VT_TOP), (LQ_TN, VT_TOP + 1.0)], sw=1.5)
L("w-vez-makovice", list(circle(Wv(LQ_TN, VT_TOP + 0.55), 0.3 * M1, 16).exterior.coords), sw=1.0, closed=True,
  fill="#ffffff")
# R1-1c: the mezzanine door in the shaft face, seen obliquely; drawn over the turret, dashed:
# hidden by the library in front (not drawn)
LQ_MDT = sorted(lq_td(_md(TW, b_ * LW_MDW / 2))[0] for b_ in (-1, 1))
assert LQ_MFL + LW_MDH < LQ_B0
_WL("w-dvere-mez", [(LQ_MDT[0], LQ_MFL), (LQ_MDT[0], LQ_MFL + LW_MDH), (LQ_MDT[1], LQ_MFL + LW_MDH), (LQ_MDT[1], LQ_MFL),
                    (LQ_MDT[0], LQ_MFL)], sw=1.5, style="dashed")
_wmx, _wmy = Wv(LQ_MDT[0], LQ_MFL)
EXTRA_TEXT.append(("w-dvere-mez-t", _wmx - 31, _wmy - 12, "dveře do\nmezipatra", 3.2, INK))
EXTRA_TEXT.append(("w-kota-mez-t", _wmx - 31, _wmy - 2, _kc(LQ_MFL), 3.2, INK))
TOP_TEXT = (*globals().get("TOP_TEXT", ()), "w-dvere-mez-t", "w-kota-mez-t")
L("w-kota-mez", [(_wmx - 21, _wmy), (_wmx, _wmy)], sw=0.6)

def _w_court_access():
    # Project the plan into the elevation; P1 hides part of the doorway, platform and stairs.
    def edges(id_, pts_):
        ln_ = LineString([Wv(*p_) for p_ in pts_])
        for style_, g_ in (("solid", ln_.difference(_w_hide)), ("dashed", ln_.intersection(_w_hide))):
            for j_, seg_ in enumerate(getattr(g_, "geoms", [g_])):
                if seg_.length > 0.05:
                    L(f"{id_}-{style_}-{j_}", list(seg_.coords), sw=1.5 if style_ == "solid" else 0.8, style=style_)

    jambs_ = uoct(TUR_C, TUR_R).boundary.intersection(TUR_DOOR)
    a_, b_ = sorted(lq_td(c_)[0] for c_ in (jambs_.coords[0], jambs_.coords[-1]))
    edges("w-dvere-dvur", [(a_, R2_SILL), (a_, R2_DOOR_COURT), (b_, R2_DOOR_COURT), (b_, R2_SILL), (a_, R2_SILL)])
    ts_ = [lq_td(c_)[0] for c_ in R2_PLAT.exterior.coords]
    edges("w-dvur-podesta", [(min(ts_), R2_SILL), (max(ts_), R2_SILL)])
    noses_ = [sorted(lq_td(_r2sw(R2_PS + _m(R2_TRO) * j_, w_))[0] for w_ in (-R2_OW, R2_OW))
              for j_ in range(R2_NO)]
    for j_, (a_, b_) in enumerate(noses_):
        top_, bot_ = (R2_NO - j_) * R2_RO, (R2_NO - j_ - 1) * R2_RO
        pts_ = [(a_, bot_), (a_, top_), (b_, top_), (b_, bot_)]
        if j_ + 1 < R2_NO:
            pts_.insert(0, (noses_[j_ + 1][0], bot_))                # visible side of the tread between risers
        edges(f"w-dvur-stupen-{j_ + 1}", pts_)

_WL("w-nadvori", [(LQ_TS - _tw - 0.5, 0.0), (LQ_LEN + 1.6, 0.0)], sw=2.0)
for _i, (_h, _ty, _t) in enumerate((
        (0.0, 0.0, "±0 nádvoří"), (LQ_SPR, LQ_SPR, f"{_kc(LQ_SPR)} pata oblouku"),
        (LQ_APX, LQ_APX, f"{_kc(LQ_APX)} vrchol oblouku"), (LQ_MSILL, 4.5, f"{_kc(LQ_MSILL)} parapet oken mezipatra"),
        (5.4, 5.1, f"{_kc(5.4)} hlava příložky"), (6.2, 5.85, f"{_kc(6.2)} hlava opěráku"),
        (LQ_MAPX, 6.5, f"{_kc(LQ_MAPX)} hrot oken mezipatra"),
        (LQ_FL, 7.2, f"{_kc(LQ_FL)} podlaha patra = ochoz"),
        (H_SUP0, 8.55, f"{_kc(H_SUP0)} dřík věžičky"),
        (LQ_EAVE, 10.1, f"{_kc2(LQ_EAVE)} okap"), (LQ_HTOP, LQ_HTOP, f"{_kc2(LQ_HTOP)} horní hrana střechy"),
        (VT_TOP, VT_TOP, f"{_kc(VT_TOP)} vrchol věžičky"))):
    _x = WSX0 + 58
    L(f"w-kota-{_i}", [(_x, Wv(0, _ty)[1]), (_x + 5, Wv(0, _ty)[1]), (_x + 12, Wv(0, _h)[1])], sw=0.6)
    EXTRA_TEXT.append((f"w-kota-t{_i}", _x - len(_t) * 3.2 * 0.55 - 2, Wv(0, _ty)[1] - 2.0, _t, 3.2, INK))
for _id, _t0, _h, _t, _lead in (
        ("dvere", 2.6, 16.2, "dveře na ochoz 0,9 × 2,05 m\nv zadní zdi (za křídlem, skryté)",
         [(2.9, 15.5), (LQ_DT[1], LQ_FL + LF_DH)]),
        ("ochoz", 9.0, 15.0, "ochoz +7,0 za křídlem (čárkovaně),\nza severovýchodním koncem viditelný",
         [(13.9, 14.0), (LQ_LEN + 0.8, H_WALL)])):
    EXTRA_TEXT.append((f"w-t-{_id}", *Wv(_t0, _h), _t, 3.2, INK))
    _WL(f"w-odkaz-{_id}", _lead, sw=0.6)
EXTRA_TEXT += [
    ("w-titul", WSX0 + 6, WSY0 + 4, "SZ křídlo, etapa 3: pohled z nádvoří", 6, INK),
    ("w-podtitul", WSX0 + 6, WSY0 + 15,
     "kolmo na řadu pilířů: vlevo věžička (jihozápad), vpravo severovýchodní konec křídla; P1–P5 osy pilířů z půdorysu",
     3.2, INK),
    ("w-pozn", WSX0 + 6, WSY1 - 24,
     "Předpoklady: okna 0,7 m (jedno na pole): mezipatro +4,8 / 5,8 / 6,3, patro +8,0 / 9,0 / 9,5; oblouky lomené +1,8 až\n"
     "+3,4; opěráky +6,2 až +7,0, příložky +5,4 až +6,0. Nekresleno: knihovna (stojí před patou věžičky), věž, vnitřek\n"
     "podloubí a podpora za oblouky, odvodnění. Čárkovaně: dveře do mezipatra a skryté hrany za pilířem P1.\n"
     "Dveře do dvora: práh +1,5, nadpraží +3,3; venku sedm stupňů a podesta.\n"
     "Čelo u věžičky je od +3,8 po střechu uzavřené lehkými výplněmi 0,5 m; střecha kryje i výplň u podpory.", 3.2, INK),
]
WSBX, WSBY = WSX1 - 60.0, WSY1 - 36.0                              # scale bar (2 m)
L("w-meritko", [(WSBX, WSBY), (WSBX + 2 * M1 * LQ_VK, WSBY)], sw=2.0)
for _i in range(3):
    L(f"w-meritko-{_i}", [(WSBX + M1 * LQ_VK * _i, WSBY - 2.5), (WSBX + M1 * LQ_VK * _i, WSBY + 2.5)], sw=1.0)
EXTRA_TEXT.append(("w-meritko-t", WSBX + 2 * M1 * LQ_VK + 3, WSBY - 2.5, "2 m", 3.5, INK))
print("5b: rez s m", round(LQ_S * UNIT_M, 3), "| hradba", round((LQ_CI - LQ_CO) * UNIT_M, 3), "| dvur n m",
      round(LQ_NY * UNIT_M, 3), "| okap", round(LQ_EAVE, 3), "| horni hrana rez", round(lq_hn(LQ_CI), 3), "max",
      round(LQ_HTOP, 3), "| dvere s m", round(LW_DS0 * UNIT_M, 3), round(LW_DS1 * UNIT_M, 3), "t", [round(t_, 3) for t_ in LQ_DT])

_finish_v2 = FINISH_PLAN
# ---------- section 6: entry house, cross-section square to the front at v = 90 (variant N2, navrh-r2.md 5) ----------
# Looking towards the tower: courtyard left, curtain right. Zv(u, h): u as in the plan (sketch units), h in metres,
# both scaled by DZ_K. Everything marked DZ_* is an assumption of the drawing proposal.
DZ_V = 90.0                                                        # cut: parlour, stove
DZ_EAVE, DZ_PLATE, DZ_PITCH, DZ_OV = 9.1, 0.18, 50.0, 0.4          # wall crown, wall plate, roof pitch, overhang
DZ_NT, DZ_FOUND, DZ_CHH, DZ_STH = 0.9 / UNIT_M, -1.0, 14.4, 1.9    # raising of the curtain, found. depth, chimney, stove
DZ_BEAM, DZ_HEAD = 0.4, 2.0                                        # floor beams; headroom box of the corridor
DZ_UI = _du_face_u(DZ_V, DZ_V)                                     # curtain: inner face here
_dz_cur = LineString([P(DZ_UI - 0.5, DZ_V), P(DZ_UI + 40, DZ_V)]).intersection(MAIN.buffer(0))
DZ_UO = max(_uvp(c_)[0] for c_ in getattr(_dz_cur, 'geoms', [_dz_cur])[0].coords)
DZ_UN = DZ_UI + DZ_NT                                              # outer face of the raising
assert DZ_UN <= DZ_UO + 0.5
_dz_tan = math.tan(math.radians(DZ_PITCH))
DZ_UM = (E_GABLE + DZ_UN) / 2
def dz_roof(u_):
    """height of the rafter line above u"""
    return DZ_EAVE + DZ_PLATE + min(u_ - E_GABLE, DZ_UN - u_) * UNIT_M * _dz_tan
DZ_RIDGE = dz_roof(DZ_UM)
DZ_EL = DZ_EAVE + DZ_PLATE - DZ_OV * _dz_tan                       # eaves tip
assert abs(DZ_RIDGE - 13.8) < 0.1
ZSX0, ZSY0 = QSX1 + 14, LSY0                                       # third column of frames
ZSX1, ZSY1 = ZSX0 + (FX1 - FX0), ZSY0 + 510                         # S3 above, end by the tower below
DZ_K = 1.4
ZX0, ZGY = ZSX0 + 140.0, ZSY0 + 220.0                              # x of the front face, y of courtyard level
def Zv(u_, h_): return (ZX0 + (u_ - E_GABLE) * DZ_K, ZGY - h_ * M1 * DZ_K)
def Zr(u0_, h0_, u1_, h1_): return Polygon([Zv(u0_, h0_), Zv(u1_, h0_), Zv(u1_, h1_), Zv(u0_, h1_)])
FOOTPRINT = FOOTPRINT.union(rect(ZSX0, ZSY0, ZSX1, ZSY1))
L("x-ramec", [(ZSX0, ZSY0), (ZSX1, ZSY0), (ZSX1, ZSY1), (ZSX0, ZSY1)], sw=1.0, closed=True)
if CURTAIN_VIEWS:
    _zx_xy = lambda u: P(u, DZ_V)
    _zx_wall, _zx_toe = curtain_section(Zv, _zx_xy, DZ_UO, DZ_UI, H_FOOT, H_WALL, 5.0)
    _Zground = curtain_ground_line(_zx_xy, _zx_toe, _zx_toe + 14)
    L("x-teren-vne", [Zv(*h) for h in _Zground], sw=1.5)
    curtain_dimensions("x", Zv, DZ_UO, DZ_UI, _zx_toe, 5.0, -1.65, z_toe=_Zground[0][1])
else:
    _zx_wall = Zr(DZ_UI, H_FOOT, DZ_UO, H_WALL)
NEW_BODIES += [
    ("rez6-hradba", _zx_wall, 'empty'),
    ("rez6-nadezdeni", Zr(DZ_UI, H_WALL, DZ_UN, DZ_EAVE), 'cross'),
    *([("rez6-kryti", Polygon([Zv(*p) for p in curtain_cover(DZ_UO, DZ_UN, H_WALL)]), 'cross')]
      if CURTAIN_PROFILE == "prikos" else []),
    ("rez6-celni-zed", Zr(E_GABLE, DZ_FOUND, DU_FR1, DZ_EAVE), 'cross'),
]
def _ZL(id_, pts_, **kw_): L(id_, [Zv(*p_) for p_ in pts_], **kw_)
def _zbox(id_, u0_, h0_, u1_, h1_, **kw_):
    _ZL(id_, [(u0_, h0_), (u1_, h0_), (u1_, h1_), (u0_, h1_)], closed=True, **{'sw': 1.0, **kw_})
for _i, _h in enumerate((3.8, H_WALL)):                            # timber floors
    _zbox(f"x-strop-{_i}", DU_FR1, _h - DZ_BEAM, DZ_UI, _h, fill="#ffffff")
_ZL("x-podlaha-prizemi", [(DU_FR1, 0.0), (DZ_UI, 0.0)], sw=1.5)
# roof: rafters on wall plates (the frame of the roof is not designed)
_zbox("x-pozednice-d", E_GABLE, DZ_EAVE, E_GABLE + 0.2 / UNIT_M, DZ_EAVE + DZ_PLATE, fill="#ffffff")
_zbox("x-pozednice-h", DZ_UN - 0.2 / UNIT_M, DZ_EAVE, DZ_UN, DZ_EAVE + DZ_PLATE, fill="#ffffff")
_ZL("x-krokve", [(E_GABLE - DZ_OV / UNIT_M, DZ_EL), (DZ_UM, DZ_RIDGE), (DZ_UN + DZ_OV / UNIT_M, DZ_EL)], sw=2.5)
# stove (cut) and chimney (before the cut plane, v 79.5-85.75: dashed)
_zbox("x-kamna", _du_su - DU_STW, 0.0, _du_su, DZ_STH, sw=1.5, fill="#ffffff")
_zbox("x-kamna-vnitrek", _du_su - DU_STW + 1.5, 0.2, _du_su - 1.5, DZ_STH - 0.2, sw=0.8)
DZ_CHU = (_du_cu - 0.6 / UNIT_M, _du_cu)
_zbox("x-komin", DZ_CHU[0], 0.0, DZ_CHU[1], DZ_CHH, sw=1.5, style="dashed")
# corridor +7: normal position (beyond the cut, dashed) and shifted past the chimney (before the cut, dotted)
DZ_COR = (DZ_UI - DU_CW0 - DU_CW, DZ_UI - DU_CW0)                  # as in the plan: 0.75 off the face, 1.2 m wide
DZ_CORK = (DZ_COR[0] - DU_JOG, DZ_COR[1] - DU_JOG)
assert DZ_CORK[1] <= DZ_CHU[0] + 0.01                               # past the chimney
_zbox("x-chodba", DZ_COR[0], H_WALL, DZ_COR[1], H_WALL + DZ_HEAD, style="dashed")
_zbox("x-chodba-komin", DZ_CORK[0], H_WALL, DZ_CORK[1], H_WALL + DZ_HEAD, style="dotted")
# ground and foundations
_ZL("x-teren-dvur", [(E_GABLE - 34, 0.0), (E_GABLE, 0.0)])
for _i in range(8):
    _ZL(f"x-teren-s{_i}", [(E_GABLE - 31 + 4 * _i, 0.0), (E_GABLE - 33.5 + 4 * _i, -0.4)], sw=0.8)
_ZL("x-zaklad-d", [(E_GABLE - 2, DZ_FOUND - 0.25), (DU_FR1 + 2, DZ_FOUND - 0.25)], sw=1.0, style="dashed")
_ZL("x-zaklad-h", [(DZ_UI - 2, H_FOOT - 0.25), (DZ_UO + (0 if CURTAIN_VIEWS else 2), H_FOOT - 0.25)], sw=1.0, style="dashed")
# height marks (left)
for _i, (_h, _t) in enumerate(((0.0, "±0 nádvoří"), (3.8, "+3,8 podlaha"), (H_WALL, "+7,0 podlaha / koruna hradby"),
                               (DZ_EAVE, f"{_kc(DZ_EAVE)} okap (koruna zdí)"), (DZ_RIDGE, f"{_kc(DZ_RIDGE)} hřeben"),
                               (DZ_CHH, f"{_kc(DZ_CHH)} hlava komína"))):
    _y = Zv(E_GABLE, _h)[1]
    L(f"x-kota-{_i}", [(ZSX0 + 69, _y), (ZSX0 + 79, _y)], sw=1.0)
    EXTRA_TEXT.append((f"x-kota-t{_i}", ZSX0 + 67 - len(_t) * 3.2 * 0.55, _y - 2.4, _t, 3.2, INK))
# labels: (id, x, y in frame units, text, leader to (u, h) or None)
_zxr = ZSX0 + 262
for _id, _x, _h, _t, _to in (
        ("komin", _zxr, 14.9, "komín 0,6 × 0,75 m\npřed rovinou řezu", (DZ_CHU[1], 13.3)),
        ("krov", _zxr, 12.6, "sedlová střecha 50°,\npřesah 0,4 m;\nkrov neřešen", (DZ_UN - 6, dz_roof(DZ_UN - 6))),
        ("chodba", _zxr, 10.7, "chodba +7,0", (DZ_COR[1] - 2, 8.6)),
        ("nadezdeni", _zxr, 9.2, "nadezdění hradby\n+7,0 až +9,1\n(tl. 0,9 m)", (DZ_UN - 2, 8.3)),
        ("hradba", _zxr, 6.15 if CURTAIN_VIEWS else 5.2, "hradba", (DZ_UO - 2, 6.0 if CURTAIN_VIEWS else 5.0)),
        ("kamna", _zxr, 2.6, "kachlová kamna\n≈1,9 m", (_du_su - 2, 1.5))):
    EXTRA_TEXT.append((f"x-t-{_id}", _x, Zv(E_GABLE, _h)[1], _t, 3.2, INK))
    _y = Zv(E_GABLE, _h)[1] + 2.0
    L(f"x-odkaz-{_id}", [(_x - 2, _y), Zv(*_to)], sw=0.6)
for _id, _u, _h, _t in (("jizba", DU_FR1 + 3, 1.9, "jizba"), ("p1", DU_FR1 + 3, 5.7, "ubytování"),
                        ("p2", DU_FR1 + 2, 8.9, "ubytování")):
    EXTRA_TEXT.append((f"x-t-{_id}", *Zv(_u, _h), _t, 3.2, INK))
EXTRA_TEXT += [
    ("x-t-nadvori", *Zv(E_GABLE - 30, 1.1), "nádvoří", 3.2, INK),
    ("x-t-celni", *Zv(E_GABLE - 31, 6.0), "čelní zeď\n0,78 m", 3.2, INK),
    ("x-titul", ZSX0 + 6, ZSY0 + 4, "Rychta, etapa 3: příčný řez", 6, INK),
    ("x-podtitul", ZSX0 + 6, ZSY0 + 15,
     "řez kolmo k průčelí u komína, pohled k věži: vlevo nádvoří, vpravo nadezděná jihozápadní hradba", 3.2, INK),
    ("x-pozn", ZSX0 + 6, ZGY + 24,
     "Chodba +7,0 široká 1,2 m, rámeček = podchozí výška 2,0 m: čárkovaně za řezem, tečkovaně u komína (o 0,6 m dál\n"
     "od hradby). Předpoklady (bez statického výpočtu): pozednice 0,18 m, trámy 0,4 m, nadezdění 0,9 m,\n"
     + ("hloubka založení. Terén vně: profil modelu. Okna a krov nejsou zakresleny."
        if CURTAIN_VIEWS else "hloubka založení. Terén vně hradby, okna a krov nejsou zakresleny."), 3.2, INK),
]
ZSBX, ZSBY = ZSX1 - 45.0, ZSY1 - 12.0                              # scale bar (2 m)
L("x-meritko", [(ZSBX, ZSBY), (ZSBX + 2 * M1 * DZ_K, ZSBY)], sw=2.0)
for _i in range(3):
    L(f"x-meritko-{_i}", [(ZSBX + M1 * DZ_K * _i, ZSBY - 2.5), (ZSBX + M1 * DZ_K * _i, ZSBY + 2.5)], sw=1.0)
EXTRA_TEXT.append(("x-meritko-t", ZSBX + 2 * M1 * DZ_K + 3, ZSBY - 2.5, "2 m", 3.5, INK))
print("6: rez v", DZ_V, "| hradba u", round(DZ_UI, 2), round(DZ_UO, 2), "| nadezdeni vnejsi u", round(DZ_UN, 2),
      "| sirka patra m", round((DZ_UI - DU_FR1) * UNIT_M, 3), "| okap", DZ_EAVE, "spicka", round(DZ_EL, 3), "hreben",
      round(DZ_RIDGE, 3), "| komin nad krytinou m", round(DZ_CHH - dz_roof(DZ_CHU[0]), 3), round(DZ_CHH - dz_roof(DZ_CHU[1]), 3),
      "| chodba u", [round(x_, 2) for x_ in DZ_COR], "u komina", [round(x_, 2) for x_ in DZ_CORK],
      "| podchozi +7 min m", round(min(dz_roof(DU_FR1), dz_roof(DZ_UI)) - H_WALL, 3), "| nadezdivka", round(DZ_EAVE - H_WALL, 2))

# end by the tower (same frame, same scale): developed section along the corridor (x = v) and on along the footbridge
# (x = distance along its axis), seen from the curtain side: house left, tower right. Yv(s, h).
DY_S0, DY_GTOP, DY_DH, DY_TW = 84.0, 11.0, 2.05, 22.0              # left end; gable top; gable door; drawn tower wall
DY_RLO, DY_RHI, DY_TOP = 4.0, 5.5, 14.8                            # annex lean-to: low end (sketch), high edge; break
DY_WIN, DY_TDH = (12.2, 13.6), 2.0                                 # tower window and door height as in the v2 section
DY_ST = DU_GV1 + DU_BAXIS.length                                   # tower face at the end of the footbridge
DY_HIP = DU_GV1 - (DZ_RIDGE - DY_GTOP) / _dz_tan / UNIT_M          # half hip from the gable top up to the ridge
DY_PAR = DU_GV1 - (DY_WIN[0] - DY_GTOP) / _dz_tan / UNIT_M         # half hip at the level of the window sill
YX0, YGY = ZSX0 + 150.0, ZSY0 + 480.0
def Yv(s_, h_): return (YX0 + (s_ - DY_S0) * DZ_K, YGY - h_ * M1 * DZ_K)
def Yr(s0_, h0_, s1_, h1_): return Polygon([Yv(s0_, h0_), Yv(s1_, h0_), Yv(s1_, h1_), Yv(s0_, h1_)])
NEW_BODIES += [
    ("rez6-stit", Yr(DU_GV0, DZ_FOUND, DU_GV1, DY_GTOP).difference(Yr(DU_GV0 - 1, H_WALL, DU_GV1 + 1, H_WALL + DY_DH)),
     'cross'),
    ("rez6-vez", Yr(DY_ST, DZ_FOUND, DY_ST + DY_TW, DY_TOP).difference(
        Yr(DY_ST - 1, H_WALL, DY_ST + DY_TW + 1, H_WALL + DY_TDH)), 'empty'),
]
def _YL(id_, pts_, **kw_): L(id_, [Yv(*p_) for p_ in pts_], **kw_)
def _ybox(id_, s0_, h0_, s1_, h1_, **kw_):
    _YL(id_, [(s0_, h0_), (s1_, h0_), (s1_, h1_), (s0_, h1_)], closed=True, **{'sw': 1.0, **kw_})
for _i, _h in enumerate((3.8, H_WALL)):
    _ybox(f"x-v-strop-{_i}", DY_S0, _h - DZ_BEAM, DU_GV0, _h, fill="#ffffff")
_YL("x-v-podlaha-prizemi", [(DY_S0, 0.0), (DY_ST, 0.0)], sw=1.5)
_YL("x-v-valba", [(DY_S0, DZ_RIDGE), (DY_HIP, DZ_RIDGE), (DU_GV1, DY_GTOP)], sw=2.5)
_ybox("x-v-lavka", DU_GV1, H_WALL - 0.15, DY_ST, H_WALL, sw=2.0, fill="#ffffff")
_YL("x-v-pult", [(DU_GV1, DY_RLO), (DY_ST, DY_RHI)], sw=2.5)
_ybox("x-v-okno", DY_ST - 0.6, DY_WIN[0], DY_ST + 5.0, DY_WIN[1], style="dashed", fill="#ffffff")
_YL("x-v-parapet", [(DY_PAR, DY_WIN[0]), (DY_ST - 0.6, DY_WIN[0])], sw=0.8, style="dotted")
_YL("x-v-vez-zlom", [(DY_ST, DY_TOP), (DY_ST + 8, DY_TOP), (DY_ST + 10, DY_TOP + 0.4), (DY_ST + 12, DY_TOP - 0.4),
                     (DY_ST + 14, DY_TOP), (DY_ST + DY_TW, DY_TOP)], sw=1.0)
_YL("x-v-zaklad", [(DU_GV0 - 2, DZ_FOUND - 0.25), (DU_GV1 + 2, DZ_FOUND - 0.25)], sw=1.0, style="dashed")
for _i, (_h, _t) in enumerate(((0.0, "±0 nádvoří"), (H_WALL, "+7,0 chodba, lávka, práh věže"),
                               (DY_GTOP, f"{_kc(DY_GTOP)} vrchol štítu"), (DZ_RIDGE, f"{_kc(DZ_RIDGE)} hřeben"))):
    _y = Yv(DY_S0, _h)[1]
    L(f"x-v-kota-{_i}", [(ZSX0 + 133, _y), (ZSX0 + 143, _y)], sw=1.0)
    EXTRA_TEXT.append((f"x-v-kota-t{_i}", ZSX0 + 131 - len(_t) * 3.2 * 0.55, _y - 2.4, _t, 3.2, INK))
for _id, _h, _t, _to in (("okno", 14.2, f"okno věže +12,2 až +13,6", (DY_ST + 4, 13.2)),
                         ("parapet", 12.3, "valba je ve výšce parapetu\n≈3,2 m od okna", None),
                         ("dvere-vez", 9.6, "dveře věže +7,0", (DY_ST + 8, 8.4)),
                         ("pult", 5.0, "pultová střecha přístavku,\nvysoká hrana +5,5", (DY_ST - 3, DY_RHI - 0.35))):
    _y = Yv(DY_S0, _h)[1]
    EXTRA_TEXT.append((f"x-v-t-{_id}", _zxr, _y, _t, 3.2, INK))
    if _to: L(f"x-v-odkaz-{_id}", [(_zxr - 2, _y + 2.0), Yv(*_to)], sw=0.6)
EXTRA_TEXT += [
    ("x-v-t-valba", *Yv(DY_S0, 15.2), "polovalba 50°", 3.2, INK),
    ("x-v-t-dvere", *Yv(DY_S0 + 3, 9.9), "dveře ve štítu\n0,9 × 2,05 m", 3.2, INK),
    ("x-v-t-lavka", *Yv(DU_GV1 + 2.5, 8.1), "lávka", 3.2, INK),
    ("x-v-t-lavka-m", *Yv(DU_GV1 + 2.0, 6.55), f"{(DY_ST - DU_GV1) * UNIT_M:.1f} m".replace('.', ','), 3.2, INK),
    ("x-v-t-pristavek", *Yv(DU_GV1 + 2.0, 2.2), "přístavek", 3.2, INK),
    ("x-v-t-vez", *Yv(DY_ST + 7, 3.0), "věž", 3.2, INK),
    ("x-v-titul", ZSX0 + 6, ZSY0 + 288, "Konec u věže: rozvinutý řez podél chodby a lávky", 4.5, INK),
    ("x-v-podtitul", ZSX0 + 6, ZSY0 + 296,
     "pohled od hradby do nádvoří: vlevo hlavní dům, vpravo věž; polovalba za řezem obrysem", 3.2, INK),
    ("x-v-pozn", ZSX0 + 6, ZSY1 - 14,
     "Lávka je odnímatelná. Předpoklady: spodní konec pultu u štítu +4,0 (náčrt),\n"
     "poloha okna po obvodu věže a tvar jejího zdiva se zde neřeší.", 3.2, INK),
]
print("6: konec u veze | stit", round(DU_GV0, 2), round(DU_GV1, 2), "| lavka m", round((DY_ST - DU_GV1) * UNIT_M, 3),
      "| valba od v", round(DY_HIP, 2), "| valba v urovni parapetu od okna m", round((DY_ST - DY_PAR) * UNIT_M, 3),
      "| stit pod parapetem m", round(DY_WIN[0] - DY_GTOP, 2), "| pult pod lavkou m", round(H_WALL - DY_RHI, 2))

# ---------- section 7: entry house, view of the front from the courtyard (variant N2) ----------
# Looking square to the front: tower left, library right (v mirrored). Fv(v, h): v as in the plan, h in metres.
# Assumptions (decision of the master, 1. 12. 2026): north end of the main roof = steeper hip, about 65 deg, from the
# eaves +9.1 at v = 58; eaves of the annex level at +4.0. Everything else marked DF_* is an assumption of this view.
DF_HIPN, DF_HIPV, DF_AEAVE = 65.0, 58.0, 4.0
DF_VR, DF_VL, DF_TTOP = -6.0, 200.0, 17.0                          # drawn range of v; height of the break of the tower
DF_AEND = _uvp(_wk)[1] + 0.6                                       # annex ends at the courtyard face of the workshop
_df_t = math.tan(math.radians(DF_HIPN))
DF_VN0 = DF_HIPV - (DZ_EAVE - DZ_EL) / _df_t / UNIT_M              # north hip: foot at the eaves tip
DF_VN1 = DF_HIPV + (DZ_RIDGE - DZ_EAVE) / _df_t / UNIT_M           # ... and its top: north end of the ridge
assert DF_VN1 < DY_HIP                                             # a piece of ridge remains
DF_TV = _uvp(TC)[1] - TR_O                                         # outline of the tower on the side of the house
PSX0, PSY0 = ZSX0, ZSY1 + 14                                       # below the frame of section 6
PSX1, PSY1 = ZSX1, PSY0 + 290
DF_K = 1.4
PX0, PGY = PSX1 - 12.0, PSY0 + 245.0                               # x of v = DF_VR, y of courtyard level
def Fv(v_, h_): return (PX0 - (v_ - DF_VR) * DF_K, PGY - h_ * M1 * DF_K)
def Fp(pts_): return Polygon([Fv(*p_) for p_ in pts_])
def Fr(v0_, h0_, v1_, h1_): return Fp([(v0_, h0_), (v1_, h0_), (v1_, h1_), (v0_, h1_)])
def _FL(id_, pts_, **kw_): L(id_, [Fv(*p_) for p_ in pts_], **kw_)
FOOTPRINT = FOOTPRINT.union(rect(PSX0, PSY0, PSX1, PSY1))
L("y-ramec", [(PSX0, PSY0), (PSX1, PSY0), (PSX1, PSY1), (PSX0, PSY1)], sw=1.0, closed=True)
# library as the context in front: its south end. R1-9 (master): the south gable of the lower hall stays (walls of
# phase 2 to +8.6, gable to H_RIDGE = +14.6) and the upper floor of phase 3 stands back behind it (4a: 0.7 m), so of
# the upper floor only what rises above the gable shows (heights of 4b). Corner buttress as in 4c.
_df_w = lf_west(LF_U1)
_df_lib = [(-3.0, 0.0), (62.0, 0.0), (62.0, H_EAVE), ((-3.0 + 62.0) / 2, H_RIDGE), (-3.0, H_EAVE)]   # lower hall
_df_up = [(_df_w, H_EAVE), (LF_V_Y, H_EAVE), (LF_V_Y, LS_EAVE), (LF_V_Y + _m(LS_OV), LS_EAVE),
          ((_df_w + LF_V_Y) / 2, lf_ridge(LF_U1)), (_df_w - _m(LS_OV), LS_EAVE), (_df_w, LS_EAVE)]       # upper floor
_df_but = Fr(DF_HIPV, 0.0, 69.5, H_WALL)
_df_upvis = Fp(_df_up).difference(Fp(_df_lib))                     # behind the gable
_df_front = unary_union([Fp(_df_lib), Fp(_df_up), _df_but])
DF_ROOF = Fp([(DF_VN0, DZ_EL), (DF_VN1, DZ_RIDGE), (DY_HIP, DZ_RIDGE), (DU_GV1, DY_GTOP), (DU_GV1, DZ_EL)])
DF_ANNEX = Fp([(DU_GV1, DF_AEAVE), (DY_ST, DY_RHI), (DF_AEND, DY_RHI), (DF_AEND, DF_AEAVE)])      # lean-to roof
_df_house = unary_union([Fr(DF_HIPV, 0.0, DU_GV1, DZ_EL), Fr(DU_GV1, 0.0, DF_AEND, DF_AEAVE)])
_df_tow = Fr(DF_TV, 0.0, DF_VL, DF_TTOP).difference(unary_union([_df_house, DF_ANNEX, DF_ROOF]))
NEW_BODIES += [
    ("pohled6-knihovna", Fp(_df_lib).difference(_df_but), 'solid'),
    ("pohled6-patro", _df_upvis, 'cross'),
    ("pohled6-operak", _df_but, 'solid'),
    ("pohled6-celo", _df_house.difference(_df_front), 'cross'),
    ("pohled6-vez", _df_tow, 'empty'),
]
def _fclip(id_, pts_, clip_, **kw_):
    """a line of the view, only its parts inside clip_ (frame coordinates)"""
    g_ = LineString([Fv(*p_) for p_ in pts_]).intersection(clip_)
    for j_, q_ in enumerate(getattr(g_, 'geoms', [g_])):
        if not q_.is_empty and q_.length > 0.5: L(f"{id_}-{j_}", list(q_.coords), **kw_)
for id_, g_ in (("y-strecha", DF_ROOF.difference(_df_front)), ("y-pult", DF_ANNEX)):
    for j_, q_ in enumerate(getattr(g_, 'geoms', [g_])):
        L(f"{id_}-{j_}", list(q_.exterior.coords), sw=2.0, closed=True, fill="#ffffff")
for k_ in range(1, 8):                                             # courses of the roofing
    _h = DZ_EL + (DZ_RIDGE - DZ_EL) * k_ / 8
    _fclip(f"y-strecha-s{k_}", [(-3.0, _h), (DF_AEND, _h)], DF_ROOF.difference(_df_front), sw=0.8)
_FL("y-stit-hrana", [(DU_GV1, DF_AEAVE), (DU_GV1, DZ_EL)], sw=1.0)
_FL("y-operak-hlava", [(DF_HIPV, 6.2), (69.5, 6.2)], sw=1.0)
_FL("y-lavka", [(DU_GV1, H_WALL - 0.15), (_uvp(PD)[1], H_WALL - 0.15), (_uvp(PD)[1], H_WALL), (DU_GV1, H_WALL),
                (DU_GV1, H_WALL - 0.15)], sw=1.0, closed=True, fill="#ffffff")
_FL("y-vez-zlom", [(DF_TV, DF_TTOP), (DF_TV + 25, DF_TTOP), (DF_TV + 28, DF_TTOP + 0.4), (DF_TV + 32, DF_TTOP - 0.4),
                   (DF_TV + 35, DF_TTOP), (DF_VL, DF_TTOP)], sw=1.0)
_FL("y-nadvori", [(DF_VL, 0.0), (DF_VR, 0.0)], sw=2.0)
for _i, (_h, _ty, _t) in enumerate((
        (0.0, 0.0, "±0 nádvoří"), (DF_AEAVE, 3.7, f"{_kc(DF_AEAVE)} okap přístavku"),
        (DY_RHI, 5.8, f"{_kc(DY_RHI)} hrana pultu"), (DZ_EAVE, 8.9, f"{_kc(DZ_EAVE)} okap"),
        (DY_GTOP, DY_GTOP, f"{_kc(DY_GTOP)} vrchol štítu"), (DZ_RIDGE, DZ_RIDGE - 0.1, f"{_kc(DZ_RIDGE)} hřeben"),
        (DZ_CHH, DZ_CHH + 0.2, f"{_kc(DZ_CHH)} hlava komína"),
        (H_RIDGE, 15.5, f"{_kc(H_RIDGE)} štít knihovny"),
        (lf_ridge(LF_U1), lf_ridge(LF_U1), f"{_kc(lf_ridge(LF_U1))} hřeben knihovny"))):
    _x = PSX0 + 60
    L(f"y-kota-{_i}", [(_x, Fv(0, _ty)[1]), (_x + 4, Fv(0, _ty)[1]), (_x + 9, Fv(0, _h)[1])], sw=0.6)
    EXTRA_TEXT.append((f"y-kota-t{_i}", _x - len(_t) * 3.2 * 0.55 - 2, Fv(0, _ty)[1] - 2.0, _t, 3.2, INK))
# labels: (id, v of the text's left edge, h of its top, text, leader from (v, h) to (v, h) or None)
for _id, _v, _h, _t, _lead in (
        ("polovalba", 139.0, 15.0, "polovalba 50°", [(121.0, 14.7), (103.0, 12.6)]),
        ("valba", 74.0, 15.6, "severní valba ≈65°", [(68.0, 15.15), (DF_HIPV + 13.2, 12.5)]),
        ("pult", 160.0, 7.4, "přístavek,\npultová střecha", [(150.0, 6.4), (143.0, 4.9)]),
        ("lavka", 150.0, 8.8, "lávka +7,0", [(135.0, 8.2), (120.0, 7.05)]),
        ("vez", 185.0, 12.5, "věž", None),
        ("dum", 95.0, -0.5, "hlavní dům", None),
        ("knihovna", 47.0, 2.9, "knihovna,\njižní konec", None),
        ("patro", 22.0, 17.9, "patro (etapa 3)\nza štítem", [(17.0, 17.0), (22.0, 15.7)]),
        ("operak", 54.0, -0.5, "nárožní opěrák", [(54.5, -0.6), (63.0, 0.8)])):
    EXTRA_TEXT.append((f"y-t-{_id}", *Fv(_v, _h), _t, 3.2, INK))
    if _lead: _FL(f"y-odkaz-{_id}", _lead, sw=0.6)
TOP_TEXT = (*globals().get('TOP_TEXT', ()), "y-t-knihovna")       # above the filled silhouette of the library
EXTRA_TEXT += [
    ("y-titul", PSX0 + 6, PSY0 + 4, "Rychta, etapa 3: pohled z nádvoří", 6, INK),
    ("y-podtitul", PSX0 + 6, PSY0 + 15,
     "kolmo na průčelí: vlevo věž, vpravo knihovna (zjednodušeně: jižní štít spodní lodi, patro etapy 3 za ním)",
     3.2, INK),
    ("y-pozn", PSX0 + 6, PSY1 - 28,
     "Předpoklady: severní valba ≈65° od okapu +9,1; okap přístavku vodorovný +4,0; pult stoupá\n"
     "k věži nejvýš na +5,5; dveře vysoké 2,05 m; osy oken; okno přístavku s parapetem +1,5. Okna: 0,5 × 0,9 m od\n"
     "+1,5; lomená 0,7 m na +4,8 / 5,8 / 6,3 a +7,7 / 8,2 / 8,6. Nekresleno: dílna, střecha nad klínem, okno věže.", 3.2, INK),
]
# windows and doors of the front (navrh-r2.md 5.4) and the head of the chimney. Axes: over the door and in the
# middle of the parlour; annex window between the gable and its door. DF_DH and the axes are assumptions.
DF_DH = 2.05                                                       # door height, as the door in the gable
DF_AXH, DF_AXJ = (70.0 + 79.0) / 2, (DU_PV1 + DU_GV0) / 2          # axis of the main door, of the parlour
DF_AXA, DF_ASILL = 130.0, 1.5                                      # annex window: axis, sill
DF_SW, DF_SH, DF_LW = _m(0.5), 0.9, _m(0.7)                        # small window; pointed window width
DF_L1, DF_L2 = (4.8, 5.8, 6.3), (7.7, 8.2, 8.6)                    # sill, springing, apex on +3.8 and +7.0
assert DF_L2[2] <= DZ_EAVE - 0.2 and DF_L2[2] < DZ_EL             # R1-9: upper windows below the roof overhang
_df_open = [(f"y-dvere-{n_}", [(v0_, 0.0), (v1_, 0.0), (v1_, DF_DH), (v0_, DF_DH)])
            for n_, (_, v0_, v1_, _h) in zip(("hlavni", "pristavek"), DU_DOORS)]
_df_open += [(f"y-okno-{n_}", [(c_ - DF_SW / 2, s_), (c_ + DF_SW / 2, s_), (c_ + DF_SW / 2, s_ + DF_SH),
                               (c_ - DF_SW / 2, s_ + DF_SH)])
             for n_, c_, s_ in (("jizba-0", DF_AXJ, 1.5), ("pristavek", DF_AXA, DF_ASILL))]
_df_open += [(f"y-okno-{n_}-{k_}", _clancet(c_, DF_LW, *h_))
             for k_, h_ in ((1, DF_L1), (2, DF_L2)) for n_, c_ in (("sin", DF_AXH), ("jizba", DF_AXJ))]
_df_holes = unary_union([Fp(q_) for _, q_ in _df_open])
assert _df_holes.intersection(_df_front).area < 1e-6 and _df_holes.difference(_df_house).area < 1e-6   # all on the wall
NEW_BODIES = [(n_, g_.difference(_df_holes), s_) if n_ == "pohled6-celo" else (n_, g_, s_) for n_, g_, s_ in NEW_BODIES]
for id_, q_ in _df_open:
    _FL(id_, q_, sw=1.5, closed=True, fill="#ffffff")
DF_CH = (DU_CHV0, DU_CHV1)                                         # chimney: behind the roof, only its head shows
assert DF_VN1 < DF_CH[0] and DF_CH[1] < DY_HIP                     # behind the ridge
_FL("y-komin", [(DF_CH[0], DZ_RIDGE), (DF_CH[0], DZ_CHH), (DF_CH[1], DZ_CHH), (DF_CH[1], DZ_RIDGE)], sw=1.5,
    closed=True, fill="#ffffff")
for _id, _v, _t in (("dvere-hlavni", 78.0, "dveře"), ("dvere-pristavek", 156.0, "dveře")):
    EXTRA_TEXT.append((f"y-t-{_id}", *Fv(_v, -0.5), _t, 3.2, INK))
EXTRA_TEXT.append(("y-t-komin", *Fv(106.0, 15.1), "hlava komína", 3.2, INK))
_FL("y-odkaz-komin", [(90.0, 14.85), (DF_CH[1] + 0.5, 14.2)], sw=0.6)
print("7: okna a dvere | osy v", DF_AXH, round(DF_AXJ, 2), DF_AXA, "| hrot +7 oken", DF_L2[2], "spicka okapu",
      round(DZ_EL, 3), "| komin nad hrebenem m", round(DZ_CHH - DZ_RIDGE, 3), "| od operaku m",
      round((DF_AXH - DF_LW / 2 - 69.5) * UNIT_M, 2))
PSBX, PSBY = PSX1 - 45.0, PSY1 - 10.0                              # scale bar (2 m)
L("y-meritko", [(PSBX, PSBY), (PSBX + 2 * M1 * DF_K, PSBY)], sw=2.0)
for _i in range(3):
    L(f"y-meritko-{_i}", [(PSBX + M1 * DF_K * _i, PSBY - 2.5), (PSBX + M1 * DF_K * _i, PSBY + 2.5)], sw=1.0)
EXTRA_TEXT.append(("y-meritko-t", PSBX + 2 * M1 * DF_K + 3, PSBY - 2.5, "2 m", 3.5, INK))
print("7: pohled | severni valba v", round(DF_VN0, 2), round(DF_VN1, 2), "| hreben v", round(DF_VN1, 2), round(DY_HIP, 2),
      "delka m", round((DY_HIP - DF_VN1) * UNIT_M, 2), "| pristavek v", DU_GV1, round(DF_AEND, 2), "| vez obrys od v",
      round(DF_TV, 2), "| hreben domu", round(DZ_RIDGE, 3), "knihovny", round(lf_ridge(LF_U1), 3))

# ---------- review 1, R1-4: neutral labels in v3 (the wording of v1/v2 stays frozen in the older scripts) ----------
_NEUTRAL = {"e0-studna-t": "studna", "t-p2-t": "světnice", "t-p3-t": "pracovna"}
assert set(_NEUTRAL) <= {t_[0] for t_ in EXTRA_TEXT}
EXTRA_TEXT = [(t_[0], t_[1], t_[2], _NEUTRAL.get(t_[0], t_[3]), *t_[4:]) for t_ in EXTRA_TEXT]

def FINISH_PLAN():
    """legend of the dashed upper outlines and the mezzanine detail"""
    x_, y_ = LEGEND_ANCHOR[0], LEGEND_ANCHOR[1] + 51 + 12 * len(EXTRA_LEGEND)
    EXTRA_LEGEND.extend([None] * 3); _finish_v2(); del EXTRA_LEGEND[-3:]
    for id_, dy_, sw_, txt_ in (
            ("leg-patro", 0, 3.0, "obrysy výše: patro knihovny, patro SZ křídla +7\n"
                                  "a úroveň +7 v Rychtě (chodba, pavlač, lávka)"),
            ("leg-mezipatro", 24, 1.0, "u věžičky: vnitřní schody, podesta a průchod do mezipatra +3,8")):
        L(id_, [(x_, y_ + dy_ + 3.5), (x_ + 22, y_ + dy_ + 3.5)], sw=sw_, style="dashed")
        EXTRA_TEXT.append((id_ + "-t", x_ + 28, y_ + dy_ - 1, txt_, 7, INK))

# ---------- section 8 (fix-r1, R1-1a/b): way from the wall walk through the stair turret to the library ----------
# Decision of the master, 1. 12. 2026 (variant A): the opening is in the diagonal face of the turret shaft turned to
# the wall walk, square to it, towards the newel. (w, t): along that face, from the newel axis outwards.
RT_A, RT_E = (-math.sqrt(0.5), -math.sqrt(0.5)), (math.sqrt(0.5), -math.sqrt(0.5))     # (u, v) directions
RT_W = 0.9 / UNIT_M                                                # width of the opening
RT_H0, RT_H1 = H_WALL, H_WALL + 2.05                               # threshold = wall walk, lintel
RT_BM0, RT_BM1 = H_SUP0, H_SUP0 + 0.3                              # beam, floor of the superstructure
def rt_uv(w_, t_): return (TUR_C[0] + RT_A[0] * t_ + RT_E[0] * w_, TUR_C[1] + RT_A[1] * t_ + RT_E[1] * w_)
def rt_xy(w_, t_): return P(*rt_uv(w_, t_))
def rt_strip(t0_, t1_, hw_=RT_W / 2):
    return Polygon([rt_xy(w_, t_) for w_, t_ in ((-hw_, t0_), (hw_, t0_), (hw_, t1_), (-hw_, t1_))])
RT_SHAFT, RT_WELL = uoct(TUR_C, TUR_R), ucirc(TUR_C, TUR_r)
RT_OPEN = _largest(rt_strip(0.0, TW + 0.01).intersection(RT_SHAFT).difference(RT_WELL))
RT_JAMB = TUR_R * math.sin(math.pi / 8) - RT_W / 2
assert RT_JAMB > 0.2 / UNIT_M and RT_OPEN.distance(RT_WELL) < 1e-6
def rt_t(oct_, w_=0.0):
    """t from - to of the outline oct_ along the line parallel to the axis at offset w_"""
    s_ = LineString([rt_xy(w_, -60), rt_xy(w_, 60)]).intersection(oct_)
    ts_ = [(_uvp(c_)[0] - TUR_C[0]) * RT_A[0] + (_uvp(c_)[1] - TUR_C[1]) * RT_A[1] for c_ in s_.coords]
    return min(ts_), max(ts_)
RT_SUP = uoct((CXT, TUR_C[1]), SW_ / math.cos(math.pi / 8))           # body of the superstructure
RT_BEAM = uoct((CXT, TUR_C[1]), (SW_ + 1) / math.cos(math.pi / 8))    # its beams reach 1 unit further
RT_TS, RT_TB = rt_t(RT_SUP), rt_t(RT_BEAM)
_rt_cr = LineString([rt_xy(0, TW), rt_xy(0, 45)]).intersection(MAIN.buffer(0))
RT_TC = rt_t(getattr(_rt_cr, 'geoms', [_rt_cr])[0].buffer(0.01))[1]   # outer edge of the crown on the axis
# R1-1a-2: beam +8.0..8.3 and floor are cut over the walk, in the opening and above the steps; trimmers carry the ends
RT_TH0, RT_DTH, RT_NSTEP = -130.0, 19.0, 7                         # steps (R1-1a-3): first riser, tread angle (u, v)
RT_TH1 = RT_TH0 + (RT_NSTEP - 1) * RT_DTH                          # top riser = edge of the floor
RT_THA = -135.0 - math.degrees(math.asin(RT_W / 2 / TUR_r))        # far edge of the entry
RT_NR = 1.6                                                        # newel (as in the plan of phase 2)
def rt_pol(th_, r_): return P(TUR_C[0] + r_ * math.cos(math.radians(th_)), TUR_C[1] + r_ * math.sin(math.radians(th_)))
RT_SECT = Polygon([rt_pol(RT_THA + (RT_TH1 - RT_THA) * k_ / 40, TUR_r) for k_ in range(41)]
                  + [rt_pol(RT_TH1 + (RT_THA - RT_TH1) * k_ / 40, RT_NR) for k_ in range(41)])
# walk profile at +7: the crown from the wing door up to the far jamb of the opening, and the strip before the opening
def _rt_nw(s_, n_): return _along(_along(LW_NWP, LW_NWD, s_), LW_NWN, n_)
RT_CROWN = Polygon([_rt_nw(s_, n_) for s_, n_ in ((-8, 0.2), (LW_DS1 + 2, 0.2), (LW_DS1 + 2, -16), (-8, -16))]
                   ).intersection(MAIN.buffer(0))
_rt_side = Polygon([rt_xy(w_, t_) for w_, t_ in ((RT_W / 2, -40), (RT_W / 2, 60), (-60, 60), (-60, -40))])
RT_PROF = unary_union([RT_CROWN, rt_strip(TW, RT_TC)]).intersection(_rt_side).difference(RT_SHAFT)
RT_NOTCH = _largest(RT_BEAM.difference(RT_SHAFT).intersection(RT_PROF))
RT_CUT = unary_union([RT_NOTCH, rt_strip(0.0, TW + 0.02), RT_SECT]          # the entry strip runs on to the newel: the
                     ).intersection(RT_BEAM).difference(ucirc(TUR_C, RT_NR))  # walker turns there under the opening
RT_PLATE = RT_BEAM.difference(RT_CUT).difference(ucirc(TUR_C, RT_NR))
RT_PLATE = unary_union([g_ for g_ in getattr(RT_PLATE, 'geoms', [RT_PLATE]) if g_.area > 1.0])     # no slivers
RT_TRW = 1.5                                                       # trimmer width (0.18 m)
RT_TRIM = RT_CUT.buffer(RT_TRW, join_style=2).difference(RT_CUT).intersection(RT_PLATE)
RT_TRIMAX = RT_CUT.buffer(RT_TRW / 2, join_style=2).exterior.intersection(RT_PLATE)   # axes of the trimmers
assert RT_PLATE.intersection(RT_PROF).area < 0.05 and RT_TRIM.intersection(RT_PROF).area < 0.05
def rt_ivals(g_, w_=0.0):
    """t intervals of the geometry g_ on the line parallel to the axis at offset w_"""
    s_ = LineString([rt_xy(w_, -60), rt_xy(w_, 60)]).intersection(g_)
    out_ = []
    for h_ in getattr(s_, 'geoms', [s_]):
        if h_.is_empty or h_.length < 0.05: continue
        ts_ = [(_uvp(c_)[0] - TUR_C[0]) * RT_A[0] + (_uvp(c_)[1] - TUR_C[1]) * RT_A[1] for c_ in h_.coords]
        out_.append((min(ts_), max(ts_)))
    return sorted(out_)
L("e3-vez-otvor", list(RT_OPEN.exterior.coords), sw=2.0, style="dashed", closed=True)           # +7: above the cut
L("e3-vez-otvor-odkaz", [(-24.0, -261.0), rt_xy(0.0, TW)], sw=0.8)
EXTRA_TEXT.append(("e3-vez-otvor-t", -36.9, -270.2, "vstup z\nochozu +7", 3.5, INK))
# detail frame of the turret, above the third column of frames
KSX0, KSY1 = QSX1 + 14, LSY0 - 14
KSX1, KSY0 = KSX0 + (FX1 - FX0), KSY1 - 430
FOOTPRINT = FOOTPRINT.union(rect(KSX0, KSY0, KSX1, KSY1))
L("k-ramec", [(KSX0, KSY0), (KSX1, KSY0), (KSX1, KSY1), (KSX0, KSY1)], sw=1.0, closed=True)
# A: section along the axis of the opening, outside (wall walk) left, newel and far wall right
KAK, KA_H = 3.0, 6.0                                               # scale; lowest drawn height
KAX, KAY = KSX0 + 150.0, KSY0 + 178.0                              # x of the newel axis, y of KA_H
def Kv(t_, h_): return (KAX - t_ * KAK, KAY - (h_ - KA_H) * M1 * KAK)
def Kr(t0_, h0_, t1_, h1_): return Polygon([Kv(t0_, h0_), Kv(t1_, h0_), Kv(t1_, h1_), Kv(t0_, h1_)])
def _KL(id_, pts_, **kw_): L(id_, [Kv(*p_) for p_ in pts_], **kw_)
def _kbox(id_, t0_, h0_, t1_, h1_, **kw_):
    _KL(id_, [(t0_, h0_), (t1_, h0_), (t1_, h1_), (t0_, h1_)], closed=True, **{'sw': 1.0, **kw_})
NEW_BODIES += [
    ("rez8-ochoz", Kr(TW, KA_H, RT_TC, RT_H0), 'empty'),
    ("rez8-drik", unary_union([Kr(TUR_r, KA_H, TW, RT_H0), Kr(-TW, KA_H, -TUR_r, RT_BM0)]), 'solid'),
    ("rez8-vreteno", Kr(-1.6, KA_H, 1.6, RT_BM0), 'solid'),
]
_KL("k-a-podlaha7", [(1.6, RT_H0), (TUR_r, RT_H0)], sw=1.5)
RT_AXPL = rt_ivals(RT_PLATE.union(ucirc(TUR_C, RT_NR).intersection(RT_BEAM)))   # beam left on the axis
for _i, (_a, _b) in enumerate(RT_AXPL):
    _kbox(f"k-a-tram-{_i}", _a, RT_BM0, _b, RT_BM1, fill="#ffffff")
for _nm, _t, _h in (("blizsi", RT_TS[1], RT_H1), ("dalsi", RT_TS[0], RT_BM1)):  # near wall opened up to the lintel
    _KL(f"k-a-nadstavba-{_nm}", [(_t, _h), (_t, 10.9)], sw=2.0)
_KL("k-a-nadpraz", [(RT_TS[1] - 0.8, RT_H1), (RT_TS[1] + 0.8, RT_H1)], sw=3.0)
_KL("k-a-zlom", [(RT_TS[1], 10.9), (2.0, 10.9), (1.0, 11.05), (-1.0, 10.75), (-2.0, 10.9), (RT_TS[0], 10.9)], sw=1.0)
_kbox("k-a-otvor", TUR_r, RT_H0, RT_TS[1], RT_H1, sw=2.0, style="dashed")          # clear passage 0.9 x 2.05
for _i, (_h, _t) in enumerate(((RT_H0, "+7,0 ochoz, práh"), (RT_BM0, "+8,0 trám"), (RT_BM1, "+8,3 podlaha nadstavby"),
                               (RT_H1, f"+{RT_H1:.2f} nadpraží".replace('.', ',')))):
    _y = Kv(0, _h)[1]
    L(f"k-a-kota-{_i}", [(KSX0 + 64, _y), (KSX0 + 72, _y)], sw=1.0)
    EXTRA_TEXT.append((f"k-a-kota-t{_i}", KSX0 + 62 - len(_t) * 3.0 * 0.55, _y - 2.2, _t, 3.0, INK))
for _id, _t, _h, _s in (("ochoz", 21.5, 7.45, "ochoz"), ("vreteno", -2.5, 7.55, "vřeteno"),
                        ("nadstavba", 8.5, 10.45, "nadstavba"), ("otvor", 12.5, 9.8, "průchod 0,9 × 2,05")):
    EXTRA_TEXT.append((f"k-a-t-{_id}", *Kv(_t, _h), _s, 3.0, INK))
_KL("k-a-odkaz-otvor", [(11.5, 9.55), (TW - 1.0, RT_H1)], sw=0.6)
EXTRA_TEXT += [
    ("k-titul", KSX0 + 6, KSY0 + 4, "Věžička: z ochozu do knihovny", 6, INK),
    ("k-a-titul", KSX0 + 6, KSY0 + 17, "A. řez osou nového otvoru: vlevo ochoz, vpravo vřeteno", 3.6, INK),
    ("k-pozn", KSX0 + 6, KSY1 - 24,
     "Bez statického výpočtu. Otvor v severní šikmé stěně dříku, osa kolmo na stěnu do středu vřetene.\n"
     "Schody uvnitř dříku pod +7,0 nejsou v tomto řezu zakreslené.", 3.2, INK),
]
# B: plan at the floor of the superstructure (+8.0..8.3), turned as the main plan: cut, trimmers, walk profile
KBK, KBR = 2.6, 27.0                                               # scale; radius of the drawn detail
KBC = P(*TUR_C)
KBX, KBY = KSX0 + 286.0, KSY0 + 118.0
def KB(q_): return (KBX + (q_[0] - KBC[0]) * KBK, KBY + (q_[1] - KBC[1]) * KBK)
RT_DISC = Point(KBC).buffer(KBR)
def _kbl(id_, g_, **kw_):
    """boundary or line g_ (plan coordinates) clipped to the disc of the detail"""
    g_ = g_.boundary if g_.geom_type.endswith('Polygon') else g_
    g_ = g_.intersection(RT_DISC)
    for j_, q_ in enumerate(getattr(g_, 'geoms', [g_])):
        if not q_.is_empty and q_.length > 0.2: L(f"{id_}-{j_}", [KB(c_) for c_ in q_.coords], **kw_)
_rt_ring = RT_SHAFT.difference(RT_WELL).difference(RT_OPEN)
NEW_BODIES += [("rez8-b-drik", affine_transform(_rt_ring, [KBK, 0, 0, KBK, KBX - KBC[0] * KBK, KBY - KBC[1] * KBK]),
                'solid')]
NEW_BODIES += [("rez8-b-podlaha", affine_transform(RT_PLATE.intersection(RT_WELL), [KBK, 0, 0, KBK, KBX - KBC[0] * KBK,
                                                                              KBY - KBC[1] * KBK]), 'h45')]
_kbl("k-b-koruna", MAIN.buffer(0), sw=0.8)
_kbl("k-b-tram", RT_PLATE, sw=1.0)
_kbl("k-b-vyrez", RT_CUT, sw=1.0, style="dashed")
_kbl("k-b-vymena", RT_TRIMAX, sw=3.5)
_kbl("k-b-profil", RT_PROF.difference(RT_BEAM.difference(RT_SHAFT)), sw=0.8, style="dotted")
_kbl("k-b-stena", RT_SUP.boundary.difference(RT_CUT.buffer(0.05)), sw=2.0)
L("k-b-vreteno", [KB(c_) for c_ in ucirc(TUR_C, RT_NR).exterior.coords], sw=1.5, closed=True)
_rt_on = RT_TRIMAX.intersection(_rt_ring.buffer(0.01))             # one mark on every run of a trimmer over the wall
_rt_pads = [h_.interpolate(0.5, normalized=True) for h_ in getattr(_rt_on, 'geoms', [_rt_on]) if h_.length > 1.0]
for j_, q_ in enumerate(_rt_pads):
    _c = KB((q_.x, q_.y))
    L(f"k-b-ulozeni-{j_}", [(_c[0] - 1.5, _c[1] - 1.5), (_c[0] + 1.5, _c[1] - 1.5), (_c[0] + 1.5, _c[1] + 1.5),
                            (_c[0] - 1.5, _c[1] + 1.5)], sw=1.0, closed=True, fill=INK)
_rt_radial = LineString([rt_pol(RT_TH1 - 5.0, RT_NR + 4.0), rt_pol(RT_TH1 + 12.0, RT_NR + 4.0)]
                        ).intersection(RT_TRIMAX)                    # a point on the trimmer along the top edge of the floor
_rt_radial = getattr(_rt_radial, 'geoms', [_rt_radial])[0]
for _id, _x, _y, _s, _from, _to in (                              # label, leader start and end
        ("vymena", 316.0, 172.0, "výměny (0,18 m),\n■ uložení na dříku", (320.0, 171.0), _rt_radial),
        ("vyrez", 316.0, 40.0, "výřez trámu\nnad ochozem", (315.0, 44.0), RT_NOTCH.representative_point()),
        ("schody", 206.0, 180.0, "otvor v podlaze\nnad schody", (232.0, 179.0), Point(rt_pol(-75.0, 6.5)))):
    EXTRA_TEXT.append((f"k-b-t-{_id}", KSX0 + _x, KSY0 + _y, _s, 3.0, INK))
    L(f"k-b-odkaz-{_id}", [(KSX0 + _from[0], KSY0 + _from[1]), KB((_to.x, _to.y))], sw=0.6)
EXTRA_TEXT += [
    ("k-b-titul", KSX0 + 206, KSY0 + 17, "B. půdorys v podlaze nadstavby", 3.6, INK),
    ("k-b-t-popis", KSX0 + 206, KSY0 + 24,
     "plně dřík pod podlahou, šrafa zbylá podlaha,\nčárkovaně výřez, tečkovaně profil ochozu", 3.0, INK),
]
# R1-1a-3: seven steps +7.0 -> +8.3 round the newel, in plan B and in C, a section developed along the walking line
RT_RISE = (RT_BM1 - RT_H0) / RT_NSTEP
RT_RW = (RT_NR + TUR_r) / 2                                        # walking line: middle of the flight
RT_TREAD = RT_RW * math.radians(RT_DTH)
assert RT_TREAD >= 0.22 / UNIT_M and (TUR_r - RT_NR) >= 0.9 / UNIT_M
RT_RISERS = [RT_TH0 + k_ * RT_DTH for k_ in range(RT_NSTEP)]
for k_, th_ in enumerate(RT_RISERS):
    L(f"k-b-stupen-{k_}", [KB(rt_pol(th_, RT_NR)), KB(rt_pol(th_, TUR_r))], sw=1.0)
    if k_ in (0, RT_NSTEP - 1):
        _q = KB(rt_pol(th_ + (9.5 if k_ == 0 else -9.5), TUR_r - 2.6))           # between its neighbours
        EXTRA_TEXT.append((f"k-b-stupen-t{k_}", _q[0] - 0.9, _q[1] - 1.9, str(k_ + 1), 3.0, INK))
_rt_wl = [KB(rt_pol(-135.0 + (RT_TH1 + 135.0) * k_ / 30, RT_RW)) for k_ in range(31)]
L("k-b-vystupnice", [KB(rt_xy(0.0, RT_TC - 2.0))] + _rt_wl, sw=1.0, style="dotted")
_chevron("k-b-vystupnice-hrot", _rt_wl[-1], _unit(_rt_wl[-3], _rt_wl[-1]), 5, INK, 1.0)
# C: developed section; s = distance walked from a point of the crown before the opening to the wall of the way out
RT_S0T = 19.0                                                      # t of the start on the axis
RT_STURN = RT_S0T - RT_RW                                          # walking line reached on the axis (th = -135)
def rt_s(th_): return RT_STURN + RT_RW * math.radians(th_ + 135.0)
RT_UEXIT = CXT + SW_                                               # face of the superstructure towards the library
RT_SEND = rt_s(0.0) + (RT_UEXIT - (TUR_C[0] + RT_RW))              # arc to the axis of the way out, then straight
KCK, KC_H = 4.5, 6.4
KCX, KCY = KSX0 + 80.0, KSY0 + 378.0
def KC(s_, h_): return (KCX + s_ * KCK, KCY - (h_ - KC_H) * M1 * KCK)
def _KCL(id_, pts_, **kw_): L(id_, [KC(*p_) for p_ in pts_], **kw_)
RT_PROFILE = [(0.0, RT_H0)]
for k_, th_ in enumerate(RT_RISERS):
    RT_PROFILE += [(rt_s(th_), RT_H0 + k_ * RT_RISE), (rt_s(th_), RT_H0 + (k_ + 1) * RT_RISE)]
RT_PROFILE.append((RT_SEND, RT_BM1))
assert abs(RT_PROFILE[-2][1] - RT_BM1) < 1e-9 and rt_s(RT_TH1) < RT_SEND
_KCL("k-c-schody", RT_PROFILE, sw=2.5)
_KCL("k-c-podchod", [(s_, h_ + 2.0) for s_, h_ in RT_PROFILE], sw=0.8, style="dotted")
RT_SLIN = RT_S0T - RT_TS[1]                                        # near wall of the superstructure on the way in
_KCL("k-c-stena-vstup", [(RT_SLIN, RT_H1), (RT_SLIN, 10.5)], sw=2.0)
_KCL("k-c-nadpraz", [(RT_SLIN - 0.7, RT_H1), (RT_SLIN + 0.7, RT_H1)], sw=3.0)
RT_XH = H_SUP0 + 0.45 + LF_DH          # R1-1b-1: lintel of the way out, 2.05 above the landing +8.45 = +10.50
_KCL("k-c-stena-vystup", [(RT_SEND, RT_XH), (RT_SEND, 10.75)], sw=2.0)
_KCL("k-c-vystup", [(RT_SEND, RT_BM1), (RT_SEND, RT_XH)], sw=1.0, style="dashed")           # the opening, 2.05 high
_KCL("k-c-vystup-nadpraz", [(RT_SEND - 0.7, RT_XH), (RT_SEND + 0.7, RT_XH)], sw=3.0)
for _i, (_s, _txt) in enumerate(((RT_S0T - TW, "líc dříku"), (RT_STURN, "osa vstupu"))):
    _KCL(f"k-c-znak-{_i}", [(_s, RT_H0 - 0.05), (_s, RT_H0 - 0.25)], sw=1.0)
    EXTRA_TEXT.append((f"k-c-znak-t{_i}", KC(_s, 0)[0] - len(_txt) * 3.0 * 0.55 / 2, KC(0, RT_H0 - 0.3)[1], _txt, 3.0, INK))
for _i, (_h, _txt) in enumerate(((RT_H0, "+7,0"), (RT_BM1, "+8,3"), (RT_H1, "+9,05"))):
    _y = KC(0, _h)[1]
    L(f"k-c-kota-{_i}", [(KSX0 + 66, _y), (KSX0 + 74, _y)], sw=1.0)
    EXTRA_TEXT.append((f"k-c-kota-t{_i}", KSX0 + 64 - len(_txt) * 3.0 * 0.55, _y - 2.2, _txt, 3.0, INK))
EXTRA_TEXT += [
    ("k-c-titul", KSX0 + 6, KSY0 + 214, "C. rozvinutý řez po výstupní čáře: z ochozu po podlahu nadstavby", 3.6, INK),
    ("k-c-t-nadpraz", *KC(RT_SLIN + 1.5, 9.25), "nadpraží", 3.0, INK),
    ("k-c-t-vystup", *KC(RT_SEND + 1.5, 10.5), "výstup, nadpraží +10,50", 3.0, INK),
    ("k-c-t-podchod", *KC(RT_STURN + 2.0, 10.55), "tečkovaně 2,0 m nad nášlapem", 3.0, INK),
    ("k-c-t-popis", KSX0 + 262, KSY0 + 262,
     f"{RT_NSTEP} stupňů po {RT_RISE:.3f} m\nnášlap {RT_TREAD * UNIT_M:.2f} m na výstupní čáře\n"
     f"(poloměr {RT_RW * UNIT_M:.2f} m)\nšířka ramene {(TUR_r - RT_NR) * UNIT_M:.2f} m\n"
     f"vstupní otvor {RT_W * UNIT_M:.2f} m".replace('.', ','), 3.2, INK),
]
# R1-1b-1: the way out on the face of the superstructure towards the library (axis of the gable door, same width)
RT_XV = (LF_DV - LF_DW / 2, LF_DV + LF_DW / 2)
L("e3-vez-vystup", [P(RT_UEXIT, RT_XV[0]), P(RT_UEXIT, RT_XV[1])], sw=3.0, style="dashed")            # above the cut
_NL("s-r1-vystup", [(RT_UEXIT, RT_BM1), (RT_UEXIT, RT_XH)], sw=3.5)                                   # seen edge-on
_NL("s-r1-vystup-nadpraz", [(RT_UEXIT - 1.2, RT_XH), (RT_UEXIT + 1.2, RT_XH)], sw=2.0)
_x = Nv(NU1, 0)[0] + 12
L("s-odkaz-r1-vystup", [(_x - 2, Nv(0, 11.0)[1]), Nv(RT_UEXIT, 10.3)], sw=0.6)       # slot between eaves and gable
EXTRA_TEXT.append(("s-t-r1-vystup", _x, Nv(0, 11.0)[1] - 2.0, "výstup z věžičky +8,3: šířka 0,9 m,\ndo +10,50 (2,05 m nad podestou)", 3.2, INK))
_cbox("c-r1-vystup", RT_UEXIT - 0.8, RT_BM1, RT_UEXIT, RT_XH, sw=1.0, style="dashed")                 # edge-on, hidden
assert abs(RT_XH - 10.5) < 1e-9
print("R1-1b-1: nadprazi kridlo", LQ_FL + LF_DH, "| stit", H_EAVE + LF_DH, "| vystup z vezicky", RT_XH,
      "| rezervy: vazny tram kridla", round(LQ_CR - (LQ_FL + LF_DH), 3), "okap horni zdi", round(LS_EAVE - (H_EAVE + LF_DH), 3),
      "| podchod od podesty +8,45 pod vystupem", round(RT_XH - (H_SUP0 + 0.45), 3), "pod stitem",
      round(H_EAVE + LF_DH - (H_SUP0 + 0.45), 3))
print("R1-1a-3: stupne", RT_NSTEP, "po", round(RT_RISE, 4), "| naslap m", round(RT_TREAD * UNIT_M, 3), "| polomer vystupni cary m",
      round(RT_RW * UNIT_M, 3), "| sirka m", round((TUR_r - RT_NR) * UNIT_M, 3), "| risery th", RT_RISERS, "| delka po vystup m",
      round(RT_SEND * UNIT_M, 2), "| podlaha nad stupni (musi byt 0 m2)", round(RT_PLATE.intersection(Polygon(
      [rt_pol(RT_THA + (RT_TH1 - RT_THA) * k_ / 40, TUR_r - 0.05) for k_ in range(41)]
      + [rt_pol(RT_TH1 + (RT_THA - RT_TH1) * k_ / 40, RT_NR + 0.05) for k_ in range(41)])).area * UNIT_M ** 2, 5))
# longitudinal sketch of the north end (s frame), seen from outside: the opening in the diagonal face
RT_SU = sorted(rt_uv(w_, TW)[0] for w_ in (-RT_W / 2, RT_W / 2))
_NL("s-r1-otvor", [(RT_SU[0], RT_BM0), (RT_SU[0], RT_H0), (RT_SU[1], RT_H0), (RT_SU[1], RT_BM0)], sw=2.0)
_NL("s-r1-otvor-horni", [(RT_SU[0], RT_BM0), (RT_SU[0], RT_H1), (RT_SU[1], RT_H1), (RT_SU[1], RT_BM0)], sw=2.0,
    closed=True, fill="#ffffff")                                   # beam and floor are cut here
RT_NU = [_uvp(c_)[0] for c_ in RT_NOTCH.exterior.coords]
_NL("s-r1-vyrez", [(min(RT_NU), RT_BM0), (min(RT_NU), RT_H1), (RT_SU[0], RT_H1)], sw=1.0, style="dashed")
_x = Nv(NU0, 0)[0] - 4
_t7 = "+7,0 vstup z ochozu"
L("s-kota-r1-vstup", [(_x, Nv(0, 6.45)[1]), (_x + 4, Nv(0, 6.45)[1]), Nv(RT_SU[0], RT_H0)], sw=0.6)
EXTRA_TEXT.append(("s-kota-t-r1-vstup", _x - len(_t7) * 3.2 * 0.55 - 3, Nv(0, 6.45)[1] - 2.0, _t7, 3.2, INK))
print("R1-1a-2: schody th", RT_TH0, RT_TH1, "vstup od", round(RT_THA, 1), "| vyrez nad ochozem m2",
      round(RT_NOTCH.area * UNIT_M ** 2, 3), "| vyriznuto celkem m2", round(RT_CUT.area * UNIT_M ** 2, 3), "| zbyva m2",
      round(RT_PLATE.area * UNIT_M ** 2, 3), "| dily", [(round(g_.area * UNIT_M ** 2, 3),
      round(g_.intersection(_rt_ring).area * UNIT_M ** 2, 3)) for g_ in getattr(RT_PLATE, 'geoms', [RT_PLATE])],
      "| tram/vymeny v profilu m2", round(RT_PLATE.intersection(RT_PROF).area * UNIT_M ** 2, 5),
      round(RT_TRIM.intersection(RT_PROF).area * UNIT_M ** 2, 5), "| ulozeni", len(_rt_pads), "| tram na ose t",
      [(round(a_, 2), round(b_, 2)) for a_, b_ in RT_AXPL], "| vyrez u", round(min(RT_NU), 2), round(max(RT_NU), 2))
print("R1-1a-1: otvor w m", round(RT_W * UNIT_M, 2), "h", RT_H0, round(RT_H1, 2), "| osteni m", round(RT_JAMB * UNIT_M, 3),
      "| stena na ose m", round((TW - TUR_r) * UNIT_M, 3), "| koruna na ose t", round(TW, 2), round(RT_TC, 2),
      "| plocha otvoru v zdi m2", round(RT_OPEN.area * UNIT_M ** 2, 3), "| pohled s u", [round(u_, 2) for u_ in RT_SU],
      "| nadstavba t", [round(x_, 2) for x_ in RT_TS], "tram t", [round(x_, 2) for x_ in RT_TB])

# R1-1b-2: the whole way wing +7.0 - wall walk - turret - landing +8.45 - library +8.6, in the main plan and in the
# longitudinal sketch; solid = open to the sky / seen from outside, dashed = under a roof / hidden
RT_COL = "#e8590c"
RT_CN, RT_TX = -4.6, 17.2                                          # axis on the crown (n); turn into the opening (t)
_rt_sd = (LW_DS0 + LW_DS1) / 2                                     # axis of the wing door
RT_LIBU = LF_U0 + 14.0                                             # end of the way, inside the library floor
_rt_wing = [(_rt_nw(_rt_sd, LW_SUP + 7.0), 7.0), (_rt_nw(_rt_sd, 0.0), 7.0)]
_rt_walk = [(_rt_nw(_rt_sd, 0.0), 7.0), (_rt_nw(_rt_sd, RT_CN), 7.0), (_rt_nw(15.0, RT_CN), 7.0),
            (rt_xy(0.0, RT_TX), 7.0), (rt_xy(0.0, RT_TS[1]), 7.0)]
_rt_in = [(rt_xy(0.0, RT_TS[1]), 7.0), (rt_xy(0.0, RT_RW), 7.0)]
for k_, th_ in enumerate(RT_RISERS):                               # flat to the riser, up one step
    _h = RT_H0 + k_ * RT_RISE
    _a0 = -135.0 if k_ == 0 else RT_RISERS[k_ - 1]
    _rt_in += [(rt_pol(_a0 + (th_ - _a0) * j_ / 4, RT_RW), _h) for j_ in range(1, 5)]
    _rt_in.append((rt_pol(th_, RT_RW), _h + RT_RISE))
_rt_in += [(rt_pol(RT_TH1 * (1 - j_ / 4), RT_RW), RT_BM1) for j_ in range(1, 5)]
_rt_in.append((P(RT_UEXIT, LF_DV), RT_BM1))
_rt_land = [(P(RT_UEXIT, LF_DV), RT_BM1), (P(RT_UEXIT, LF_DV), H_SUP0 + 0.45), (P(LF_U0, LF_DV), H_SUP0 + 0.45)]
_rt_lib = [(P(LF_U0, LF_DV), H_SUP0 + 0.45), (P(LF_U0, LF_DV), H_EAVE), (P(RT_LIBU, LF_DV), H_EAVE)]
RT_ROUTE = (("kridlo", _rt_wing, "dashed"), ("ochoz", _rt_walk, "solid"), ("vezicka", _rt_in, "dashed"),
            ("lavka", _rt_land, "solid"), ("knihovna", _rt_lib, "dashed"))
assert all(math.dist(a_[1][-1][0], b_[1][0][0]) < 1e-6 and abs(a_[1][-1][1] - b_[1][0][1]) < 1e-9
           for a_, b_ in zip(RT_ROUTE, RT_ROUTE[1:]))              # one continuous way, in plan and in height
for _nm, _pts, _st in RT_ROUTE:
    _xy = [_pts[0][0]]
    for q_, _h in _pts[1:]:
        if math.dist(q_, _xy[-1]) > 1e-6: _xy.append(q_)
    L(f"e3-trasa-{_nm}", _xy, sw=2.5, style=_st, color=RT_COL)
    _NL(f"s-trasa-{_nm}", [(_uvp(q_)[0], h_) for q_, h_ in _pts], sw=2.5, style=_st, color=RT_COL)
_rt_end = [P(RT_LIBU - 3.0, LF_DV), P(RT_LIBU, LF_DV)]
_chevron("e3-trasa-sipka", _rt_end[1], _unit(*_rt_end), 4.5, RT_COL, 1.5)
_rt_se = [Nv(RT_LIBU - 3.0, H_EAVE), Nv(RT_LIBU, H_EAVE)]
_chevron("s-trasa-sipka", _rt_se[1], _unit(*_rt_se), 5.0, RT_COL, 1.5)
EXTRA_TEXT.append(("s-t-trasa", NSX0 + 6, NSY1 - 28,
                   "Oranžově trasa z patra SZ křídla +7,0 do knihovny +8,6: plně viditelná, čárkovaně skrytá.", 3.2, RT_COL))
_rt_finish = FINISH_PLAN
def FINISH_PLAN():
    """legend row of the way through the turret, before the other line rows"""
    x_, y_ = LEGEND_ANCHOR[0], LEGEND_ANCHOR[1] + 51 + 12 * len(EXTRA_LEGEND)
    EXTRA_LEGEND.append(None); _rt_finish(); EXTRA_LEGEND.pop()
    L("leg-trasa", [(x_, y_ + 3.5), (x_ + 22, y_ + 3.5)], sw=2.5, color=RT_COL)
    EXTRA_TEXT.append(("leg-trasa-t", x_ + 28, y_ - 1,
                       "trasa +7 → +8,6: SZ křídlo, ochoz, věžička, knihovna (čárkovaně uvnitř)", 7, INK))
# clearances along the way (plan): body 0.9 m wide
_rt_solid = RT_SHAFT.difference(RT_WELL).difference(rt_strip(0.0, TW + 0.5))          # shaft wall beside the opening
_rt_under = LineString([q_ for q_, h_ in _rt_walk + _rt_in if h_ < H_SUP0 - 1e-9])     # below the top of the wall
_rt_body = _rt_under.buffer(RT_W / 2, cap_style=2, join_style=1)
_rt_low = LineString([q_ for q_, h_ in _rt_walk + _rt_in if h_ < RT_BM1 - 1e-9]).buffer(RT_W / 2, cap_style=2,
                                                                                       join_style=1)
def _rt_width(q0_, q1_, f_):
    """clear width of the wall walk square to the way at fraction f_ of the leg q0_-q1_"""
    c_ = (q0_[0] + (q1_[0] - q0_[0]) * f_, q0_[1] + (q1_[1] - q0_[1]) * f_)
    d_ = _unit(q0_, q1_); n_ = (-d_[1], d_[0])
    g_ = LineString([_along(c_, n_, -14), _along(c_, n_, 14)]).intersection(RT_CROWN.difference(RT_SHAFT))
    return min((h_.length for h_ in getattr(g_, 'geoms', [g_]) if h_.distance(Point(c_)) < 0.3), default=0.0)
_rt_w1 = [(_rt_width(_rt_walk[1][0], _rt_walk[2][0], k_ / 20), k_ / 20) for k_ in range(21)]
_rt_w2 = [(_rt_width(_rt_walk[2][0], _rt_walk[3][0], k_ / 20), k_ / 20) for k_ in range(21)]
print("R1-1b-2: delka v pudorysu m", round(sum(LineString([q_ for q_, _ in p_]).length for _, p_, _ in RT_ROUTE) * UNIT_M, 2),
      "| trasa 0.9 ve zdivu driku m2", round(_rt_body.intersection(_rt_solid).area * UNIT_M ** 2, 5),
      "| osa od zdiva driku min m", round(_rt_under.distance(_rt_solid) * UNIT_M, 3), "| osa od vnejsi hrany koruny min m",
      round((LineString([q_ for q_, _ in _rt_walk[1:4]]).distance(LineString([_rt_nw(-8, -9.25), _rt_nw(40, -9.25)])))
            * UNIT_M, 3),
      "| pod tramem/podlahou (pred poslednim stupnem) m2", round(_rt_low.intersection(RT_PLATE).intersection(
          unary_union([RT_CROWN, RT_SECT, rt_strip(RT_RW, RT_TC)])).area * UNIT_M ** 2, 4),
      "| ochoz sirka min m: usek 1", round(min(_rt_w1)[0] * UNIT_M, 3), "usek k zatacce", round(min(_rt_w2)[0] * UNIT_M, 3),
      "| pohled s u od", round(_uvp(_rt_wing[0][0])[0], 2), "do", RT_LIBU, "| vyska nad podlahou: kridlo",
      LQ_FL + LF_DH - 7.0, "vstup", round(RT_H1 - RT_H0, 2), "vystup nad podestou", round(RT_XH - H_SUP0 - 0.45, 2),
      "stit", round(H_EAVE + LF_DH - H_SUP0 - 0.45, 2))

# ---------- review 2, R2-1: way from the turret into the mezzanine (+3.8) ----------
# Proposal, not canon, no structural calculation. In the turret one flat sector of the stair at +3.8 serves both doors
# (hall at 0 deg, mezzanine at 135 deg, angles in (u, v)); the next flight climbs on with growing angle, as the seven
# steps of R1-1a-3 do. Outside, a timber floor on joists bridges the gap between the shaft and the end of the wing.
R2_H = LQ_MFL                                                       # landing and passage floor
R2_TH0, R2_TH1, R2_NR = -26.0, 156.0, 1.6                           # landing sector (deg), newel radius (units)
R2_STEP, R2_RISE = 18.5, (H_WALL - R2_H) / 14                       # flight above: step angle (deg), riser (m)
R2_SOFFIT = 0.2                                                     # assumed thickness under a tread (m)
R2_WALK_R = 6.1                                                     # radius of the walking line (sketch units)
R2_HEAD = math.ceil((360.0 - (R2_TH1 - R2_TH0)) / R2_STEP) * R2_RISE - R2_SOFFIT     # lowest point above the landing
R2_SILL, R2_DOOR_COURT = 1.5, 3.3                                   # courtyard door below: threshold, lintel (R2-1d)
_r2a = math.degrees(math.asin(4.5 / TUR_r)), math.degrees(math.asin(LW_MDW / 2 / TUR_r))   # half angles of the doors
assert R2_TH0 <= -_r2a[0] and R2_TH1 >= 135.0 + _r2a[1]             # both doorways lie wholly at the landing
assert R2_HEAD >= 2.0 and math.radians(R2_STEP) * R2_WALK_R * UNIT_M >= 0.22
assert (H_WALL - R2_SOFFIT) - R2_H >= 2.0                           # flat sector at +7 above the landing, later turn
R2_JB = 3.55                                                        # underside of the joists (boards from +3.75)
assert R2_DOOR_COURT < R2_JB and R2_DOOR_COURT < R2_H - R2_SOFFIT
def _r2arc(r_, a0_, a1_, n_=36): return [rt_pol(a0_ + (a1_ - a0_) * k_ / n_, r_) for k_ in range(n_ + 1)]
R2_LAND = Polygon(_r2arc(TUR_r, R2_TH0, R2_TH1) + _r2arc(R2_NR, R2_TH1, R2_TH0))
L("e3-r2-podesta", list(R2_LAND.exterior.coords), sw=1.5, style="dashed", closed=True)
def _r2nt(n_, t_): return P(*_dq(n_, t_))                           # (n, t) of the wing end, as _dq
# passage floor: between the shaft, the infills and the line of the end wall (the mezzanine floor goes on from there)
_r2reg = Polygon([_r2nt(*q_) for q_ in ((10.0, -28.0), (LW_A, -28.0), (LW_A, _dh), (10.0, _dh + LW_A - 10.0))])
_r2reg = _r2reg.difference(unary_union([MAIN, LW_SUPP, LIB_SHELL, uoct(TUR_C, TUR_R)] + LW_FILLS))
R2_FLOOR = max((p_ for p_ in getattr(_r2reg, 'geoms', [_r2reg]) if p_.distance(Point(_md(TW + 3, 0.0))) < 0.5),
               key=lambda p_: p_.area)
L("e3-r2-podlaha", list(R2_FLOOR.exterior.coords), sw=0.8, style="dashed", closed=True)
# trimmer under the end wall, borne by the inner support and by the remnant cross wall; joists from the shaft to it
R2_TRN = LW_A + LW_WT / 2
_r2l = LineString([_r2nt(R2_TRN, -30.0), _r2nt(R2_TRN, 30.0)])
def _r2hit(g_):
    x_ = _r2l.intersection(g_)
    return [((c_[0] - _r2nt(R2_TRN, -30.0)[0]) ** 2 + (c_[1] - _r2nt(R2_TRN, -30.0)[1]) ** 2) ** 0.5 - 30.0
            for p_ in getattr(x_, 'geoms', [x_]) for c_ in p_.coords]
R2_BEAR = _m(0.15)
R2_T0 = max(_r2hit(LW_SUPP))                                        # face of the support
R2_T1 = min(t_ for t_ in _r2hit(MAIN) if t_ > 0)                    # face of the cross wall
R2_TRIM = LineString([_r2nt(R2_TRN, R2_T0 - R2_BEAR), _r2nt(R2_TRN, R2_T1 + R2_BEAR)])
assert R2_TRIM.intersection(LW_SUPP).length >= R2_BEAR - 0.05 and R2_TRIM.intersection(MAIN).length >= R2_BEAR - 0.05
L("e3-r2-pruvlak", list(R2_TRIM.coords), sw=2.0, style="dashed")
R2_JOISTS = []
for _i, _w in enumerate((-LW_MDW / 2 - 0.5, 0.0, LW_MDW / 2 + 0.5)):     # offsets from the axis of the new door
    _t = 0.707 + _w
    _ln = LineString([_r2nt(8.0, _t), _r2nt(R2_TRN, _t)])
    _x = _ln.intersection(uoct(TUR_C, TUR_R))
    _n0 = max(math.dist(_r2nt(8.0, _t), c_) for p_ in getattr(_x, 'geoms', [_x]) for c_ in p_.coords) + 8.0   # shaft face
    R2_JOISTS.append((LineString([_r2nt(_n0 - R2_BEAR, _t), _r2nt(R2_TRN, _t)]), _n0))
    assert R2_JOISTS[-1][0].intersection(uoct(TUR_C, TUR_R)).length >= R2_BEAR - 0.05
    L(f"e3-r2-tram-{_i}", list(R2_JOISTS[-1][0].coords), sw=1.2, style="dashed")
# The lower route is drawn at scale in the separate R3-1b section.
for _i, _u in enumerate((-TW, TW)):                                 # break marks at the foot of the upper sketch
    _x, _y = Nv(_u, NH0)
    L(f"s-r2-zlom-{_i}", [(_x, _y), (_x - 2.0, _y + 1.4), (_x + 2.0, _y + 2.8), (_x, _y + 4.2)], sw=1.0)
EXTRA_TEXT.append(("s-rez-vezicka-t", Nv(TW, NH0)[0] + 8.0, Nv(TW, NH0)[1] + 1.0,
                   "Dolní trasu ukazuje řez schodištěm věžičky.", 3.2, INK))
print("R2-1: podesta uhly", R2_TH0, R2_TH1, "| sirka m", round((TUR_r - R2_NR) * UNIT_M, 3), "| oblouk r 6.1 m",
      round(math.radians(R2_TH1 - R2_TH0) * R2_WALK_R * UNIT_M, 2), "| nad podestou m", round(R2_HEAD, 3),
      "| stupen", round(R2_RISE, 4), "naslap", round(math.radians(R2_STEP) * R2_WALK_R * UNIT_M, 3),
      "| podlaha m2", round(R2_FLOOR.area * UNIT_M ** 2, 2), "| pruvlak m", round((R2_T1 - R2_T0) * UNIT_M, 2),
      "| tramy m", [round((R2_TRN - n_) * UNIT_M, 2) for _l, n_ in R2_JOISTS])

# ---------- review 2, R2-2: the south gable of the lower hall in phase 3 ----------
# Decision of the master, 1. 12. 2026 (proposal, not canon): the gable of phase 2 stays up to +14.6; above +8.6 it is
# thinned from inside by 0.38 m (to the face of the set-back upper floor), so the two do not meet in one body; the ledge
# carries the south wall of the upper floor. The upper floor does not move.
SG_IN = LF_U1                                                      # inner face of the gable above +8.6
SG_LEDGE, SG_THIN = SG_IN - UL, E_GABLE - SG_IN                    # ledge and remaining thickness (sketch units)
assert abs(SG_LEDGE * UNIT_M - 0.38) < 0.006 and abs(SG_THIN * UNIT_M - 0.70) < 0.006
# view c (edge-on): the gable stands in front of the set-back upper floor; its inner profile with the ledge is hidden
NEW_BODIES += [("pohled4c-stit", Cr(SG_IN, H_EAVE, E_GABLE, H_RIDGE), 'solid')]
_cbox("c-sg-obrys", SG_IN, H_EAVE, E_GABLE, H_RIDGE, sw=2.0)
_CL("c-sg-lic-skryty", [(UL, H_SPRING + 1.0), (UL, H_EAVE), (SG_IN, H_EAVE)], sw=1.0, style="dashed")
EXTRA_TEXT = [(t_[0], t_[1], t_[2], "jižní štít spodní lodi\ndo +14,6 před ustoupeným\npatrem (viz řez štítem)",
               *t_[4:]) if t_[0] == "c-t-jih" else t_ for t_ in EXTRA_TEXT]
EXTRA_LINES = [l_ for l_ in EXTRA_LINES if l_[0] != "c-odkaz-jih"]
_CL("c-odkaz-jih", [(150.0, 13.5), (E_GABLE - SG_THIN / 2, 12.4)], sw=0.6)
# detail below view c: vertical section through the gable beside its window, south left
GSX0, GSY0, GSX1, GSY1 = CSX0, CSY1 + 14, CSX1, CSY1 + 264
GK, GH0 = 2.4, 7.9                                                 # scale; foot of the drawn part (above the window)
GX0, GY0 = GSX0 + 105.0, GSY1 - 38.0                               # x of the outer face of the gable, y of GH0
def Gv(u_, h_): return (GX0 + (E_GABLE - u_) * GK, GY0 - (h_ - GH0) * M1 * GK)
def Gr(u0_, h0_, u1_, h1_): return Polygon([Gv(u0_, h0_), Gv(u1_, h0_), Gv(u1_, h1_), Gv(u0_, h1_)])
def _GL(id_, pts_, **kw_): L(id_, [Gv(*p_) for p_ in pts_], **kw_)
FOOTPRINT = FOOTPRINT.union(rect(GSX0, GSY0, GSX1, GSY1))
L("g-ramec", [(GSX0, GSY0), (GSX1, GSY0), (GSX1, GSY1), (GSX0, GSY1)], sw=1.0, closed=True)
SG_TOP = lf_ridge(LF_U1)
SG_WALL = unary_union([Gr(UL, GH0, E_GABLE, H_EAVE), Gr(SG_IN, H_EAVE, E_GABLE, H_RIDGE)])
SG_UPPER = Gr(SG_IN - LS_T, H_EAVE, SG_IN, SG_TOP - 0.15)
assert SG_WALL.intersection(SG_UPPER).area < 1e-6
NEW_BODIES += [("rez9-stit", SG_WALL, 'solid'), ("rez9-patro", SG_UPPER, 'cross')]
_SGN = SG_IN - LS_T - 14.0                                         # north end of the drawn part
_GL("g-strecha", [(SG_IN, SG_TOP), (_SGN, SG_TOP - 0.05)], sw=2.5)
_GL("g-podlaha", [(SG_IN - LS_T, H_EAVE), (_SGN, H_EAVE)], sw=1.5)
_GL("g-zlom", [(E_GABLE + 2, GH0), (E_GABLE - 3, GH0), (E_GABLE - 4, GH0 - 0.1), (E_GABLE - 5, GH0 + 0.1),
               (E_GABLE - 6, GH0), (UL - 2, GH0)], sw=1.0)
for _id, _u0, _u1, _h, _t, _dy in (("spodni", UL, E_GABLE, GH0 - 0.35, f"{(E_GABLE - UL) * UNIT_M:.2f} m", -0.08),
                                   ("tenci", SG_IN, E_GABLE, 14.95, f"{SG_THIN * UNIT_M:.2f} m", 0.45),
                                   ("odstupek", UL, SG_IN, H_EAVE, None, 0.0)):
    if _t:
        _GL(f"g-kota-{_id}", [(_u0, _h), (_u1, _h)], sw=0.6)
        for _j, _u in enumerate((_u0, _u1)):
            _GL(f"g-kota-{_id}-{_j}", [(_u, _h - 0.1), (_u, _h + 0.1)], sw=0.6)
        EXTRA_TEXT.append((f"g-kota-t-{_id}", Gv(_u1, 0)[0] - len(_t) * 3.2 * 0.55 - 3, Gv(0, _h + _dy)[1] - 2.0,
                           _t.replace('.', ','), 3.2, INK))
_gx = GSX0 + 190.0
for _id, _h, _t, _to in (
        ("hreben", 16.9, f"hřeben patra {_kc(SG_TOP)}", (_SGN + 8, SG_TOP)),
        ("stit", 14.6, f"jižní štít spodní lodi do {_kc(H_RIDGE)},\nnad {_kc(H_EAVE)} ztenčený zevnitř", (SG_IN + 1.5, 14.2)),
        ("patro", 12.0, "jižní stěna patra 0,6 m\n(líc na líc se štítem)", (SG_IN - LS_T / 2, 11.5)),
        ("odstupek", 9.9, f"odstupek {SG_LEDGE * UNIT_M:.2f} m na {_kc(H_EAVE)}:\nuložení stěny patra,\n"
                          f"{(LS_T - SG_LEDGE) * UNIT_M:.2f} m přesahuje nad sál".replace('.', ','),
         (SG_IN - SG_LEDGE / 2, H_EAVE))):
    _y = Gv(0, _h)[1]
    EXTRA_TEXT.append((f"g-t-{_id}", _gx, _y - 2.0, _t, 3.2, INK))
    L(f"g-odkaz-{_id}", [(_gx - 3, _y), Gv(*_to)], sw=0.6)
EXTRA_TEXT += [
    ("g-titul", GSX0 + 6, GSY0 + 4, "Jižní štít knihovny: svislý řez", 6, INK),
    ("g-podtitul", GSX0 + 6, GSY0 + 15, "řez vedle štítového okna, nad jeho hrotem: vlevo jih, vpravo patro", 3.6, INK),
    ("g-pozn", GSX0 + 6, GSY1 - 14,
     "Bez statického výpočtu. Uložení a přesah stěny patra nejsou ověřené.", 3.2, INK),
]
print("R2-2: stit do", H_RIDGE, "| tl. spodni m", round((E_GABLE - UL) * UNIT_M, 3), "nad +8.6 m", round(SG_THIN * UNIT_M, 3),
      "| odstupek m", round(SG_LEDGE * UNIT_M, 3), "| presah steny patra m", round((LS_T - SG_LEDGE) * UNIT_M, 3),
      "| prunik stit x patro", round(SG_WALL.intersection(SG_UPPER).area, 6), "| pohled c u", round(SG_IN, 2), E_GABLE,
      "| hreben patra", round(SG_TOP, 3))

# R2-1d (variant C of r3/R2-1b, decision of the master): the courtyard door is raised to +1.5. Inside, a flat sector at
# the door and 10 risers up to the +3.8 landing; outside, a platform at the door and 7 risers down to the courtyard.
R2_E1 = 156.0                                                       # entry sector from the door (100 deg) to the first riser
R2_NI, R2_NO, R2_TRO = 10, 7, 0.26                                  # risers inside, outside; outer tread (m)
R2_SWI = (R2_TH0 + 360.0) - R2_E1                                   # inner flight: first riser -> edge of the landing
R2_RI, R2_RO = (R2_H - R2_SILL) / R2_NI, R2_SILL / R2_NO
R2_E0 = math.degrees(math.atan2(BIS_UV[1], BIS_UV[0])) - math.degrees(math.asin(4.5 / TUR_r))    # doorway edge
assert R2_E0 >= 99.0 and math.degrees(math.atan2(BIS_UV[1], BIS_UV[0])) + math.degrees(math.asin(4.5 / TUR_r)) <= R2_E1
assert R2_SILL + R2_SOFFIT + 2.0 <= R2_H and R2_DOOR_COURT - R2_SILL >= 1.8 - 1e-9
R2_TREAD_IN = math.radians(R2_SWI / (R2_NI - 1)) * R2_WALK_R * UNIT_M
assert R2_TREAD_IN >= 0.22
EXTRA_LINES[:] = [l_ for l_ in EXTRA_LINES if not l_[0].startswith("e2-stupen-")]   # generic treads of phase 2 give way
for _j in range(R2_NI - 1):                                         # risers inside (above the cut: dashed)
    _a = R2_E1 + R2_SWI * _j / (R2_NI - 1)
    L(f"e3-r2-stupen-{_j}", [rt_pol(_a, R2_NR), rt_pol(_a, TUR_r)], sw=1.0, style="dashed")
L("e3-r2-vstup", [rt_pol(R2_E0, R2_NR), rt_pol(R2_E0, TUR_r)], sw=1.0, style="dashed")
def _r2sw(s_, w_): return P(*tq(s_, w_))                            # s out along the axis of the door, w along it
def _r2box(s0_, s1_, hw_): return Polygon([_r2sw(*q_) for q_ in ((s0_, -hw_), (s1_, -hw_), (s1_, hw_), (s0_, hw_))])
R2_OW, R2_PW, R2_PS = _m(1.2) / 2, _m(1.56) / 2, 26.0               # half widths of flight and platform, its outer edge
R2_PLAT = _largest(_r2box(10.0, R2_PS, R2_PW).difference(unary_union([uoct(TUR_C, TUR_R), MAIN, LIB_SHELL])))
R2_STEPS = _r2box(R2_PS, R2_PS + _m(R2_TRO) * (R2_NO - 1), R2_OW)
_w_court_access()
L("e3-r2-venku-podesta", list(R2_PLAT.exterior.coords), sw=1.5, closed=True)
L("e3-r2-venku-schody", list(R2_STEPS.exterior.coords), sw=1.5, closed=True)
for _j in range(1, R2_NO - 1):
    _s = R2_PS + _m(R2_TRO) * _j
    L(f"e3-r2-venku-stupen-{_j}", [_r2sw(_s, -R2_OW), _r2sw(_s, R2_OW)], sw=1.0)
_r2_tip = _r2sw(R2_PS + 1.5, 0.0)
_r2_tail = _r2sw(R2_PS + 11.5, 0.0)
L("e3-r2-venku-smer", [_r2_tail, _r2_tip], sw=1.0)
_chevron("e3-r2-venku-sipka", _r2_tip, _unit(_r2_tail, _r2_tip), 3.5, INK, 1.0)
EXTRA_TEXT += [
    ("e3-r2-nahoru-t", 14.0, -233.0, "nahoru", 3.2, INK),
    ("e3-r2-dvere-t", 16.0, -264.0, "dveře nad sebou:\n+1,5 do dvora,\n+3,8 do mezipatra", 3.5, INK),
    ("e3-r2-uvnitr-t", -16.0, -325.0, "uvnitř 10 stupňů\nna podestu +3,8", 3.2, INK),
]
_r2_door_face = uoct(TUR_C, TUR_R).boundary.intersection(LineString([_r2sw(0, 0), _r2sw(R2_PS, 0)]))
L("e3-r2-dvere-odkaz", [(15.0, -256.5), _r2_door_face.coords[0]], sw=0.6)
L("e3-r2-uvnitr-odkaz", [(-13.0, -315.0), rt_pol(R2_E1 + R2_SWI * 2 / (R2_NI - 1), R2_WALK_R)], sw=0.6)
# the leaf of the courtyard door opens outwards over the platform
_r2sec = {l_[0]: l_[1] for l_ in EXTRA_LINES if l_[0].startswith("dv-vez-dvur")}
R2_SWING = Polygon([_r2sec["dv-vez-dvur-kridlo"][0]] + _r2sec["dv-vez-dvur-oblouk"])
assert R2_SWING.difference(unary_union([R2_PLAT, uoct(TUR_C, TUR_R)]).buffer(0.05)).area < 0.05
R2_OUT = unary_union([R2_PLAT, R2_STEPS])
assert R2_OUT.intersection(unary_union([MAIN, LW_SUPP, LW_BUTT] + LW_PIERS)).area < 0.05
print("R2-1d: uvnitr", R2_NI, "po", round(R2_RI, 3), "naslap", round(R2_TREAD_IN, 3),
      "| venku", R2_NO, "po", round(R2_RO, 3), "delka m", round(_m(R2_TRO) * (R2_NO - 1) * UNIT_M, 2), "| podesta m2",
      round(R2_PLAT.area * UNIT_M ** 2, 2))

# R3-1b: the stair section is unfolded along the walking line. Both coordinates are in metres.
JSX0, JSY0, JSX1, JSY1 = WSX0, WSY1 + 14, WSX1, WSY1 + 244
J_SCALE, J_X, J_Y = 26.0, JSX0 + 30.0, JSY1 - 27.0
FOOTPRINT = FOOTPRINT.union(rect(JSX0, JSY0, JSX1, JSY1))
L("j-ramec", [(JSX0, JSY0), (JSX1, JSY0), (JSX1, JSY1), (JSX0, JSY1)], sw=1.0, closed=True)

def Jv(s_, h_): return (J_X + s_ * J_SCALE, J_Y - h_ * J_SCALE)
def _JL(id_, pts_, **kw_): L(f"j-{id_}", [Jv(*p_) for p_ in pts_], **kw_)
def _jt(id_, s_, h_, text_): EXTRA_TEXT.append((f"j-t-{id_}", *Jv(s_, h_), text_, 3.5, INK))
def _jbox(id_, s0_, s1_, h0_, h1_, fill_):
    _JL(id_, [(s0_, h0_), (s1_, h0_), (s1_, h1_), (s0_, h1_)], sw=1.0, closed=True, fill=fill_)

def _jflight(s_, h_, count_, tread_, rise_):
    pts_ = []
    for k_ in range(count_):
        x_ = s_ + k_ * tread_
        pts_.extend([(x_, h_ + k_ * rise_), (x_, h_ + (k_ + 1) * rise_)])
    return pts_

_j_shaft = uoct(TUR_C, TUR_R)
_j_court_axis = LineString([_r2sw(0, 0), _r2sw(R2_PS, 0)])
_j_platform = _j_court_axis.intersection(R2_PLAT).length * UNIT_M
_j_court_wall = (_j_court_axis.intersection(_j_shaft).length - TUR_r) * UNIT_M
_j_mez_axis = LineString([_md(0, 0), _md(TUR_R + LW_A, 0)])
_j_mez_face = _j_mez_axis.intersection(_j_shaft).length
_j_mez_wall = (_j_mez_face - TUR_r) * UNIT_M
_j_approach = (R2_TRN + (CXT - TUR_C[0]) * _dn[0] - _j_mez_face) * UNIT_M
_j_walk_radius = R2_WALK_R * UNIT_M
_j_radial = (TUR_r - R2_WALK_R) * UNIT_M
_j_court_angle = math.degrees(math.atan2(BIS_UV[1], BIS_UV[0]))
_j_mez_angle = math.degrees(math.atan2(_dn[1], _dn[0]))
J_OUT = (R2_NO - 1) * R2_TRO                                       # outer lip of the platform
J_DOOR0 = J_OUT + _j_platform
J_DOOR1 = J_DOOR0 + _j_court_wall
J_STAIR = J_DOOR1 + _j_radial + math.radians(R2_E1 - _j_court_angle) * _j_walk_radius
J_LAND = J_STAIR + (R2_NI - 1) * R2_TREAD_IN
J_MEZ0 = J_LAND + math.radians(_j_mez_angle - R2_TH0) * _j_walk_radius + _j_radial
J_MEZ1 = J_MEZ0 + _j_mez_wall
J_BEAM = J_MEZ1 + _j_approach
J_END = J_BEAM + 1.15                                              # short drawn continuation of the mezzanine

_JL("teren", [(-0.75, 0), (0, 0)], sw=1.6)
_JL("schody-venku", _jflight(0, 0, R2_NO, R2_TRO, R2_RO), sw=2.0)
_JL("podesta-venku", [(J_OUT, R2_SILL), (J_DOOR0, R2_SILL)], sw=2.0)
_JL("prah-dvur", [(J_DOOR0, R2_SILL), (J_DOOR1, R2_SILL)], sw=2.0)
_JL("nastup", [(J_DOOR1, R2_SILL), (J_STAIR, R2_SILL)], sw=2.0)
_JL("schody-uvnitr", _jflight(J_STAIR, R2_SILL, R2_NI, R2_TREAD_IN, R2_RI), sw=2.0)
_jbox("zed-pod-prahem", J_DOOR0, J_DOOR1, 0, R2_SILL, "#868e96")
_jbox("nadprazi-dvur", J_DOOR0, J_DOOR1, R2_DOOR_COURT, R2_H - R2_SOFFIT, "#868e96")
_jbox("podesta-uvnitr", J_LAND, J_MEZ0, R2_H - R2_SOFFIT, R2_H, "#ffffff")
_jbox("zed-pod-mezipatrem", J_MEZ0, J_MEZ1, R2_H - 0.9, R2_H, "#868e96")
_jbox("nadprazi-mezipatra", J_MEZ0, J_MEZ1, R2_H + LW_MDH, R2_H + LW_MDH + 0.32, "#868e96")
for _id, _x, _low, _high in (("dvur", J_DOOR0, R2_SILL, R2_DOOR_COURT),
                             ("mezipatro", J_MEZ1, R2_H, R2_H + LW_MDH)):
    _JL(f"osteni-{_id}", [(_x, _low), (_x, _high)], sw=0.8, style="dashed")
_jbox("pruchod-podlaha", J_MEZ1, J_BEAM, R2_H - 0.05, R2_H, "#ffffff")
_jbox("pruchod-tram", J_MEZ1, J_BEAM, R2_JB, R2_H - 0.05, "#e9d8bd")
_jbox("mezipatro-podlaha", J_BEAM, J_END, LQ_MB1, LQ_MFL, "#ffffff")
for _i, _s in enumerate((J_BEAM, J_BEAM + 0.7)):
    _jbox(f"mezipatro-tram-{_i}", _s, _s + 0.2, LQ_MB0, LQ_MB1, "#e9d8bd")

# The upper flight enters the developed section one full turn above the landing.
_j_soffit = R2_H + R2_HEAD
_j_over_end = J_LAND + _j_walk_radius * math.radians(R2_STEP * math.ceil(R2_SWI / R2_STEP) - R2_SWI)
_j_upper_tread = _j_walk_radius * math.radians(R2_STEP)
_j_upper = _jflight(_j_over_end - 3 * _j_upper_tread, _j_soffit + R2_SOFFIT - 3 * R2_RISE, 5, _j_upper_tread, R2_RISE)[1:]
_j_upper.append((_j_over_end + 2 * _j_upper_tread, _j_upper[-1][1]))
# Small tread nosings keep the section continuous; the soffit stays on the projected tread intervals.
_j_nosing = [_j_upper[0]] + [(s_ - 0.05, h_) for s_, h_ in _j_upper[1:-1]] + [_j_upper[-1]]
_JL("horni-rameno", _j_nosing + [(s_, h_ - R2_SOFFIT) for s_, h_ in reversed(_j_upper)],
    sw=1.0, closed=True, fill="#e9ecef")
_jt("horni-rameno", _j_upper[0][0] - 1.1, _j_upper[-1][1] + 0.32, "horní rameno schodiště")
_j_dim = (J_LAND + _j_over_end) / 2
_JL("kota-vyska", [(_j_dim, R2_H), (_j_dim, _j_soffit)], sw=0.7)
for _i, _h in enumerate((R2_H, _j_soffit)):
    _JL(f"kota-vyska-{_i}", [(_j_dim - 0.07, _h), (_j_dim + 0.07, _h)], sw=0.7)
_jt("vyska", _j_dim + 0.2, 5.12, f"podchozí výška\n{R2_HEAD:.2f} m".replace('.', ','))

_jt("teren", -0.75, 0.23, "±0")
for _id, _x, _from, _to, _h in (
        ("prah", J_OUT - 0.75, J_OUT - 0.75, J_OUT, R2_SILL),
        ("nadprazi", J_DOOR0 - 0.85, J_DOOR0 - 0.85, J_DOOR0, R2_DOOR_COURT),
        ("mezipatro", J_END + 0.12, J_END, J_END + 0.72, R2_H)):
    _JL(f"kota-{_id}", [(_from, _h), (_to, _h)], sw=0.7)
    _jt(_id, _x, _h + 0.23, _kc(_h))

_jt("venku", -0.60, 2.23, f"{R2_NO} venkovních stupňů")
_jt("podesta-venku", J_OUT + 0.10, 1.75, "venkovní podesta")
_jt("dvere-dvur", J_DOOR0 - 1.16, 2.75, "dveře do dvora")
_jt("uvnitr", J_STAIR - 0.40, 4.24, f"{R2_NI} vnitřních stupňů")
_jt("podesta", J_LAND + 0.45, 3.29, "podesta +3,8")
_jt("dvere-mez", J_MEZ1 + 0.20, 5.86, "dveře do mezipatra")
_jt("mezipatro-popis", J_MEZ1 + 0.20, 4.23, "podlaha mezipatra")
_jt("tramy", J_BEAM + 0.16, 3.21, "trámy")
_JL("meritko", [(J_END - 1.2, 0), (J_END - 0.2, 0)], sw=1.2)
for _i, _s in enumerate((J_END - 1.2, J_END - 0.2)):
    _JL(f"meritko-{_i}", [(_s, -0.08), (_s, 0.08)], sw=0.8)
_jt("meritko", J_END - 0.05, 0.10, "1 m")
EXTRA_TEXT += [
    ("j-titul", JSX0 + 6, JSY0 + 4, "Řez schodištěm věžičky", 6, INK),
    ("j-podtitul", JSX0 + 6, JSY0 + 15, "Rozvinutý řez po trase chůze z nádvoří do mezipatra", 3.6, INK),
]

if SOUTH and "water_level" not in SOUTH['bridge']:
    LABEL_MOVE["51chL4zBETYnYP7Ki8v8N"].update(x=169.75, y=26.56)

PLAN_TITLE = "Svícov – půdorys v3: etapa 3 (1 jednotka náčrtu = 0,12 m)"
print("e3 kuchyne vnitrek m2", round(KIT3_IN.area * UNIT_M ** 2, 1), "| sklad vnitrek m2", round(SK_IN.area * UNIT_M ** 2, 1),
      "| dilna bez zdi m2", round(WS_IN.difference(WS_WALL).area * UNIT_M ** 2, 1),
      "| dum m2", round(DU_FOOT.area * UNIT_M ** 2, 1), "bez celni zdi", round(DU_FOOT.difference(DU_FRONT).area * UNIT_M ** 2, 1))
