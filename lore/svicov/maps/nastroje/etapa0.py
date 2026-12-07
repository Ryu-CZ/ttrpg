"""Phase 0: the Romanesque castle as Ramon received it (key version v1). Executed by draw.py when ETAPY
points here; etapy_zastavby.py (v2) and etapy_vez.py (v3) run it first.

Decisions of the user (30. 11. 2026) that belong to phase 0 and were applied back to v1:
- scale 1 sketch unit = 0.12 m;
- round tower, variant B: about 14.5 m across, walls about 3 m, same centre as the sketch; original entrance
  raised (+7 m), reached from the wall walk of the west curtain (drawn dotted);
- well in the courtyard, part of the ruin (restored and deepened in phase 1, see etapy_zastavby.py);
- the west flank is the steepest, a wild mountain stream (bystrina) below it cut the cliff (terrain.py
  west=3 river=1 traces the stream and stores it in the terrain file as `svicov_river`).
Drawing fixes: gate passages square to the walls (main gate 2.5 m for a cart, inner gate 2 m), one smooth
path from the main gate to the summit instead of the straight sketch segments.
Proposal of the drawing, not canon: exact positions and sizes of well, passages and path."""
import bisect, os

RIVER = d.pop('svicov_river', None)                  # stream course traced by terrain.py (river=1)
SOUTH = d.pop('svicov_south', None)                  # terrain.py south=1: river round the south, bridge (jih.py)
HILL = d.pop('svicov_hill', None)                    # terrain.py hill=1: natural hill and terraces (kopec.py)
def ground(name):
    """Terrain along an inset line, sampled from the final height field: metres above the courtyard datum
    Z_REF (field value at the well). Returns g(u) and line(a, b) = [(u, h)] between a and b."""
    rows = HILL['profiles'][name]
    us = [r[0] for r in rows]; hs = [r[3] - HILL['z_ref'] for r in rows]
    def g(u):
        assert us[0] - 1e-9 <= u <= us[-1] + 1e-9, (name, u)
        i = min(max(bisect.bisect_right(us, u) - 1, 0), len(us) - 2)
        return hs[i] + (u - us[i]) / (us[i + 1] - us[i]) * (hs[i + 1] - hs[i])
    def line(a, b): return [(a, g(a))] + [(u, h) for u, h in zip(us, hs) if a < u < b] + [(b, g(b))]
    return g, line
LEGEND_ANCHOR = (-200, 565) if SOUTH else (-200, 262)
TEXT_FIT = bool(SOUTH)                               # multi-line labels fully visible in Excalidraw
CONTOUR_KEYS = 'a0'                                  # gorge contours exceed the 123 keys of prefix 'a'

def rect(x0, y0, x1, y1):
    return Polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
def circle(c, r, n=48):
    return Polygon([(c[0] + r * math.cos(2 * math.pi * k / n), c[1] + r * math.sin(2 * math.pi * k / n)) for k in range(n)])
INK, THIN, WATER = "#1e1e1e", 1.5, "#1971c2"
UNIT_M = 0.12                                        # scale decision (30. 11. 2026)
M1 = 1 / UNIT_M                                      # sketch units per metre
def L(id_, pts, sw=THIN, style="solid", color=INK, closed=False, fill=None):
    EXTRA_LINES.append((id_, [tuple(p) for p in pts], sw, style, color, closed, fill))
def _unit(a, b):
    l_ = math.dist(a, b); return ((b[0] - a[0]) / l_, (b[1] - a[1]) / l_)
