"""Výřez pater předhradí etapy 4 (K4): přízemí čítárny −6,2, patro čítárny −2,8, patro strážce a skladu −3,6.
Načítá etapa4.py po etapa4_predhradi.py a používá jeho geometrii (E4B_*). Výřez leží pod ostatními výřezy
(x 480–1000 j., y 1730–1990 j.), v měřítku plánu, neotočený, sever nahoře."""
from shapely import affinity

# Posun z modelu do výřezu: levý plán (přízemí) a pravý plán (patra).
E4C_DY = 1840.0
E4C_DX = {"a": 310.0, "b": 460.0}
E4C_WIN = box_ = Polygon([(160, -86), (330, -86), (330, 170), (160, 170)])
E4C_T = 0.35        # tloušťka stropu (podlaha − podhled), předpoklad; podhled strážce −3,95 podle návrhu §5
E4C_JET = 0.45      # převis (006-A3)
E4C_TIMB = 0.20     # hrázděná stěna (006-A3)
E4C_Z = {"read0": -6.2, "read1": -2.8, "guard1": -3.6}


def e4c_sh(g, k):
    return affinity.translate(g, E4C_DX[k], E4C_DY)


def e4c_fr(frame, k):
    return lambda s, t: (frame(s, t)[0] + E4C_DX[k], frame(s, t)[1] + E4C_DY)


def e4c_ring(name, g, k, **kw):
    for i, p in enumerate(getattr(g, "geoms", (g,))):
        if p.geom_type == "Polygon" and not p.is_empty:
            L(f"{name}-{i}", e4c_sh(p, k).exterior.coords, closed=True, **kw)


# ---------- místnosti (podle výpočtu b2) ----------
e4c_walls_all = unary_union([STAB, RET, MAIN, ENTR, GATEB, E4B_WEST, E4B_FIRE])
e4c_opened = [e4b_box(E4B_GUARD_XY, *E4B_GUARD_DOOR, -.39, .39), e4b_box(E4B_GUARD_XY, *E4B_STABLE_DOOR, -.39, .39),
              e4b_box(E4B_READ_XY, -2.2, .35, -.28, .39)]
_e4c_rooms = unary_union([e4c_walls_all, *e4c_opened])
_e4c_holes = [Polygon(r) for p in getattr(_e4c_rooms, "geoms", (_e4c_rooms,)) for r in p.interiors]
E4C_LIB = next(h for h in _e4c_holes if h.contains(Point(268, -54)))
E4C_STAB = next(h for h in _e4c_holes if h.contains(Point(247, 40)))

# Stěna přízemí, kterou nahrazuje hrázděná v patře: západní líc (STAB[0] a E4B_WEST).
e4c_west_old = STAB.geoms[0]
e4c_old = unary_union([STAB, GATEB]).intersection(E4C_WIN)
e4c_new = unary_union([E4B_WEST, E4B_FIRE])

# Západní stěna patra: hrázděná, převis 0,45 m měřený od skutečného (nepravidelného) západního líce zdi přízemí.
# Líc se zjišťuje paprskem z rámu b2 a vyhlazuje klouzavým průměrem (±0,8 m); hrázdění je rovné po polích.
e4c_fire_n = -12 - 3.25        # severní líc požární zdi (y j.)
# Severní konec západní stěny čítárny (u vstupu) je bez převisu: terén tam stoupá a podhled by byl pod 2,2 m
# nad zemí (měření c2). Převis začíná na s = −0,7 m (podhled ≥ 2,25 m), dál na sever je stěna v líci zdi.
E4C_JET_S0 = -.70
e4c_mass = unary_union([STAB.geoms[0], E4B_WEST, *e4c_opened])


def e4c_raw_face(fr, s):
    a = fr(s, .60)
    hit = LineString([a, fr(s, -1.8)]).intersection(e4c_mass)
    if hit.is_empty:
        return -.39
    far = max((c for part in getattr(hit, "geoms", (hit,)) for c in part.coords), key=lambda c: math.dist(c, a))
    return .60 - math.dist(far, a) / M1


