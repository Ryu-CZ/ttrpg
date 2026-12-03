"""K3a–K3c: výřez 2. patra +3,8 nad jádrem a ochoz (úkol 006, brief c1).

Samostatný výřez v měřítku plánu, neotočený, sever nahoře; plán se do něj jen posune
(x' = x + P2DX, y' = y + P2DY). Moduly etapy 4 se načítají dřív, než etapa4.py definuje
E4_EAST, E4_NORTH, E4_LINING, E4_PIERS a e4_masonry, proto se vše kreslí až ve FINISH_PLAN.
"""
from shapely.affinity import translate as _p2_translate
from shapely.ops import split as _p2_split

P2X0, P2Y0, P2X1, P2Y1 = 1740.0, -48.0, 2010.0, 292.0          # rámec výřezu (j.)
P2DX, P2DY = 1690.0, 304.0                                      # posun plánu do výřezu
FOOTPRINT = FOOTPRINT.union(rect(P2X0, P2Y0, P2X1, P2Y1))
L("e4-p2-ramec", [(P2X0, P2Y0), (P2X1, P2Y0), (P2X1, P2Y1), (P2X0, P2Y1)], sw=1.0, closed=True)

P2_GREY = "#868e96"
P2_FRONT_T = 0.2 * M1               # hrázděná dvorní stěna 0,2 m (006-A3)
P2_OVER = 0.45 * M1                 # převis 0,45 m (006-A4)
P2_BACK_T = 0.5 * M1                # zadní zeď 0,5 m (006-A5, navrh.md § 3)
P2_AREAS = {}
P2_DOOR = 0.9 * M1                  # dveře 0,9 m (jako dveře skladu, předpoklad)
P2_PART_DOOR = 0.8 * M1             # dveře v lehkých příčkách 0,8 m (předpoklad)


def _p2g(g):
    return _p2_translate(g, P2DX, P2DY)


def _p2p(p):
    return (p[0] + P2DX, p[1] + P2DY)


def _p2l(id_, pts, **kw):
    L(id_, [_p2p(p) for p in pts], **kw)


def _p2t(id_, x, y, text, fs=3.5, color=None):
    EXTRA_TEXT.append((id_, x + P2DX, y + P2DY, text, fs, color or INK))


def _p2seq(coords, a, b):
    """Úsek kruhu souřadnic z a do b (nejbližší vrcholy), kratším ze dvou směrů."""
    n = len(coords) - 1                                  # kruh je uzavřený (první = poslední)
    ia = min(range(n), key=lambda k: math.dist(coords[k], a))
    ib = min(range(n), key=lambda k: math.dist(coords[k], b))
    fw = [tuple(coords[(ia + k) % n]) for k in range((ib - ia) % n + 1)]
    bw = [tuple(coords[(ia - k) % n]) for k in range((ia - ib) % n + 1)]
    return fw if len(fw) <= len(bw) else bw


def _p2ring_of(point):
    """Vnější kruh polygonu z MAIN, který prochází nejblíž bodu."""
    best = min(_p2parts(MAIN), key=lambda p: p.exterior.distance(Point(point)))
    return list(best.exterior.coords)


def _p2parts(g):
    return [p for p in getattr(g, "geoms", (g,)) if p.geom_type == "Polygon" and not p.is_empty]


def _p2rings(name, geom, **kw):
    for j, part in enumerate(_p2parts(geom)):
        if part.area < 0.3:
            continue
        for k, ring in enumerate((part.exterior, *part.interiors)):
            _p2l(f"{name}-{j}-{k}", ring.coords, closed=True, **kw)


def _p2strip(line, d):
    """Pás šířky d na západní straně lomené čáry (východ = do místností)."""
    for sign in (1, -1):
        s = line.buffer(sign * d, single_sided=True, cap_style=2, join_style=2, mitre_limit=10)
        if s.centroid.x < line.centroid.x:
            return s
    raise AssertionError("pás převisu")


