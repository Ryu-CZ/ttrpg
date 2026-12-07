"""K8/K9: rozvinuté pohledy, stejné měřítko jako řezy; dokončení listu v4."""

from shapely.ops import polylabel

_E4V_WOOD = "#1e1e1e"
_E4V_STONE = "#ffffff"
_E4V_PLASTER = "#ffffff"
_E4V_ROOF = "#e9ecef"
_E4V_GLASS = "#e9ecef"
_E4V_SHADE = "#868e96"
_E4V_REF = "#64748b"


def _e4v_panel(key, frame, zero, title, note):
    global FOOTPRINT
    x0, y0, x1, y1 = frame
    prefix = "e4-pohled-" + key + "-"
    FOOTPRINT = FOOTPRINT.union(rect(*frame))

    def line(id_, pts, **style):
        L(prefix + id_, [(x0 + 20 + x * M1, zero - z * M1) for x, z in pts], **style)

    def label(id_, x, z, s, fs=4.2, color=INK):
        EXTRA_TEXT.append((prefix + id_, x0 + 20 + x * M1, zero - z * M1, s, fs, color))

    L(prefix + "ramec", rect(*frame).exterior.coords, closed=True, sw=1.0)
    EXTRA_TEXT.extend([
        (prefix + "nadpis", x0 + 20, y0 + 9, title, 6.4, INK),
        (prefix + "podnadpis", x0 + 20, y0 + 20, note, 4.2, INK),
    ])
    return line, label


def _e4v_mirror(line, label, axis_sum):
    # U textu se překlápí box, nikoli písmo.
    def mirrored_line(id_, pts, **style):
        line(id_, [(axis_sum - x, z) for x, z in pts], **style)

    def mirrored_label(id_, x, z, s, fs=4.2, color=INK):
        width = max(map(len, s.splitlines())) * fs * .55 / M1
        label(id_, axis_sum - x - width, z, s, fs, color)

    return mirrored_line, mirrored_label


def _e4v_box(line, tag, a, b, low, high, **kw):
    line(tag, [(a, low), (b, low), (b, high), (a, high)], closed=True, **kw)


def _e4v_scale(line, label, z):
    line("meritko", [(0, z), (5, z)], sw=1.3)
    for i in range(6):
        line(f"meritko-{i}", [(i, z - .17), (i, z + .17)], sw=.8)
    label("meritko-t", 5.35, z + .25, "5 m")


def _e4v_facade(line, front, floor, eave, soffit):
    a, b = front[0][0], front[-1][0]
    _e4v_box(line, "omitka", a, b, soffit, eave, fill=_E4V_PLASTER)
    for i, z in enumerate((soffit, floor, eave)):
        line(f"vodorovna-{i}", [(a, z), (b, z)], color=_E4V_WOOD, sw=2)
    for j, (x, _) in enumerate(front):
        line(f"sloupek-{j}", [(x, floor), (x, eave)], color=_E4V_WOOD, sw=2)
    for k, ((a, _), (b, _)) in enumerate(zip(front, front[1:])):
        q = min(.40, (b-a)*.30)
        for j, (c, sign) in enumerate(((a, 1), (b, -1))):
            line(f"pole-{k}-{j}", [(c, floor + .20), (c + sign*q, floor + .92)],
                 color=_E4V_WOOD, sw=1.2)


def _e4v_cross(line, tag, center, width, lo, hi):
    a, b = center - width / 2, center + width / 2
    _e4v_box(line, tag, a, b, lo, hi, fill=_E4V_GLASS, sw=1.2)
    line(tag + "-svisle", [(center, lo), (center, hi)], color=_E4V_WOOD, sw=.9)
    z = lo + (hi - lo) * .63
    line(tag + "-pricle", [(a, z), (b, z)], color=_E4V_WOOD, sw=.9)


def _e4v_portal(line, tag, x, width, base, height=2.05):
    a, b, z = x - width / 2, x + width / 2, base + height
    _e4v_box(line, tag + "-osteni", a - .12, b + .12, base, z + .14, fill=_E4V_STONE, sw=1.15)
    _e4v_box(line, tag, a, b, base, z, fill="#e9ecef", sw=.95)
    line(tag + "-pas", [(a, base+.70), (b, base+.70)], color=_E4V_WOOD, sw=.8)
    line(tag + "-pas-horni", [(a, z-.48), (b, z-.48)], color=_E4V_WOOD, sw=.8)


