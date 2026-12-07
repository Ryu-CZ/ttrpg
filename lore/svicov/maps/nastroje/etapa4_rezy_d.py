"""K6: řez D–D vjezdem (006), x = 150 j.; detail stájí je samostatný."""
from pathlib import Path
import numpy as np


def _e4d_draw():
    # 008 dodává přesnou dlaždici severní opravy; vně ní platí mřížka 007b.
    grid = np.load(Path(os.environ["ETAPY"]).resolve().parents[2] /
                   "work/007-hradby-teren/build/mrizka-b-po.npy")
    north = HILL.get("north_ground")
    if north:
        nx, ny, nd, ng = north
        ng = np.asarray(ng)

    def ground(x, y):
        field, x0, y0, step = grid, -230, -460, 2
        if north and nx <= x < nx + nd*(ng.shape[1]-1) and ny <= y < ny + nd*(ng.shape[0]-1):
            field, x0, y0, step = ng, nx, ny, nd
        u, v = (x-x0)/step, (y-y0)/step
        i, j = int(u), int(v)
        r, s = u-i, v-j
        return float((1-s)*((1-r)*field[j, i] + r*field[j, i+1]) +
                     s*((1-r)*field[j+1, i] + r*field[j+1, i+1]) - HILL["z_ref"])

    xs = 150.0
    cut = LineString([(xs, -314), (xs, -220)])
    north_cut = LineString([(xs, -314), (xs, -280)])

    def yspan(geom, axis=cut):
        return geom.intersection(axis).bounds[1::2]

    foot, _ = yspan(MAIN, north_cut)
    co, ci = yspan(CURTAIN_CROWN, north_cut)
    _, support = yspan(E4_NORTH)
    lining0, lining1 = yspan(E4_LINING)
    lone, _ = yspan(MAIN, LineString([(xs, -240), (xs, -220)]))
    p0, p1 = yspan(E4_PIERS[1])
    a, b = E4_PIER_CENTRES
    axis = LineString([a, _along(a, _unit(a, b), 100)])
    # Konec leží v severním rameni zdi G2, ne v průchodovém otvoru.
    end = axis.intersection(CURTAIN_CROWN).geoms[0].coords[-1]
    start = _along(a, _unit(a, b), -.30*M1)
    beam = LineString([start, end]).buffer(.15*M1, cap_style=2)  # 006-A7
    beam0, beam1 = yspan(beam)
    road_axis = LineString(ROAD_PTS)
    road = road_axis.buffer(1*M1)  # § 4: vnitřní cesta 2,00 m
    r0, r1 = yspan(road)
    floor, soffit, lintel = 3.80, 3.45, 3.10
    z = lambda y: ground(xs, y)

    def highest(x, lo, hi):
        ys = [lo, hi, *range(2*math.ceil(lo/2), 2*math.ceil(hi/2), 2)]
        return max((ground(x, y), y) for y in ys)

    zb, yb = highest(xs, beam0, beam1)
    zr, yr = highest(xs, r0, r1)
    gap = (r0 - beam1)*UNIT_M
    assert gap > 0 and not beam.intersects(road)
    print(f"d1b řezu: trámy {soffit-zr:.4f} m u ({xs}; {yr:.3f}), "
          f"průvlak {lintel-zb:.4f} m u ({xs}; {yb:.3f}), odstup {gap:.4f} m")

    # Kóta stáje: stejný vzorek a konzervativní odečet stupně jako v b2.
    s0, s1 = E4B_STABLE_DOOR
    t0 = E4B_WALL_M / 2
    going = E4B_GUARD_RUN / (E4B_GUARD_STEPS - 1)

    def underside(s):
        i = min(E4B_GUARD_STEPS - 1, math.floor((s-E4B_GUARD_START)/going+1e-9))
        return E4B_GUARD_Z + i*E4B_RISE - E4B_STRINGER

    stable_clear, s, t = min((underside(s)-ground(*E4B_GUARD_XY(s, t)), s, t)
                             for s in np.linspace(s0, s1, 150)
                             for t in np.linspace(t0, t0+E4B_STAIR_W, 20))
    stable_z = ground(*E4B_GUARD_XY(s, t))
    print(f"d1b stáje: {stable_clear:.4f} m u {E4B_GUARD_XY(s,t)}, "
          f"podlaha {stable_z:.4f}, pod schodnicí {underside(s):.4f}")

    def fmt(v):
        return f"{v:.2f}".replace(".", ",").replace("-", "−")

    def text(key, x, y, label, size=4.2):
        EXTRA_TEXT.append(("d-" + key, x, y, label, size, INK))

    def view(y, h):
        return 2838 + y + 314, 1844 - h*M1

    def draw(key, pts, conv=view, **kw):
        L("d-" + key, [conv(*p) for p in pts], **kw)

    def box(key, a, b, low, high, **kw):
        draw(key, [(a, low), (b, low), (b, high), (a, high)], closed=True, **kw)

    def new(key, pts):
        e4_masonry("d-" + key, Polygon([view(*p) for p in pts]))

    def leader(key, anchor, x, y):
        L("d-" + key, [view(*anchor), (x-3, y), (x, y)], sw=.6)

    def dim(key, conv, pos, low, high, label, dx=3):
        x, y0 = conv(pos, low)
        _, y1 = conv(pos, high)
        L("d-"+key, [(x, y0), (x, y1)], sw=.7)
        for i, y in enumerate((y0, y1)):
            L(f"d-{key}-{i}", [(x-1.6, y+1.6), (x+1.6, y-1.6)], sw=.7)
        text(key+"-t", x+dx, (y0+y1)/2-2, label)

    L("d-ramec", rect(2740, 1700, 3100, 2090).exterior.coords, sw=1, closed=True)
    text("title", 2754, 1711, "D–D  |  Vjezd  •  etapa 4", 7)
    text("sub", 2754, 1723, "Sever vlevo, jih vpravo • x = 150 j. • výšky od nádvoří ±0", 4.4)

    z_toe = z(foot)
    founded = min(H_FOOT, z_toe-.2)
    draw("hradba", [(ci,H_FOOT),(co,H_FOOT),(co,founded),
                    *curtain_outer(co, foot, founded, z_toe, 5), (co,H_WALL),(ci,H_WALL)],
         closed=True, sw=1.5)
    L("d-kota-prikos", [view(co, TALUS_TOP), (2827, 1832), (2811, 1832)], sw=.6)
    text("kota-prikos-t", 2754, 1829,
         f"+2,50 horní hrana příkosu\n≈ {talus_angle(co, foot, z_toe):.0f}°", 3.8)
    draw("kota-pata", [(foot, -4.1), (ci, -4.1)], sw=.8)
    for k, y in enumerate((foot, ci)):
        draw(f"kota-pata-{k}", [(y, -4.28), (y, -3.92)], sw=.8)
    text("kota-pata-t", *view((foot+ci)/2-5, -4.32), fmt((ci-foot)*UNIT_M)+" m", 3.2)
    box("cimburi", co, co+.30*M1, H_WALL, H_WALL+1, sw=1, style="dashed")

    # § 4: pult klesá napříč řezem k západnímu dvoru. V D–D je vidět jen jeho průnik.
    front = (117.2, -231.5)
    direction = _unit(front, (E4_PIERS[0].bounds[0], -272))
    east = (-direction[1], direction[0])
    eave = _along(front, east, -(P2_OVER + .40*M1))
    def roof(y):
        return 6.80 + math.tan(math.pi/6)*UNIT_M*((xs-eave[0])*east[0] + (y-eave[1])*east[1])

    # Hlava štítu a kapnice: severní hrana je v líci zadní zdi, bez přesahu na ochoz.
    gable = roof(support)+.25
    new("podpora-stit", [(ci,-2),(support,-2),(support,gable),(ci,gable)])
    drip = support+.10*M1
    draw("rimsa", [(ci,gable),(drip,gable),(drip,gable+.10),(ci,gable+.20)],
         sw=1.2, closed=True, fill="#ffffff")
    draw("kapnice", [(drip-.23,gable),(drip-.23,gable-.075)], sw=.7)
    arrow = [(ci+.8,gable+.57),(drip+2,gable+.35),(drip+2,gable-.12)]
    draw("odtok", arrow, sw=1, color=WATER)
    draw("odtok-hrot", [(drip+1.3,gable+.05), arrow[-1], (drip+2.7,gable+.05)], sw=1, color=WATER)

    box("osamela-zed", lone, lining0, -2, soffit, sw=1.4)
    new("prizdivka", [(lining0,-2),(lining1,-2),(lining1,soffit),(lining0,soffit)])
    new("pilir", [(p0,-2),(p1,-2),(p1,lintel),(p0,lintel)])
    box("pruvlak", beam0, beam1, lintel, soffit, sw=1, fill="#ffffff")
    box("strop", support, -220, soffit, floor, sw=1, fill="#ffffff")
    draw("prkna", [(support,floor-.05),(-220,floor-.05)], sw=.5)
    draw("strecha", [(support,roof(support)),(-220,roof(-220)),
                     (-220,roof(-220)-.25),(support,roof(support)-.25)],
         sw=1.1, closed=True, fill="#ffffff")
    draw("vazny-tram", [(support,7.05),(-220,7.05)], sw=.65, style="dashed")

    def profile(key, lo, hi, **kw):
        ys = [lo, *range(2*math.ceil(lo/2), 2*math.ceil(hi/2), 2), hi]
        if ys[0] == ys[1]:
            del ys[0]
        draw(key, [(y,z(y)) for y in ys], **kw)

    for i, (lo, hi) in enumerate(((-314,foot),(support,p0),(p1,lone),(lining1,-220))):
        profile(f"teren-{i}", lo, hi, sw=1.25)
    profile("cesta", r0, r1, sw=2.2, color="#2b8a3e")
    dim("k-tramy", view, yr, zr, soffit, fmt(soffit-zr)+" m")
    # Kóta v místě jižní hrany průvlaku by překryla pilíř; vynes ji doleva.
    by = p0-5.0
    for i,h in enumerate((zb,lintel)):
        draw(f"k-pruvlak-vynes-{i}", [(by,h),(yb,h)], sw=.5, style="dashed")
    dim("k-pruvlak", view, by, zb, lintel, "A", dx=-5)

    text("sever", 2838, 1869, "SEVER")
    text("jih", 2921, 1869, "JIH")
    text("pole", 2959, 1834, "A: "+fmt(lintel-zb)+" m pod průvlakem.", 3.8)
    text("podpora-t", 2959, 1842, "Severní pole končí na podpoře u hradby.", 3.8)
    text("knihy", 2887, 1786, "knihy", 5)
    text("cesta-t", 2894, 1879, "Průvlak nad cestou není: vede "+fmt(gap)+" m severně od pásu cesty.")
    text("teren-t", 2894, 1887, "Zeleně: pás cesty 2,00 m (v řezu šikmo).")
    leader("odk-stit", (drip,gable+.12), 2955, 1756)
    text("stit-t", 2959, 1752, "Severní štít: římsa a kapnice do dvora\n(předpoklad; směr odtoku modře)")
    leader("odk-strecha", (-224,roof(-224)), 2955, 1774)
    text("strecha-t", 2959, 1771, "Pult 30° k západu, podélně v řezu\nPlášť 0,25 m (předpoklad)\nKoruna čela +6,80 m mimo řez")
    leader("odk-zed", (lining1,1.3), 2955, 1820)
    text("zed-t", 2959, 1817, "Osamělá zeď a přizdívka (šrafy)")
    for key, desc, y, target in (
        ("cimburi", "Cimbuří +8,00", 1756, (co+.30*M1, 8)),
        ("vazny", "Vazný trám do +7,05", 1764, (support, 7.05)),
        ("ochoz-vyska", "Ochoz +7,00", 1772, (ci, H_WALL)),
        ("podlaha", "Podlaha +3,80", 1780, (support, floor)),
        ("podhled", "Podhled +3,45", 1788, (support, soffit)),
        ("pruvlak", "Průvlak +3,10", 1796, (beam0, lintel)),
    ):
        text("vyska-" + key, 2754, y-2.6, desc)
        L("d-odk-vyska-" + key, [(2803, y), (2816, y), view(*target)], sw=.55,
          color="#64748b")
    text("ochoz-t", 2754, 1811, "Ochoz mezi štítem a cimbuřím:\n"+fmt((ci-co)*UNIT_M-.30)+" m v řezu\nCimbuří 0,30 m (předpoklad)")
    text("staje-title", 2754, 1902, "Detail stájí  |  podél ramene strážce", 6)
    text("staje-sub", 2754, 1912, "Samostatný řez, průchod u stájových dveří; jih vpravo.")
    def st(s,h):
        return 2838+(s-3.1)*M1, 1970-(h+7.5)*M1
    ss = [3.1, *[E4B_GUARD_START+i*going for i in range(E4B_GUARD_STEPS)
                 if 3.1 < E4B_GUARD_START+i*going < E4B_GUARD_HEAD], E4B_GUARD_HEAD, E4B_GUARD_UP]
    steps = [(ss[0],underside(ss[0]))]
    for a_,b_ in zip(ss,ss[1:]):
        steps += [(b_,underside(a_)),(b_,underside(b_))]
    # Skutečný nášlap je o jednu výšku nad konzervativní měrnou rovinou b2.
    draw("schodnice", [(s_,h+E4B_RISE) for s_,h in steps], conv=st, sw=1)
    draw("stupne", [(s_,h+E4B_RISE+E4B_STRINGER) for s_,h in steps], conv=st, sw=1)
    draw("merna-hrana", [(s-.14,underside(s)),(s+.42,underside(s))],
         conv=st, sw=.65, style="dashed")
    draw("staje-podlaha", [(s_,ground(*E4B_GUARD_XY(s_, t))) for s_ in np.linspace(ss[0],ss[-1],25)], conv=st, sw=1.1)
    dim("k-staje", st, s, stable_z, underside(s), fmt(stable_clear)+" m")
    a_, b_ = st(s0, -8.45), st(s1, -8.45)
    L("d-dvere-staje", [(a_[0],a_[1]-1.5),a_,b_,(b_[0],b_[1]-1.5)], sw=.7)
    text("dvere-staje-t", a_[0]-5, a_[1]+2, "dveře stájí", 3.5)
    text("staje-t", 2886, 1936, "V místě minima: podlaha "+fmt(stable_z)+" m,\n"
         "konzervativní odečet pod schodnicí "+fmt(underside(s))+" m.\n"
         "Schodnice 0,15 m; podesta a patro skladu −3,60 m (c2).")

    L("d-meritko", [(2754,2000),(2754+5*M1,2000)], sw=1.15)
    for k in (0, 5):
        x = 2754+k*M1
        L(f"d-meritko-{k}", [(x,1998),(x,2002)], sw=1)
    text("meritko-0-t", 2754, 2004, "0")
    text("meritko-5-t", 2754+5*M1, 2004, "5 m")
    text("legenda", 2754, 2021, "Prázdný obrys: starší zdivo • svislé šrafy: nové zdivo • čárkovaně: cimbuří a vazný trám mimo rovinu")


_e4d_finish = FINISH_PLAN


def FINISH_PLAN():
    _e4d_finish()
    _e4d_draw()