def _p2door(id_, wall, centre, wdir, into, width, depth=8.0):
    """Otvor ve zdi (odečte se) a křídlo s obloukem; wdir = směr podél zdi, into = do místnosti."""
    gap = Polygon([_along(_along(centre, wdir, -width / 2), into, -depth),
                   _along(_along(centre, wdir, width / 2), into, -depth),
                   _along(_along(centre, wdir, width / 2), into, depth),
                   _along(_along(centre, wdir, -width / 2), into, depth)])
    hinge = _along(centre, wdir, -width / 2)
    swing(id_, hinge, wdir, into, width, conv=_p2p)
    return wall.difference(gap)


def _p2build():
    C1 = _p2ring_of((194.5, -285.6))
    C2 = _p2ring_of((117.3, -234.4))
    print('p2 kruhy', len(C1), len(C2), C1 is C2)
    ch = {}

    # ---- dvorní čelo patra: čára líců přízemí a pás převisu --------------------------------
    p_start = (117.2, -231.5)
    # čelo nad vjezdem: líc přízemí vede lícem dvorního pilíře (hrázdění je o 0,45 m před ním), oprava nálezu c-2/1
    pil = unary_union(E4_PIERS)
    print('p2 pilíře', [tuple(round(v, 1) for v in g.bounds) for g in getattr(pil, "geoms", (pil,))])
    pw = min(g.bounds[0] for g in getattr(pil, "geoms", (pil,)))
    SUV = _unit(p_start, (pw, -272.0))
    ray = LineString([p_start, _along(p_start, SUV, 120)])
    hit = ray.intersection(MAIN)
    # paprsek začíná na západním konci osamělé zdi (ta je ve MAIN): bere se první dopad za ní, tj. líc hradby
    dl_n = min((pt for g in getattr(hit, "geoms", (hit,)) for pt in g.coords if math.dist(pt, p_start) > 5.0),
               key=lambda c: math.dist(c, p_start))
    FRONT = [(78.0, -58.0), (78.0, -62.0), (78.4, -68.7), (79.6, -75.3), (80.6, -79.3), (81.7, -83.0),
             (102.7, -147.5), K3_NW, p_start, dl_n]
    fline = LineString(FRONT)
    strip_out = _p2strip(fline, P2_OVER).difference(MAIN)           # čelo: líc přízemí → vnější líc převisu
    strip_in = _p2strip(fline, P2_OVER - P2_FRONT_T).difference(MAIN)  # vnitřní líc hrázděné stěny

    # ---- zadní zdi a zdi kolem kuchyně ------------------------------------------------------
    east_edge = LineString([(139.5, -61.2), (140.3, -64.2), (161.2, -128.5), (172.5, -163.4)])
    back_k = KIT3_OUT.intersection(east_edge.buffer(P2_BACK_T, cap_style=2, join_style=2)).difference(MAIN)
    wall_ring = KIT3_OUT.difference(KIT3_IN)
    s_wall = wall_ring.intersection(rect(70, -66, 145, -57)).difference(MAIN)
    n_band = Polygon([_along(K3_NW, NU, -20), _along(K3_NE, NU, 40),
                      _along(_along(K3_NE, NU, 40), NM, WK), _along(_along(K3_NW, NU, -20), NM, WK)])
    n_wall = KIT3_OUT.intersection(n_band).difference(MAIN)
    k3_door_t = 44.0
    k3_c = _along(_along(K3_NW, NU, k3_door_t), NM, WK / 2)
    n_wall = _p2door("e4-p2-dv-k3", n_wall, k3_c, NU, mul(NM, -1), 0.9 * M1, depth=WK)
    back_s = E4_EAST.difference(MAIN)
    back_v = E4_NORTH.difference(MAIN)

    # ---- místnosti -----------------------------------------------------------------------
    kit_floor = unary_union([KIT3_OUT, strip_out.intersection(rect(60, -190, 130, -50))])
    room_k = unary_union([KIT3_OUT, strip_in.intersection(rect(60, -176.2, 130, -50))]) \
        .difference(unary_union([back_k, s_wall, n_wall.union(n_band.intersection(KIT3_OUT)), MAIN]))
    room_k = max(_p2parts(room_k), key=lambda p: p.area)

    n_face = _p2seq(C2, (173.6, -227.5), (117.3, -234.4))                       # sever lícem zdi, od východu k západu
    s_face = _p2seq(C2, (116.9, -231.6), (173.6, -224.7))                       # jih lícem zdi, od západu k východu
    # severní líc od západu k východu + jižní líc od východu k západu
    lone = Polygon(n_face[::-1] + s_face[::-1]).buffer(0)
    print('p2 lone', round(lone.area, 1), [len(x) for x in (n_face, s_face)])

    g2u_w = _p2seq(C1, (194.5, -285.6), (182.8, -252.1))
    g2u_e = _p2seq(C1, (188.2, -250.1), (199.5, -281.5))
    sv_in = _p2seq(C1, (199.5, -281.5), (232.5, -243.2)) + _p2seq(C1, (231.1, -242.0), (217.6, -231.2))
    n_in = _p2seq(C1, dl_n, (194.5, -285.6))
    g2l_w = _p2seq(C2, (176.2, -234.2), (173.6, -227.5))
    g2l_e = _p2seq(C2, (180.6, -202.9), (182.6, -234.4))
    band_n = _p2seq(C2, (203.3, -220.0), (180.7, -201.9))

    vj0 = Polygon(list(n_in) + g2u_w + [(176.9, -236.5)] + g2l_w + n_face + [p_start, dl_n]).buffer(0)
    print('p2 vj0', round(vj0.area * UNIT_M ** 2, 1), [len(x) for x in (n_in, g2u_w, g2l_w, n_face)])
    gw2 = Polygon([(182.8, -252.1), (188.2, -250.1), (182.6, -234.4), (176.9, -236.5)])
    gw1 = Polygon([(217.6, -231.2), (222.0, -225.6), (208.9, -215.2), (204.5, -220.9)])
    tri = Polygon(sv_in + [(204.5, -220.9)] + band_n + g2l_e + [(188.2, -250.1)] + g2u_e).buffer(0)
    print('p2 tri', round(tri.area * UNIT_M ** 2, 1), [len(x) for x in (sv_in, band_n, g2l_e, g2u_e)])

    sk_floor = unary_union([SK_FOOT, SK_WALL, strip_out.intersection(rect(100, -240, 130, -170))])
    room_s = unary_union([SK_FOOT, SK_WALL, strip_in.intersection(rect(100, -240, 130, -170))]).difference(
        unary_union([back_s, MAIN]))
    room_v = unary_union([vj0, strip_in.intersection(rect(100, -310, 135, -226))]).difference(
        unary_union([back_v, MAIN]))
    hall = unary_union([room_s, lone.difference(MAIN), room_v.difference(back_v)]).buffer(0.01).buffer(-0.01)
    floor_front = unary_union([kit_floor, sk_floor, vj0, lone, strip_out.difference(MAIN)])
    ch.update(dict(fline=fline, strip_out=strip_out, strip_in=strip_in, back_k=back_k, s_wall=s_wall,
                   n_wall=n_wall, n_band=n_band, back_s=back_s, back_v=back_v, room_k=room_k, room_s=room_s,
                   room_v=room_v, lone=lone, gw1=gw1, gw2=gw2, tri=tri, hall=hall, dl_n=dl_n, k3_c=k3_c,
                   floor_front=floor_front, vj0=vj0, kit_floor=kit_floor, sk_floor=sk_floor))
    return ch


