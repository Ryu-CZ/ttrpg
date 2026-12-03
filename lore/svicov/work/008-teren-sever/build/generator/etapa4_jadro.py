"""K1d: schodišťová věžička S1, schody z kuchyně a přesunuté vyústění."""

# 006-A13: střed je průsečík dvorních líců odsazených o vnější poloměr.
E4_S1_R = 1.25 * M1
E4_S1_IN = E4_S1_R - 0.4 * M1
E4_S1_C = _cross(_along(K3_NW, GN, -E4_S1_R), GD,
                _along(K3_NW, SN, -E4_S1_R), SU)
E4_S1_OUTLINE = circle(E4_S1_C, E4_S1_R, 180)

# Předpoklad: dvorní otvor šířky 0,9 m (jako dveře skladu z dvora).
e4_s1_out = (-1, 0)
e4_s1_tangent = (0, 1)
e4_s1_half_door = 0.45 * M1


def e4_s1_door_xy(s, w):
    return _along(_along(E4_S1_C, e4_s1_out, s), e4_s1_tangent, w)


E4_S1_ENTRY = Polygon([e4_s1_door_xy(s, w) for s, w in (
    (0, -e4_s1_half_door), (E4_S1_R + 1, -e4_s1_half_door),
    (E4_S1_R + 1, e4_s1_half_door), (0, e4_s1_half_door))])
E4_S1_WALL = E4_S1_OUTLINE.difference(circle(E4_S1_C, E4_S1_IN, 180)).difference(E4_S1_ENTRY)
e4_s1_jamb = math.sqrt(E4_S1_R**2 - e4_s1_half_door**2)
swing("e4-s1-dvere", e4_s1_door_xy(e4_s1_jamb, -e4_s1_half_door),
      e4_s1_tangent, e4_s1_out, 2 * e4_s1_half_door)
FOOTPRINT = FOOTPRINT.union(E4_S1_OUTLINE)

# Vřeteno a stupně jsou značkou, nikoli výkresem schodiště. Výstupy v patře patří do K3c.
e4_s1_post = 0.12 * M1
L("e4-s1-vreteno", circle(E4_S1_C, e4_s1_post).exterior.coords, sw=0.8, closed=True)
for k in range(10):
    angle = math.radians(-135 + k * 30)
    direction = (math.cos(angle), math.sin(angle))
    L(f"e4-s1-stupen-{k}", [_along(E4_S1_C, direction, r)
                           for r in (e4_s1_post, E4_S1_IN)], sw=0.8)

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

# Vyústění u jižního boku věžičky; staré vyústění leželo v jejím půdorysu.
EXTRA_LINES[:] = [line for line in EXTRA_LINES
                  if line[0] not in {"e3-odtok-osa", "e3-odtok-hrot", "e3-odtok-vyusteni"}]
EXTRA_TEXT[:] = [label for label in EXTRA_TEXT if label[0] != "e3-odtok-t"]
e4_s1_tangency = _along(E4_S1_C, GN, E4_S1_R)
E4_SVOD = _along(_along(e4_s1_tangency, GD, -1.1 * M1), GN, -0.22 * M1)
E4_SVOD_ZNACKA = circle(E4_SVOD, 0.12 * M1)
L("e4-svod-vyusteni", E4_SVOD_ZNACKA.exterior.coords, sw=1.5, color=WATER, closed=True)
L("e4-svod-odkaz", [(94, -167), (102, -167), _along(E4_SVOD, (-1, 0), 0.12 * M1)],
  sw=0.8, color=WATER)
EXTRA_TEXT.extend([
    ("e4-s1-t", 77, -197, "schodišťová věžička\nvchod (předpoklad)", 3.5, INK),
    ("e4-kuch-schody-t", 112, -138, "schody do jizby\n(předpoklad)", 3.5, INK),
    ("e4-svod-t", 84, -171, "svod", 3.5, WATER),
])

# Hák v etapa4.py načítá modul před definicí e4_masonry.
_e4_jadro_finish = FINISH_PLAN


def FINISH_PLAN():
    _e4_jadro_finish()
    e4_masonry("e4-s1", E4_S1_WALL)
