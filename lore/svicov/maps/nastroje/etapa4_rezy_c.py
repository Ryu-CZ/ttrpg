"""K5: příčný řez C–C kuchyní, západ vlevo. Načítá etapa4.py."""
from bisect import bisect_right as _c5_bisect

C5_Y = -136
C5_FRAME = (2050, 1750, 2380, 1980)

# Z ověřeného pole 007 (mrizka-b-po.npy, řádek y = −136, krok 2 j.),
# po odečtu svicov_hill.z_ref. Východní K12 není v dlaždici curtain_ground.
C5_TERRAIN = (
    (72, 0.127), (74, 0.123), (76, 0.118), (78, 0.113), (80, 0.108),
    (82, 0.103), (84, 0.097), (86, 0.092), (88, 0.086), (90, 0.080),
    (92, 0.073), (94, 0.067), (96, 0.060), (98, 0.053), (100, 0.046),
    (172, -0.328), (174, -0.335), (176, -0.344), (178, -0.353), (180, -0.365),
    (182, -0.377), (184, -0.391), (186, -0.405), (188, -0.419), (190, -0.432),
    (192, -0.443), (194, -0.451), (196, -0.456), (198, -0.455), (200, -0.999),
    (202, -1.700), (204, -2.455), (206, -3.215), (208, -3.868), (210, -3.977),
)


def _c5_terrain(a, b):
    xs = [x for x, _ in C5_TERRAIN]

    def at(x):
        i = min(_c5_bisect(xs, x) - 1, len(xs) - 2)
        (x0, h0), (x1, h1) = C5_TERRAIN[i:i+2]
        return x, h0 + (h1 - h0) * (x - x0) / (x1 - x0)

    return [at(a), *((x, h) for x, h in C5_TERRAIN if a < x < b), at(b)]


