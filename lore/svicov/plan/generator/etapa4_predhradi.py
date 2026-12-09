"""Předhradí etapy 4: přízemí, K2a a K2b. Načítá etapa4.py."""
# Místní rámce: s roste k jihu, t dovnitř stájí, obojí v metrech.
def e4b_frame(a, b):
    dx, dy = _unit(a, b)

    def xy(s, t):
        return a[0] + M1 * (s * dx + t * dy), a[1] + M1 * (s * dy - t * dx)

    return xy


def e4b_box(xy, s0, s1, t0, t1):
    return Polygon([xy(s, t) for s, t in ((s0, t0), (s1, t0), (s1, t1), (s0, t1))])


def e4b_door(name, xy, s0, s1, side):
    width = abs(s1 - s0)
    angles = [i * math.pi / 32 for i in range(17)]
    pts = [xy(s0 + (s1 - s0) * math.cos(a), side * width * math.sin(a)) for a in angles]
    L(name + "-kridlo", [xy(s0, 0), pts[-1]], sw=1)
    L(name + "-oblouk", pts, sw=.65)
    return Polygon([xy(s0, 0), *pts])


E4B_GUARD_XY = e4b_frame((236.9, 6), (219, 52))
E4B_READ_XY = e4b_frame((252.8, -58), (236.9, 6))
E4B_WALL_M = .78
e4b_half = E4B_WALL_M / 2
E4B_GUARD_DOOR = (.22, 1.12)
E4B_STABLE_DOOR = (3.92, 5.32)
E4B_READ_DOOR = (-1.75, .25)
e4b_old_stab = STAB
e4b_old = unary_union([STAB, RET, MAIN, GATEB, ENTR])

# Zruš krátkou šikmou příčku, zachovej obě průběžné zdi. Řez u východního líce
# sleduje jeho sklon a končí v jeho zdivu, ne vně předhradí.
def e4b_east_face(y):
    return STAB.intersection(LineString([(271, y), (300, y)])).bounds[0]


e4b_old_cross = Polygon([(250, -18), (e4b_east_face(-18), -18),
                         (e4b_east_face(1), 1), (250, 1)])
e4b_r_cut = e4b_box(E4B_READ_XY, *E4B_READ_DOOR, -.65, .65)
STAB = STAB.difference(e4b_old_cross.union(e4b_r_cut))

e4b_w_raw = e4b_box(E4B_GUARD_XY, -.30, 5.80, -e4b_half, e4b_half)
e4b_g_cut = e4b_box(E4B_GUARD_XY, *E4B_GUARD_DOOR, -.65, .65)
e4b_s_cut = e4b_box(E4B_GUARD_XY, *E4B_STABLE_DOOR, -.65, .65)
e4b_w_parts = e4b_w_raw.difference(unary_union([e4b_old, e4b_g_cut, e4b_s_cut]))
# Odštípnutý úlomek v nepravidelném napojení není další zdí.
E4B_WEST = unary_union([p for p in e4b_w_parts.geoms if p.area >= .5])
e4b_f_raw = rect(241.5, -12 - M1 * e4b_half, 285, -12 + M1 * e4b_half)
E4B_FIRE = e4b_f_raw.difference(STAB.union(RET).union(MAIN))
ALLW = unary_union([MAIN, GATEB, STAB, ENTR, RET, E4B_WEST, E4B_FIRE])

e4b_read_mid = sum(E4B_READ_DOOR) / 2
e4b_stable_mid = sum(E4B_STABLE_DOOR) / 2
E4B_DOOR_SWINGS = unary_union([
    e4b_door("e4b-ctitarna-dvere-sever", E4B_READ_XY, E4B_READ_DOOR[0], e4b_read_mid, -1),
    e4b_door("e4b-ctitarna-dvere-jih", E4B_READ_XY, E4B_READ_DOOR[1], e4b_read_mid, -1),
    e4b_door("e4b-staje-dvere-sever", E4B_GUARD_XY, E4B_STABLE_DOOR[0], e4b_stable_mid, -1),
    e4b_door("e4b-staje-dvere-jih", E4B_GUARD_XY, E4B_STABLE_DOOR[1], e4b_stable_mid, -1),
    e4b_door("e4b-strazce-dvere", E4B_GUARD_XY, *E4B_GUARD_DOOR, 1),
])

