"""Key version v2: phases 1-2 (etapy_zastavby.py, which runs etapa0.py) plus a study of the tower, variant B.
Until 30. 11. 2026 this was a separate key version v3 (git tag svicov-plan-v3); the user merged it into v2.
Executed by draw.py when ETAPY points here.

User decisions (30. 11. 2026): tower about 14-15 m across with walls about 3 m; the original entrance is raised
and reached from the wall walk; a ground-level entrance comes later; the upper entrance will also serve a wall
walk or timber gallery from upper floors of later library wings; timber superstructure with a gallery (after
Sovinec) and a shingled tent roof (after Carpathian castles); timber stairs along the inner face of the wall.
Proposal (not canon): floor heights and use of the floors. Inset top right = section + entrance floor."""
import os
exec(open(os.path.join(os.path.dirname(os.environ['ETAPY']) or '.', 'etapy_zastavby.py')).read())

# timber stairs along the inner face of the wall, one flight per floor, winding the same way round.
# Ramon built the floors into the ruin, so the stairs are his timber work too (user question 30. 11. 2026;
# both timber stairs and stairs in the wall thickness occur in castle towers). Angles phi from the door:
# flights avoid the door (0), the windows (0 on +11 and +19, 180 on +15) and the fireplace (180 on +11).
FLIGHTS = ((7.0, 11.0, 25, 85), (11.0, 15.0, 95, 155), (15.0, 19.0, 215, 275), (19.0, 22.5, 285, 345))
ST_W = 0.9 / UNIT_M                                                # flight 0.9 m wide
def _sector(r0, r1, a0, a1, n=24):
    out = [(TC[0] + r1 * math.cos(math.radians(a0 + (a1 - a0) * k / n)), TC[1] + r1 * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
    inn = [(TC[0] + r0 * math.cos(math.radians(a0 + (a1 - a0) * k / n)), TC[1] + r0 * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
    return Polygon(out + inn[::-1])
R_S0, R_S1 = TR_I - ST_W, TR_I                                     # along the inner face
A_S0, A_S1 = TH_D + FLIGHTS[0][2], TH_D + FLIGHTS[0][3]
FLIGHT1 = _sector(R_S0, R_S1, A_S0, A_S1)

# ---------- inset top right: section through the entrance axis + entrance floor plan ----------
TX0, TY0, TX1, TY1 = 410.0, -472.0, 676.0, 100.0
FOOTPRINT = FOOTPRINT.union(rect(TX0, TY0, TX1, TY1))
L("t-ramec", [(TX0, TY0), (TX1, TY0), (TX1, TY1), (TX0, TY1)], sw=1.0, closed=True)
SX, SG = 545.0, -150.0
def Sv(x, h): return (SX + x * M1, SG - h * M1)
def srect(x0, h0, x1, h1): return Polygon([Sv(x0, h0), Sv(x1, h0), Sv(x1, h1), Sv(x0, h1)])
RO, RI = 7.25, 4.25
H_SPR, H_CRN, H_F1, H_F2, H_F3, H_F4, H_EAV, H_APX = 4.0, 6.0, 7.0, 11.0, 15.0, 19.0, 22.5, 32.0
_arc = [Sv(-RI + 2 * RI * k / 24, H_SPR + (H_CRN - H_SPR) * math.sin(math.pi * k / 24)) for k in range(25)]
VAULT = Polygon(_arc + [Sv(RI, H_F1), Sv(-RI, H_F1)]).buffer(0)
HATCH = srect(-0.5, H_SPR, 0.5, H_F1 + 0.1)
OPEN = unary_union([
    srect(-RO - 0.1, H_F1, -RI + 0.1, H_F1 + 2.0),              # raised entrance from the wall walk
    srect(-RO - 0.1, H_F2 + 1.2, -RI + 0.1, H_F2 + 2.6),         # windows: one per floor, alternating sides
    srect(RI - 0.1, H_F3 + 1.2, RO + 0.1, H_F3 + 2.6),
    srect(-RO - 0.1, H_F4 + 1.2, -RI + 0.1, H_F4 + 2.2),
    srect(RI - 0.1, H_F2, RI + 0.8, H_F2 + 1.4),                 # fireplace recess
])
SEC = unary_union([srect(-RO, -1.0, -RI, H_EAV), srect(RI, -1.0, RO, H_EAV), VAULT.difference(HATCH)]).difference(OPEN)
# curtain wall with the wall walk, seen beyond the section on the left
CUR = unary_union([srect(-RO - 6.0, -1.0, -RO, H_F1)] +
                  [srect(-RO - 6.0 + 1.8 * k, H_F1, -RO - 6.0 + 1.8 * k + 0.9, H_F1 + 1.0) for k in range(3)])
XR, XFOOT = RO + 1.5, RO                          # outer end of the drawn ground and foot of the masonry on the right
if HILL:    # section along the entrance axis TC + RD*x (metres); the curtain wall beyond shows above the soil
    GT, GT_LINE = ground('vez')
    # fix 3c (proposal, not canon): on the bluff side the tower stands on rock; a battered base runs down the outer
    # face to the ground and the foundation goes at least F_UNDER below the lowest ground within XR - RO of the face
    TAL_TOP, TAL_DEG, F_UNDER, XR = 1.0, 75.0, 0.5, RO + 2.0    # chosen: top of the batter (m), its slope (deg)
    _tk = math.tan(math.radians(TAL_DEG))
    _gap = [(x, TAL_TOP - _tk * (x - RO) - h) for x, h in GT_LINE(RO, XR)]   # batter above the ground
    assert _gap[0][1] > 0 and any(g_ <= 0 for _, g_ in _gap), 'the batter does not meet the ground'
    (_xa, _ga), (_xb, _gb) = next((a_, b_) for a_, b_ in zip(_gap, _gap[1:]) if b_[1] <= 0)
    XFOOT = _xa + (_xb - _xa) * _ga / (_ga - _gb)               # toe of the batter on the ground
    TAL_FOOT = TAL_TOP - _tk * (XFOOT - RO)
    G_MIN = min(h for _, h in GT_LINE(RO, XR))
    FND = math.floor((G_MIN - F_UNDER) * 10) / 10               # underside of the foundation
    SEC = SEC.union(Polygon([Sv(RI, FND), Sv(RI, TAL_TOP), Sv(RO, TAL_TOP), Sv(XFOOT, TAL_FOOT), Sv(XFOOT, FND)]))
    print('rez veze: teren u lice %.2f m, nejniz do 2 m %.2f | prikos %.0f st, od %+.2f po %.2f m (vyska %.2f, predstup %.2f) | '
          'zaklad %.2f m, %.2f pod terenem u lice' % (GT(RO), G_MIN, TAL_DEG, TAL_TOP, TAL_FOOT, TAL_TOP - TAL_FOOT,
                                                  XFOOT - RO, FND, GT(RO) - FND))
    if CURTAIN_VIEWS:
        def _projected_toe_height(x):
            xy = lambda v: _along(_along(TC, RD, x/UNIT_M), TD, v)
            v = curtain_face(xy, 50, -10, added_only=True)
            assert v is not None, x
            return curtain_height(xy(v))
        GTC = _projected_toe_height
        def _projected_toe_line(a, b):
            n = math.ceil((b-a)/0.12)
            return [(x, GTC(x)) for x in (a+(b-a)*i/n for i in range(n+1))]
        _bottom = _projected_toe_line(-RO - 6.0, -RO)
        def GTC_LINE(a, b):
            assert b == -RO
            return _projected_toe_line(a, -RO-6.0)[:-1] + _bottom
        _merlons = CUR.intersection(srect(-RO-6.0, H_F1, -RO, H_F1+1.1))
        CUR = Polygon([Sv(x, h) for x, h in _bottom] + [Sv(-RO, H_F1), Sv(-RO-6, H_F1)]).union(_merlons)
        if CURTAIN_PROFILE == "prikos":
            L("t-hradba-prikos", [Sv(x, TALUS_TOP) for x in (-RO-6, -RO)], sw=0.8)
            EXTRA_TEXT.append(("t-prikos-popis", *Sv(-RO - 5.5, 1.65), "příkos do +2,50", 3.2, INK))
        else:
            for k, edge in enumerate((0.0, -CURTAIN_COVER_DROP)):
                for j, h in enumerate((2.5, 5.0)):
                    L(f"t-rimsa-{j}-{k}", [Sv(x, h+edge) for x in (-RO-6, -RO)], sw=0.8)
            EXTRA_TEXT.append(("t-rimsa-popis", *Sv(-RO - 6, 1.65), "římsy +2,5 a +5,0", 3.2, INK))
    else:
        GTC, GTC_LINE = GT, GT_LINE
        CUR = CUR.intersection(Polygon([Sv(x, h) for x, h in GT_LINE(-RO - 6.0, -RO)] +
                                       [Sv(-RO, H_F1 + 2.0), Sv(-RO - 6.0, H_F1 + 2.0)]))
NEW_BODIES += [("rez-vez", SEC, 'empty'), ("rez-hradba", CUR, 'empty')]
for k, hh in enumerate((H_F2, H_F3, H_F4)):                       # timber floors
    L(f"t-strop-{k}", [Sv(-RI, hh), Sv(RI, hh), Sv(RI, hh - 0.3), Sv(-RI, hh - 0.3)], sw=1.0, closed=True)
_rm = RI - 0.45                                                    # flights along the inner face, projected
for k, (h0, h1, f0, f1) in enumerate(FLIGHTS):
    L(f"t-schody-{k}", [Sv(-_rm * math.cos(math.radians(f0 + (f1 - f0) * j / 12)), h0 + (h1 - 0.3 - h0) * j / 12)
                        for j in range(13)], sw=1.0, style="dashed")
L("t-krb-kryt", [Sv(RI - 0.1, H_F2 + 1.4), Sv(RI - 1.1, H_F2 + 1.4), Sv(RI - 0.6, H_F2 + 2.6), Sv(RI - 0.1, H_F2 + 2.6)], sw=1.0)
L("t-kour", [Sv(RI + 0.45, H_F2 + 1.4), Sv(RI + 0.45, H_EAV)], sw=1.0, style="dashed")
# top: timber superstructure with a gallery on cantilevered beams (after Sovinec), shingled tent roof
# with bell-cast eaves and a finial (after Carpathian castles); heights are estimates
H_OKAP, H_ZLOM, H_APX, H_MAK = 25.6, 26.2, 33.0, 34.6
GX, EXV, ZX = RO + 1.1, RO + 1.9, RO + 0.9                       # gallery face, eaves, roof kink
L("t-tram", [Sv(-GX, H_EAV), Sv(GX, H_EAV), Sv(GX, H_EAV + 0.35), Sv(-GX, H_EAV + 0.35)], sw=1.0, closed=True)
for sg, nm in ((-1, "l"), (1, "p")):
    L(f"t-kosnik-{nm}", [Sv(sg * RO, H_EAV - 1.5), Sv(sg * (GX - 0.1), H_EAV)], sw=1.0)
    for j, (h0, h1) in enumerate(((H_EAV + 0.35, H_EAV + 1.4), (H_EAV + 2.3, H_OKAP))):   # boarding, window between
        L(f"t-bedneni-{nm}{j}", [Sv(sg * (GX - 0.25), h0), Sv(sg * GX, h0), Sv(sg * GX, h1), Sv(sg * (GX - 0.25), h1)], sw=1.0, closed=True)
def _roof_w(h):
    if h <= H_ZLOM: return EXV + (ZX - EXV) * (h - H_OKAP) / (H_ZLOM - H_OKAP)
    return ZX * (H_APX - h) / (H_APX - H_ZLOM)
L("t-strecha", [Sv(-EXV, H_OKAP), Sv(-ZX, H_ZLOM), Sv(0, H_APX), Sv(ZX, H_ZLOM), Sv(EXV, H_OKAP)], sw=2.0, closed=True, fill="#ffffff")
for k in range(1, 11):
    hh = H_OKAP + (H_APX - H_OKAP) * k / 11; hw = _roof_w(hh)
    L(f"t-strecha-s{k}", [Sv(-hw, hh), Sv(hw, hh)], sw=0.8)
L("t-makovice-tyc", [Sv(0, H_APX), Sv(0, H_MAK)], sw=1.5)
L("t-makovice", list(circle(Sv(0, H_MAK - 0.7), 0.45 * M1, 16).exterior.coords), sw=1.0, closed=True, fill="#ffffff")
_kx = RI + 0.45; _kh = H_ZLOM + (ZX - _kx) / ZX * (H_APX - H_ZLOM)      # roof height at the chimney
L("t-komin", [Sv(_kx - 0.45, H_EAV + 0.35), Sv(_kx + 0.45, H_EAV + 0.35), Sv(_kx + 0.45, _kh + 1.6), Sv(_kx - 0.45, _kh + 1.6)], sw=1.5, closed=True, fill="#ffffff")
if HILL:    # soil outside the masonry from the height field; the floor inside the tower stays at +-0
    L("t-teren", [Sv(x, h) for x, h in GTC_LINE(-RO - 7.0, -RO)], sw=1.5)
    L("t-teren-v", [Sv(x, h) for x, h in GT_LINE(XFOOT, XR)], sw=1.5)
    L("t-podlaha", [Sv(-RI, 0), Sv(RI, 0)], sw=1.5)
    L("t-zaklad-odkaz", [Sv(RO + 2.55, -1.3), Sv(RO + (TAL_TOP + 0.6) / _tk, -0.6)], sw=0.8)
    EXTRA_TEXT.append(("t-zaklad-t", *Sv(RO + 2.65, -0.8), "založeno na skále,\npříkos", 3.2, INK))
else:
    L("t-teren", [Sv(-RO - 7.0, 0), Sv(RO + 1.5, 0)], sw=1.5)
for k in range(int((XR + RO + 7.0) / 0.75) + 1):
    x_ = -RO - 7.0 + 0.75 * k
    h0_ = h1_ = 0.0
    if HILL:
        if x_ <= -RO or x_ - 0.35 >= XFOOT:
            g_ = GTC if x_ <= -RO else GT
            h0_ = g_(x_); h1_ = min(h0_, g_(max(x_ - 0.35, -RO - 7.0)))
        elif not (x_ - 0.35 >= -RI and x_ <= RI):
            continue                                       # no soil strokes inside the masonry
    L(f"t-teren-s{k}", [Sv(x_, h0_), Sv(x_ - 0.35, h1_ - 0.4)], sw=0.8)
for k, (hh, t_) in enumerate(((0.0, "±0 nádvoří"), (H_F1, "+7 vstup"), (H_F2, "+11"), (H_F3, "+15"),
                              (H_F4, "+19"), (H_EAV, "+22,5 koruna zdiva"), (H_OKAP, "+25,6 okap"), (H_APX, "+33 vrchol"))):
    L(f"t-kota-{k}", [Sv(RO + 2.6, hh), Sv(RO + 3.6, hh)], sw=1.0)
    EXTRA_TEXT.append((f"t-kota-t{k}", *Sv(RO + 3.9, hh + 0.55), t_, 3.2, INK))
_tl = -RI + 0.4
EXTRA_TEXT += [
    ("t-titul", TX0 + 5, TY0 + 4, "Věž: řez a vstupní podlaží", 6, INK),
    ("t-rez-t", TX0 + 5, TY0 + 15, "řez osou vstupu (výšky a využití pater odhadem)", 3.6, INK),
    ("t-p0-t", *Sv(_tl, 3.1), "přízemí bez vstupu:\nsklad, jen otvorem\nv klenbě", 3.2, INK),
    ("t-p1-t", *Sv(_tl, H_F1 + 3.4), "vstupní podlaží", 3.2, INK),
    ("t-p2-t", *Sv(_tl, H_F2 + 3.6), "Ramonova světnice\ns krbem", 3.2, INK),
    ("t-p3-t", *Sv(_tl, H_F3 + 3.4), "pracovna,\nprvní knihy", 3.2, INK),
    ("t-p4-t", *Sv(_tl, H_F4 + 3.0), "horní patro, střílny", 3.2, INK),
    ("t-hradba-t", *Sv(-RO - 6.0, H_F1 + 2.9), "ochoz\nhradby", 3.2, INK),
    ("t-komin-t", *Sv(_kx + 0.8, _kh + 1.2), "komín", 3.2, INK),
    ("t-nadstavba-t", *Sv(_tl, H_EAV + 2.3), "dřevěná nadstavba s ochozem", 3.2, INK),
    ("t-strecha-t", *Sv(-RO - 6.8, H_ZLOM + 2.2), "šindelová\nstanová střecha", 3.2, INK),
]

# entrance floor (+7), same orientation as the main plan
PX, PY = 512.0, -38.0
_sh = lambda g_: affine_transform(g_, [1, 0, 0, 1, PX - TC[0], PY - TC[1]])
def Tp(p): return (p[0] + PX - TC[0], p[1] + PY - TC[1])
FLOOR1 = MAIN.intersection(ellipse(TC, TR_O + 14, TR_O + 14)).difference(
    DOOR.intersection(ellipse(TC, TR_O + 0.3, TR_O + 0.3)))                   # the wall walk runs up to the door
NEW_BODIES += [("vyrez-vez", _sh(FLOOR1), 'empty'), ("vyrez-schody", _sh(FLIGHT1), 'timber'),
               ("vyrez-ochoz", _sh(GALLERY.intersection(ellipse(TC, TR_O + 14, TR_O + 14))), 'timber')]
for k in range(1, 16):                                             # 16 risers of 0.25 m from +7 to +11
    a_ = math.radians(A_S0 + (A_S1 - A_S0) * k / 16)
    L(f"t-schod-{k}", [Tp((TC[0] + (R_S0 + 0.4) * math.cos(a_), TC[1] + (R_S0 + 0.4) * math.sin(a_))),
                       Tp((TC[0] + (R_S1 - 0.4) * math.cos(a_), TC[1] + (R_S1 - 0.4) * math.sin(a_)))], sw=0.8)
_hc = Tp((TC[0] + 10, TC[1] + 6)); _hs = 0.5 / UNIT_M
L("t-poklop", [(_hc[0] - _hs, _hc[1] - _hs), (_hc[0] + _hs, _hc[1] - _hs), (_hc[0] + _hs, _hc[1] + _hs), (_hc[0] - _hs, _hc[1] + _hs)], sw=1.0, style="dashed", closed=True)
_q = _dp(TR_O - TR_I, 0)
swing("t-dv-vstup", Tp((_q[0] - TD[0] * DW, _q[1] - TD[1] * DW)), TD, RD, 8)
_ta = math.radians((A_S0 + A_S1) / 2)
EXTRA_TEXT += [
    ("t-plan-t", TX0 + 5, PY - 78, "vstupní podlaží +7 (natočené jako plán)", 3.6, INK),
    ("t-vstup-t", Tp(PD)[0] - 38, Tp(PD)[1] - 20, "vstup z dřevěného\nochozu", 3.2, INK),
    ("t-mural-t", *Tp((TC[0] + (R_S0 - 9) * math.cos(_ta) - 19, TC[1] + (R_S0 - 9) * math.sin(_ta))), "dřevěné schody na +11", 3.2, INK),
    ("t-poklop-t", _hc[0] - 12, _hc[1] + _hs + 1.5, "poklop do přízemí", 3.2, INK),
]
if SOUTH:   # two older labels were struck through by the drawing (review 1 of task 001); the drawing stays
    _NUDGE = {"t-p4-t": (10.0, 0.0),                   # right of the dashed stair flight
              "p-nadezd-t": (0.0, Ev(0, H_EAVE + 0.3)[1] - 2.0 - Ev(0, H_EAVE + 0.15)[1])}  # between eaves and 1st course
    EXTRA_TEXT = [(t[0], t[1] + _NUDGE.get(t[0], (0, 0))[0], t[2] + _NUDGE.get(t[0], (0, 0))[1], *t[3:]) for t in EXTRA_TEXT]
    TOP_TEXT = ("p-nadezd-t",)                         # above the white roof that is drawn later
SBX3, SBY3 = TX0 + 8, TY1 - 12                                     # scale bar of the inset (5 m)
L("t-meritko", [(SBX3, SBY3), (SBX3 + 5 * M1, SBY3)], sw=2.0)
for k in range(6):
    L(f"t-meritko-{k}", [(SBX3 + M1 * k, SBY3 - 2.5), (SBX3 + M1 * k, SBY3 + 2.5)], sw=1.0)
EXTRA_TEXT.append(("t-meritko-t", SBX3 + 5 * M1 + 3, SBY3 - 2.5, "5 m", 3.5, INK))

PLAN_TITLE = "Svícov – půdorys v2: etapy 1–2 a věž (1 jednotka náčrtu = 0,12 m)"
print("vez vnitrek m2", round(math.pi * (RI ** 2), 1), "| dilna vnitrek m2", round(WS_IN.area * UNIT_M ** 2, 1),
      "| schody na ochoz", round((ST1 - ST0) * UNIT_M, 1), "m")
if os.environ.get('SVICOV_DEBUG'):
    _rl = LineString(ROAD_PTS)
    _hit = _rl.intersection(unary_union([ALLW] + [g for n_, g, _ in NEW_BODIES if n_.startswith('etapa')]))
    print("road hits masonry/bodies:", [(round(g.centroid.x), round(g.centroid.y)) for g in getattr(_hit, 'geoms', [_hit]) if not g.is_empty])
    print("road to well m", round(_rl.distance(Point(*WELL_C)) * UNIT_M, 2), "| G1", [round(v, 1) for v in G1], "G2", [round(v, 1) for v in G2])