def _c5_draw():
    global FOOTPRINT
    fx0, fy0, fx1, fy1 = C5_FRAME
    origin, zero = fx0 + 40, fy0 + 140
    ink = INK
    timber = "#704c32"
    blue = "#1971c2"

    def view(x, h):
        return origin + x, zero - h * M1

    def line(name, pts, **style):
        L("e4-c5-" + name, [view(x, h) for x, h in pts], **style)

    def label(name, x, h, text, size=4.2, color=ink):
        EXTRA_TEXT.append(("e4-c5-" + name, *view(x, h), text, size, color))

    def polygon(pts):
        return Polygon([view(x, h) for x, h in pts])

    def corners(a, b, low, high):
        return [(a, low), (b, low), (b, high), (a, high)]

    def wood(name, a, b, low, high):
        line(name, corners(a, b, low, high), closed=True, sw=0.9, color=timber)

    def dim(name, xtext, htext, xpoint, hpoint, text, right=False):
        a = xtext - 3 if right else xtext + 59
        mid = a - 5 if right else a + 5
        line(name, [(a, htext), (mid, htext), (xpoint, hpoint)], sw=0.6)
        line(name + "-znak", [(xpoint - 1.5, hpoint), (xpoint + 1.5, hpoint)], sw=0.65)
        label(name + "-text", xtext, htext + 0.28, text, 4)

    def height(z):
        return f"{z:+.2f}".replace(".", ",").replace("-", "−")

    ray = LineString([(72, C5_Y), (210, C5_Y)])
    bounds = lambda geom: ray.intersection(geom).bounds[::2]
    west, _ = bounds(KIT3_OUT)
    west_in, _ = bounds(KIT3_IN)
    ci, co = bounds(CURTAIN_CROWN)
    foot = curtain_face(lambda x: (x, C5_Y), co + 20, ci, added_only=True)

    # Čelo patra měříme přímo z čar výřezu c1. Hrázdění se tu řeže šikmo,
    # takže jeho 0,20 m a převis 0,45 m mají v řezu delší průmět.
    def front(face):
        prefix = f"e4-p2-hrazda-{face}-"
        hits = [ray.intersection(LineString([(x - P2DX, y - P2DY) for x, y in pts]))
                for name, pts, *_ in EXTRA_LINES if name.startswith(prefix)]
        return next(p.x for p in hits if not p.is_empty and p.geom_type == "Point")

    front_out, front_in = front("v"), front("n")
    front_cos = P2_FRONT_T / (front_in - front_out)
    # Normála K12 z měrného řezu K1a (vnitřní → vnější líc).
    wall_cos = 6.86 / math.hypot(6.86, 2.21)
    rear_in = ci - P2_BACK_T / wall_cos
    merlon_in = co - 0.30 * M1 / wall_cos  # předpoklad; tloušťka kolmo na hradbu
    floor, sill, soffit, wall_top, tie = 3.8, -0.2, 3.45, 6.8, 7.05
    merlon_top = H_WALL + 1
    eave = front_out - 0.4 * M1 / front_cos
    pitch = math.tan(math.radians(30))
    roof = lambda x: 6.8 + (x - eave) * UNIT_M * pitch

    FOOTPRINT = FOOTPRINT.union(rect(*C5_FRAME))
    L("e4-c5-ramec", rect(*C5_FRAME).exterior.coords, closed=True, sw=1.0)
    label("nadpis", -26, 15.6, "C–C  |  příčný řez kuchyní", 6.4)
    label("podnadpis", -26, 14.2, "ZÁPAD → VÝCHOD  ·  y = −136 j.  ·  ±0,00 = nádvoří u studny", 4.2)

    # Stejný profil jako B–B; pata je změřena v půdorysu.
    terrain_toe = _c5_terrain(foot, 210)[0][1]
    foundation = min(H_FOOT, terrain_toe - 0.2)
    footing_step = [(co, H_FOOT), (co, foundation)] if foundation < H_FOOT else []
    curtain = [(ci, H_FOOT), *footing_step, *curtain_outer(co, foot, foundation, terrain_toe, 5),
               (co, H_WALL), (ci, H_WALL)]
    NEW_BODIES.extend([
        ("e4-c5-hradba", polygon(curtain), "empty"),
        ("e4-c5-dvorni-zed", polygon(corners(west, west_in, H_FOOT, soffit)), "empty"),
        ("e4-c5-vyzdivka", polygon(corners(rear_in, ci, H_FOOT, soffit)), "empty"),
    ])
    e4_masonry("e4-c5-zadni-zed", polygon([(rear_in, floor), (ci, floor),
                                           (ci, roof(ci)), (rear_in, roof(rear_in))]))
    line("cimburi", corners(merlon_in, co, H_WALL, merlon_top), closed=True, sw=1.2, style="dashed")

    line("teren-dvur", _c5_terrain(72, west), sw=1.8)
    line("teren-vne", _c5_terrain(foot, 210), sw=1.8)
    line("podlaha-kuchyne", [(west_in, sill), (rear_in, sill)], sw=1.5)
    wood("stropni-tram", front_out, ci, soffit, floor - 0.05)
    wood("podlaha-patra", front_out, ci, floor - 0.05, floor)
    wood("hrazdena-stena", front_out, front_in, floor, wall_top)
    wood("vazny-tram", front_in, rear_in, wall_top, tie)
    line("vzpera", [(west, soffit - 0.6), (west, soffit - 0.45), (front_out, soffit),
                    (front_out + 1.4, soffit)], closed=True, sw=0.9, color=timber)
    line("pult", [(eave, roof(eave)), (ci, roof(ci))], sw=2.6)
    line("zlab", [(eave - 1.2, roof(eave)), (eave - 0.85, roof(eave) - 0.12),
                  (eave + 0.25, roof(eave) - 0.12), (eave + 0.6, roof(eave))], sw=1.1, color=blue)
    line("odtok", [(eave + 13, roof(eave + 13) + 0.35), (eave + 2, roof(eave + 2) + 0.35)],
         sw=0.9, color=blue)
    x, z = eave + 2, roof(eave + 2) + 0.35
    line("odtok-hrot", [(x + 3, z + 0.04), (x, z), (x + 2.1, z + 0.32)], color=blue, sw=0.9)
    label("sklon", 84, 10.55, "pult 30° · odtok do dvora", 4, blue)
    label("patro", 113, 5.4, "ubytování", 5)
    label("prizemi", 113, 1.9, "kuchyně", 5)
    label("nadvori", 67, -0.65, "nádvoří", 4)
    dim("kota-teren-vne", 218, -2.35, 205, _c5_terrain(205, 210)[0][1],
        "terén po zesílení hradby", right=True)
    label("hradba", 194, 3.25, "hradba", 4.2)
    line("hradba-odkaz", [(192, 3), (180, 3), (co + 1, 3)], sw=0.6)

    label("kota-vazny-text", 105, 6.62, f"{height(tie)} vazný trám", 3.8)
    line("kota-vazny", [(124, 6.52), (124, tie)], sw=.6)
    line("kota-vazny-znak", [(122.5, tie), (125.5, tie)], sw=.65)
    dim("kota-okap", 6, 7.65, eave, roof(eave), f"{height(roof(eave))} okap")
    dim("kota-hrazda", 6, 6.65, front_out, wall_top, f"{height(wall_top)} koruna stěny")
    dim("kota-patro", 6, 4.25, front_out, floor, f"{height(floor)} podlaha patra")
    dim("kota-podhled", 6, 3.25, front_out, soffit, f"{height(soffit)} podhled")
    dim("kota-vzpera", 6, 2.25, west - 2, soffit - 0.25, "vzpěra · převis 0,45 m")
    dim("kota-teren-dvur", 6, 0.1, 72, C5_TERRAIN[0][1],
        f"{height(C5_TERRAIN[0][1])} terén v řezu")
    dim("kota-kuchyne", 6, -2.2, west_in, sill, f"{height(sill)} podlaha kuchyně")
    dim("kota-pult", 194, 11.6, rear_in, roof(rear_in),
        f"{height(roof(rear_in))} pult u vnitřního líce", right=True)
    dim("kota-cimburi", 194, 9.8, co, merlon_top, f"{height(merlon_top)} cimbuří", right=True)
    dim("kota-ochoz", 194, 6.5, (ci + merlon_in) / 2, H_WALL,
        f"{height(H_WALL)} ochoz", right=True)
    dim("kota-vyzdivka", 194, 1.0, (rear_in + ci) / 2, 0.95, "vyzdívka kuchyně", right=True)
    dim("kota-stena", 194, 5.45, ci, 5.45, "zadní zeď 0,50 m", right=True)

    clear = (merlon_in - ci) * UNIT_M
    walk_dim = 8.7
    line("sirka-ochozu", [(ci, walk_dim), (merlon_in, walk_dim)], sw=0.8)
    for k, x in enumerate((ci, merlon_in)):
        line(f"sirka-{k}", [(x, walk_dim - 0.18), (x, walk_dim + 0.18)], sw=0.8)
    dim("kota-sirka", 194, 8.7, merlon_in, walk_dim,
        f"{clear * wall_cos:.2f}".replace(".", ",") + " m kolmo · úzké místo, průchod", right=True)
    dim("kota-prikos", 197, 2.25, co, TALUS_TOP,
        f"+2,50 horní hrana příkosu · ≈ {talus_angle(co, foot, terrain_toe):.0f}°", right=True)
    line("kota-pata", [(ci, -4.25), (foot, -4.25)], sw=0.8)
    for k, x in enumerate((ci, foot)):
        line(f"kota-pata-{k}", [(x, -4.43), (x, -4.07)], sw=0.8)
    label("kota-pata-text", (ci + foot) / 2 - 5, -4.5, f"{(foot-ci)*UNIT_M:.2f} m".replace(".", ","), 3.2)

    label("legenda", -26, -6.3,
          "Svislé šrafy: etapa 4   ·   hnědě: dřevo v řezu   ·   čárkovaně: cimbuří (tl. 0,30 m, předpoklad)", 4.1)
    label("legenda-predpoklad", -26, -7.4,
          "Pracovní profil: zadní zeď nad vyzdívkou; hloubka založení převzata z řezu B–B.", 4.1)
    line("meritko", [(205, -7.3), (205 + 5*M1, -7.3)], sw=1.5)
    for k in range(6):
        x = 205 + k*M1
        line(f"meritko-{k}", [(x, -7.48), (x, -7.12)], sw=0.8)
    label("meritko-text", 252, -7, "5 m", 4.2)

    assert eave < front_out < west < rear_in < ci < merlon_in < co < foot
    print(f"K5 y={C5_Y}: x [j.] dvorní líce přízemí {west:.3f}/{west_in:.3f}, "
          f"patra {front_out:.3f}/{front_in:.3f}, zadní líc místnosti {rear_in:.3f}, "
          f"koruna {ci:.3f}/{co:.3f}, pata {foot:.3f}, okap {eave:.3f}")
    print(f"K5 [m] koruna {(co-ci)*UNIT_M:.4f}, pata {(foot-ci)*UNIT_M:.4f}, "
          f"ochoz {clear:.4f} v řezu / {clear*wall_cos:.4f} kolmo k hradbě, "
          f"pult rozpětí k vnitřnímu líci {(rear_in-eave)*UNIT_M:.4f}, "
          f"horní hrany {roof(rear_in):.4f}/{roof(ci):.4f}, terén u paty {terrain_toe:.4f}")


_c5_finish = FINISH_PLAN


def FINISH_PLAN():
    _c5_finish()
    _c5_draw()
