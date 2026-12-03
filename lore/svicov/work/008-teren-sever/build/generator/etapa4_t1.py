"""K7: půdorys a řez strážnicí T1. Souřadnice plánu v j., kóty v m od nádvoří."""
T1_FLOOR, T1_TOP, T1_RIDGE = H_WALL, 10.0, 13.0
T1_LOWER, T1_WALL, T1_SILL, T1_HEAD = 3.8, 0.50, 7.30, 9.40
T1_EYE, T1_DOOR_TOP = T1_FLOOR + 1.60, T1_FLOOR + 2.00
T1_EYE_BACK = 0.30                  # za vnitřním lícem
T1_SPLAY = ("JV", "JZ")
T1_SPLAY_LIP = 0.30                 # účinná hrana od vnitřního líce
T1_SPLAY_DROP = 0.60                # sklon od hrany k vnějšímu líci
T1_SV_THROAT, T1_SV_INSIDE = 0.30, 1.00  # délka vnějšího hrdla, vnitřní šířka
T1_FRAME = (2060, 2100, 2620, 2460)
T1_SHIFT = (1970, 2500)


def _t1_build():
    doors = list(_p2_t1_doors())
    _, no, ni, _, _, _ = doors[0]
    _, so, si, _, _, _ = doors[1]
    # Stávající vnější líc koruny. Mezi ostěními G1 jej spojuje obrys stropu brány.
    def face(a, b):
        poly = min(CURTAIN_CROWN.geoms, key=lambda g: g.exterior.distance(Point(a)))
        return _p2seq(list(poly.exterior.coords), a, b)

    north_east = face(no, (223.54, -226.82))
    south = face((208.94, -215.25), so)
    outer = Polygon([no] + north_east + south[:-1] + [so, si, (178, -205),
                    (176.9, -236.5), (182.8, -252.1), (194.5, -285.6), ni])
    assert outer.is_valid, outer.wkt
    stair = rect(182, -209.8 - 14 * 0.20 * M1, 182 + 0.9 * M1, -209.8)
    # Půdorys c1 zůstává; na +7 jsou nejnižší tři nášlapy pod podlahou.
    sx, sy, ex, ey = stair.bounds
    hole = rect(sx, sy, ex, ey - 3 * 0.20 * M1)
    walls = outer.difference(outer.buffer(-T1_WALL * M1, join_style=2)).difference(hole)
    door_symbols = []
    for name, end, inner, across, forward, width in doors:
        hinge = _along(end, across, 0.02 * M1)
        door_symbols.append((name, hinge, across, forward, width))

    def window(name, a, b, where, width):
        tangent = _unit(a, b)
        p = _along(a, tangent, math.dist(a, b) * where)
        outward = (tangent[1], -tangent[0])
        if outer.covers(Point(_along(p, outward, 2))):
            outward = mul(outward, -1)
        v = _along(p, outward, 5)
        c = outer.boundary.intersection(LineString([v, _along(p, outward, -12)]))
        if c.geom_type != "Point":
            c = min(c.geoms, key=lambda q: q.distance(Point(v)))
        p = (c.x, c.y)
        ends = [_along(p, tangent, sign * width * M1 / 2) for sign in (-1, 1)]
        return name, p, tangent, outward, ends

    windows = [
        window("SV", (199.39, -293.82), (242.13, -244.72), 0.10, 0.65),
        window("JV", (241.63, -241.10), (223.54, -226.82), 0.64, 0.60),
        window("JZ", (208.94, -215.25), so, 0.51, 0.55),
        window("vjezd", (182.8, -252.1), (194.5, -285.6), 0.50, 0.70),
        window("dvůr", (176.9, -236.5), (178, -205), 0.65, 0.60),
        window("G2", (176.9, -236.5), (182.8, -252.1), 0.45, 0.65),
    ]
    for name, p, tangent, outward, ends in windows:
        cut = [_along(q, outward, .25 * M1) for q in ends]
        if name == "SV":
            def jamb(end, sign):
                inner = _along(p, tangent, sign * T1_SV_INSIDE * M1 / 2)
                return [_along(end, outward, -T1_SV_THROAT * M1),
                        _along(inner, outward, -T1_WALL * M1),
                        _along(inner, outward, -.65 * M1)]

            cut += jamb(ends[1], 1) + jamb(ends[0], -1)[::-1]
        else:
            cut.extend(_along(q, outward, -.65 * M1) for q in reversed(ends))
        walls = walls.difference(Polygon(cut))
    nd, sd = door_symbols
    mids = [_along(h, a, w / 2) for _, h, a, _, w in door_symbols]
    route = LineString([mids[0], _along(mids[0], nd[3], 5.7), (202, -284), (210, -269),
                        (220, -251), (224, -244), (215, -234), (202.8, -221),
                        _along(mids[1], sd[3], 3.7), mids[1]])
    # Ostění se směrem do místnosti rozevírají; u koutů průchod určuje vnitřní líc.
    passage = LineString([_along(mids[0], nd[3], -2), *route.coords, _along(mids[1], sd[3], -2)])
    walls = walls.difference(passage.buffer(0.40 * M1, cap_style=2))
    return outer, walls, stair, hole, doors, door_symbols, windows, route