def _along(p, d_, t): return (p[0] + d_[0] * t, p[1] + d_[1] * t)
def _chaikin(pts, it=4):
    """corner cutting: rounds bends without overshoot; collinear runs (the gate passages) stay straight"""
    for _ in range(it):
        out = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            out += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]), (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
        pts = out + [pts[-1]]
    return pts

# ---------- tower variant B: same centre as the user's sketch, smaller ring ----------
TR_O, TR_I = 7.25 / UNIT_M, 4.25 / UNIT_M             # outer / inner radius in sketch units (14.5 m, 8.5 m)
TOWER = (TC, TR_O, TR_O)                               # read by etapy_zastavby.py (workshop, lean-to front)
def _ext(f1a, f1b, f2a, f2b, back=8.0, fwd=30.0):
    """extend a wall end (two face lines ending at f1b, f2b) into the new tower ring"""
    d1, d2 = _unit(f1a, f1b), _unit(f2a, f2b)
    return Polygon([_along(f1b, d1, -back), _along(f1b, d1, fwd), _along(f2b, d2, fwd), _along(f2b, d2, -back)])
EXT_W = _ext((-81, -48), (-32, -18), (-69, -52), (-27, -25))      # west curtain wall
EXT_E = _ext((137, 48), (112, 54), (133, 40), (109, 46))          # east wall
RING = ellipse(TC, TR_O, TR_O).difference(ellipse(TC, TR_I, TR_I))
MAIN = MAIN.difference(ellipse(TC, 81.4, 85.2)).union(perturb(unary_union([RING, EXT_W, EXT_E]), 700, 0.3))

# ---------- gates: passages square to the walls (draw.py cuts them along the sketched path) ----------
# Inner gate: the old slanted cuts are walled up, new ones cut at right angles, 2 m wide (pack animal,
# handcart, rider; the turn inside the gate room keeps carts out, they unload in the outer bailey).
_old = PASS.intersection(unary_union([Point(214, -222).buffer(12), Point(182, -242).buffer(11)]))
_zone = unary_union([Point(214, -222).buffer(16), Point(182, -242).buffer(15)])
MAIN = MAIN.union(unary_union(main).intersection(_old.buffer(1.5)))
MAIN = MAIN.union(MAIN.buffer(0.8).buffer(-0.8).intersection(_zone))      # smooth the seams of the walled-up cuts
def _gate(a, b, near, thick, hw=1.0 / UNIT_M):
    """passage square to the wall a-b at the foot of `near` on its centre line; returns centre and outward normal"""
    d_ = _unit(a, b); n_ = (-d_[1], d_[0])
    t_ = (near[0] - a[0]) * d_[0] + (near[1] - a[1]) * d_[1]
    c_ = _along(a, d_, t_); h_ = thick / 2 + 3
    cut = Polygon([(c_[0] + d_[0] * s1 + n_[0] * s2, c_[1] + d_[1] * s1 + n_[1] * s2) for s1, s2 in ((-hw, -h_), (hw, -h_), (hw, h_), (-hw, h_))])
    return c_, n_, cut
G1, G1N, _c1 = _gate((180, -197), (237, -242), (213.2, -223.3), 7.0)   # outer passage, from the outer bailey
G2, G2N, _c2 = _gate((177, -228), (199, -289), (182.5, -243.3), 6.0)   # inner passage, into the courtyard
MAIN = MAIN.difference(unary_union([_c1, _c2]))
# main gate: passage 2.5 m wide for a cart, square to the gatehouse on its own axis (walls.py: pS -> pN)
_gS, _gN = (194.3, 69.0), (202.0, 46.8)
GDIR = _unit(_gS, _gN); GM = ((_gS[0] + _gN[0]) / 2, (_gS[1] + _gN[1]) / 2); _gn = (-GDIR[1], GDIR[0])
_ghw = 1.25 / UNIT_M
_gcut = Polygon([(GM[0] + GDIR[0] * a_ + _gn[0] * b_, GM[1] + GDIR[1] * a_ + _gn[1] * b_)
                 for a_, b_ in ((-30, -_ghw), (30, -_ghw), (30, _ghw), (-30, _ghw))])
GATEB = perturb(GATE.difference(_gcut), 400, 0.25).difference(MAIN)
ALLW = unary_union([MAIN, GATEB, STAB, ENTR, RET])

# ---------- raised entrance: where the west wall walk meets the tower ----------
_c0, _dc = (-29.5, -21.5), _unit((-75.0, -50.0), (-29.5, -21.5))  # wall centre line, towards the tower
_fx, _fy = _c0[0] - TC[0], _c0[1] - TC[1]
_b = _fx * _dc[0] + _fy * _dc[1]
_t = -_b - math.sqrt(_b * _b - (_fx * _fx + _fy * _fy - TR_O ** 2))  # first hit of the outer face
PD = _along(_c0, _dc, _t)                                          # door on the outer face
RD = _unit(PD, TC)                                                 # radial, into the tower
TD = (-RD[1], RD[0])
DW = 0.5 / UNIT_M                                                  # half width: door 1 m
def _dp(s_, w_): return (PD[0] + RD[0] * s_ + TD[0] * w_, PD[1] + RD[1] * s_ + TD[1] * w_)
DOOR = Polygon([_dp(-3, -DW), _dp(TR_O - TR_I + 2, -DW), _dp(TR_O - TR_I + 2, DW), _dp(-3, DW)])
TH_D = math.degrees(math.atan2(PD[1] - TC[1], PD[0] - TC[0]))
L("e0-vstup", list(DOOR.intersection(ellipse(TC, TR_O + 0.5, TR_O + 0.5)).exterior.coords), sw=1.5, style="dotted", closed=True)
_lv = _along(PD, (-RD[0], -RD[1]), 6)
EXTRA_TEXT.append(("e0-vstup-t", _lv[0] + 4, _lv[1] - 24, "vstup do věže z ochozu\nve výšce +7 m", 4, INK))

# ---------- well: part of the Romanesque ruin ----------
# User 30. 11. 2026: near the centre of the free courtyard, 1 m west and 1 m south of its centroid (87, -163),
# so later wings along the curtain walls keep their space. Shaft 1.6 m, stone curb 2.6 m (drawing proposal).
# The cave found while deepening it in phase 1 is DM-only and is not drawn.
WELL_C = (87.0 - 1.0 / UNIT_M, -163.0 + 1.0 / UNIT_M)
WR_O, WR_I = 1.3 / UNIT_M, 0.8 / UNIT_M
WELL = perturb(ellipse(WELL_C, WR_O, WR_O).difference(ellipse(WELL_C, WR_I, WR_I)), 900, 0.15)
NEW_BODIES += [("etapa0-studna", WELL, 'empty')]
EXTRA_TEXT.append(("e0-studna-t", WELL_C[0] + WR_O + 4, WELL_C[1] - 4, "studna\n(z ruiny)", 4, INK))
FOOTPRINT = unary_union([g for g in (FOOTPRINT, ellipse(TC, TR_O, TR_O), ellipse(WELL_C, WR_O, WR_O)) if g is not None])

# ---------- path: one smooth curve from the main gate to the summit, square through the gate passages ----------
DROP_EXTRA = ('hM750unlz0VxqKp8N486m', 'ipOnPKkHFgHdlCGTowHFm', 'J-lAko8MO3f6yV1vwBGhY', 'mMJaAs55eLFGfKW3l9nHN')
ROAD = [(195.4, 74.8), GM, _along(GM, GDIR, 14), (209.0, 20.0), (219.0, -20.0), (233.0, -95.0), (233.0, -160.0),
        _along(G1, G1N, 16), _along(G1, G1N, 6), G1, _along(G1, G1N, -6),
        _along(G2, G2N, 6), G2, _along(G2, G2N, -6), _along(G2, G2N, -16),
        (140.0, -254.0), (108.0, -246.0), (80.0, -215.0), (55.0, -168.0), (46.0, -112.0), (42.0, -62.0)]
if HILL:    # kopec.py shaped the road profile along these control points; they must match the drawn path
    assert len(ROAD) == len(HILL['road_ctl']) and all(math.dist(a, b) < 1e-6 for a, b in zip(ROAD, HILL['road_ctl']))
ROAD_PTS = _chaikin(ROAD)
L("e-cesta", ROAD_PTS, sw=4.0, style="dotted", color="#2f9e44")

# ---------- south=1: wild river round the south side, bridge, outer road, arrow to Voskovice ----------
# All coordinates come from the terrain file (jih.py); nothing is smoothed or re-entered here.
def _chevron(id_, tip, d_, size, color, sw, closed=False):
    pts = [_along(_along(tip, d_, -size), (-d_[1], d_[0]), sg * size * 0.55) for sg in (1, -1)]
    L(id_, [pts[0], tip, pts[1]], sw=sw, color=color, closed=closed, fill=color if closed else None)
def _bridge(id_, a, b, half, flare):
    """two deck edges a-b with flared ends (abutments)"""
    d_ = _unit(a, b); n_ = (-d_[1], d_[0])
    for nm, sg in (("l", 1), ("p", -1)):
        p0_, p1_ = _along(a, n_, sg * half), _along(b, n_, sg * half)
        f0_ = _along(_along(p0_, d_, -flare), n_, sg * flare); f1_ = _along(_along(p1_, d_, flare), n_, sg * flare)
        L(f"{id_}-hrana-{nm}", [p0_, p1_], sw=2.0)
        L(f"{id_}-opera-{nm}0", [f0_, p0_], sw=2.0)
        L(f"{id_}-opera-{nm}1", [p1_, f1_], sw=2.0)
if SOUTH:
    DROP_EXTRA += ('JyG4CKFoosnM7-KCvsXS0',)         # outer road of the sketch: redrawn from the shared geometry
    # gate labels of the sketch moved so that no contour or other line runs through them (draw.py, sketch units);
    # "vnitřní brána" is set on one line, its two-line box does not fit anywhere beside the gate
    LABEL_MOVE = {'51chL4zBETYnYP7Ki8v8N': {'x': 175.75, 'y': 29.56, 'angle': math.radians(15)},
                  'dwVu-g30RpSI4lMO4TyRN': {'x': 136.29, 'y': -261.74, 'angle': math.radians(10), 'width': 45.46,
                                            'height': 9.47, 'text': 'vnitřní brána', 'originalText': 'vnitřní brána'},
                  'xBOTIFbaTfk_XRhvMMqM4': {'x': 233.2, 'y': 26.12}}      # fix 2: "stáje" off a contour
    _br = SOUTH['bridge']
    DECK_POLY = Polygon(_br['deck'])
    _axis = [tuple(q) for q in SOUTH['axis'] if q[1] >= -400]     # same north end of the drawn line as before
    _rv = LineString(_axis).difference(DECK_POLY)    # the water is hidden under the deck
    for k, g_ in enumerate(getattr(_rv, 'geoms', [_rv])):
        L(f"e-reka-{k}", list(g_.coords), sw=3.0, color=WATER)
    _rl = min(_axis, key=lambda q: abs(q[1] + 260))
    EXTRA_TEXT.append(("e-reka-t", _rl[0] - 40, _rl[1] - 4, "dravá řeka", 6, WATER))
    # flow arrow beside the south-eastern reach, on the castle side (free of dense contours)
    _fd = _unit((215.0, 341.71015), (300.0, 385.0)); _fn = (-_fd[1], _fd[0])
    _fc = _along((257.5, 363.4), _fn, -14.0)
    L("e-tok-osa", [_along(_fc, _fd, -14), _along(_fc, _fd, 8)], sw=2.0, color=WATER)
    _chevron("e-tok-hrot", _along(_fc, _fd, 15), _fd, 8, WATER, 1.0, closed=True)
    L("e-cesta-vnejsi", SOUTH['road'], sw=4.0, style="dotted", color="#2f9e44")
    _bridge("e0-most", tuple(_br['castle_end']), tuple(_br['village_end']), math.dist(_br['deck'][0], _br['deck'][3]) / 2, 6.0)
    _a0, _a1 = (tuple(q) for q in SOUTH['arrow'])
    _most_xy, _voskovice_xy = (171.0, 263.0), (28.0, 424.0)
    if "water_level" in _br:  # southwest crossing (005)
        LABEL_MOVE['51chL4zBETYnYP7Ki8v8N'].update(x=169.75, y=23.56)  # clear of the relocated road
        _bx, _by = _br['center']
        _most_xy = (_bx - 7.5, _by + 8.5)
        _voskovice_xy = (_a1[0] - 13.0, _a1[1] + 4.0)
    EXTRA_TEXT.append(("e0-most-t", *_most_xy, "most", 6, INK))
    L("e-voskovice-osa", [_a0, _a1], sw=4.0, color="#2f9e44")
    _chevron("e-voskovice-hrot", _a1, _unit(_a0, _a1), 13, "#2f9e44", 4.0)
    EXTRA_TEXT.append(("e-voskovice-t", *_voskovice_xy, "Voskovice", 7, "#2f9e44"))
    _gaps = [rect(x_ - 1, y_ - 0.5, x_ + len(s_) * fs_ * 0.6 + 1, y_ + fs_ * 1.25 + 0.5)
             for id_, x_, y_, s_, fs_, _ in EXTRA_TEXT if id_ in ("e-reka-t", "e0-most-t")]
    FOOTPRINT = unary_union([FOOTPRINT, DECK_POLY] + _gaps)   # no contours through the deck and the new labels

# ---------- wild mountain stream (bystrina) in the gorge below the west cliff ----------
elif RIVER:
    _rv = LineString(RIVER).intersection(Polygon([(-232, -400), (60, -400), (60, 229), (-232, 229)]))
    for k, g_ in enumerate(getattr(_rv, 'geoms', [_rv])):
        L(f"e-potok-{k}", _chaikin(list(g_.coords), 3), sw=3.0, color=WATER)
    _rl = min(RIVER, key=lambda q: abs(q[1] + 260))
    EXTRA_TEXT.append(("e-potok-t", _rl[0] - 34, _rl[1] - 4, "dravý\npotok", 6, WATER))

# ---------- north arrow (user 30. 11. 2026: south = bottom of the sheet; rotate with NORTH_DEG, clockwise) ----------
NORTH_DEG = 0.0
NA_C, NA_R = (-190.0, -385.0), 20.0
def _rot(p):
    a_ = math.radians(NORTH_DEG); x_, y_ = p[0] - NA_C[0], p[1] - NA_C[1]
    return (NA_C[0] + x_ * math.cos(a_) - y_ * math.sin(a_), NA_C[1] + x_ * math.sin(a_) + y_ * math.cos(a_))
_nx, _ny = NA_C
L("sever-osa", [_rot((_nx, _ny + NA_R)), _rot((_nx, _ny - NA_R + 4))], sw=1.5)
L("sever-hrot-l", [_rot((_nx, _ny - NA_R - 2)), _rot((_nx - 6, _ny - NA_R + 12)), _rot((_nx, _ny - NA_R + 8))], sw=1.5, closed=True, fill=INK)
L("sever-hrot-p", [_rot((_nx, _ny - NA_R - 2)), _rot((_nx + 6, _ny - NA_R + 12)), _rot((_nx, _ny - NA_R + 8))], sw=1.5, closed=True)
L("sever-kruh", list(circle(NA_C, 9, 32).exterior.coords), sw=1.0, closed=True)
_st = _rot((_nx, _ny - NA_R - 12))
EXTRA_TEXT.append(("sever-t", _st[0] - 3.2, _st[1] - 5, "S", 10, INK))

# 007: retain the crown geometry while the later phases compute their upper floors and sections.
# The footing belongs to the final main plan only.
if HILL:
    GARDEN_LABEL = (168, -122, 4.9)                   # full-size text does not fit between the footing and the cliff
    CURTAIN_CROWN = MAIN
    CURTAIN_FOOT_M = 1.9
    # Consecutive outside-face knuckles from the K1 survey (sketch units).
    _CURTAIN_RUNS = (
        ((223.54, -226.82), (241.63, -241.10)),
        ((242.13, -244.72), (199.39, -293.82), (41.91, -316.93), (-34.11, -246.07),
         (-102.30, -130.59), (-80.42, -47.30), (-12.05, -5.78)),
        ((86.69, 60.24), (140.23, 47.10), (140.29, -62.64), (182.92, -194.86),
         (208.94, -215.25)),
    )

def _curtain_foot():
    """Survey the actual thickness, offset only the exterior, and leave the crown unchanged."""
    from statistics import median
    from kopec import ROAD_BAND
    from sraz import ROAD_HALF

    core = max(CURTAIN_CROWN.geoms, key=lambda g: g.area)
    face_ = list(core.exterior.coords)[:-1]
    near = lambda a: min(range(len(face_)), key=lambda j: math.dist(face_[j], a))
    road = LineString(ROAD_PTS)
    road_band = road.buffer(ROAD_BAND[0] + 0.501 * M1, quad_segs=32)
    outer_band = LineString(SOUTH['road']).buffer(ROAD_HALF + 0.501 * M1, quad_segs=32)
    # Beyond the north end of RET its sketched alignment still terminates the footing.
    # A mere polygon subtraction leaves a lobe on the far side of the retaining wall.
    ret_head = min(RET.geoms, key=lambda g: g.bounds[1])
    ret_tip = min(list(ret_head.exterior.coords), key=lambda p: p[0])
    ret_dir = _unit((240, -246), (271, -98))
    ret_east = (ret_dir[1], -ret_dir[0])
    ret_a, ret_b = [_along(ret_tip, ret_dir, s) for s in (-100, 200)]
    ret_stop = Polygon([ret_a, ret_b, _along(ret_b, ret_east, 100), _along(ret_a, ret_east, 100)])
    # Stop on the visible ENTR joint rather than filling the hairline between its
    # perturbed west face and the old curtain.
    entr_ring = list(ENTR.exterior.coords)[:-1]
    ex, ey = min(entr_ring, key=lambda p: p[1])
    seam = sorted((p for p in entr_ring if p[0] < ex + 0.5 and p[1] < ey + 12), key=lambda p: p[1])
    entr_stop = Polygon(seam + [(ex - 1, seam[-1][1]), (ex - 1, ey)])
    # Only new masonry is clipped at adjoining bodies; their faces are never re-cut.
    contact = unary_union([GATEB, STAB, ENTR, entr_stop, RET, ret_stop, ellipse(TC, TR_O, TR_O), DECK_POLY])
    extras = []
    for run_id, run_ in enumerate(_CURTAIN_RUNS):
        ends = [near(p) for p in run_]
        strips = []
        for j, k in zip(ends, ends[1:]):
            assert j < k, (j, k)
            chain = face_[j:k + 1]
            u = _unit(chain[0], chain[-1])
            n = (-u[1], u[0])

            def thickness(p):
                ray = LineString([_along(p, n, 0.01), _along(p, n, -15)])
                hit = core.intersection(ray)
                return next((g.length for g in getattr(hit, 'geoms', (hit,))
                             if g.geom_type == 'LineString' and g.distance(Point(p)) < 0.02), 15)

            measured = [thickness(p) for p in chain]
            centre = median(measured)
            # At a corner the normal can hit the neighbouring wall rather than the opposing face.
            # Continue the thickness of this run through that joint.
            offsets = [CURTAIN_FOOT_M * M1 - (w if abs(w - centre) <= 1.5 else centre) for w in measured]
            # Bevel the two free ends at G1 at 45° back into the old face.
            if (run_id == 0 and j == ends[0]) or (run_id == 2 and k == ends[-1]):
                jamb = chain[0 if run_id == 0 else -1]
                offsets = [min(w, abs(sum((a-b)*d for a,b,d in zip(p, jamb, u))))
                           for p, w in zip(chain, offsets)]
            new = [_along(p, n, w) for p, w in zip(chain, offsets)]
            strips.append((chain, new, u))
        for (old_a, new_a, u), (old_b, new_b, v) in zip(strips, strips[1:]):
            a, b = new_a[-1], new_b[0]
            cross = u[0]*v[1] - u[1]*v[0]
            if abs(cross) > 1e-6:
                m = _along(a, u, ((b[0]-a[0])*v[1] - (b[1]-a[1])*v[0]) / cross)
                extras.append(Polygon([old_a[-1], a, m, b]).buffer(0))
        for old, new, _ in strips:
            extras.append(Polygon(old + new[::-1]).buffer(0))
        # The two strips meeting the round tower continue to its face, not across the tower.
        if run_id in (1, 2):
            last = run_id == 1
            old, new, u = strips[-1 if last else 0]
            end = -1 if last else 0
            a, b = old[end], new[end]
            span = (CURTAIN_FOOT_M * M1) * (1 if last else -1)
            extras.append(Polygon([a, b, _along(b, u, span), _along(a, u, span)]))
    garden = None
    if 'GARDEN_DOOR' in globals():
        # Lengthen the existing cut along its axis, without moving or widening either jamb.
        edge = list(GARDEN_DOOR.exterior.coords)[:4]
        garden = Polygon([edge[0], edge[1], _along(edge[2], GN, CURTAIN_FOOT_M * M1),
                          _along(edge[3], GN, CURTAIN_FOOT_M * M1)])
    gate = Polygon([_along(p, G1N, CURTAIN_FOOT_M * M1) if
                    sum((a-b)*c for a,b,c in zip(p, G1, G1N)) > 0 else p
                    for p in list(_c1.exterior.coords)[:-1]])
    raw = unary_union(extras).difference(CURTAIN_CROWN)
    return raw.difference(unary_union([contact, road_band, outer_band, gate] + ([garden] if garden is not None else [])))

# Old hill drawings without the elevation sample tile still reproduce from their terrain files.
CURTAIN_VIEWS = bool(HILL and 'curtain_ground' in HILL)
CURTAIN_PROFILE = globals().get("CURTAIN_PROFILE", "rimsy")
TALUS_TOP = 2.5
CURTAIN_COVER_DROP = 0.08  # m; high edge of each coping is at the dimensioned level
_CURTAIN_ADDED = None

def _curtain_addition():
    global _CURTAIN_ADDED
    if _CURTAIN_ADDED is None:
        _CURTAIN_ADDED = _curtain_foot()
    return _CURTAIN_ADDED

def curtain_height(p):
    """Metres from Z_REF, interpolated from the final terrain field at plan point p."""
    x0, y0, d, rows = HILL['curtain_ground']
    x, y = (p[0] - x0) / d, (p[1] - y0) / d
    i, j = int(x), int(y)
    assert 0 <= x < len(rows[0])-1 and 0 <= y < len(rows)-1, p
    r, s = x-i, y-j
    return (1-s)*((1-r)*rows[j][i] + r*rows[j][i+1]) + s*((1-r)*rows[j+1][i] + r*rows[j+1][i+1])

def curtain_face(xy, outside, inside, added_only=False):
    """Extreme coordinate along a unit-length axis, using the same addition as the main plan."""
    a, b = xy(outside), xy(inside)
    ray = LineString([a, b])
    solids = _curtain_addition()
    hit = ray.intersection(solids)
    if not added_only:
        hit = hit.union(ray.intersection(CURTAIN_CROWN))
    if hit.is_empty:
        return None
    d_ = hit.distance(Point(a))
    return outside + math.copysign(d_, inside - outside)

def curtain_outer(co, foot, founded, z_toe, upper):
    """Outer section vertices from the foundation up to the vertical face."""
    if CURTAIN_PROFILE == "prikos":
        return [(foot, founded), (foot, z_toe), (co, TALUS_TOP)]
    mid = (co + foot)/2
    return [(foot, founded), (foot, 2.5-CURTAIN_COVER_DROP), (mid, 2.5),
            (mid, upper-CURTAIN_COVER_DROP), (co, upper)]

def talus_angle(co, foot, z_toe):
    return math.degrees(math.atan2(TALUS_TOP - z_toe, abs(foot-co)*UNIT_M))

def curtain_cover(co, raised, top):
    """Triangular weathering over the exposed crown, with a 60° fall outward."""
    return [(co, top), (raised, top), (raised, top + abs(raised-co)*UNIT_M*math.sqrt(3))]

COVER_FILL = "#e9ecef"

def library_cover_band(prefix, view, start, end, openings, interruptions):
    """Project the sloping face of W on the library crown (nominal shelf 0.42 m)."""
    height = H_WALL + 0.42 * math.sqrt(3)
    def band(a, b):
        return Polygon([view(a, H_WALL), view(b, H_WALL), view(b, height), view(a, height)])
    visible = band(start, end).difference(unary_union([openings, *[band(a, b) for a, b in interruptions]]))
    for k, part in enumerate(visible.geoms if hasattr(visible, "geoms") else [visible]):
        if not part.is_empty:
            L(f"{prefix}-kryti-plocha-{k}", part.exterior.coords, sw=0.9, closed=True, fill=COVER_FILL)
    return height

def curtain_section(view, xy, co, ci, bottom, top, upper, clip=None):
    """Return cut body and toe; section axes are in sketch units, heights in metres."""
    sign = math.copysign(1, co-ci)
    foot = curtain_face(xy, co + sign*25, ci, added_only=True)
    assert foot is not None, (co, ci, xy(co))
    z_toe = curtain_height(xy(foot))
    founded = min(bottom, z_toe - 0.2)
    profile = [(ci, bottom), (co, bottom), (co, founded),
               *curtain_outer(co, foot, founded, z_toe, upper), (co, top), (ci, top)]
    body = Polygon([view(*p) for p in profile])
    if clip is not None:
        body = body.intersection(Polygon([view(x, h) for x, h in
                                         [(co+sign*25, clip), (ci, clip), (ci, top), (co+sign*25, top)]]))
    return body, foot

def curtain_ground_line(xy, a, b):
    """Sample a transverse ground line up to and including the toe."""
    n = max(1, math.ceil(abs(b-a)))
    return [(x, curtain_height(xy(x))) for x in (a+(b-a)*i/n for i in range(n+1))]

def curtain_dimensions(prefix, view, co, ci, foot, upper, hdim=None, *, z_toe=None):
    """Label the coping or talus and keep the original thickness dimension."""
    sign = math.copysign(1, co-ci)
    if CURTAIN_PROFILE == "prikos":
        angle = talus_angle(co, foot, z_toe)
        text = f"+2,50 horní hrana příkosu\n≈ {angle:.0f}°"
        if hdim is None:  # R1-6 starts above the talus; do not extend the cut or draw a false leader.
            tx, ty = view(co, 3.5)
            tx -= 64
            ty += 7
            text += " · pod výřezem"
        else:
            b = co + sign*17
            h = TALUS_TOP if sign < 0 else TALUS_TOP + 0.9  # Rychta: nad odkazem ke kamnům
            L(f"{prefix}-prikos-kota", [view(co, TALUS_TOP), view(b-sign*5, h), view(b, h)], sw=0.65)
            tx, ty = view(b, h)
            tx += -49 if sign < 0 else 2
            ty -= 5
        EXTRA_TEXT.append((f"{prefix}-prikos-popis", tx, ty, text, 3.2, INK))
    else:
        for k, (h, face) in enumerate(((upper, co), (2.5, (co+foot)/2))):
            if hdim is None and k: break                 # cropped cut shows only the upper setback
            a, b = face + sign*5, face + sign*9
            L(f"{prefix}-rimsa-kota-{k}", [view(face, h), view(a, h), view(b, h)], sw=0.65)
            tx, ty = view(b, h)
            EXTRA_TEXT.append((f"{prefix}-rimsa-popis-{k}", tx-8 if sign < 0 else tx+1, ty-5,
                               f"+{h:.1f}".replace('.', ','), 3.2, INK))
    if hdim is not None:
        L(f"{prefix}-pata-kota", [view(foot, hdim), view(ci, hdim)], sw=0.8)
        for k, x in enumerate((foot, ci)):
            L(f"{prefix}-pata-kota-{k}", [view(x, hdim-0.18), view(x, hdim+0.18)], sw=0.8)
        tx, ty = view((foot+ci)/2, hdim)
        EXTRA_TEXT.append((f"{prefix}-pata-popis", tx-5, ty+2, f"{abs(foot-ci)*UNIT_M:.2f} m".replace('.', ','), 3.2, INK))

def _draw_curtain_foot():
    global MAIN, ALLW
    added = _curtain_addition()
    # Snap the zero-width join created by successive intersections, without buffering the inside face.
    from shapely.ops import linemerge, snap
    crown_face = CURTAIN_CROWN.boundary.intersection(added.buffer(0.001)).intersection(MAIN.boundary.buffer(0.001))
    parts = [g for g in getattr(crown_face, 'geoms', (crown_face,)) if g.geom_type == 'LineString']
    crown_face = linemerge(parts)
    for k, line in enumerate(getattr(crown_face, 'geoms', (crown_face,))):
        if line.geom_type == 'LineString' and line.length > 0.3:
            L(f"zdivo-koruna-{k}", list(line.coords), sw=0.8, style="dashed")
    # GEOS can split a shared edge when overlay introduces rounded intersection coordinates.
    merged = MAIN.union(snap(added, MAIN, 1e-8))
    # The tower join can enclose an edge-on overlay sliver; keep all real holes.
    MAIN = unary_union([Polygon(g.exterior, [h for h in g.interiors if Polygon(h).area > 0.02])
                        for g in getattr(merged, 'geoms', (merged,))])
    ALLW = ALLW.union(added)

VRCHOL = (4, -78, "vrchol ▲")         # label left of the summit, clear of the kitchen and the path
PLAN_TITLE = "Svícov – půdorys v1: původní tvrz (1 jednotka náčrtu = 0,12 m)"

def FINISH_PLAN():
    """called by draw.py after the phase files: legend rows of line symbols and the scale bar,
    placed under the style rows of EXTRA_LEGEND (their number depends on the phase)"""
    rows = [("horni", "otvor ve vyšším podlaží (vstup do věže)")]
    if SOUTH: rows += [("reka", "dravá řeka — schematická osa, šířka nezobrazena"), ("most", "most"), ("tok", "směr toku řeky")]
    elif RIVER: rows.append(("potok", "dravý potok (bystřina, vyhloubila západní sráz)"))
    if HILL:
        _draw_curtain_foot()
        rows.append(("koruna", "líc hradby nad příkosem (horní hrana příkosu)"
                     if CURTAIN_PROFILE == "prikos" else "líc koruny hradby (nad římsami)"))
    x0, ya = LEGEND_ANCHOR
    y0 = ya + 51 + 12 * len(EXTRA_LEGEND)
    for j, (lid, txt) in enumerate(rows):
        yy = y0 + 12 * j
        if lid == "horni":
            L("leg-horni", [(x0, yy), (x0 + 22, yy), (x0 + 22, yy + 7), (x0, yy + 7)], sw=1.5, style="dotted", closed=True)
        elif lid == "most":
            _bridge("leg-most", (x0 + 3, yy + 3.5), (x0 + 19, yy + 3.5), 2.0, 2.0)
        elif lid == "tok":
            L("leg-tok-osa", [(x0, yy + 3.5), (x0 + 16, yy + 3.5)], sw=2.0, color=WATER)
            _chevron("leg-tok-hrot", (x0 + 22, yy + 3.5), (1.0, 0.0), 7, WATER, 1.0, closed=True)
        elif lid == "koruna":
            L("leg-koruna", [(x0, yy + 3.5), (x0 + 22, yy + 3.5)], sw=0.8, style="dashed")
        else:
            L(f"leg-{lid}", [(x0, yy + 3.5), (x0 + 22, yy + 3.5)], sw=3.0, color=WATER)
        EXTRA_TEXT.append((f"leg-{lid}-t", x0 + 28, yy - 1, txt, 7, INK))
    SBX, SBY = float(x0), y0 + 12 * len(rows) + 3                 # main scale bar (10 m)
    L("m-meritko", [(SBX, SBY), (SBX + 10 * M1, SBY)], sw=3.0)
    for k in range(11):
        L(f"m-meritko-{k}", [(SBX + k * M1, SBY - (3 if k % 5 == 0 else 1.5)), (SBX + k * M1, SBY + (3 if k % 5 == 0 else 1.5))], sw=1.5)
    EXTRA_TEXT.extend([("m-meritko-t0", SBX - 1.5, SBY + 4, "0", 5, INK), ("m-meritko-t5", SBX + 5 * M1 - 2, SBY + 4, "5", 5, INK),
                       ("m-meritko-t10", SBX + 10 * M1 - 3, SBY + 4, "10 m", 5, INK)])
    if HILL:
        EXTRA_TEXT.append(("leg-teren-007", x0, SBY + 19,
            ("Pata zesílena ven, terén upraven; u G1 zůstává rovný příjezd.\n"
             "Příkos: tvar je návrh, statika neověřena. v1–v3 ukazují starší kresbu s římsami."
             if CURTAIN_PROFILE == "prikos" else
             "Pata hradby je zesílena směrem ven; terén u paty byl upraven.\n"
             "Výjimka u G1: příjezd k bráně zůstává rovný.")
            + "\nPodrobnosti a měření: 007.", 6, INK))