DROP_EXTRA += ("xBOTIFbaTfk_XRhvMMqM4",)
EXTRA_TEXT.extend([
    ("e4b-staje-t", 245, 40, "stáje", 5, INK),
    ("e4b-ctitarna-t", 268, -54, "čítárna", 4.5, INK),
    ("e4b-pozarni-zed-t", 250, -8, "požární zeď", 3, INK),
])

# Schodiště: samostatný vstup strážce na spodní podestu a výstup přímo k bráně.
E4B_STAIR_W = .90
E4B_READ_STEPS, E4B_GUARD_STEPS = 17, 16
E4B_READ_RUN, E4B_GUARD_RUN = 4.30, (E4B_GUARD_STEPS - 1) * .23
E4B_READ_START, E4B_GUARD_START = -.30, E4B_GUARD_DOOR[1]
E4B_READ_HEAD = E4B_READ_START + E4B_READ_RUN
E4B_GUARD_HEAD = E4B_GUARD_START + E4B_GUARD_RUN
E4B_GUARD_UP = 6.35
E4B_GUARD_Z = -6.80
E4B_RISE = .20
E4B_STRINGER = .15


E4B_READ_STAIR_T = .46


def e4b_stair(name, xy, start, end, steps, upper, t0):
    t1 = t0 + E4B_STAIR_W
    flight = e4b_box(xy, start, end, t0, t1)
    for t in (t0, t1):
        L(name + f"-bok-{t}", [xy(start, t), xy(end, t)], sw=1)
    for i in range(steps):
        s = start + i * (end - start) / (steps - 1)
        L(name + f"-stupen-{i}", [xy(s, t0), xy(s, t1)], sw=.6)
    landing = e4b_box(xy, end, upper, t0, t1)
    for t in (t0, t1):
        L(name + f"-podesta-{t}", [xy(end, t), xy(upper, t)], sw=.65, style="dashed")
    L(name + "-vystup", [xy(upper, t0), xy(upper, t1)], sw=.65, style="dashed")

    mid = (t0 + t1) / 2
    tip = end - .12
    L(name + "-smer", [xy(start + .22, mid), xy(tip, mid)], sw=.95)
    L(name + "-hrot", [xy(tip - .25, mid - .19), xy(tip, mid), xy(tip - .25, mid + .19)], sw=.95)
    return flight, landing


E4B_READ_STAIR, E4B_READ_LANDING = e4b_stair(
    "e4b-ctitarna-schody", E4B_READ_XY, E4B_READ_START, E4B_READ_HEAD, E4B_READ_STEPS,
    E4B_READ_HEAD + .9, E4B_READ_STAIR_T)
E4B_GUARD_STAIR, E4B_GUARD_LANDING = e4b_stair(
    "e4b-strazce-schody", E4B_GUARD_XY, E4B_GUARD_START, E4B_GUARD_HEAD, E4B_GUARD_STEPS,
    E4B_GUARD_UP, e4b_half)
EXTRA_TEXT.extend([
    ("e4b-ctitarna-schody-t", 260, -33, "schody čítárny", 3, INK),
    ("e4b-strazce-schody-t", 243, 22, "schody strážce\n(předpoklad)", 3, INK),
])

# Dvojice průduchů je nad půdorysným řezem; ohniště je na severu v přízemí.
E4B_READ_CHIM = rect(262 - .75 * M1, -8.75 - .9 * M1, 262 + .75 * M1, -8.75)
E4B_READ_FLUES = [rect(262 + (x - .15) * M1, -8.75 - .6 * M1,
                       262 + (x + .15) * M1, -8.75 - .3 * M1) for x in (-.30, .30)]