def e4c_seg(fr, s0, s1, jet):
    n = math.ceil((s1 - s0) / .4)
    ss = [s0 + (s1 - s0) * i / n for i in range(n + 1)]
    raw = [e4c_raw_face(fr, v) for v in ss]
    face = [sum(raw[max(0, i - 2):i + 3]) / len(raw[max(0, i - 2):i + 3]) for i in range(len(ss))]
    out = [f - E4C_JET if jet else f for f in face]
    inn = [o + E4C_TIMB for o in out]
    return {"fr": fr, "s": ss, "face": face, "out": out, "inn": inn, "jet": jet,
            "pts_face": [fr(v, t) for v, t in zip(ss, face)], "pts_out": [fr(v, t) for v, t in zip(ss, out)],
            "pts_in": [fr(v, t) for v, t in zip(ss, inn)]}


E4C_SEGS = {"c0": e4c_seg(E4B_READ_XY, -2.45, E4C_JET_S0, False), "c": e4c_seg(E4B_READ_XY, E4C_JET_S0, 5.30, True),
            "s1": e4c_seg(E4B_READ_XY, 6.10, 7.95, True), "s2": e4c_seg(E4B_GUARD_XY, -.30, 5.80, True)}


def e4c_strip(seg, t_in=.39):
    fr = seg["fr"]
    return Polygon(seg["pts_in"] + [fr(v, t_in) for v in reversed(seg["s"])]).buffer(0)


def e4c_jetpoly(seg):
    return Polygon(seg["pts_face"] + list(reversed(seg["pts_out"]))).buffer(0)


E4C_JET_POLY = unary_union([e4c_jetpoly(E4C_SEGS[k]) for k in ("c", "s1", "s2")])
# Požární zeď v patře dosahuje k vnitřnímu líci hrázdění (mezera mezi úseky c a s1).
_c_end, _s1_start = E4C_SEGS["c"], E4C_SEGS["s1"]
E4C_FIRE_UP = E4B_FIRE.union(Polygon([_c_end["pts_in"][-1], _s1_start["pts_in"][0],
                                      E4B_READ_XY(6.10, .39), E4B_READ_XY(5.30, .39)]).buffer(0))
e4c_strip_r = unary_union([e4c_strip(E4C_SEGS["c0"]), e4c_strip(E4C_SEGS["c"])]).intersection(
    rect(200, -80, 320, e4c_fire_n))
E4C_LIB_UP = E4C_LIB.union(e4c_strip_r)
e4c_strip_s = unary_union([e4c_strip(E4C_SEGS["s1"]), e4c_strip(E4C_SEGS["s2"])])
E4C_GATE = GATE
E4C_STAB_UP = E4C_STAB.union(e4c_strip_s).difference(E4C_GATE).difference(E4C_FIRE_UP)
E4C_STAB_UP = unary_union([p for p in getattr(E4C_STAB_UP, "geoms", (E4C_STAB_UP,)) if p.area > 5])

# Strážce: zděný obvod 0,5 m po obvodu brány; okna na jih (k příchodu) a na západ; dveře u schodů.
E4C_WALL_M = .5
e4c_gs = e4b_frame((170.5, 65.5), (230.5, 73.5))   # jižní čelo, t dovnitř (k severu)
e4c_gw = e4b_frame((174.0, 42.0), (170.5, 65.5))   # západní čelo, t dovnitř (k východu)
E4C_WINDOWS = [(e4c_gs, 1.2, 2.1), (e4c_gs, 4.8, 5.7), (e4c_gw, 1.0, 1.9)]
e4c_gring = E4C_GATE.difference(E4C_GATE.buffer(-E4C_WALL_M * M1, join_style=2))
e4c_door_s = LineString([E4B_GUARD_XY(0, E4B_STAIR_W / 2 + .39), E4B_GUARD_XY(9, E4B_STAIR_W / 2 + .39)]).intersection(
    E4C_GATE.exterior)
e4c_ds = e4c_door_s.bounds[0:2] if not e4c_door_s.is_empty else None
E4C_FLOOR_G = E4C_GATE.buffer(-E4C_WALL_M * M1, join_style=2)
E4C_GUARD_MASONRY = e4c_gring
if e4c_ds:
    e4c_dcut = Point(*e4c_ds).buffer(.5 * M1).intersection(
        e4b_box(E4B_GUARD_XY, 4.9, 7.4, .39, .39 + E4B_STAIR_W))
    E4C_GUARD_MASONRY = e4c_gring.difference(
        e4b_box(E4B_GUARD_XY, 5.1, 6.45, .39 + .02, .39 + E4B_STAIR_W - .02))
for fr, s0, s1 in E4C_WINDOWS:
    E4C_GUARD_MASONRY = E4C_GUARD_MASONRY.difference(e4b_box(fr, s0, s1, -.1, E4C_WALL_M + .1))

