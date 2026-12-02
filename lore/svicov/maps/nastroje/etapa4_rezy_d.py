"""K6: řez D–D vjezdem (sever–jih), úkol 006, brief d1b.

Rovina řezu: svislá rovina x = 150 j. (středním pilířem vjezdu), pohled k východu: vlevo sever (hradba), vpravo jih (sklad).
Geometrie se bere z generátoru (MAIN, CURTAIN_CROWN, E4_*, ROAD_PTS) a z mřížky terénu 007 (mrizka-b-po.npy);
výšky, které v geometrii nejsou, jsou označeny „předpoklad“ (viz build/result-d1b.md).
Kreslí se až ve FINISH_PLAN (E4_* se definují po načtení modulů).
"""
import numpy as _np
from shapely.geometry import LineString as _LS, Point as _Pt, Polygon as _Pg
from shapely.ops import unary_union as _uu

# ---- výřez (j.), dále na východ od výřezu d1a; viz build/d1b/misto.txt ----------------------
D_X0, D_Y0, D_X1, D_Y1 = 3000.0, 1700.0, 3560.0, 2100.0
D_XS = 150.0                       # rovina řezu: x = 150 j. (osa středního pilíře)
D_K = 2.0                          # měřítko řezu = 2× měřítko plánu (jako řez B–B)
D_GY = D_Y0 + 285.0                # y nádvoří (±0)
D_X00 = D_X0 + 118.0               # x výřezu pro y = D_YN0
D_YN0 = -314.0                     # nejseverněji kreslený bod řezu (j. plánu)

FOOTPRINT = FOOTPRINT.union(rect(D_X0, D_Y0, D_X1, D_Y1))
L("d-ramec", [(D_X0, D_Y0), (D_X1, D_Y0), (D_X1, D_Y1), (D_X0, D_Y1)], sw=1.0, closed=True)

# Výšky [m od nádvoří ±0]
D_FLOOR = 3.8                      # podlaha patra (006-A2)
D_BEAM_B, D_BEAM_T = 3.10, 3.45    # průvlak 0,30 × 0,35 m: spodek zadán, vrch = spodek trámů (předpoklad: 0,35 m)
D_JOIST_B = 3.45                   # spodek stropních trámů (podlaha 3,8 − 0,35 m, předpoklad A1 z c2)
D_WALLPLATE = 6.8                  # koruna stěn (brief)
D_TIE_T = 7.05                     # vazný trám (brief)
D_EAVE = 6.8                       # okap (brief)
D_ROOF_T = 0.25                    # tloušťka střešního pláště kolmo ke svislici (krokev + šindel), předpoklad
D_GABLE_UP = 0.35                  # štít nad střechou, předpoklad
D_COPING = (0.20, 0.10)            # římsa štítu: výška na severní (vyšší) a jižní hraně, předpoklad
D_MERLON_T, D_MERLON_H = 0.30, 1.0  # cimbuří: tloušťka (master: předpoklad 0,3 m), výška +8,0
D_ROAD_HW = 1.25                   # polovina šířky cesty (b2)


def _dv(y, h):
    return (D_X00 + (y - D_YN0) * D_K, D_GY - h * M1 * D_K)


def _dpoly(pts):
    return _Pg([_dv(*p) for p in pts])


def _drect(y0, h0, y1, h1):
    return _dpoly([(y0, h0), (y1, h0), (y1, h1), (y0, h1)])


def _dl(id_, pts, **kw):
    L(id_, [_dv(*p) for p in pts], **kw)


def _dt(id_, x, y, txt, size=3.2):
    EXTRA_TEXT.append((id_, x, y, txt, size, INK))


def _dc(v, n=2):
    return f"{v:.{n}f}".replace(".", ",").replace("-", "−")


def _dkc(v, n=2):
    return f"{v:+.{n}f}".replace(".", ",").replace("-", "−")


def _d_grid():
    return _np.load(os.path.join(os.path.dirname(os.environ["ETAPY"]), "..", "..", "work", "007-hradby-teren",
                                 "build", "mrizka-b-po.npy"))