def _t1_profile(elements, p, n, length=300):
    """Průsečíky s výstupními vrstevnicemi 007; souřadnice (vzdálenost, výška) v m."""
    return _t1_contours(elements, LineString([p, _along(p, n, length)]))


def _t1_contours(elements, r):
    profile = {}
    for e in elements:
        h = (e.get("customData") or {}).get("vyska")
        if not e["id"].startswith("vrst-") or h is None or len(e.get("points", ())) < 2:
            continue
        v = LineString([(e["x"] + x, e["y"] + y) for x, y in e["points"]])
        hit = v.intersection(r)
        for q in getattr(hit, "geoms", (hit,)):
            if not q.is_empty and q.geom_type == "Point":
                profile[round(r.project(q) * UNIT_M, 6)] = h - HILL["z_ref"]
    return sorted(profile.items())


def _t1_draw():
    outer, walls, stair, hole, doors, symbols, windows, route = _t1_build()
    x0, y0, x1, y1 = T1_FRAME
    dx, dy = T1_SHIFT

    def plan(p):
        return p[0] + dx, p[1] + dy

    def pl(tag, pts, **kw):
        L("e4-t1-" + tag, [plan(p) for p in pts], **kw)

    def label(tag, p, txt, size=6, color=INK):
        EXTRA_TEXT.append(("e4-t1-" + tag, *p, txt, size, color))

    L("e4-t1-frame", rect(x0, y0, x1, y1).exterior.coords, closed=True, sw=0.8)
    label("plan-title", (2082, 2120), "T1 · půdorys +7,0 m")
    label("plan-note", (2082, 2130), "Sever nahoře · neotočeno · měřítko jako hlavní plán", 4)
    for name, a, b, _, inward, _ in doors:
        # Podesta je samotná koruna; šipka ukazuje další směr ochozu.
        pa, pb = (_along(p, inward, -13) for p in (a, b))
        pl(f"podesta-{name}", [a, pa, pb, b], sw=1.0, style="dashed", color="#64748b")
        m = _along(pa, _unit(pa, pb), math.dist(pa, pb) / 2)
        _chevron(f"e4-t1-sipka-{name}", plan(m), inward, 1.8, "#64748b", 1.2)
    for i, g in enumerate(_p2parts(walls)):
        for j, r in enumerate((g.exterior, *g.interiors)):
            pl(f"zed-{i}-{j}", r.coords, closed=True, sw=1.7)
        for k in range(1, math.ceil((g.bounds[2] - g.bounds[0]) / 1.8)):
            u = g.bounds[0] + k * 1.8
            ch = g.buffer(-0.15).intersection(LineString([(u, -320), (u, -180)]))
            for j, q in enumerate(getattr(ch, "geoms", (ch,))):
                if q.geom_type == "LineString" and q.length > 0.5:
                    pl(f"sraf-{i}-{k}-{j}", q.coords, sw=0.45)
    pl("otvor-schodu", hole.exterior.coords, closed=True, sw=1.4)
    for i, g in enumerate(_p2parts(stair.difference(hole))):
        pl(f"schody-pod-{i}", g.exterior.coords, closed=True, sw=.55, style="dashed", color="#64748b")
    sx, sy, ex, ey = stair.bounds
    for i in range(1, 14):
        y = sy + 0.2 * M1 * i
        pl(f"stupen-{i}", [(sx, y), (ex, y)], sw=0.45,
           style="solid" if y <= hole.bounds[3] else "dashed")
    _chevron("e4-t1-schody-sipka", plan(((sx + ex) / 2, sy + 2.5)), (0, 1), 1.8, INK, 1)
    pl("trasa", route.coords, style="dashed", sw=1.1, color="#1971c2")
    for name, h, a, inward, w in symbols:
        swing("e4-t1-dvere-" + name, h, a, inward, w, conv=plan)
    for name, p, t, n, ends in windows:
        depths = ((0, T1_SPLAY_LIP - T1_WALL) if name in T1_SPLAY else
                  (-.13, -.23) if name != "SV" else (0, -T1_SV_THROAT))
        for i, depth in enumerate(depths):
            pl(f"okno-{name}-{i}", [_along(p, n, depth * M1) for p in ends],
               sw=0.9, style="dashed" if name in T1_SPLAY and i == 0 else "solid")
        if name in ("SV", "JV"):
            a = _along(p, t, 6.34 * M1 if name == "SV" else -.65 * M1)
            pl(f"chrlic-{name}", [a, _along(a, n, .35 * M1)], sw=1.5, color="#1971c2")
    label("plan-room", (2165, 2242), "strážnice", 3.1)
    label("plan-stair", (2075, 2271), "Schody z +3,8 m\n15 stupňů · rozdíl 3,2 m", 4)
    pl("schody-odkaz", [(120, -224), (181, -224)], sw=0.65, color="#64748b")
    label("plan-n", (2080, 2180), "severní dveře", 4)
    pl("sever-odkaz", [(160, -312), (184, -293)], sw=0.65, color="#64748b")
    label("plan-s", (2190, 2300), "jižní dveře", 4)
    pl("jih-odkaz", [(217, -197), (203, -209)], sw=0.65, color="#64748b")
    label("plan-key", (2082, 2345), "Modrá čárkovaná: průchod ochozem.\nDvojitá čára: okno či střílna.\nKrátká modrá čára: chrlič.\nSvislé šrafy: zdivo etapy 4.\nSV: výjimka +5,29 m proti v3.\nSráz a plný parapet k +7,00 brání výhledu k patě.", 4.5)
    door_size = f"{symbols[0][-1] * UNIT_M:.2f} × {T1_DOOR_TOP - T1_FLOOR:.2f}".replace(".", ",")
    label("plan-doorm", (2082, 2325), f"Dveře: {door_size} m světlé, práh +7,0 m.", 4)
    L("e4-t1-meritko", [(2082, 2395), (2082 + 5 * M1, 2395)], sw=1.5)
    for i in (0, 1, 5):
        x = 2082 + i * M1
        L(f"e4-t1-meritko-{i}", [(x, 2392), (x, 2398)], sw=1.5)
    label("meritko-t", (2084 + 5 * M1, 2391), "5 m", 4)

    # Řez v kolmici k severovýchodní stěně, prochází ostěním a vrcholem stanu.
    _, p, _, n, _ = windows[0]
    def plan_cut(m):
        return _along(p, n, m * M1)
    west = -outer.intersection(LineString([p, plan_cut(-18)])).length * UNIT_M
    roof_peak = west * 0.53
    ux, vy = 2422, 2295

    def sec(m, z):
        return ux + M1 * m, vy - M1 * z

    def sl(tag, pts, **kw):
        L("e4-t1-sec-" + tag, [sec(m, z) for m, z in pts], **kw)

    pl("osa-rezu", [plan_cut(west - 1), plan_cut(2.5)], color="#64748b", style="dashed", sw=0.65)
    label("sec-title", (2300, 2120), "T1 · řez E–E′ (jihozápad–severovýchod)")
    label("sec-note", (2300, 2130), "Stejné měřítko v obou osách · výšky od nádvoří ±0", 4)
    label("sec-e", plan(plan_cut(west - 2)), "E", 4)
    label("sec-ee", plan(plan_cut(3)), "E′", 4)
    # Viditelná vnitřní stěna a řez vnější stěnou v místě okna.
    sl("zed-jz", [(west, T1_LOWER), (west, T1_TOP),
                 (west + T1_WALL, T1_TOP), (west + T1_WALL, T1_LOWER)], sw=1.7)
    for name, floor, top in (("dolni", 5, T1_FLOOR), ("horni", T1_HEAD, T1_TOP)):
        sl("zed-sv-" + name, [(-T1_WALL, floor), (0, floor), (0, top), (-T1_WALL, top)],
           sw=1.7, closed=True)
    sl("podlaha-7", [(west + T1_WALL, T1_FLOOR), (-T1_WALL, T1_FLOOR),
                    (-T1_WALL, T1_FLOOR - .35), (west + T1_WALL, T1_FLOOR - .35)], sw=1.5, closed=True)
    sl("podlaha-38", [(west, T1_LOWER), (-T1_WALL, T1_LOWER)], sw=1.2)
    # Kóta +5 pro horní ústupek po 007; přesný vnější průběh paty se bere z půdorysu.
    foot = curtain_face(lambda j: _along(p, n, j), 25, -5)
    ground_profile = _t1_profile(els, p, n)
    if len(ground_profile) > 1:
        sl("teren", [(m, z) for m, z in ground_profile if m <= 10],
           sw=1.25, color="#9c6644")
    if foot is not None and foot > 0:
        foot *= UNIT_M
        toe_z = next((z0 + (z1 - z0) * (foot - d0) / (d1 - d0)
                     for (d0, z0), (d1, z1) in zip(ground_profile, ground_profile[1:]) if d0 <= foot <= d1), None)
        step = [(0, 5), (foot / 2, 4.92), (foot / 2, 2.5), (foot, 2.42)]
        if toe_z is not None:
            step.append((foot, toe_z))
        sl("pata", step, sw=1.2)
    sl("strecha", [(west, T1_TOP), (roof_peak, T1_RIDGE), (0, T1_TOP)], sw=2)
    sl("koruna", [(west, T1_TOP), (0, T1_TOP)], sw=0.8)
    # Okap neklesá ven za líc; chrlič je jediný přesah (006-A16).
    sl("chrlic", [(-.23, T1_TOP + .08), (0, T1_TOP), (.35, T1_TOP - .14)], sw=1.8, style="dashed")
    sl("chrlic-spad", [(.35, T1_TOP - .14), (.35, T1_TOP - .95)], sw=1, style="dashed", color="#1971c2")
    depth = T1_WALL + T1_EYE_BACK
    sl("oko-paprsek", [(-depth, T1_EYE), (10, T1_FLOOR - 10 * (T1_EYE - T1_FLOOR) / depth)], sw=0.8,
       style="dashed", color="#1971c2")
    for z, txt, left in ((T1_RIDGE, "+13,0  vrchol stanu", roof_peak),
                         (T1_TOP, "+10,0  koruna a chrlič", .35),
                         (T1_FLOOR, "+7,0  strážnice a ochoz", 0),
                         (T1_LOWER, "+3,8  knihy", 0), (0, "±0  nádvoří", .8)):
        sl(f"kota-{z}", [(left, z), (6.4, z)], sw=.6, color="#64748b", style="dashed")
        label(f"sec-kota-text-{z}", sec(6.8, z + .3), txt, 4)
    label("sec-sill", (2300, 2267), "Parapet SV +7,00 m · řez kolmo k SV stěně\nSV: vnější hrdlo 0,30 m, rozevření dovnitř na 1,00 m.",
          4)
    label("sec-drain", (2300, 2340), "Střecha bez přesahu přes líc; ven vyčnívají jen chrliče.\nVoda odkapává mimo trasu ochozu.\nPaprsek: oko +8,60 m, přes parapet.\nTerén: jen mezi vrstevnicemi 007, bez extrapolace.", 4)
    # Detail snížených parapetů: účinná hrana uvnitř zdi, ne na vnějším líci.
    inside, lip = -T1_WALL, T1_SPLAY_LIP - T1_WALL
    dscale = 4 * M1

    def detail(x, z):
        return 2550 + dscale * x, 2398 - dscale * (z - T1_FLOOR)

    label("splay-title", (2512, 2320), "JV a JZ · detail parapetu (4×)", 5)
    L("e4-t1-splay-wall", [detail(x, z) for x, z in
      ((inside, 6), (inside, T1_FLOOR), (lip, T1_FLOOR),
       (0, T1_FLOOR - T1_SPLAY_DROP), (0, 6))], sw=1.5)
    L("e4-t1-splay-sight", [detail(x, z) for x, z in
      ((inside - T1_EYE_BACK, T1_EYE), (lip, T1_FLOOR),
       (.20, T1_FLOOR - (.20 - lip) * (T1_EYE - T1_FLOOR) / (T1_EYE_BACK + T1_SPLAY_LIP)))],
      sw=0.85, style="dashed", color="#1971c2")
    label("splay-lip", (2556, 2390), "+7,00 · účinná hrana\n0,30 m od vnitřního líce", 4)
    label("splay-front", (2556, 2420), "vnější líc", 4)
    print("T1: plochy hrubá/čistá m²", round(outer.area * UNIT_M**2, 2),
          round(outer.difference(walls.union(hole)).area * UNIT_M**2, 2))
    print("T1: koruny dveří m / průchod m", [(name, round(math.dist(a, b) * UNIT_M, 3),
          round(w * UNIT_M, 3)) for name, a, b, _, _, w in doors])
    q = route.buffer(0.40 * M1, cap_style=2)
    print("T1: průnik trasy 0,8 m a zdiva / schodů, mimo půdorys m²",
          round(q.intersection(walls).area * UNIT_M**2, 4),
          round(q.intersection(stair).area * UNIT_M**2, 4),
          round(q.difference(outer).area * UNIT_M**2, 4))


_e4_t1_finish = FINISH_PLAN


def FINISH_PLAN():
    _e4_t1_finish()
    if "_p2_t1_doors" in globals():
        _t1_draw()
