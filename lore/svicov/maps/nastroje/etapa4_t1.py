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

    # Dlouhá osa od dvorního okna přes vrchol k SV hradbě.
    # Dolní část řezu odskakuje na osu ramene; stanice zůstávají v průmětu na E–E′.
    from shapely.ops import polylabel

    _, p, *_ = next(w for w in windows if w[0] == "dvůr")
    peak = polylabel(outer, tolerance=.01)
    direction = _unit(p, (peak.x, peak.y))
    axis = LineString([p, _along(p, direction, 100)])
    cut = axis.intersection(outer)
    core = outer.buffer(-T1_WALL * M1, join_style=2)
    inner = axis.intersection(core)

    def station(q):
        return sum((a - b) * v for a, b, v in zip(q, p, direction)) * UNIT_M

    def span(line):
        return sorted(station(q) for q in (line.coords[0], line.coords[-1]))

    left, right = span(cut)
    a, b = span(inner)
    r = station((peak.x, peak.y))
    ux, vy = 2320, 2330

    def sec(m, z):
        return ux + M1 * m, vy - M1 * z

    def sl(tag, pts, **kw):
        L("e4-t1-sec-" + tag, [sec(m, z) for m, z in pts], **kw)

    def box(tag, x0, x1, z0, z1, **kw):
        sl(tag, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], closed=True, **kw)

    def plan_cut(m):
        return _along(p, direction, m * M1)

    rise = T1_RIDGE - T1_TOP
    ends = [Point(plan_cut(m)) for m in (left, right)]
    rim = list(outer.exterior.coords)
    facets = [min((LineString([u, v]) for u, v in zip(rim, rim[1:])),
                  key=lambda e: e.distance(q)) for q in ends]
    assert all(outer.buffer(1e-8).covers(Polygon([*edge.coords, (peak.x, peak.y)]))
               for edge in facets)
    pitch = [round(math.degrees(math.atan2(rise, e.distance(peak) * UNIT_M))) for e in facets]
    cut_pitch = [round(math.degrees(math.atan2(rise, run))) for run in (r - left, right - r)]

    pl("osa-rezu", [plan_cut(left - .9), plan_cut(right + 1.6)],
       color="#64748b", style="dashed", sw=0.65)
    label("sec-title", (2300, 2117), "T1 · řez E–E′ (jihozápad–severovýchod)")
    label("sec-note", (2300, 2128), "Stejné měřítko v obou osách · výšky od nádvoří ±0", 4)
    label("sec-e", plan(plan_cut(left - 1.4)), "E", 4)
    label("sec-ee", plan(plan_cut(right + 1.8)), "E′", 4)

    sl("strecha", [(left, T1_TOP), (r, T1_RIDGE), (right, T1_TOP)], sw=2)
    sl("koruna", [(a, T1_TOP), (b, T1_TOP)], sw=.6, color="#64748b", style="dashed")
    # Ve zdivu se opravdu řeže dvorní okno; pohled na zadní stěny je tenčí.
    box("zed-jz-dole", left, a, T1_FLOOR, T1_SILL, sw=1.6)
    box("zed-jz-nahore", left, a, T1_HEAD, T1_TOP, sw=1.6)
    box("zed-sv", b, right, T1_FLOOR, T1_TOP, sw=1.6)
    back = "#64748b"
    for name, key, text_x, lead_x in (("G2", "back", 1.43, 2.00), ("vjezd", "entrance", 3.76, 4.97)):
        _, _, _, _, jambs = next(w for w in windows if w[0] == name)
        jamb, other = sorted(map(station, jambs))
        box("okno-" + name, jamb, other, T1_SILL, T1_HEAD, sw=.85, color=back)
        label("sec-" + key, sec(text_x, 9.16), name, 3.5, back)
        sl(name + "-odkaz", [(lead_x, 8.90), (jamb, 8.90)], sw=.55, color=back)
    _, hinge, across, _, width = symbols[0]
    door0, door1 = sorted((station(hinge), station(_along(hinge, across, width))))
    # Vzdálenější ostění severních dveří zakrývá řezaná SV zeď.
    sl("dvere-sever", [(door0, T1_FLOOR), (door0, T1_DOOR_TOP), (min(b, door1), T1_DOOR_TOP)],
       sw=.85, color=back)
    label("sec-room", sec(2.93, 8.32), "strážnice", 3.5)
    label("sec-lower", sec(3.55, 5.85), "knihy", 4.5)
    sl("dvere-odkaz", [(door0, 8.35), (8.75, 8.35)], sw=.55, color=back)
    label("sec-door", sec(8.9, 8.55), "sev. dveře", 3.5, back)

    sx, sy, ex, ey = stair.bounds
    xm = (sx + ex) / 2
    toe, landing = (xm, ey), (xm, sy)
    lo, hi = station(toe), station(landing)
    h0 = station((xm, hole.bounds[3]))
    pl("osa-schodu", [toe, landing], color="#704c32", style="dashed", sw=.65)

    # Podlaha +7 v odsazené rovině schodů: otvor od hrany nad 3. nášlapem po podestu.
    _, floor1 = span(cut.difference(CURTAIN_CROWN))
    for k, (u, v) in enumerate(((left, h0), (hi, right))):
        box(f"podlaha-7-{k}", u, v, T1_FLOOR - .35, T1_FLOOR, sw=1.3)
    sl("podlaha-38", [(lo, T1_LOWER), (floor1, T1_LOWER)], sw=1.2)
    for k, (u, v) in enumerate(((lo, left), (floor1, right))):
        sl(f"podpora-{k}", [(u, T1_LOWER), (u, T1_FLOOR - .35), (v, T1_FLOOR - .35)],
           sw=1.15)

    count = 15
    rise_step = (T1_FLOOR - T1_LOWER) / count
    run = math.dist(toe, landing) * UNIT_M
    step = (hi - lo) / (count - 1)
    timber = "#704c32"
    steps = [(lo, T1_LOWER)]
    for i in range(count):
        m, z = lo + i * step, T1_LOWER + (i + 1) * rise_step
        steps.append((m, z))
        if i < count - 1:
            steps.append((m + step, z))
    sl("schody", steps, sw=1.2, color=timber)

    def clear_dim(tag, x, z0, z1, txt, text_x, text_z):
        sl(tag, [(x, z0), (x, z1)], sw=.65, color=back)
        for k, z in enumerate((z0, z1)):
            sl(f"{tag}-{k}", [(x - .13, z), (x + .13, z)], sw=.65, color=back)
        label("sec-text-" + tag, sec(text_x, text_z), txt, 3.8, back)

    z3 = T1_LOWER + 3 * rise_step
    soffit = T1_FLOOR - .35
    clear_dim("svetla-schody", -.65, z3, soffit, f"{soffit - z3:.2f} m".replace(".", ","),
              -2.46, 5.78)
    sl("svetla-schody-spodek", [(-.65, z3), (lo + 2.5 * step, z3)], sw=.55, color=back)
    sl("svetla-schody-vrsek", [(-.65, soffit), (h0, soffit)], sw=.55, color=back)

    # Úhlová kóta mezi vodorovnou a spojnicí hran nášlapů, odsazená pod rameno.
    angle = math.atan2(rise_step, step)
    m, z, radius = 2.54, 4.21, .56
    sl("sklon-vodorovna", [(m, z), (m + 1.0, z)], sw=.55, color=timber)
    sl("sklon-sikma", [(m, z), (m + .85 * math.cos(angle), z + .85 * math.sin(angle))],
       sw=.55, color=timber)
    sl("sklon-oblouk", [(m + radius * math.cos(t), z + radius * math.sin(t))
       for t in (angle * i / 12 for i in range(13))], sw=.65, color=timber)
    label("sec-sklon", sec(3.66, 4.49), f"{math.degrees(angle):.0f}° v řezu", 3.5, timber)

    for key, x, z, stop, txt in (
        ("vrchol", r, T1_RIDGE, 18.0, "+13,00 vrchol"),
        ("koruna", right, T1_TOP, 15.4, "+10,00 koruna"),
        ("strážnice", right, T1_FLOOR, 18.0, "+7,00 strážnice a ochoz"),
        ("knihy", floor1, T1_LOWER, 14.5, "+3,80 knihy"),
    ):
        sl("kota-" + key, [(x, z), (stop, z)], sw=.55, color=back)
        label("sec-kota-text-" + key, sec(8.9, z + .86), txt, 4)

    sl("svetla-podhled-odkaz", [(right, soffit), (14.5, soffit)], sw=.55, color=back)
    clear_dim("svetla-koruna", 15.4, T1_FLOOR, T1_TOP, "3,00 m", 15.64, 9.62)
    clear_dim("svetla-vrchol", 18.0, T1_FLOOR, T1_RIDGE, "6,00 m", 18.24, 11.55)
    clear_dim("svetla-dole", 14.5, T1_LOWER, soffit, "2,85 m", 14.74, 5.62)

    label("sec-roof", (2300, 2309),
          f"Stan bez přesahu: sklony ploch JZ {pitch[0]}° / SV {pitch[1]}° "
          f"(v řezu {cut_pitch[0]}° / {cut_pitch[1]}°).\n"
          "Výšky pod střechou jsou bez odečtu krovu. Chrliče leží mimo tento řez.\n"
          "Okno vlevo: dvůr v řezu. Severní dveře a okna G2 a vjezdu: v pohledu.", 4)
    label("sec-eyes", (2300, 2340),
          "Oko +8,60: 1,60 m nad podlahou, 0,85 m nad deskou stolu (+7,75; předpoklad).\n"
          "Nad podlahou: parapety SV/JV/JZ 0,00 m (účinná hrana), dovnitř 0,30 m.\n"
          "Horní hrana oken +9,40: 2,40 m nad podlahou.\n"
          "Schody: odsazený šikmý průsek (hnědě); 15 výšek, převýšení 3,20 m.\n"
          f"Nášlapy: 14 × 0,20 m; rameno {f"{run:.2f}".replace(".", ",")} m, skutečný sklon "
          f"{math.degrees(math.atan2(rise_step, run / 14)):.0f}°.", 4)
    print(f"T1 E–E′: šířka {right-left:.4f} m / světlá {b-a:.4f} m; "
          f"vrchol ({peak.x:.3f}; {peak.y:.3f}) j.; "
          f"střecha plochy {pitch}°, v řezu {cut_pitch}°; schody {count} výšek / "
          f"{run:.4f} m v půdorysu / {hi-lo:.4f} m v průmětu; +{T1_LOWER:.2f} až "
          f"+{T1_FLOOR:.2f} m; světlost nad 3. nášlapem {soffit-z3:.4f} m")

    # Detail snížených parapetů: účinná hrana uvnitř zdi, ne na vnějším líci.
    inside, lip = -T1_WALL, T1_SPLAY_LIP - T1_WALL
    dscale = 4 * M1

    def detail(x, z):
        return 2530 + dscale * x, 2404 - dscale * (z - T1_FLOOR)

    label("splay-title", (2490, 2338), "JV a JZ · detail parapetu (4×)", 5)
    L("e4-t1-splay-wall", [detail(x, z) for x, z in
      ((inside, 6), (inside, T1_FLOOR), (lip, T1_FLOOR),
       (0, T1_FLOOR - T1_SPLAY_DROP), (0, 6))], closed=True, sw=1.5)
    L("e4-t1-splay-sight", [detail(x, z) for x, z in
      ((inside - T1_EYE_BACK, T1_EYE), (lip, T1_FLOOR),
       (.20, T1_FLOOR - (.20 - lip) * (T1_EYE - T1_FLOOR) / (T1_EYE_BACK + T1_SPLAY_LIP)))],
      sw=0.85, style="dashed", color="#1971c2")
    for tag, start, z, title in (
        ("lip", lip, T1_FLOOR, "+7,00 · účinná hrana"),
        ("front", 0, T1_FLOOR - T1_SPLAY_DROP, "+6,40 · vnější líc"),
    ):
        y = detail(0, z)[1]
        L(f"e4-t1-splay-kota-{tag}", [detail(start, z), (2570, y)], sw=.55, color=back)
        L(f"e4-t1-splay-ryska-{tag}", [(2570, y - 2), (2570, y + 2)], sw=.55, color=back)
        label("splay-" + tag, (2573, y - 2.5), title, 3.8)
    L("e4-t1-splay-kota-vyska", [(2570, detail(0, z)[1])
       for z in (T1_FLOOR, T1_FLOOR - T1_SPLAY_DROP)], sw=.55, color=back)
    L("e4-t1-splay-meritko", [(2510, 2448), (2510 + .50 * dscale, 2448)], sw=1.2)
    for i in (0, 1):
        x = 2510 + i * .50 * dscale
        L(f"e4-t1-splay-meritko-{i}", [(x, 2446), (x, 2450)], sw=.8)
    label("splay-meritko-t", (2532, 2441), "0,50 m", 3.8)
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