# Východní zeď: okna čítárny a střílnová okénka skladu (006-A10), v existujícím zdivu.
e4c_ge = e4b_frame((293.2, -69.4), (261.0, 89.0))   # t = 0 vnitřní líc východní zdi, kladné ven (k východu)
E4C_EAST_OPEN = [(e4c_ge, 3.0, 3.9, "okno"), (e4c_ge, 6.0, 6.9, "okno"), (e4c_ge, 9.0, 9.9, "okno"),
                 (e4c_ge, 16.0, 16.3, "slit"), (e4c_ge, 18.5, 18.8, "slit")]
E4C_HATCH_UP = e4c_old
for fr, s0, s1, _ in E4C_EAST_OPEN:
    E4C_HATCH_UP = E4C_HATCH_UP.difference(e4b_box(fr, s0, s1, -.2, 2.0))

# ---------- kresba (po načtení e4_masonry z etapa4.py) ----------
E4C_BR = "e4c-"
_e4c_finish = FINISH_PLAN


def e4c_text(id_, k, x, y, s, fs=3.2):
    EXTRA_TEXT.append((E4C_BR + id_, E4C_DX[k] + x, E4C_DY + y, s, fs, INK))


def e4c_window(name, k, fr, s0, s1, tc):
    """dvojitá čára skla v otvoru; tc je střed tloušťky zdi (m) ve vlastním rámu"""
    for j, dt in enumerate((-.09, .09)):
        L(f"{name}-sklo-{j}", [e4c_fr(fr, k)(s0, tc + dt), e4c_fr(fr, k)(s1, tc + dt)], sw=.65)


def e4c_timber(name, k, seg):
    """hrázděná stěna 0,2 m: dvě tenké čáry, čela a šikmé vzpěry po poli asi 2,4 m;
    čárkovaně vyhlazený líc zdi přízemí pod převisem"""
    sh = lambda pts: [(x + E4C_DX[k], y + E4C_DY) for x, y in pts]
    out, inn = sh(seg["pts_out"]), sh(seg["pts_in"])
    L(f"{name}-hrazda-0", out, sw=1.0)
    L(f"{name}-hrazda-1", inn, sw=1.0)
    for j in (0, -1):
        L(f"{name}-celo-{j}", [out[j], inn[j]], sw=1.0)
    n = max(1, round((seg["s"][-1] - seg["s"][0]) / 2.4))
    m = len(out) - 1
    for i in range(n):
        a, b = round(i * m / n), round((i + 1) * m / n)
        L(f"{name}-vzpera-{i}", [inn[min(m, a + 1)], out[max(0, b - 1)]], sw=.8)
    if seg["jet"]:
        L(f"{name}-spodni-zed", sh(seg["pts_face"]), sw=.65, style="dashed")


e4c_up_lib_m2 = (E4C_LIB_UP.area - E4B_READ_STAIR.area) * UNIT_M ** 2
e4c_up_sklad_m2 = (E4C_STAB_UP.area - E4B_GUARD_STAIR.area) * UNIT_M ** 2
e4c_up_guard_m2 = E4C_FLOOR_G.area * UNIT_M ** 2