E4B_HEARTH = rect(262 - .45 * M1, -8.75 - 1.35 * M1, 262 + .45 * M1, -8.75 - .9 * M1)
e4b_hearth_ring = list(E4B_HEARTH.exterior.coords)
L("e4b-ctitarna-ohniste", e4b_hearth_ring[1:] + e4b_hearth_ring[:1], sw=1.1)

e4b_chim_xy = e4b_frame((219.5, 61.5), _along((219.5, 61.5), GDIR, 1))
E4B_GUARD_CHIM = e4b_box(e4b_chim_xy, -.5, .5, -.5, .5)
E4B_GUARD_FLUE = e4b_box(e4b_chim_xy, -.2, .2, -.2, .2)


def e4b_chimney(name, body, flues):
    L(name, body.exterior.coords, sw=1.25, closed=True, fill="#ffffff")
    for i, flue in enumerate(flues):
        L(name + f"-pruduch-{i}", flue.exterior.coords, sw=.65, closed=True, fill=INK)


e4b_chimney("e4b-ctitarna-komin", E4B_READ_CHIM, E4B_READ_FLUES)
e4b_chimney("e4b-strazce-komin", E4B_GUARD_CHIM, [E4B_GUARD_FLUE])
EXTRA_TEXT.extend([
    ("e4b-ctitarna-komin-t", 266, -24, "krb a komín\n(předpoklad)", 2.8, INK),
    ("e4b-strazce-komin-t", 231, 66, "komín strážce", 3, INK),
])
E4B_MASONRY = [("e4b-zapadni-zed-staji", E4B_WEST), ("e4b-pozarni-zed", E4B_FIRE)]
FOOTPRINT = unary_union([FOOTPRINT, E4B_WEST, E4B_FIRE, E4B_READ_STAIR, E4B_GUARD_STAIR,
                         E4B_READ_CHIM, E4B_HEARTH])

# Etapa 4 načte modul před kreslením zdiva u G2. Při dokončení nahraď
# jen tuto kresbu, zkrácenou podle pokračování vnitřního líce podpory.
_e4b_finish = FINISH_PLAN


def FINISH_PLAN():
    global E4_NORTH, FOOTPRINT
    x = 188
    edge = E4_NORTH.intersection(LineString([(x, -300), (x, -270)])).bounds[3]
    tooth = e4_clip(E4_NORTH, ((x, -300), (1, 0)), ((x, edge), e4_ns))
    E4_NORTH = E4_NORTH.difference(tooth)
    FOOTPRINT = FOOTPRINT.difference(tooth)
    EXTRA_LINES[:] = [row for row in EXTRA_LINES if not row[0].startswith("e4-vjezd-severni-podpora-")]
    e4_masonry("e4-vjezd-severni-podpora", E4_NORTH)

    x, y = LEGEND_ANCHOR
    y += 51 + 12 * len(EXTRA_LEGEND)
    EXTRA_LEGEND.extend([None, None])
    _e4b_finish()
    del EXTRA_LEGEND[-2:]
    e4b_chimney("leg-e4b-komin", rect(x + 2, y, x + 20, y + 7),
                [rect(x + 5, y + 2, x + 9, y + 5), rect(x + 13, y + 2, x + 17, y + 5)])
    EXTRA_TEXT.append(("leg-e4b-komin-t", x + 28, y - 1, "komín a průduchy (etapa 4)", 7, INK))
    for k in range(4):
        L(f"leg-e4b-stupen-{k}", [(x + k * 5, y + 12), (x + k * 5, y + 19)], sw=.65)
    L("leg-e4b-schody", [(x, y + 15.5), (x + 20, y + 15.5)], sw=1)
    L("leg-e4b-hrot", [(x + 16, y + 13), (x + 20, y + 15.5), (x + 16, y + 18)], sw=1)
    EXTRA_TEXT.append(("leg-e4b-schody-t", x + 28, y + 11,
                       "směr stoupání schodů; horní podesta čárkovaně", 7, INK))
    for name, geom in E4B_MASONRY:
        e4_masonry(name, geom)