def _e4v_court():
    start = len(EXTRA_LINES)
    ch = _p2build()
    del EXTRA_LINES[start:]  # _p2build také kreslí dveře K3; ve výřezu už jsou.
    segments = list(zip(ch["fline"].coords, list(ch["fline"].coords)[1:]))
    shop0, shop1 = list(_wface.coords)[::-1]
    length = math.dist(shop0, shop1) * UNIT_M
    segments_x = []
    fields = []
    for a, b in segments:
        width = math.dist(a, b) * UNIT_M
        count = max(1, round(width / 2.4))  # stejný výpočet jako ve výřezu c1
        segments_x.append((length, length + width))
        fields.extend((length + width * j / count, width / count) for j in range(count))
        length += width

    def station(p):
        return segments_x[0][0] + ch["fline"].project(Point(p)) * UNIT_M

    def loc(p):
        return station(p.centroid.coords[0])

    def subline(prefix, line):
        return lambda tag, pts, **kw: line(prefix + tag, pts, **kw)

    panel_line, panel_label = _e4v_panel("dvur", (2050, 2500, 2630, 2710), 2658,
                            "Východní křídlo · pohled z nádvoří",
                            "Sever vlevo · rozvinuté dvorní líce · T1 v odsazeném průmětu · výšky od nádvoří ±0")
    outer, _, _, _, _, _, windows, _ = _t1_build()
    left, ymin, right, ymax = outer.bounds
    offset = length + 4
    tx = lambda p: offset + (ymax - p[1]) * UNIT_M
    r = tx((left, ymin))
    line, label = _e4v_mirror(panel_line, panel_label, r)
    src = {name: pts for name, pts, *_ in EXTRA_LINES}
    cz = lambda p: (C5_FRAME[1] + 140 - p[1]) / M1
    dz = lambda p: (1844 - p[1]) / M1
    eave = cz(src["e4-c5-pult"][0])
    high_c = cz(src["e4-c5-pult"][1])
    high_d = dz(src["d-strecha"][0])
    beam = min(map(dz, src["d-pruvlak"]))
    floor, soffit = 3.80, 3.45
    a = segments_x[0][0]
    lodge = segments_x[-1][0]
    cc = station(next(iter(ch["fline"].intersection(LineString([(70, C5_Y), (140, C5_Y)])).coords)))
    k3 = segments_x[-2][0]
    # Horní hrana je bod u zadní zdi, nikoli sedlový hřeben. Mezi
    # uzly se kreslí schéma; C–C a severní štít se shodují s řezy.
    crown = [(a, high_c), (cc, high_c), (k3, high_c), (lodge, high_c), (length, high_d)]
    terrain = [(0, .13), (a, .13), (cc, .13), (k3, E4_SACHTA_PRAH_Z),
               (lodge, -.70), (length, -1.0)]
    line("strecha", [(a, eave), (length, eave), *reversed(crown)], closed=True, fill=_E4V_ROOF, sw=1.5)
    label("roof-t", cc - 2.75, high_c + .80, "řez C–C, 4.2: +" + f"{high_c:.2f}".replace(".", ",") + " u zadní zdi")
    _e4v_box(line, "dilna-zed", 0, a, .13, 3.35, fill=_E4V_STONE)
    line("dilna-strecha", [(0, 3.35), (a, 3.35), (a, 5.5)], closed=True, fill=_E4V_ROOF)
    line("prizemi", terrain[1:-1] + [(lodge, soffit), (a, soffit)], closed=True, fill=_E4V_STONE, sw=1.5)
    _e4v_box(line, "vjezd-stin", lodge, length, -1.0, soffit, fill=_E4V_SHADE)
    line("teren", terrain, sw=1)
    _e4v_facade(subline("hrazda-", line), fields + [(length, 0)], floor, eave, soffit)
    for j, (x, w) in enumerate(fields):
        if w >= 1.8:  # Úzké díly v zalomení mají jen výplň.
            _e4v_cross(line, f"kriz-{j}", x + w / 2, .9, 4.65, 6.25)
        if x < lodge - .1 and (w > 1.2 or j == 0):
            line(f"konzola-{j}", [(x+.04, soffit-.58), (x+.18, soffit-.53),
                                (x+.24, soffit-.32), (x+.43, soffit-.12),
                                (x+.46, soffit), (x+.04, soffit)],
                 closed=True, fill=_E4V_WOOD, color=_E4V_WOOD, sw=.8)

    # Ostění podle otvorů v plánu. Pouze dveře, ne samostatné těleso Š1.
    shop_x = LineString([shop0, shop1]).project(WS_DOOR.centroid) * UNIT_M
    _e4v_portal(line, "dvere-dilna", shop_x, 2 * D3_HW * UNIT_M, .13)
    _e4v_portal(line, "dvere-kuch", loc(KIT_DOOR_Y), 1.08, -.20)
    _e4v_portal(line, "dvere-sachta", loc(E4_SACHTA_ENTRY), .80, E4_SACHTA_PRAH_Z)
    _e4v_portal(line, "dvere-sklad", loc(SK_DOOR), 2 * D2_HW * UNIT_M, -.48)
    # Průvlak míří od dvora do hloubky. V průčelí je vidět jeho čelo;
    # poloha středního pilíře je za ním a kreslí se čárkovaně.
    front_pier, inner_pier = map(station, E4_PIER_CENTRES)
    _e4v_box(line, "vjezd-stredni-pilir", inner_pier-.30, inner_pier+.30,
             -.99, beam, color=INK, style="dashed", sw=.95)
    _e4v_box(line, "vjezd-dvorni-pilir", front_pier-.30, front_pier+.30,
             -.93, beam, fill=_E4V_STONE, sw=1.05)
    _e4v_box(line, "vjezd-pruvlak", front_pier-.15, front_pier+.15, beam, soffit,
             fill=_E4V_WOOD, sw=.9)
    _e4v_box(line, "vjezd-osteni-sever", length-.40, length, -1.0, soffit, fill=_E4V_STONE)
    sachta_text = "Š1 schody do knih"
    label("sachta-t", loc(E4_SACHTA_ENTRY) - len(sachta_text) * 4.2 * .55 / (2 * M1),
          -2.80, sachta_text)
    label("beam-t", lodge, -2.80, f"průvlak +{beam:.2f} · 2 pilíře".replace(".", ","))
    chimney_y = (-64.0 - 58.8) / 2  # obrys v půdorysu c1
    chimney_x = station((78, chimney_y))
    _e4v_box(line, "komin", chimney_x - .31, chimney_x + .31, high_c, 12.10, fill=_E4V_STONE)
    label("komin-t", chimney_x + .7, 12.62, "komín +12,10")

    # Odsazený průmět: T1 je za vjezdem; záhyb se nepředstírá jako rovná fasáda.
    peak = polylabel(outer, tolerance=.01)
    assert outer.covers(peak)
    line("t1-stan", [(offset, T1_TOP), (tx(peak.coords[0]), T1_RIDGE), (r, T1_TOP)],
         closed=True, fill=_E4V_ROOF, sw=1.5)
    _e4v_box(line, "t1-teleso", offset, r, -1.0, T1_TOP, fill=_E4V_STONE, sw=1.5)
    for name, _, _, _, ends in windows:
        if name in ("dvůr", "vjezd"):
            a0, a1 = sorted(map(tx, ends))
            _e4v_box(line, "t1-okno-" + name, a0, a1, T1_SILL, T1_HEAD, fill=_E4V_GLASS)
    for j, z in enumerate((T1_LOWER, T1_FLOOR)):
        line(f"t1-patro-{j}", [(offset, z), (r, z)], style="dashed", sw=.65, color=_E4V_REF)
    label("t1-t", offset, -1.75, "T1 za vjezdem · +10,00 / +13,00")
    label("dilna-t", 0, -1.75, "dílna")
    label("kuch-t", a + 1.2, -1.75, "kuchyně")
    label("sklad-t", k3 + 1.0, -1.75, "sklad")
    label("vjezd-t", lodge + 1.0, -1.75, "vjezd")
    _e4v_scale(panel_line, panel_label, -4.25)
    panel_label("urovne", 9, -4.05, "+3,80 podlaha · +3,45 podhled · +6,80 okap")
    print("K8a: pole [m]", [round(w, 3) for _, w in fields], "| C–C", round(high_c, 4),
          "| D–D", round(high_d, 4), "| T1", T1_TOP, T1_RIDGE)


