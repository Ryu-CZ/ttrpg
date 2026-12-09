"""Brief f: schody z kuchyně a vnitřní schodiště do knih."""

# JZ roh SK_IN: dvorní líc je odsazený o WK, severní líc K3 zůstává.
e4_sachta_roh = _cross(_along(K3_NW, SN, WK), SU, K3_NW, NU)
# Plných 1,80 m dává u dveří v K3 jen 0,235 m; zmenšení zachová vůli ≥ 0,25 m.
e4_sachta_strana = 1.78 * M1
e4_sachta_zed = 0.3 * M1


def e4_sachta_xy(s, t):
    return _along(_along(e4_sachta_roh, SU, s), NU, t)


E4_SACHTA_IN = Polygon([e4_sachta_xy(s, t) for s, t in (
    (0, 0), (e4_sachta_strana, 0), (e4_sachta_strana, e4_sachta_strana), (0, e4_sachta_strana))])
e4_sachta_vne = e4_sachta_strana + e4_sachta_zed
E4_SACHTA_OUT = Polygon([e4_sachta_xy(s, t) for s, t in (
    (0, 0), (e4_sachta_vne, 0), (e4_sachta_vne, e4_sachta_vne), (0, e4_sachta_vne))])
E4_SACHTA_ZED = E4_SACHTA_OUT.difference(unary_union([E4_SACHTA_IN, MAIN, KIT3_OUT, SK_WALL]))

# Průraz přes celou dvorní zeď; závěs na severním ostění, 0,25 m za vnějším lícem.
e4_sachta_prah = _along(e4_sachta_xy(e4_sachta_strana / 2, 0), SN, -WK)
e4_sachta_dvere = 0.8 * M1
e4_sachta_osteni = _along(_along(e4_sachta_prah, SU, e4_sachta_dvere / 2), SN, 0.25 * M1)
E4_SACHTA_ENTRY = Polygon([_along(_along(e4_sachta_prah, SU, s), SN, t) for s, t in (
    (-e4_sachta_dvere / 2, -1), (e4_sachta_dvere / 2, -1),
    (e4_sachta_dvere / 2, WK + 1), (-e4_sachta_dvere / 2, WK + 1))])
NEW_BODIES = [(name, geom.difference(E4_SACHTA_ENTRY) if name == "etapa3-sklad" else geom, style)
              for name, geom, style in NEW_BODIES]
swing("e4-sachta-dvere", e4_sachta_osteni, mul(SU, -1), mul(SN, -1), e4_sachta_dvere)
FOOTPRINT = FOOTPRINT.union(E4_SACHTA_OUT)

# Bilineární odečet terénu 008 před prahem (mimo severní dlaždici platí mřížka 007b).
E4_SACHTA_PRAH_Z = -0.2529

# Dvůr před prahem stoupá ven od fasády. Sběrný kamenný žlábek zachytí vodu
# před podestou. U dveří je štěrbinový kryt v rovině dlažby kvůli otevírání ven.
e4_zlab_a = _along(_along(e4_sachta_prah, SU, -0.65 * M1), SN, -0.43 * M1)
e4_zlab_b = _along(_along(e4_sachta_prah, SU, 2.5 * M1), SN, -0.85 * M1)
e4_zlab_dir = _unit(e4_zlab_a, e4_zlab_b)
e4_zlab_norm = (-e4_zlab_dir[1], e4_zlab_dir[0])
for e4_side in (-1, 1):
    L(f"e4-sachta-zlab-{e4_side}", [_along(p, e4_zlab_norm, e4_side * 0.1 * M1)
                                   for p in (e4_zlab_a, e4_zlab_b)], sw=0.8, color=WATER)
_chevron("e4-sachta-zlab-spad", e4_zlab_b, e4_zlab_dir, 2, WATER, 0.8)
EXTRA_TEXT.append(("e4-sachta-zlab-t", 81, -199, "žlábek\nod prahu", 3.2, WATER))