def FINISH_PLAN():
    _e4c_finish()
    dx, dy = E4C_DX, E4C_DY
    # zdivo: stará šrafou etap 0–3 (jen přízemí a východní/severní zdi), nové svisle (legenda etapy 4)
    NEW_BODIES.append(("e4c-a-zdivo", e4c_sh(e4c_old, "a"), 'h45'))
    e4_masonry("e4c-a-nove", e4c_sh(e4c_new, "a"))
    e4c_old_up = E4C_HATCH_UP.difference(unary_union([e4c_west_old, E4B_WEST]).buffer(.01)).difference(E4C_GATE)
    NEW_BODIES.append(("e4c-b-zdivo", e4c_sh(e4c_old_up, "b"), 'h45'))
    e4_masonry("e4c-b-nove", e4c_sh(E4C_FIRE_UP, "b"))
    e4_masonry("e4c-b-strazce-zdivo", e4c_sh(E4C_GUARD_MASONRY, "b"))
    road = ((195.4, 74.8), (198.15, 57.9), (202.7, 44.7), (209.0, 20.0), (219.0, -20.0))
    for k in ("a", "b"):
        # v patře čára cesty končí před bytem strážce (cesta vede pod ním)
        L(f"e4c-{k}-cesta", [(x + dx[k], y + dy) for x, y in (road if k == "a" else road[2:])],
          sw=1.2, style="dotted")

    # ---------- levý plán: přízemí ----------
    k = "a"
    rd, gd = e4c_fr(E4B_READ_XY, k), e4c_fr(E4B_GUARD_XY, k)
    e4b_door("e4c-a-dv-s", rd, E4B_READ_DOOR[0], e4b_read_mid, -1)
    e4b_door("e4c-a-dv-j", rd, E4B_READ_DOOR[1], e4b_read_mid, -1)
    e4b_door("e4c-a-st-s", gd, E4B_STABLE_DOOR[0], e4b_stable_mid, -1)
    e4b_door("e4c-a-st-j", gd, E4B_STABLE_DOOR[1], e4b_stable_mid, -1)
    e4b_door("e4c-a-str", gd, *E4B_GUARD_DOOR, 1)
    e4b_stair("e4c-a-schody-c", rd, E4B_READ_START, E4B_READ_HEAD, E4B_READ_STEPS, E4B_READ_HEAD + .9, E4B_READ_STAIR_T)
    e4b_stair("e4c-a-schody-s", gd, E4B_GUARD_START, E4B_GUARD_HEAD, E4B_GUARD_STEPS, E4B_GUARD_UP, e4b_half)
    e4b_chimney("e4c-a-komin-c", e4c_sh(E4B_READ_CHIM, k), [e4c_sh(f, k) for f in E4B_READ_FLUES])
    e4b_chimney("e4c-a-komin-s", e4c_sh(E4B_GUARD_CHIM, k), [e4c_sh(E4B_GUARD_FLUE, k)])
    e4c_ring("e4c-a-ohniste", E4B_HEARTH, k, sw=1.1)
    e4c_text("a-titul", k, 168, -126, "Přízemí předhradí", 6)
    e4c_text("a-sub", k, 168, -113, "půdorys v měřítku plánu, sever nahoře;\nčítárna −6,2, stáje −7,1 až −8,3", 3.2)
    e4c_text("a-citarna", k, 266, -52, "čítárna\n%.0f m²" % (E4C_LIB.area * UNIT_M ** 2), 4.2)
    e4c_text("a-staje", k, 252, 40, "stáje\n%.0f m²" % (E4C_STAB.area * UNIT_M ** 2), 4.2)
    e4c_text("a-pozarni", k, 248, -6, "požární zeď", 2.4)
    e4c_text("a-krb", k, 271, -22, "krb", 2.8)
    e4c_text("a-schody-c", k, 222, -40, "schody čítárny\n17 stupňů", 2.6)
    e4c_text("a-schody-s", k, 180, 22, "schody strážce\n16 stupňů", 2.6)
    e4c_text("a-dvere-c", k, 213, -78, "vstup do čítárny", 2.6)
    e4c_text("a-pruj", k, 176, 77, "průjezd brány", 2.8)
    e4c_text("a-cesta-t", k, 193, -4, "cesta", 3)

    # ---------- pravý plán: patra ----------
    k = "b"
    rd, gd = e4c_fr(E4B_READ_XY, k), e4c_fr(E4B_GUARD_XY, k)
    # hrázděná západní stěna: čítárna (do požární zdi), sklad (od požární zdi k pilíři brány)
    for nm, seg in E4C_SEGS.items():
        e4c_timber(f"e4c-b-hr-{nm}", k, seg)
    # otvory schodišť v podlaze (čárkovaně)
    for nm, geom in (("c", E4B_READ_STAIR), ("s", E4B_GUARD_STAIR)):
        e4c_ring(f"e4c-b-otvor-{nm}", geom, k, sw=.9, style="dashed")
    e4b_chimney("e4c-b-komin-c", e4c_sh(E4B_READ_CHIM, k), [e4c_sh(f, k) for f in E4B_READ_FLUES])
    e4b_chimney("e4c-b-komin-s", e4c_sh(E4B_GUARD_CHIM, k), [e4c_sh(E4B_GUARD_FLUE, k)])
    e4c_ring("e4c-b-ohniste-c", E4B_HEARTH, k, sw=1.1)
    cx = e4b_frame((219.5, 61.5), _along((219.5, 61.5), GDIR, 1))
    e4c_ring("e4c-b-ohniste-s", e4b_box(cx, -.45, .45, .5, .95), k, sw=1.1)
    # okna: strážce (jih, západ), východní zeď (čítárna, sklad)
    for i, (fr, s0, s1) in enumerate(E4C_WINDOWS):
        e4c_window(f"e4c-b-okno-s{i}", k, fr, s0, s1, E4C_WALL_M / 2)
    for i, (fr, s0, s1, kind) in enumerate(E4C_EAST_OPEN):
        e4c_window(f"e4c-b-okno-v{i}", k, fr, s0, s1, .5)
    e4c_text("b-titul", k, 168, -126, "Patra předhradí", 6)
    e4c_text("b-sub", k, 168, -113, "nad čítárnou −2,8, nad stájemi\na branou −3,6", 3.2)
    e4c_text("b-citarna", k, 266, -68, "čítárna\n−2,8\n%.0f m²" % e4c_up_lib_m2, 4.2)
    e4c_text("b-sklad", k, 250, 52, "sklad\n−3,6\n%.0f m²" % e4c_up_sklad_m2, 4.2)
    e4c_text("b-strazce", k, 183, 56, "strážce −3,6; %.0f m²" % e4c_up_guard_m2, 2.8)
    e4c_text("b-pozarni", k, 247, -6, "požární zeď až pod střechu,\nbez dveří čítárna – sklad", 2.4)
    e4c_text("b-previs", k, 208, -42, "hrázdění,\npřevis 0,45 m", 2.6)
    e4c_text("b-previs2", k, 188, 12, "hrázdění,\npřevis 0,45 m", 2.6)
    e4c_text("b-otvor-c", k, 262, -32, "otvor schodů", 2.4)
    e4c_text("b-otvor-s", k, 246, 24, "otvor schodů", 2.4)
    e4c_text("b-krb", k, 271, -22, "krb", 2.8)
    e4c_text("b-okna", k, 296, -48, "okna", 2.4)
    e4c_text("b-cesta-t", k, 186, -4, "cesta\n(pod patrem\nvede dál k bráně)", 2.6)
    # dveře strážce: otvor v severní stěně bytu na ose schodů (stejný řez jako v E4C_GUARD_MASONRY), křídlo do bytu
    e4b_door("e4c-b-dv-str", lambda a, b: gd(5.1 + b, a), .41, 1.27, 1)
    e4c_text("b-dv-str", k, 232, 49, "dveře strážce\n(u konce schodů)", 2.4)

    notes = ["Poznámky k patrům",
             "Výšky v m od nádvoří ±0. Strop 0,35 m: podhled čítárny −3,15,",
             "skladu a strážce −3,95; podhled převisu 2,2–3,5 m nad terénem.",
             "Schody čítárny: 17 stupňů po 0,20 m, −6,2 → −2,8 (3,4 m).",
             "Schody strážce: 16 stupňů po 0,20 m, −6,8 → −3,6 (3,2 m).",
             "Strážce bydlí nad průjezdem, krb má v komíně východního",
             "pilíře brány; okna na jih k příchodu a na západ k cestě.",
             "Čítárna: krb na požární zdi, knihy u oken v severní polovině,",
             "od ohniště nejméně 3 m. Do skladu a ke strážci z ní žádné dveře.",
             "Hrázděná je jen západní stěna do předhradí (převis 0,45 m od",
             "líce zdi); stěna čítárny u vstupu je v líci zdi, bez převisu.",
             "Východní zeď zůstává zděná: okna čítárny, střílnová okénka skladu.",
             "Jižní čelo brány a stěny strážce jsou zděné (0,5 m)."]
    for i, line in enumerate(notes):
        e4c_text(f"pozn-{i}", "b", 160 + 154, -86 + i * 7.2, line, 3.6 if i == 0 else 2.8)

    # měřítko 5 m pod plány
    x0, y0 = E4C_DX["a"] + 214, E4C_DY + 112
    L("e4c-meritko", [(x0, y0), (x0 + 5 * M1, y0)], sw=1.2)
    for m in range(6):
        L(f"e4c-meritko-{m}", [(x0 + m * M1, y0 - 2), (x0 + m * M1, y0 + 2)], sw=.8)
    EXTRA_TEXT.append(("e4c-meritko-t0", x0 - 1, y0 + 4, "0", 3, INK))
    EXTRA_TEXT.append(("e4c-meritko-t5", x0 + 5 * M1 - 3, y0 + 4, "5 m", 3, INK))