def _e4v_bailey():
    panel_line, panel_label = _e4v_panel("predhradi", (2650, 2500, 3220, 2710), 2585,
                            "Brána a čítárna · pohled z předhradí (od západu)",
                            "Sever vlevo · obě čela jsou vedle pohledu rozvinuta kolmo · výšky od nádvoří ±0")
    x = lambda p: (GATE.bounds[3] - p[1]) * UNIT_M
    z_g, z_r = E4C_Z["guard1"], E4C_Z["read1"]
    e_g, e_r = z_g + 2.8, z_r + 2.8
    s_g, s_r = z_g - E4C_T, z_r - E4C_T
    fire = sorted(x(E4B_READ_XY(s, 0)) for s in (5.30, 6.10))
    north = x(E4B_READ_XY(-2.45, 0))
    gate = x((0, GATE.bounds[1]))
    a, b = fire

    def end_width(room, y, start):
        hit = room.intersection(LineString([(190, y), (310, y)]))
        return (hit.bounds[2] - start[0]) * UNIT_M

    fire_y = E4B_READ_XY(5.30, 0)[1] + 1
    read_room = E4C_LIB_UP.union(E4C_FIRE_UP).union(STAB)
    read_w = end_width(read_room, fire_y, E4B_READ_XY(5.30, 0))
    south_a, south_b = (170.5, 65.5), (230.5, 73.5)
    gate_w = math.dist(south_a, south_b) * UNIT_M
    pult = math.tan(math.pi / 6)
    g_hi = e_g + pult * gate_w
    r_hi = e_r + pult * read_w
    # U společné požární zdi má sklad stejný příčný běh jako čítárna.
    # Samostatná širší brána má svůj vrchol g_hi na jižním čele.
    store_hi = e_g + pult * read_w
    fire_top = r_hi + .25
    # Štíty jen zakrývají pulty; jejich šířky jsou převzaty z příslušných čel.
    g_top, r_top = g_hi + .35, r_hi + .25
    # Severní čelo bude vlevo od hlavního pohledu, jižní čelo vpravo.
    line, label = _e4v_mirror(panel_line, panel_label, north + read_w + 4)
    terrain = [(0, -7.80), (gate, -7.50), (a, -6.45), (b, -6.2), (north, -6.2)]
    line("podnoz", terrain + [(north, s_r), (b, s_r), (b, s_g), (0, s_g)],
         closed=True, fill=_E4V_STONE, sw=1.5)
    _e4v_box(line, "pult-sklad", gate, a, e_g, store_hi, fill=_E4V_ROOF)
    _e4v_box(line, "pult-brana", 0, gate, e_g, g_hi, fill=_E4V_ROOF)
    _e4v_box(line, "pult-sever", b, north, e_r, r_hi, fill=_E4V_ROOF)
    _e4v_box(line, "strazce", 0, gate, s_g, e_g, fill=_E4V_STONE, sw=1.5)
    # Viditelná pata sleduje terén od stájí k čítárně přes šířku zdi.
    line("pozarni-zed", [*terrain[2:4], (b, fire_top), (a, fire_top)],
         closed=True, fill=_E4V_STONE, sw=1.5)

    for k, tags, z, eave, soffit in (("sklad", ("s1", "s2"), z_g, e_g, s_g),
                                      ("citarna", ("c0", "c"), z_r, e_r, s_r)):
        for tag in tags:
            seg = E4C_SEGS[tag]
            ss = seg["s"]
            xx = sorted(x(p) for p in (seg["pts_out"][0], seg["pts_out"][-1]))
            count = max(1, round((ss[-1] - ss[0]) / 2.4))
            fields = [(xx[0] + (xx[1] - xx[0])*i/count, 0) for i in range(count+1)]
            sub = lambda name, pts, **style: line(k + "-" + tag + "-" + name, pts, **style)
            _e4v_facade(sub, fields, z, eave, soffit)
            for i, ((u, _), (v, _)) in enumerate(zip(fields, fields[1:])):
                _e4v_cross(sub, f"okno-{i}", (u+v)/2, .75, z+.85, z+2.35)
    for fr, lo, hi in E4C_WINDOWS:
        if fr is e4c_gw:
            u, v = sorted(x(fr(s, 0)) for s in (lo, hi))
            _e4v_cross(line, "zapad-strazce", (u+v)/2, v-u, z_g+.85, z_g+2.35)
    for tag, fr, (lo, hi), sill, ht in (
            ("staje", E4B_GUARD_XY, E4B_STABLE_DOOR, -7.27, 2.4),
            ("strazce", E4B_GUARD_XY, E4B_GUARD_DOOR, E4B_GUARD_Z, 2.05),
            ("citarna", E4B_READ_XY, E4B_READ_DOOR, -6.2, 2.05)):
        u, v = sorted(x(fr(s, 0)) for s in (lo, hi))
        _e4v_portal(line, "dvere-" + tag, (u+v)/2, v-u, sill, ht)
    for tag, chimney, roof in (("strazce", E4B_GUARD_CHIM, g_hi), ("citarna", E4B_READ_CHIM, fire_top)):
        u, v = sorted(x((0, yy)) for yy in chimney.bounds[1::2])
        _e4v_box(line, "komin-" + tag, u, v, roof-.1, roof+.6, fill=_E4V_STONE)
    label("strazce-t", 0, -8.35, "strážce")
    label("sklad-t", gate+.7, -8.35, "sklad nad stájemi")
    label("citarna-t", b+1, -8.35, "dvoupodlažní čítárna")
    label("pozarni-t", a-.9, fire_top+1.35, "požární zeď", 3.8)

    def gable(tag, start, width, eave, high, top, base):
        # Stupně zůstávají nad šikmou krytinou, žádná římsa nevyčnívá v půdorysu.
        contour = [(start, base), (start+width, base), (start+width, top),
                   (start+width*.73, top), (start+width*.73, max(eave, high-pult*width*.20)+.25),
                   (start+width*.42, max(eave, high-pult*width*.20)+.25),
                   (start+width*.42, eave+pult*width*.42+.25), (start, eave+pult*width*.42+.25)]
        line(tag, contour, closed=True, fill=_E4V_STONE, sw=1.45)
        line(tag + "-pult", [(start, eave), (start+width, high)], style="dashed", sw=.65, color=_E4V_REF)

    # Jižní čelo zůstává pohledem od jihu: západ vlevo, východ vpravo.
    south_start = north + read_w + 7
    line = panel_line
    gable("stit-brany", south_start, gate_w, e_g, g_hi, g_top, -7.8)
    edge = LineString([south_a, south_b])
    opening = edge.intersection(_gcut)
    oa, ob = sorted(south_start + edge.project(Point(p)) * UNIT_M for p in opening.coords)
    _e4v_box(line, "prujezd", oa, ob, -7.8, s_g, fill=_E4V_SHADE, sw=1.3)
    _e4v_box(line, "prujezd-ram", oa-.14, ob+.14, -7.8, s_g+.18, sw=.9)
    for j, (fr, lo, hi) in enumerate(E4C_WINDOWS):
        if fr is e4c_gs:
            _e4v_cross(line, f"jih-strazce-{j}", south_start + (lo+hi)/2, hi-lo, z_g+.85, z_g+2.35)
    panel_label("stit-brany-t", south_start, -8.35, "jižní čelo · hlavní brána")
    rstart = north + 4 + gate_w + 3
    line, _ = _e4v_mirror(panel_line, panel_label, rstart + read_w)
    gable("stit-citarny", rstart, read_w, e_r, r_hi, r_top, -6.2)
    panel_label("stit-citarny-t", 0, -8.35, "severní čelo · čítárna")
    _e4v_scale(panel_line, panel_label, -11.85)
    panel_label("urovne", 9, -11.60, "Patra −3,60 / −2,80 · čítárna dole −6,20 · průjezd 3,85 m pod stropem")
    print(f"K8c: průjezd {s_g+7.8:.2f} m; čítárna o {z_r-z_g:.2f} m výš; "
          f"vrcholy štítů brána {g_top:+.3f}, čítárna {r_top:+.3f}; požární zeď {fire_top:+.3f}")