def _p2_t1_doors():
    """Prahy na příčných profilech koruny; společná geometrie symbolů c1 a půdorysu +7."""
    for name, a, b, station, sign in (
        ("sever", (42, -317), (199, -294), 151, 1),
        ("jih", (182.92, -194.86), (208.94, -215.25), 24, -1),
    ):
        t = _unit(a, b)
        n = (-sign * t[1], sign * t[0])
        p = _along(a, t, station)
        start = Point(_along(p, n, -4))
        band = LineString([start, _along(p, n, 18)]).intersection(CURTAIN_CROWN)
        outer, inner = sorted((tuple(band.coords[0]), tuple(band.coords[-1])), key=lambda q: start.distance(Point(q)))
        yield name, outer, inner, n, t, 0.80 * M1


def _p2draw():
    global FOOTPRINT
    ch = _p2build()
    C_OUT = _p2ring_of((194.5, -285.6))
    room_k, room_s, room_v, tri, hall = ch["room_k"], ch["room_s"], ch["room_v"], ch["tri"], ch["hall"]

    # ---- orientace: přízemí čárkovaně ------------------------------------------------------
    for name, g in (("kuch", KIT3_OUT), ("sklad", unary_union([SK_FOOT, SK_WALL])),
                    ("lining", E4_LINING), ("north", E4_NORTH), ("east", E4_EAST),
                    ("pilire", unary_union(E4_PIERS)), ("s1", E4_S1_OUTLINE)):
        _p2rings(f"e4-p2-zem-{name}", g, sw=0.6, style="dashed", color=P2_GREY)
    for k, r in enumerate(getattr(E4_KUCH_SCHODY, "geoms", (E4_KUCH_SCHODY,))):
        _p2rings(f"e4-p2-zem-schody-{k}", r, sw=0.5, style="dashed", color=P2_GREY)

    # ---- starší zdivo: hradba (koruna = ochoz), G2 a osamělá zeď; kreslí se jako ve v3 -----------
    win = rect(70, -322, 247, -35)
    old = MAIN.intersection(win)
    NEW_BODIES.append(("e4-p2-hradba", _p2g(old), 'empty'))
    crown = CURTAIN_CROWN.intersection(rect(70, -322, 247, -50))
    NEW_BODIES.append(("e4-p2-ochoz", _p2g(crown), 'h45'))
    FOOTPRINT = FOOTPRINT.union(_p2g(win))

    # ---- nové zdivo etapy 4 v patře ---------------------------------------------------------
    new_masonry = unary_union([ch["back_k"], ch["s_wall"], ch["n_wall"], ch["back_s"], ch["back_v"],
                               ch["gw1"].difference(MAIN), ch["gw2"].difference(MAIN)])
    # kuchyňský komín v jižní zdi patra: 0,96 × 0,62 m pro dva průduchy (krb a athanor), oprava nálezu 7
    e4_masonry("e4-p2-zdivo", _p2g(new_masonry))
    L("e4-p2-komin", [_p2p(p) for p in [(102, -64.0), (110, -64.0), (110, -58.8), (102, -58.8)]],
      closed=True, fill="#1e1e1e")

    # ---- dvorní hrázděná stěna s převisem: dvojitá čára a šikmé vzpěry --------------------------
    front = ch["fline"]
    for k, (a, b) in enumerate(zip(list(front.coords), list(front.coords)[1:])):
        d = _unit(a, b)
        n = (-d[1], d[0])
        if n[0] > 0:
            n = (-n[0], -n[1])                         # k západu
        pa, pb = _along(a, n, P2_OVER), _along(b, n, P2_OVER)
        pa2, pb2 = _along(a, n, P2_OVER - P2_FRONT_T), _along(b, n, P2_OVER - P2_FRONT_T)
        if k == 0:
            pass
        _p2l(f"e4-p2-hrazda-v-{k}", [pa, pb], sw=1.0)
        _p2l(f"e4-p2-hrazda-n-{k}", [pa2, pb2], sw=1.0)
        length = math.dist(a, b)
        steps = max(1, round(length / (2.4 * M1)))
        for j in range(steps):
            t0, t1 = j * length / steps, (j + 1) * length / steps
            _p2l(f"e4-p2-vzpera-{k}-{j}", [_along(pa2, d, t0), _along(pa, d, t1)], sw=0.6)
    # severní konec čela dosedá na zadní zeď / hradbu
    # ---- věžička S1 v patře: zeď, vřeteno, dveře do ubytování a do knih ------------------------
    areas = {}
    ring = E4_S1_OUTLINE.difference(circle(E4_S1_C, E4_S1_IN, 180))
    rmid = (E4_S1_R + E4_S1_IN) / 2
    s1_gaps = []
    for tag, room in (("ub", room_k), ("kn", room_s)):
        angs = [a for a in range(360) if room.contains(Point(_along(
            E4_S1_C, (math.cos(math.radians(a)), math.sin(math.radians(a))), E4_S1_R + 0.6)))]
        runs, cur = [], []
        for a in angs:
            if cur and a != cur[-1] + 1:
                runs.append(cur)
                cur = []
            cur.append(a)
        if cur:
            runs.append(cur)
        run = max(runs, key=len)
        mid = (run[0] + run[-1]) / 2
        half = 0.35 * M1                                   # dveře 0,7 m (předpoklad)
        print('p2 s1 run', tag, len(run), run[0], run[-1], round(half / M1, 2))
        da = math.degrees(half / rmid)
        dirn = (math.cos(math.radians(mid)), math.sin(math.radians(mid)))
        tang = (-dirn[1], dirn[0])
        wedge = Polygon([E4_S1_C] + [_along(E4_S1_C, (math.cos(math.radians(mid - da + 2 * da * k / 8)),
                                                      math.sin(math.radians(mid - da + 2 * da * k / 8))), E4_S1_R + 2)
                                     for k in range(9)])
        ring = ring.difference(wedge)
        swing(f"e4-p2-dv-s1-{tag}", _along(_along(E4_S1_C, dirn, rmid), tang, -half), tang, dirn, 2 * half, conv=_p2p)
        s1_gaps.append((tag, round(2 * half / M1, 2), round(mid)))
    L("e4-p2-s1-vreteno", [_p2p(p) for p in circle(E4_S1_C, 0.12 * M1, 24).exterior.coords], sw=0.8, closed=True)
    for k in range(10):
        a = math.radians(-135 + k * 30)
        d = (math.cos(a), math.sin(a))
        _p2l(f"e4-p2-s1-stupen-{k}", [_along(E4_S1_C, d, 0.12 * M1), _along(E4_S1_C, d, E4_S1_IN)], sw=0.8)
    room_k = room_k.difference(E4_S1_OUTLINE)
    room_s = room_s.difference(E4_S1_OUTLINE)

    # ---- otvor schodů z kuchyně (hlavice u K3) ------------------------------------------------
    hole = Polygon([e4_kuch_xy(s, w) for s, w in ((0, -e4_kuch_hw), (E4_KUCH_RAMENO, -e4_kuch_hw),
                                                   (E4_KUCH_RAMENO, e4_kuch_hw), (0, e4_kuch_hw))])
    _p2l("e4-p2-schody-otvor", hole.exterior.coords, sw=1.3, closed=True)
    for k in range(1, E4_KUCH_STUPNE):
        s = k * E4_KUCH_NASLAP
        if s < E4_KUCH_RAMENO:
            _p2l(f"e4-p2-schody-stupen-{k}", [e4_kuch_xy(s, -e4_kuch_hw), e4_kuch_xy(s, e4_kuch_hw)], sw=0.4)
    _chevron("e4-p2-schody-hrot", _p2p(e4_kuch_xy(E4_KUCH_RAMENO - 1.5, 0)), mul(e4_kuch_up, -1), 1.5, INK, 1.0)

    # ---- příčky: chodba | ložnice | jizba ----------------------------------------------------
    s_c = E4_KUCH_RAMENO + 2.5
    base = _along(K3_NW, NM, WK + s_c)
    c1a, c1b = _along(base, NU, -40), _along(base, NU, 160)
    y_j = -64.5 - 2.0 * M1
    j1a, j1b = (60.0, y_j), (170.0, y_j)
    PD = P2_PART_DOOR
    for tag, a, b, c, wdir, flip in (("c", c1a, c1b, _along(base, NU, 52), NU, 1), ("j", j1a, j1b, (112.0, y_j), (1.0, 0.0), -1)):
        into = (-wdir[1], wdir[0])
        gap = Polygon([_along(_along(c, wdir, -PD / 2), into, -3), _along(_along(c, wdir, PD / 2), into, -3),
                       _along(_along(c, wdir, PD / 2), into, 3), _along(_along(c, wdir, -PD / 2), into, 3)])
        seg = LineString([a, b]).intersection(room_k.buffer(0.05)).difference(gap)
        for k, part in enumerate(getattr(seg, "geoms", (seg,))):
            if part.geom_type == "LineString" and part.length > 0.4:
                _p2l(f"e4-p2-pricka-{tag}-{k}", part.coords, sw=1.0)
        swing(f"e4-p2-dv-pricka-{tag}", _along(c, wdir, -PD / 2), wdir, mul(into, flip), PD, conv=_p2p)
    side = lambda a, b, d: Polygon([a, b, _along(b, d, 400), _along(a, d, 400)])
    chodba = room_k.intersection(side(c1a, c1b, mul(NM, -1)))
    jizba = room_k.intersection(side(j1a, j1b, (0, 1)))
    lozn = room_k.difference(chodba).difference(jizba)
    big = lambda g: max(_p2parts(g), key=lambda p: p.area)
    for k_, g_ in (("chodba", chodba), ("jizba", jizba), ("loznice", lozn)):
        areas[k_] = big(g_).area * UNIT_M ** 2
    areas["otvor"] = hole.intersection(chodba).area * UNIT_M ** 2
    areas["ubytovani"] = room_k.area * UNIT_M ** 2

    # ---- schody trojúhelník +3,8 → +7,0: 15 stupňů, 14 nášlapů po 0,20 m, šířka 0,9 m -------------
    st_x0, st_x1, st_y1 = 182.0, 182.0 + 0.9 * M1, -209.8
    st_y0 = st_y1 - 14 * 0.20 * M1
    _p2l("e4-p2-vez-schody", rect(st_x0, st_y0, st_x1, st_y1).exterior.coords, sw=1.3, closed=True)
    for k in range(1, 14):
        y = st_y1 - k * 0.20 * M1
        _p2l(f"e4-p2-vez-stupen-{k}", [(st_x0, y), (st_x1, y)], sw=0.4)
    xm = (st_x0 + st_x1) / 2
    _chevron("e4-p2-vez-hrot", _p2p((xm, st_y0 + 1.5)), (0, 1), 1.5, INK, 1.0)
    areas["tri"] = tri.area * UNIT_M ** 2
    areas["tri_bez_schodu"] = tri.difference(rect(st_x0, st_y0, st_x1, st_y1)).area * UNIT_M ** 2
    areas["sklad"] = room_s.area * UNIT_M ** 2
    areas["vjezd"] = room_v.area * UNIT_M ** 2

    # ---- zeď G2 s dveřmi, T1 obrys a dveře ochozu ---------------------------------------------
    g2d = _unit((182.8, -252.1), (176.9, -236.5))
    g2n = (-g2d[1], g2d[0])
    if g2n[0] < 0:
        g2n = (-g2n[0], -g2n[1])
    g2c = (182.4, -243.3)
    swing("e4-p2-dv-g2", _along(g2c, g2d, -P2_DOOR / 2), g2d, g2n, P2_DOOR, conv=_p2p)
    for name, outer, _, across, inward, width in _p2_t1_doors():
        swing(f"e4-p2-dv-t1-{name}", _along(outer, across, 0.02 * M1),
              across, inward, width, conv=_p2p)
    print("p2 koruna celá", [round(v, 1) for v in CURTAIN_CROWN.bounds])
    # označení konců ochozu v rámu výřezu (nález 6): řez čárkovaně + popisek
    _p2l("e4-p2-ochoz-konec-sz", [(70.0, -312.7), (70.0, -303.8)], sw=1.6, style="dashed")
    _p2l("e4-p2-ochoz-konec-j", [(132.2, -50.0), (140.1, -50.0)], sw=1.6, style="dashed")

    # ---- popisky ---------------------------------------------------------------------------
    f0 = lambda v: f"{v:.0f}".replace('.', ',')
    rp = lambda g: (lambda p: (p.x, p.y))(g.representative_point())
    for id_, g, txt, fs in (("lozn", big(lozn), f"ložnice\n{f0(areas['loznice'])} m²", 5),
                            ("chodba", big(chodba), f"chodba\n{f0(areas['chodba'])} m²", 3.4),
                            ("jizba", big(jizba), f"jizba\n{f0(areas['jizba'])} m²", 3.6),
                            ("sklad", room_s, f"knihy (sklad)\n{f0(areas['sklad'])} m²", 3.8),
                            ("vjezd", room_v, f"knihy (vjezd)\n{f0(areas['vjezd'])} m²", 3.8),
                            ("tri", tri, f"knihy v\ntrojúhelníku\n{f0(areas['tri'])} m²", 3.2)):
        x, y = rp(g)
        if id_ == "chodba":
            hb = hole.bounds
            x, y = hb[2] + 3 + 12, (hb[1] + hb[3]) / 2 + 4         # vpravo od schodů, ne přes ně
        if id_ == "tri":
            x, y = 208.0, -257.0
        _p2t(f"e4-p2-t-{id_}", x - 12, y - 4, txt, fs)
    _p2t("e4-p2-t-komin", 90, -52.5, "komín kuchyně", 3.2)
    _p2t("e4-p2-t-t1", 196, -243, "nad ním T1:\npříčné dveře +7,0", 3.0)
    _p2t("e4-p2-t-vschody", 190.5, -226, "schody\n+3,8→+7", 2.6)
    _p2t("e4-p2-t-g2", 150, -249, "zeď G2 s dveřmi", 3.2)
    _p2t("e4-p2-t-k3", 118, -178, "požární zeď K3", 3.2)
    _p2t("e4-p2-t-s1", E4_S1_C[0] - 10, E4_S1_C[1] - E4_S1_R - 6, "věžička S1", 3.2)
    _p2t("e4-p2-t-ochoz", 76, -326, "ochoz na koruně hradby +7,0", 3.6)
    _p2t("e4-p2-t-ochoz-sz", 72, -299, "ochoz pokračuje\nk SZ křídlu", 2.8)
    _p2t("e4-p2-t-ochoz-j", 90, -45, "ochoz pokračuje k dílně\n(mimo výřez)", 2.8)
    _p2t("e4-p2-t-previs", 54, -118, "převis 0,45 m", 3.2)
    _p2t("e4-p2-t-title", 56, -347, "2. patro +3,8 nad jádrem (výřez, sever nahoře)", 5)
    tx, ty = 205.0, -150.0
    _p2l("e4-p2-leg-zem", [(tx, ty), (tx + 20, ty)], sw=0.6, style="dashed", color=P2_GREY)
    _p2t("e4-p2-leg-zem-t", tx + 24, ty - 2.5, "přízemí (orientace)", 3.2)
    sby = ty + 20
    _p2l("e4-p2-meritko", [(tx, sby), (tx + 5 * M1, sby)], sw=2.0)
    for k in range(6):
        _p2l(f"e4-p2-meritko-{k}", [(tx + M1 * k, sby - 2.5), (tx + M1 * k, sby + 2.5)], sw=1.0)
    _p2t("e4-p2-meritko-t", tx + 5 * M1 + 3, sby - 2.5, "5 m", 3.2)
    e4_masonry("e4-p2-s1-zdivo", _p2g(ring))
    # ---- kontrola: nic za vnější líc hradby ani v průchodech G1/G2 ---------------------------
    band = Polygon(C_OUT)
    allnew = unary_union([new_masonry, ring])
    floors = unary_union([room_k, room_s, room_v, tri])
    # vnější líc: paprsek ze zkoumaného bodu na sever a na východ musí zasáhnout hradbu (jinak je bod za ní)
    def _inside(pt):
        n = LineString([pt, (pt[0], pt[1] - 400)])
        e = LineString([pt, (pt[0] + 400, pt[1])])
        return n.intersects(band) or e.intersects(band)
    verts = [c for g in (allnew, floors) for part in _p2parts(g) for c in part.exterior.coords]
    outside = [c for c in verts if not _inside(c) and not band.buffer(0.05).contains(Point(c))]
    print("p2 kontrola vnějšího líce: vrcholů za hradbou", len(outside), "z", len(verts), outside[:3])
    g1z, g2z = rect(202.7, -233.5, 223.8, -213.0), rect(174.0, -253.2, 191.0, -233.4)
    print("p2 kontrola: zdivo x starší zdivo m2", round(allnew.intersection(MAIN).area * UNIT_M ** 2, 3),
          "| podlaha x MAIN m2", round(floors.intersection(MAIN).area * UNIT_M ** 2, 3),
          "| podlaha nad G1 m2", round(floors.intersection(g1z).area * UNIT_M ** 2, 2),
          "| podlaha nad G2 m2", round(floors.intersection(g2z).area * UNIT_M ** 2, 2),
          "| zdivo v G1/G2 m2", round(allnew.intersection(unary_union([g1z, g2z])).area * UNIT_M ** 2, 2))
    print("p2 plochy m2:", {k: round(v, 2) for k, v in areas.items()}, "S1", s1_gaps)


_e4_p2_finish = FINISH_PLAN


def FINISH_PLAN():
    _e4_p2_finish()
    _p2draw()