# Mřížka 008: obě povrchové větve klesají do téhož prostoru, ale samy
# neprojdou branami. Návrh: společná vpusť a mělký krytý žlábek pod dlažbou
# přes bránu u skladu, pak otevřeným stupňovaným skluzem vnitřní branou
# na předhradí. Vpusť a prvních 2,4 m žlábku drží odstup od zdi skladu.
e4_odtok_trasa = [(107, -213), (107, -226), (107, -233), (118, -239),
                  (146, -242), (175, -243), (183, -242), (200, -229),
                  (209, -225), (219, -222), (225, -218)]
e4_odtok_vpust = e4_odtok_trasa[0]
e4_odtok_vyusteni = e4_odtok_trasa[-1]
e4_svod_bod = _along(OUTLET, _fall, 3.0)
e4_svod_smer = _unit(e4_svod_bod, (104.5, -202))
e4_odtok_vetve = [(e4_zlab_b, e4_odtok_vpust),
                  (_along(e4_svod_bod, e4_svod_smer, 2.0), (104.5, -202), (106, -210), e4_odtok_vpust)]
for e4_i, e4_pts in enumerate(e4_odtok_vetve):
    L(f"e4-dvur-spad-{e4_i}", e4_pts, sw=0.8, color=WATER)
    e4_smer = _unit(*e4_pts[-2:])
    _chevron(f"e4-dvur-spad-hrot-{e4_i}", _along(e4_pts[-1], e4_smer, -2.5 - e4_i * 4),
             e4_smer, 1.8, WATER, 0.8)
L("e4-dvur-vpust", circle(e4_odtok_vpust, 1.3, 16).exterior.coords,
  sw=1.0, color=WATER, closed=True)
L("e4-dvur-kryty-odtok", e4_odtok_trasa[:-2], sw=1.3, style="dashed", color=WATER)
L("e4-dvur-skluz", e4_odtok_trasa[-3:], sw=1.3, color=WATER)
_chevron("e4-dvur-vyusteni", e4_odtok_vyusteni, _unit(*e4_odtok_trasa[-2:]), 2.5, WATER, 1.0)
L("e4-dvur-odtok-odkaz", [(114, -253.5), (118, -239)], sw=0.7, color=WATER)
EXTRA_TEXT.append(("e4-dvur-odtok-t", 93, -266, "krytý odtok (návrh)\nbranou u skladu\nk vnitřní bráně", 3.2, WATER))
for e4_i, (e4_a, e4_b) in enumerate((((227, -213), (230, -200)),
                                     ((237, -141), (238, -128)),
                                     ((227, -43), (224, -29)),
                                     ((207, 53), (203, 70)))):
    L(f"e4-predhradi-spad-{e4_i}", [e4_a, e4_b], sw=0.8, color=WATER)
    _chevron(f"e4-predhradi-spad-hrot-{e4_i}", e4_b, _unit(e4_a, e4_b), 2.2, WATER, 0.8)
# Vyústění se nehýbe; kratší popisek nechá průchod spádnici.
EXTRA_TEXT = [(id_, 72, -183, "svod obou\nstřech", fs, color) if id_ == "e3-odtok-t"
              else (id_, x, y, txt, fs, color) for id_, x, y, txt, fs, color in EXTRA_TEXT]

E4_SACHTA_STUPNE = math.ceil((3.8 - E4_SACHTA_PRAH_Z) / 0.20)
e4_sachta_stred = e4_sachta_xy(e4_sachta_strana / 2, e4_sachta_strana / 2)
e4_sachta_vreteno = circle(e4_sachta_stred, 0.12 * M1, 24)
e4_sachta_vystup = _unit(e4_sachta_stred, e4_sachta_xy(e4_sachta_strana, e4_sachta_strana / 2))
e4_sachta_konec = math.atan2(e4_sachta_vystup[1], e4_sachta_vystup[0])


