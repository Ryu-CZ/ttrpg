"""Pracovní v4 (úkol 006), spuštění z draw.py s ETAPY=etapa4.py.
Nad přízemím v3 skládá nové půdorysy, řezy a pohledy.
Souřadnice jsou v jednotkách náčrtu, výšky v metrech od nádvoří.
"""
import os

exec(open(os.path.join(os.path.dirname(os.environ["ETAPY"]), "etapa3.py")).read())

PLAN_TITLE = "Svícov – půdorys v4: etapa 4 (1 jednotka náčrtu = 0,12 m)"

# Moduly kroků etapy 4: každý builder pracuje ve vlastním souboru (souběžná práce).
# E4_MODULES=jadro,predhradi,jadro_patro,predhradi_patro,rezy_c,rezy_d,t1,pohledy (výchozí všechny existující); pro samostatný běh např. E4_MODULES=jadro.
for _m in os.environ.get("E4_MODULES", "jadro,predhradi,jadro_patro,predhradi_patro,rezy_c,rezy_d,t1,pohledy").split(","):
    _p = os.path.join(os.path.dirname(os.environ["ETAPY"]), f"etapa4_{_m}.py")
    if _m and os.path.exists(_p):
        exec(open(_p).read())


def e4_masonry(name, geom):
    """Etapa 4: svislé šrafy místo křížových šraf etapy 3."""
    for j, part in enumerate(getattr(geom, "geoms", (geom,))):
        if part.geom_type != "Polygon" or part.area < 0.0001:
            continue
        for k, ring in enumerate((part.exterior, *part.interiors)):
            L(f"{name}-lic-{j}-{k}", ring.coords, sw=2.0, closed=True)
        interior = part.buffer(-0.3)
        x0, y0, x1, y1 = part.bounds
        for k in range(1, math.ceil((x1 - x0) / 1.8)):
            x = x0 + k * 1.8
            hit = interior.intersection(LineString([(x, y0), (x, y1)]))
            for n, seg in enumerate(getattr(hit, "geoms", (hit,))):
                if seg.geom_type == "LineString" and seg.length > 0.6:
                    L(f"{name}-srafa-{j}-{k}-{n}", seg.coords, sw=0.5)


# Vjezd: středy pilířů přímo na sever od skutečného líce osamělé zdi.
E4_LONE_A, E4_LONE_B = (117, -233), (175, -226)
E4_LONE_D = _unit(E4_LONE_A, E4_LONE_B)
E4_LONE_S = (-E4_LONE_D[1], E4_LONE_D[0])
E4_GATES = _c1.union(_c2)


def e4_clip(geom, *planes):
    mask = [(85, -330), (260, -330), (260, -148), (85, -148)]
    for p, n in planes:
        mask = clip_half(mask, p, n)
    return geom.intersection(Polygon(mask))


E4_PIER_CENTRES = []
E4_PIERS = []
for x in (121, 150):
    face_y = MAIN.intersection(LineString([(x, -240), (x, -220)])).bounds[1]
    y = face_y - 4.6 * M1
    E4_PIER_CENTRES.append((x, y))
    r = 0.3 * M1
    E4_PIERS.append(rect(x - r, y - r, x + r, y + r))

# Maska na straně skladu ukončí přizdívku u dvorní zdi; opačný konec dosedá k G2.
e4_lone = e4_clip(
    MAIN, (_along(E4_LONE_A, E4_LONE_S, -2.0), E4_LONE_S),
    (_along(E4_LONE_A, E4_LONE_S, 2.0), mul(E4_LONE_S, -1)))
E4_LINING = e4_clip(
    e4_lone.buffer(.4 * M1, join_style=2),
    (E4_LONE_A, E4_LONE_S), (_along(K3_NW, SN, WK), SN),
    ((177, -225), (-1, 0))).difference(MAIN).difference(E4_GATES)

# Pás u K05: odsazení skutečného líce, ukončené v prodloužené dvorní čáře
# skladu a u zdi G2 (maska je uvnitř koruny, nikoli u zesílené paty).
e4_nd = _unit((42, -313), (199, -290))
e4_ns = (-e4_nd[1], e4_nd[0])
e4_gd = _unit((177, -228), (199, -289))
E4_NORTH = e4_clip(
    MAIN.buffer(.5 * M1, join_style=2),
    ((42, -313), e4_ns), (_along((42, -313), e4_ns, 11), mul(e4_ns, -1)),
    (K3_NW, SN), ((199, -289), (e4_gd[1], -e4_gd[0])),
).difference(MAIN).difference(E4_GATES)

# Východ skladu: pás od severního štítu kuchyně po osamělou zeď.
# Vnitřní líc se láme: severní část sleduje jižní pokračování G2, jižní K12.
e4_store_d = _unit((177, -228), (178, -197))
e4_k12_d = _unit((183, -197), (139, -61))
e4_store_band = e4_clip(
    MAIN.buffer(.5 * M1, join_style=2),
    (E4_LONE_A, E4_LONE_S), (_NA, mul(NM, -1)), ((156, -210), (1, 0)),
)
E4_EAST = unary_union([
    e4_clip(e4_store_band, ((0, -197), (0, -1)), ((177, -228), (-e4_store_d[1], e4_store_d[0]))),
    e4_clip(e4_store_band, ((0, -197), (0, 1)), ((183, -197), (-e4_k12_d[1], e4_k12_d[0]))),
]).difference(MAIN).difference(KIT3_OUT).difference(E4_LINING).difference(E4_GATES)

E4_GROUND = [("e4-vjezd-pilir-dvur", E4_PIERS[0]), ("e4-vjezd-pilir-stred", E4_PIERS[1]),
             ("e4-sklad-prizdivka", E4_LINING), ("e4-vjezd-severni-podpora", E4_NORTH),
             ("e4-sklad-vychodni-podpora", E4_EAST)]
for e4_name, e4_geom in E4_GROUND:
    e4_masonry(e4_name, e4_geom)
FOOTPRINT = FOOTPRINT.union(unary_union([geom for _, geom in E4_GROUND]))


_e4_finish = FINISH_PLAN


def FINISH_PLAN():
    x, y = LEGEND_ANCHOR
    y += 51 + 12 * len(EXTRA_LEGEND)
    EXTRA_LEGEND.extend([None, None])
    _e4_finish()
    del EXTRA_LEGEND[-2:]

    e4_masonry("leg-e4-zdivo", rect(x, y, x + 22, y + 7))
    EXTRA_TEXT.append(("leg-e4-zdivo-t", x + 28, y - 1, "zdivo etapy 4", 7, INK))
    for k in (0, 7):
        L(f"leg-e4-hrazda-{k}", [(x, y + 12 + k), (x + 22, y + 12 + k)], sw=1.0)
    for k in range(3):
        L(f"leg-e4-vzpera-{k}", [(x + k * 7.5, y + 19), (x + k * 7.5 + 7, y + 12)], sw=1.0)
    EXTRA_TEXT.append(("leg-e4-hrazda-t", x + 28, y + 11, "hrázdění", 7, INK))