def _e4v_drain():
    global e4_odtok_trasa
    # V3 čáry se vynechají jen v hotové v4; vyústění svodu zůstává.
    hide = {"e3-odtok-osa", "e3-odtok-hrot", "e4-dvur-vyusteni", "e4-dvur-kryty-odtok",
            "e4-dvur-skluz", "e4-dvur-odtok-odkaz"}
    EXTRA_LINES[:] = [row for row in EXTRA_LINES if row[0] not in hide]
    e4_odtok_trasa = list(e4_odtok_trasa)
    e4_odtok_trasa[3] = (116, -241)
    e4_odtok_trasa[-2] = (219, -221)
    r = e4_odtok_trasa
    walls = unary_union([MAIN, SK_WALL, *[geom for _, geom in E4_GROUND]])
    clearance = LineString(r).distance(walls) * UNIT_M
    assert clearance >= .6, clearance
    L("e4-dvur-kryty-odtok", r[:-2], sw=1.3, style="dashed", color=WATER)
    L("e4-dvur-skluz", r[-3:], sw=1.3, color=WATER)
    _chevron("e4-dvur-vyusteni", r[-1], _unit(*r[-2:]), 2.5, WATER, 1.0)
    leader = [(137, -237), r[3]]
    assert LineString(leader).disjoint(LineString(ROAD))
    L("e4-dvur-odtok-odkaz", leader, sw=.7, color=WATER)
    print(f"K9: odstup osy od zdí {clearance:.3f} m; "
          f"kryté dno {LineString(r[:-2]).length * UNIT_M:.3f} m; "
          f"skluz {LineString(r[-3:]).length * UNIT_M:.3f} m")