def e4_sachta_smer(k):
    angle = e4_sachta_konec + (E4_SACHTA_STUPNE - k) * math.tau / 12
    return (math.cos(angle), math.sin(angle))


def e4_sachta_stupen(k):
    return [_along(e4_sachta_stred, e4_sachta_smer(k), r * M1) for r in (0.12, 0.85)]


# Dolní otáčka jako půdorysná značka: další paprsky by se překreslily.
L("e4-sachta-vreteno", e4_sachta_vreteno.exterior.coords, sw=0.8, closed=True)
for e4_k in range(1, 13):
    L(f"e4-sachta-stupen-{e4_k}", e4_sachta_stupen(e4_k), sw=0.8)
e4_d = e4_sachta_smer(6)
_chevron("e4-sachta-hrot", _along(e4_sachta_stred, e4_d, 0.56 * M1),
         (e4_d[1], -e4_d[0]), 1.4, INK, 1.0)
# Odkaz končí přímo na severní stěně šachty, nikoli u dveří skladu.
e4_sachta_odkaz = e4_sachta_xy(e4_sachta_vne, 1.1 * M1)
L("e4-sachta-odkaz", [e4_sachta_odkaz, (139, -193)], sw=0.7)
EXTRA_TEXT.append(("e4-sachta-t", 138, -202, "schody do knih\n(předpoklad)", 3.5, INK))

# Předpoklad: pata schodů v -0,2 m (rozmezí podlahy kuchyně v návrhu § 1).
# U požární zdi K3 končí horní stupeň; podesta dole nechá dveře do skladu po straně volné.
E4_KUCH_SIRKA = 0.9 * M1
E4_KUCH_PREVYSENI = 3.8 - (-0.2)
E4_KUCH_STUPNE = 20
E4_KUCH_NASLAP = (E4_KUCH_PREVYSENI / E4_KUCH_STUPNE) * M1 / math.tan(math.radians(60))
E4_KUCH_RAMENO = (E4_KUCH_STUPNE - 1) * E4_KUCH_NASLAP
e4_kuch_pata = E4_KUCH_RAMENO + E4_KUCH_SIRKA
e4_kuch_stred = (D1_W - D1_HW) * 0.65


def e4_kuch_xy(s, w):
    return _ng(WK + s, e4_kuch_stred + w)


e4_kuch_hw = E4_KUCH_SIRKA / 2
E4_KUCH_SCHODY = Polygon([e4_kuch_xy(s, w) for s, w in (
    (0, -e4_kuch_hw), (e4_kuch_pata, -e4_kuch_hw),
    (e4_kuch_pata, e4_kuch_hw), (0, e4_kuch_hw))])
for w in (-e4_kuch_hw, e4_kuch_hw):
    L(f"e4-kuch-schody-bok-{w > 0}", [e4_kuch_xy(s, w) for s in (0, e4_kuch_pata)], sw=1.0)
for k in range(1, E4_KUCH_STUPNE):
    L(f"e4-kuch-schody-stupen-{k}", [e4_kuch_xy(k * E4_KUCH_NASLAP, w)
                                   for w in (-e4_kuch_hw, e4_kuch_hw)], sw=0.6)
e4_kuch_tip = e4_kuch_xy(E4_KUCH_NASLAP, 0)
e4_kuch_up = mul(NM, -1)
L("e4-kuch-schody-smer", [e4_kuch_xy(e4_kuch_pata, 0), e4_kuch_tip], sw=1.3)
_chevron("e4-kuch-schody-hrot", e4_kuch_tip, e4_kuch_up, 1.5, INK, 1.0)

EXTRA_TEXT.append(("e4-kuch-schody-t", 112, -138, "schody do ubytování\n(předpoklad)", 3.5, INK))

# Hák v etapa4.py načítá modul před definicí e4_masonry.
_e4_jadro_finish = FINISH_PLAN


def FINISH_PLAN():
    _e4_jadro_finish()
    e4_masonry("e4-sachta", E4_SACHTA_ZED)