def _d_vdim(id_, y, h0, h1, txt, tdx=3.0, tdy=0.0):
    """svislá kóta v rovině řezu: čára od h0 do h1 na y (j. plánu), značky a text vpravo"""
    p0, p1 = _dv(y, h0), _dv(y, h1)
    L(f"{id_}-c", [p0, p1], sw=0.8)
    for k, p in enumerate((p0, p1)):
        L(f"{id_}-z{k}", [(p[0] - 2.5, p[1]), (p[0] + 2.5, p[1])], sw=0.8)
    _dt(f"{id_}-t", p1[0] + tdx, (p0[1] + p1[1]) / 2 - 2.0 + tdy, txt)


def _d_build():
    grid = _d_grid()
    zr = HILL["z_ref"]

    def gr(x, y):
        X, Y = (x + 230) / 2, (y + 460) / 2
        i, j = int(X), int(Y)
        r, s = X - i, Y - j
        return ((1 - s) * ((1 - r) * grid[j, i] + r * grid[j, i + 1])
                + s * ((1 - r) * grid[j + 1, i] + r * grid[j + 1, i + 1]) - zr)

    # kontrola mřížky proti terénní dlaždici hradby (stejný terén 007): kde jsou obě definované
    chk = []
    for (x, y) in ((150, -312), (150, -318), (121, -306), (170, -308)):
        try:
            chk.append(abs(gr(x, y) - curtain_height((x, y))))
        except AssertionError:
            pass
    print("d1b: mřížka × dlaždice hradby, největší rozdíl m:", round(max(chk), 4) if chk else "bez společných bodů")

    xs = D_XS
    lc = _LS([(xs, -340), (xs, -190)])

    def span(geom):
        h = lc.intersection(geom)
        ys = [c[1] for part in getattr(h, "geoms", (h,)) for c in part.coords]
        return (min(ys), max(ys)) if ys else None

    crown = span(CURTAIN_CROWN)                       # koruna hradby (vnější, vnitřní líc)
    co, ci = crown
    north = span(E4_NORTH)                            # nová podpora 0,5 m u hradby
    lone_ln = lc.intersection(MAIN)
    lone_parts = sorted([(p.bounds[1], p.bounds[3]) for p in getattr(lone_ln, "geoms", (lone_ln,))])
    lone = lone_parts[-1]                             # osamělá zeď (jižnější úsek MAIN)
    lining = span(E4_LINING)                          # přizdívka 0,4 m na straně skladu
    pier = span(E4_PIERS[1])                          # střední pilíř
    assert north and lone and lining and pier, (north, lone, lining, pier)
    # sever–jih: hradba | podpora | severní pole | pilíř | jižní pole | osamělá zeď | přizdívka | sklad
    road = _LS(ROAD_PTS).intersection(lc)
    yr = road.y if road.geom_type == "Point" else sorted(p.y for p in road.geoms)[0]
    print("d1b: rovina x=150 j.; koruna", [round(v, 2) for v in crown], "podpora", [round(v, 2) for v in north],
          "pilíř", [round(v, 2) for v in pier], "cesta (osa) y", round(yr, 2), "osamělá zeď", [round(v, 2) for v in lone],
          "přizdívka", [round(v, 2) for v in lining])

    # ---- střecha: rovina 30° od okapu (rovnoběžně s dvorním čelem patra) -----------------------
    pw = min(g.bounds[0] for g in E4_PIERS)
    p_start = (117.2, -231.5)
    suv = _unit(p_start, (pw, -272.0))                # směr dvorního čela (k severu)
    ne = (-suv[1], suv[0])                            # normála; musí mířit na východ
    if ne[0] < 0:
        ne = (-ne[0], -ne[1])
    eave0 = _along(p_start, ne, -(P2_OVER + 0.4 * M1))   # okap: čelo − převis 0,45 m − přesah 0,4 m

    def roof_z(y):
        d = ((xs - eave0[0]) * ne[0] + (y - eave0[1]) * ne[1]) * UNIT_M
        return D_EAVE + d * math.tan(math.radians(30)), d

    # ---- terén ----------------------------------------------------------------------------------
    ys_g = [y for y in _np.arange(-312, -216, 2.0)]
    ground = [(float(y), float(gr(xs, y))) for y in ys_g]

    # ---- hradba (profil z generátoru: líc, římsy, pata) ----------------------------------------
    xy = lambda t: (xs, t)
    body, foot = curtain_section(_dv, xy, co, ci, H_FOOT, H_WALL, 5.0)
    e4_hradba = body
    L("d-hradba-lic", list(body.exterior.coords), sw=2.0, closed=True)
    for k, y in enumerate(range(int(co), int(ci) + 1, 2)):
        pass
    _dl("d-teren-vne", curtain_ground_line(xy, foot - 17, foot), sw=1.5)
    _dl("d-teren", [p for p in ground if p[0] >= ci - 0.1] , sw=1.5)
    # nádvoří a zemina u paty, šrafa terénu
    for k in range(5):
        y = foot - 14 + 3.5 * k
        a, b = _dv(y, curtain_height(xy(max(foot - 17, y)))), None
    # cimbuří (zub v řezu): 0,3 m u vnějšího líce, do +8,0 (předpoklad tloušťky)
    mer = _drect(co, H_WALL, co + D_MERLON_T * M1, H_WALL + D_MERLON_H)
    L("d-cimburi", mer.exterior.coords, sw=1.5, closed=True, fill="#ffffff")
    _dl("d-ochoz-lic", [(ci, H_WALL), (ci, H_WALL + 0.0)], sw=1.0)

    # ---- podpora 0,5 m + zadní zeď + štít se římsou --------------------------------------------
    y_n0, y_n1 = north
    zr_n, _ = roof_z(y_n1)
    z_gable = zr_n + D_GABLE_UP
    e4_masonry("d-podpora", _dpoly([(y_n0, H_FOOT + 0.3), (y_n1, H_FOOT + 0.3), (y_n1, z_gable), (y_n0, z_gable)]))
    # římsa se spádem k jihu (do dvora): severní hrana vyšší, bez přesahu k ochozu
    c_h0, c_h1 = D_COPING
    over_s = 0.10 * M1
    cop = _dpoly([(y_n0, z_gable), (y_n1 + over_s, z_gable), (y_n1 + over_s, z_gable + c_h1), (y_n0, z_gable + c_h0)])
    L("d-rimsa", cop.exterior.coords, sw=1.5, closed=True, fill="#ffffff")
    # kapnice na jižní hraně
    _dl("d-rimsa-kapnice", [(y_n1 + over_s - 0.4, z_gable), (y_n1 + over_s - 0.4, z_gable - 0.06)], sw=0.8)

    # ---- osamělá zeď, přizdívka, pilíř, průvlak --------------------------------------------------
    lone_geom = _drect(lone[0], H_FOOT + 0.5, lone[1], D_JOIST_B)
    L("d-osamela-zed", lone_geom.exterior.coords, sw=2.0, closed=True)
    e4_masonry("d-prizdivka", _drect(lining[0], H_FOOT + 0.5, lining[1], D_JOIST_B))
    e4_masonry("d-pilir", _drect(pier[0], H_FOOT + 0.5, pier[1], D_BEAM_B))
    y_p = (pier[0] + pier[1]) / 2
    bw = 0.30 * M1 / 2
    L("d-pruvlak", _dpoly([(y_p - bw, D_BEAM_B), (y_p + bw, D_BEAM_B), (y_p + bw, D_BEAM_T), (y_p - bw, D_BEAM_T)]).exterior.coords,
      sw=1.5, closed=True, fill="#ffffff")

    # ---- strop: trámy N–S (podélně v řezu) od podpory přes pilíř na přizdívku ------------------
    y_tn0 = y_n1 + 0.1 * M1
    y_ts1 = lining[1] - 0.05 * M1
    L("d-tramy", _dpoly([(y_tn0, D_JOIST_B), (y_ts1, D_JOIST_B), (y_ts1, D_FLOOR), (y_tn0, D_FLOOR)]).exterior.coords,
      sw=1.5, closed=True, fill="#ffffff")
    _dl("d-tramy-podlaha", [(y_tn0, D_FLOOR - 0.06), (y_ts1, D_FLOOR - 0.06)], sw=0.6)
    # jižně od osamělé zdi: sklad, podlaha patra pokračuje (trámy W–E, v řezu příčně — jen čára)
    y_s_end = -222.0
    _dl("d-podlaha-sklad", [(y_ts1, D_FLOOR), (y_s_end, D_FLOOR)], sw=1.5)
    _dl("d-podlaha-sklad-d", [(y_ts1, D_JOIST_B), (y_s_end, D_JOIST_B)], sw=1.0, style="dashed")
    _dl("d-sklad-zem", [(lining[1], -1.3), (y_s_end, -1.3)], sw=1.5)

    # ---- střecha (pult 30° padá k západu; v řezu x = 150 j. je to téměř vodorovný plášť) --------
    ra, rb = y_n1, y_s_end
    top = [(y, roof_z(y)[0]) for y in (ra, (ra + rb) / 2, rb)]
    band = [*top, *[(y, z - D_ROOF_T) for y, z in top[::-1]]]
    L("d-strecha", [_dv(*p) for p in band], sw=1.5, closed=True, fill="#ffffff")
    # vazné trámy W–E (mimo rovinu): jen čárkovaně
    _dl("d-vazny-tram-a", [(y_n1, D_WALLPLATE), (y_s_end, D_WALLPLATE)], sw=1.0, style="dashed")
    _dl("d-vazny-tram-b", [(y_n1, D_TIE_T), (y_s_end, D_TIE_T)], sw=1.0, style="dashed")

    # ---- cesta a kóty ----------------------------------------------------------------------------
    hw = D_ROAD_HW * M1
    r0, r1 = yr - hw, yr + hw
    _dl("d-cesta", [(r0, float(gr(xs, r0))), (r1, float(gr(xs, r1)))], sw=3.0, color="#2f9e44")

    # ---- měření světlých výšek po celé délce stropu ----------------------------------------------
    # průvlak: přímka středů pilířů (121; −272,2) – (150; −268,9), dál k východu až ke zdi G2 (x ≈ 188)
    (px0, py0), (px1, py1) = E4_PIER_CENTRES
    sl = (py1 - py0) / (px1 - px0)
    beam_y = lambda x: py0 + sl * (x - px0)
    bx = [float(v) for v in _np.arange(px0, 188.0 + 1e-9, 0.5)]
    beam_clear = [(D_BEAM_B - float(gr(x, beam_y(x))), x) for x in bx]
    bmin = min(beam_clear)
    road_xy = [p for p in ROAD_PTS if 118.5 <= p[0] <= 188.0]
    joist_clear = []
    for (x, y) in road_xy:
        gmax = max(float(gr(x, y + t)) for t in _np.linspace(-hw, hw, 9))
        joist_clear.append((D_JOIST_B - gmax, x, y))
    jmin = min(joist_clear)
    print("d1b: pod průvlakem min", round(bmin[0], 3), "m u x =", bmin[1], "j.;",
          "pod trámy nad cestou min", round(jmin[0], 3), "m u (x; y) =", (round(jmin[1], 1), round(jmin[2], 1)))
    g_beam = float(gr(xs, y_p - 5)) ; g_beam2 = float(gr(xs, y_p))
    g_road = max(float(gr(xs, yr + t)) for t in _np.linspace(-hw, hw, 9))
    g_north = float(gr(xs, (y_n1 + pier[0]) / 2))
    print("d1b: terén v řezu — u pilíře", round(g_beam2, 3), "cesta max", round(g_road, 3), "severní pole", round(g_north, 3))

    # kóty v obrazu
    kx = (y_p - 7.0)                                      # kóta pod průvlakem tesně vedle pilíře
    _d_vdim("d-k-pruvlak", y_p + 0.5 * M1 * 0 - 6.2, g_beam, D_BEAM_B, f"{_dc(D_BEAM_B - g_beam)} m pod průvlakem", tdx=-60.0, tdy=0)
    _d_vdim("d-k-cesta", yr, g_road, D_JOIST_B, f"{_dc(D_JOIST_B - g_road)} m pod trámy\nnad cestou", tdx=3.0)
    _d_vdim("d-k-sev", (y_n1 + pier[0]) / 2, g_north, D_JOIST_B, f"{_dc(D_JOIST_B - g_north)} m\nseverní pole", tdx=-2.0, tdy=40)
    # ochoz
    och = (ci - co) * UNIT_M - D_MERLON_T
    cy = H_WALL + 1.35
    _dl("d-ochoz-kota", [(co + D_MERLON_T * M1, cy), (ci, cy)], sw=0.8)
    for k, y in enumerate((co + D_MERLON_T * M1, ci)):
        _dl(f"d-ochoz-kota-{k}", [(y, cy - 0.15), (y, cy + 0.15)], sw=0.8)
    # kóty výšek vlevo
    xk = D_X0 + 8.0
    for i, (h, th, t) in enumerate((
            (0.0, 0.0, "±0 nádvoří"), (D_BEAM_B, D_BEAM_B, f"{_dkc(D_BEAM_B)} spodek průvlaku"),
            (D_JOIST_B, D_JOIST_B + 0.45, f"{_dkc(D_JOIST_B)} spodek trámů"),
            (D_FLOOR, D_FLOOR + 0.55, f"{_dkc(D_FLOOR)} podlaha patra"),
            (H_WALL, H_WALL, f"{_dkc(H_WALL, 1)} koruna hradby = ochoz"),
            (D_WALLPLATE, D_WALLPLATE + 0.2, f"{_dkc(D_WALLPLATE, 1)} koruna stěn (vazné trámy do {_dkc(D_TIE_T)})"),
            (H_WALL + 1.0, H_WALL + 1.0, f"{_dkc(H_WALL + 1.0, 1)} cimbuří"))):
        pass
    heights = [(0.0, "±0 nádvoří"), (D_BEAM_B, f"{_dkc(D_BEAM_B)} spodek průvlaku"), (D_JOIST_B, f"{_dkc(D_JOIST_B)} spodek trámů"),
               (D_FLOOR, f"{_dkc(D_FLOOR)} podlaha patra"), (H_WALL, f"{_dkc(H_WALL, 1)} koruna hradby = ochoz"),
               (D_WALLPLATE, f"{_dkc(D_WALLPLATE, 1)} koruna stěn, vazné trámy do {_dkc(D_TIE_T)}"),
               (H_WALL + 1.0, f"{_dkc(H_WALL + 1.0, 1)} cimbuří")]
    # řádky se rozloží, aby se texty nepřekrývaly (min. 0,55 m mezi nimi)
    last = -99
    for i, (h, t) in enumerate(sorted(heights)):
        th = max(h, last + 0.62)
        last = th
        yy = D_GY - h * M1 * D_K
        ty = D_GY - th * M1 * D_K
        L(f"d-kota-{i}", [(D_X0 + 150.0, yy), (D_X0 + 153.0, yy)], sw=0.6)
        L(f"d-kota-sp-{i}", [(D_X0 + 150.0, yy), (D_X0 + 143.0, ty), (D_X0 + 8.0, ty)], sw=0.0 + 0.6) if False else None
        _dt(f"d-kota-t{i}", xk, ty - 2.0, t)
        L(f"d-kota-o{i}", [(xk + len(t) * 3.2 * 0.55, ty + 1.0), (D_X0 + 150.0, yy)], sw=0.5)
    return dict(co=co, ci=ci, north=north, pier=pier, lone=lone, lining=lining, yr=yr, y_p=y_p, foot=foot,
                z_roof=[roof_z(y) for y in (north[1], pier[0], lone[0])], bmin=bmin, jmin=jmin, och=och,
                g=dict(beam=g_beam2, road=g_road, north=g_north), z_gable=z_gable, gr=gr, roof_z=roof_z,
                joist_clear=joist_clear, beam_clear=beam_clear)


_e4_rd_finish = FINISH_PLAN


def FINISH_PLAN():
    _e4_rd_finish()
    r = _d_build()
    globals()["D_RESULT"] = r