def _e4v_t1_finish():
    src = {name: pts for name, pts, *_ in EXTRA_LINES}
    pre = "e4-t1-sec-"
    axis = src["e4-t1-osa-schodu"]
    rise = T1_FLOOR - T1_LOWER
    angle = math.atan2(rise / 15, math.dist(*axis) * UNIT_M / 14)
    base = src[pre + "sklon-vodorovna"][0]
    ray = lambda length, a: (base[0] + M1*length*math.cos(a), base[1] - M1*length*math.sin(a))
    low = src[pre+"svetla-schody-spodek"][-1]
    high = (low[0], src[pre+"svetla-schody-vrsek"][-1][1])
    updates = {
        pre+"sklon-sikma": [base, ray(.85, angle)],
        pre+"sklon-oblouk": [ray(.56, angle*i/12) for i in range(13)],
        pre+"svetla-schody": [low, high],
        pre+"svetla-schody-0": [(low[0]-1, low[1]), (low[0]+1, low[1])],
        pre+"svetla-schody-1": [(high[0]-1, high[1]), (high[0]+1, high[1])],
    }
    drop = {pre+"svetla-schody-spodek", pre+"svetla-schody-vrsek"}
    EXTRA_LINES[:] = [(key, updates.get(key, pts), *style) for key, pts, *style in EXTRA_LINES if key not in drop]
    for i, (key, x, y, txt, fs, color) in enumerate(EXTRA_TEXT):
        if key == pre+"sklon":
            y, txt = 2299, f"{math.degrees(angle):.0f}° skutečný sklon"
        elif key == pre+"text-svetla-schody":
            x, y = 2332, 2283
        elif key == "e4-t1-splay-meritko-t":
            x, y = 2511, 2451
        elif key == "e4-t1-plan-key":
            txt += "\nHnědá čárkovaná: osa ramene schodů."
        EXTRA_TEXT[i] = key, x, y, txt, fs, color
    print(f"K9: skutečný sklon T1 {math.degrees(angle):.3f}°, "
          f"místní kóta u nášlapu {(low[1]-high[1])*UNIT_M:.2f} m")


def _e4v_labels():
    keep = {"e4-sachta-t", "e4-kuch-schody-t"}
    for i, (key, x, y, txt, fs, color) in enumerate(EXTRA_TEXT):
        if key not in keep:
            txt = (txt.replace("\n(předpoklad; směr odtoku modře)", "\nSměr odtoku modře")
                   .replace("\n(předpoklad)", "").replace(" (předpoklad)", "")
                   .replace(", předpoklad)", ")").replace("; předpoklad)", ")")
                   .replace(" (výška předpoklad)", "").replace("\n(tvar předpoklad)", ""))
        if key == "leg-teren-007":
            txt = txt.split("\nPodrobnosti", 1)[0]
        if key == "e4-dvur-odtok-t":
            x, y, txt = 138, -241, "krytý odtok (návrh)\nk vnitřní bráně"
        EXTRA_TEXT[i] = key, x, y, txt, fs, color


_e4v_finish = FINISH_PLAN


def FINISH_PLAN():
    _e4v_finish()
    if all(key in globals() for key in ("C5_FRAME", "_e4d_draw", "_t1_build", "_p2build")):
        _e4v_court()
    if "E4C_SEGS" in globals():
        _e4v_bailey()
    if "e4_odtok_trasa" in globals():
        _e4v_drain()
    if "_t1_draw" in globals() and "_p2build" in globals():
        _e4v_t1_finish()
    _e4v_labels()
