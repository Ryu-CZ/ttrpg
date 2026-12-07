"""Rozmístění v4 (010a–b, 012), v jednotkách po zvětšení 4×."""

_E4_LAYOUT = (
    ("01", "Etapa 0–1", (("t-ramec", -912, -4408),)),
    ("2", "Etapa 2", (("v-ramec", 440, -4408),)),
    ("3", "Etapa 3", (
        ("r-ramec", 2236, -4408), ("u-ramec", 2236, -3352),
        ("c-ramec", 2236, -2216), ("g-ramec", 2236, -920),
        ("s-ramec", 3856, -4408), ("k-ramec", 3856, -3252),
        ("j-ramec", 3856, -1476), ("q-ramec", 5476, -4408),
        ("w-ramec", 5476, -2792), ("x-ramec", 5476, -1320),
        ("y-ramec", 5476, 776),
    )),
    ("4", "Etapa 4", (
        ("e4-p2-ramec", -912, 3812), ("e4-c5-ramec", 80, 3812),
        ("e4-t1-frame", 1456, 3812), ("e4-pohled-dvur-ramec", 3752, 3812),
        ("e4c-ramec", -912, 5364), ("d-ramec", 880, 5364),
        ("e4-pohled-predhradi-ramec", 2219, 5364),
    )),
)

_E4_FRAME_SIZE = {
    "c-ramec": (1508, 2296), "k-ramec": (1508, 2696),
    "e4-p2-ramec": (936, 1324), "e4-pohled-dvur-ramec": (1785, 840),
    "e4c-ramec": (1736, 1063), "d-ramec": (1283, 1361),
    "e4-pohled-predhradi-ramec": (1420, 804),
}
_E4_MERGED = {"g-ramec", "j-ramec"}
_E4_TITLES = {
    "t-titul": "0.1 Věž: řez a vstupní podlaží",
    "v-titul": "2.1 Knihovna: sál v patře a pohled F zvenčí",
    "r-titul": "3.1 Knihovna: příčný řez A–A",
    "u-titul": "3.2 Knihovna: řez za severním štítem",
    "c-titul": "3.3 Knihovna: pohled G z nádvoří",
    "s-titul": "3.4 Věžička a severní konec patra: pohled H od hradby (náčrt)",
    "k-titul": "3.5 Věžička: z ochozu do knihovny",
    "q-titul": "3.6 SZ křídlo: příčný řez B–B",
    "w-titul": "3.7 SZ křídlo: pohled J z nádvoří",
    "x-titul": "3.8 Rychta: příčný řez",
    "y-titul": "3.9 Rychta: pohled K z nádvoří",
    "e4-p2-t-title": "4.1 2. patro +3,8 nad jádrem (výřez, sever nahoře)",
    "e4-c5-nadpis": "4.2 Kuchyně: příčný řez C–C",
    "e4-t1-plan-title": "4.3 T1: půdorys +7,0 m a řez E–E′",
    "e4-pohled-dvur-nadpis": "4.4 Východní křídlo: pohled L z nádvoří",
    "e4c-a-titul": "4.5 Předhradí: přízemí a patra",
    "d-title": "4.6 Vjezd: řez D–D",
    "e4-pohled-predhradi-nadpis": "4.7 Brána a čítárna: pohled M z předhradí (od západu)",
}
_E4_DETAIL_TITLES = {
    "g-titul": "Detail: jižní štít, svislý řez",
    "k-a-titul": "a) řez osou nového otvoru: vlevo ochoz, vpravo vřeteno",
    "k-b-titul": "b) půdorys v podlaze nadstavby",
    "k-c-titul": "c) rozvinutý řez po výstupní čáře: z ochozu po podlahu nadstavby",
    "j-titul": "d) Řez schodištěm věžičky",
    "d-staje-title": None,
    "d-staje-sub": None,
    "e4-t1-sec-title": "Řez E–E′ (jihozápad–severovýchod)",
    "e4c-b-titul": "b) Patra",
}
_E4_TEXT = {
    "d-k-pruvlak-t": "h",
    "d-pole": "h: 4,02 m pod průvlakem.",
    "e2-vez-t": "schodišťová věžička\nviz pohled J, 3.7",
    "s-t-zlab": "žlab pod lávkou +8,29 → +8,09,\nchrlič do dvora, viz řez 3.2",
    "c-t-jih": "jižní štít spodní lodi\ndo +14,6 před ustoupeným\npatrem (viz detail níže)",
    "s-rez-vezicka-t": "Dolní trasu ukazuje řez schodištěm věžičky, 3.5 d).",
    "e4-c5-legenda-predpoklad": "Pracovní profil: zadní zeď nad vyzdívkou; hloubka založení převzata z řezu B–B, 3.6.",
    "e4-pohled-dvur-roof-t": "řez C–C, 4.2: +11,28 u zadní zdi",
    "e4c-b-pozarni": "požární zeď až pod\nstřechu, bez dveří\nčítárna – sklad",
}
_E4_TEXT_X = {
    "e4c-a-schody-c": -700, "e4c-b-cesta-t": -236, "e4c-b-previs2": -232,
    "e4c-b-strazce": -240, "e4c-b-okna": 234, "e4c-b-pozarni": 28,
}
_E4_TEXT_Y = {
    "e4c-b-titul": 5436, "e4c-a-sub": 5460, "e4c-b-sub": 5460,
    "e4c-b-pozarni": 5868,
}


def _e4_text(e, title, size):
    text = text_el(e["id"], e["x"], e["y"], e["text"] if title is None else title,
                   size, e["index"])
    for attr in ("text", "originalText", "width", "height", "fontSize"):
        e[attr] = text[attr]


def _e4_bounds(e):
    x, y = e["x"], e["y"]
    if e.get("points"):
        xs, ys = zip(*e["points"])
        return x + min(xs), y + min(ys), x + max(xs), y + max(ys)
    return x, y, x + e["width"], y + e["height"]


_E4_L1 = {
    "e4-p2-ramec": (3776, 2224), "e4-c5-ramec": (4768, 2224),
    "e4-t1-frame": (6144, 2224), "e4-pohled-dvur-ramec": (3776, 3776),
    "e4c-ramec": (5617, 3776), "d-ramec": (3776, 4951),
    "e4-pohled-predhradi-ramec": (5115, 4951),
}


def _e4_inside(outer, inner):
    l, t, r, b = outer
    x0, y0, x1, y1 = inner
    return l <= x0 <= x1 <= r and t <= y0 <= y1 <= b


def _e4_clip_segment(a, b, box):
    # Interval parametru segmentu uvnitř obou souřadnicových pásem.
    start, end = 0, 1
    for p, q, lo, hi in zip(a, b, box[:2], box[2:]):
        if p == q:
            if not lo <= p <= hi:
                return None
        else:
            u, v = sorted(((lo - p) / (q - p), (hi - p) / (q - p)))
            start, end = max(start, u), min(end, v)
    if start < end:
        return tuple(tuple(round(p + s * (q - p), 2) for p, q in zip(a, b))
                     for s in (start, end))


def _e4_clip_line(e, window):
    assert e["type"] == "line" and e["id"].startswith(("vrst-", "e-reka-1")), e["id"]
    points = [(round(e["x"] + x, 2), round(e["y"] + y, 2)) for x, y in e["points"]]
    parts = []
    current = None
    for a, b in zip(points, points[1:]):
        if a == b:
            continue
        clipped = _e4_clip_segment(a, b, window)
        if clipped is None or clipped[0] == clipped[1]:
            current = None
            continue
        start, end = clipped
        if current is None or current[-1] != start:
            current = [start]
            parts.append(current)
        current.append(end)
        if end != b:
            current = None
    for i, part in enumerate(parts):
        x, y = part[0]
        xs, ys = zip(*part)
        yield dict(e, id=e["id"] if not i else f'{e["id"]}-o{i + 1}',
                   index=e["index"] if not i else f'{e["index"]}V{i}',
                   x=x, y=y, width=round(max(xs) - min(xs), 2),
                   height=round(max(ys) - min(ys), 2),
                   points=[[round(px - x, 2), round(py - y, 2)] for px, py in part])


def _e4_move(e, dx, dy):
    e["x"] = round(e["x"] + dx, 2)
    e["y"] = round(e["y"] + dy, 2)


def _e4_skip_legend_hatch(ident):
    # Vynech každou druhou už oříznutou čáru; obdélník vzorku zůstává stejný.
    if ident.startswith("leg-mladsi-s"):
        return int(ident.removeprefix("leg-mladsi-s")) % 2 == 0
    if ident.startswith("leg-etapa1-srafa-"):
        return int(ident.rsplit("-", 1)[1]) % 2 == 1
    if ident.startswith("leg-etapa3-srafa-"):
        return int(ident.rsplit("-", 1)[1]) % 2 == 0
    if ident.startswith("leg-e4-zdivo-srafa-"):
        return int(ident.rsplit("-", 2)[1]) % 2 == 1
    return False


def _e4_l1(els, by_id, scale):
    window = tuple(v * scale for v in (-912, -1832, 3488, 4528))
    old_map = tuple(v * scale for v in (-992, -1912, 1800, 3604))
    frames = []
    for key, _, members in _E4_LAYOUT:
        for ident, _, _ in members:
            if ident in _E4_MERGED:
                continue
            l, t, r, b = _e4_bounds(by_id[ident])
            if key == "4":
                x, y = _E4_L1[ident]
                dx, dy = x * scale - l, y * scale - t
            else:
                dx, dy = (1540 * scale if key == "3" else 0), 0
            pad = 8 * scale
            frames.append(((l - pad, t - pad, r + pad, b + pad), dx, dy))

    bar_x = by_id["m-meritko"]["x"]
    ticks = {n: by_id[f"m-meritko-{n}"]["x"] for n in (0, 5, 10)}
    result, map_boxes = [], []
    for e in els:
        ident = e["id"]
        if ident.startswith("e4-rejstrik"):
            result.append(e)
            continue
        l, t, r, b = _e4_bounds(e)
        center = ((l + r) / 2, (t + b) / 2) * 2
        views = [(dx, dy) for box, dx, dy in frames if _e4_inside(box, center)]
        assert len(views) <= 1, (ident, views)
        if views:
            assert not ident.startswith(("leg", "m-meritko")), ident
            _e4_move(e, *views[0])
            result.append(e)
            continue
        if ident.startswith(("leg", "m-meritko")):
            if _e4_skip_legend_hatch(ident):
                continue
            if ident == "leg-titul":
                _e4_text(e, "Svícov – půdorys v4: etapa 4 (půdorys ≙ 1 : 100; řezy a pohledy mají vlastní měřítka)",
                         e["fontSize"])
            if ident.startswith("m-meritko"):
                if e["type"] == "text":
                    tick = ticks[int(ident.removeprefix("m-meritko-t"))]
                    e["x"] = bar_x + 2 * (tick - bar_x) - e["width"] / 2
                else:
                    e["x"] = bar_x + 2 * (e["x"] - bar_x)
                    e["width"] *= 2
                    e["points"] = [[2 * x, y] for x, y in e["points"]]
            _e4_move(e, -112 * scale, 2492 * scale)
        else:
            assert _e4_inside(old_map, center), (ident, center)
            for k in ("x", "y", "width", "height"):
                e[k] = round(2 * e[k], 2)
            _e4_move(e, 848 * scale, 1608 * scale)
            if e.get("points"):
                e["points"] = [[round(2 * x, 2), round(2 * y, 2)] for x, y in e["points"]]
            if e["type"] == "text":
                w, h = e["width"], e["height"]
                tower = ident == "MzTsiKBz0AsC11sm4P0VU"
                _e4_text(e, None, 128 * scale if tower else 2 * e["fontSize"])
                if tower:
                    _e4_move(e, (w - e["width"]) / 2, (h - e["height"]) / 2)
            if not _e4_inside(window, _e4_bounds(e)):
                cropped = [part for part in _e4_clip_line(e, window)
                           if part["id"] != "vrst--3-10-0"]
                result.extend(cropped)
                map_boxes.extend(_e4_bounds(part) for part in cropped)
                continue
        result.append(e)
        # Nula je vystředěná na levém dílku a zasahuje jen do vnitřního odsazení rámu.
        if ident != "m-meritko-t0":
            map_boxes.append(_e4_bounds(e))
    return result, map_boxes


def POST_LAYOUT(els):
    by_id = {e["id"]: e for e in els}
    scale = SC / 4
    regions = []
    for _, _, frames in _E4_LAYOUT:
        for ident, tx, ty in frames:
            if ident == "e4c-ramec":
                box = tuple(v * scale for v in (1888, 6832, 3527, 8102))
            else:
                box = _e4_bounds(by_id[ident])
            regions.append((box, tx * scale - box[0], ty * scale - box[1]))

    # Každý prvek posuzuj jednou v původních zdrojových oblastech.
    for e in els:
        x0, y0, x1, y1 = _e4_bounds(e)
        for (l, t, r, b), dx, dy in regions:
            if l - scale <= x0 and t - scale <= y0 and x1 <= r + scale and y1 <= b + scale:
                e["x"] = round(e["x"] + dx, 2)
                e["y"] = round(e["y"] + dy, 2)
                break

    index = els[-1]["index"]
    els[:] = [e for e in els if e["id"] not in _E4_MERGED]
    px, py = next((x, y) for ident, x, y in _E4_LAYOUT[-1][2] if ident == "e4c-ramec")
    fr = by_id["e4-c5-ramec"].copy()
    fr.update(id="e4c-ramec", x=px * scale, y=py * scale, index=index + "V")
    by_id[fr["id"]] = fr
    els.append(fr)
    for ident, (w, h) in _E4_FRAME_SIZE.items():
        w, h = w * scale, h * scale
        by_id[ident].update(width=w, height=h,
                           points=[[0.0, 0.0], [w, 0.0], [w, h], [0.0, h], [0.0, 0.0]])

    for titles, size in ((_E4_TITLES, 24), (_E4_DETAIL_TITLES, 14.4)):
        for ident, title in titles.items():
            e = by_id[ident]
            _e4_text(e, title, size * scale)
            e["fontFamily"] = 5

    for ident, title in _E4_TEXT.items():
        e = by_id[ident]
        _e4_text(e, title, e["fontSize"])
    l, t, r, b = _e4_bounds(by_id["e4c-ramec"])
    for e in by_id.values():
        if e["type"] == "text" and e["fontSize"] < 12.8 * scale:
            x0, y0, x1, y1 = _e4_bounds(e)
            if l <= x0 and t <= y0 and x1 <= r and y1 <= b:
                _e4_text(e, None, 12.8 * scale)
    for attr, positions in (("x", _E4_TEXT_X), ("y", _E4_TEXT_Y)):
        for ident, pos in positions.items():
            by_id[ident][attr] = pos * scale

    # Uvolni osu jižního konce D–D; sklad zůstává na místě.
    by_id["e3-vetrani-t"]["x"] -= 8 * scale
    by_id["e3-vetrani-t"]["y"] += 18 * scale
    by_id["e3-sklad-t"]["y"] += 23 * scale  # Místo pro D pod hrotem, mimo šrafu.

    annotations = []
    _e4_annotations(annotations, scale, index)
    els[:], map_boxes = _e4_l1(els + annotations, by_id, scale)
    # Anotace se počítají před rámy, ale kreslí se nad nimi (až po jejich indexech).
    annotations = els[-len(annotations):]
    del els[-len(annotations):]

    groups = [(key, title, [_e4_bounds(by_id[ident]) for ident, _, _ in frames
                            if ident not in _E4_MERGED])
              for key, title, frames in _E4_LAYOUT]
    groups.append(("m", "Půdorys", map_boxes))
    group_frames = []
    pad = 80 * scale
    for (key, title, boxes), suffix, frame_suffix in zip(groups, ("W", "X", "Y", "Z", "ZV"), "WXYZa"):
        ls, ts, rs, bs = zip(*boxes)
        l, t, r, b = min(ls) - pad, min(ts) - pad, max(rs) + pad, max(bs) + pad
        head = text_el(f"e4-skupina-{key}-t", l + 48 * scale, t, title, 64 * scale, index + suffix)
        head["y"] -= head["height"] / 2
        els.append(head)
        gap_l = head["x"] - 16 * scale
        gap_r = head["x"] + head["width"] + 16 * scale
        group_frames.append(line_el(f"e4-skupina-{key}-ramec",
                                    [(gap_r, t), (r, t), (r, b), (l, b), (l, t), (gap_l, t)],
                                    index + "Z" + frame_suffix, None, color="#868e96", sw=2))
    els.extend(group_frames)
    els.extend(annotations)


_E4_MARKS = (
    # ID, stopa řezu (nebo None), šipka, hrot, poloha písmene, odkaz.
    ("e4-rez-C-z", ((150, -544), (186, -544)), ((150, -544), (150, -572)),
     ((160, -566), (150, -584), (140, -566)), (108, -598), "C/4.2"),
    ("e4-rez-C-v", ((876, -544), (840, -544)), ((876, -544), (876, -572)),
     ((886, -566), (876, -584), (866, -566)), (892, -598), "C/4.2"),
    ("e4-rez-D-s", ((600, -1300), (600, -1264)), ((600, -1300), (628, -1300)),
     ((622, -1290), (640, -1300), (622, -1310)), (568, -1344), "D/4.6"),
    ("e4-rez-D-j", ((600, -880), (600, -916)), ((600, -880), (628, -880)),
     ((622, -870), (640, -880), (622, -890)), (627, -871), "D/4.6"),
    ("e4-pohled-F", None, ((-436, -860), (-394, -838)),
     ((-401, -830), (-380, -830), (-391, -847)), (-466, -894), "F/2.1"),
    ("e4-pohled-H", None, ((-306, -1090), (-264, -1068)),
     ((-271, -1060), (-250, -1060), (-261, -1077)), (-336, -1124), "H/3.4"),
    ("e4-pohled-G", None, ((210, -760), (168, -782)),
     ((175, -790), (154, -790), (165, -773)), (180, -754), "G/3.3"),
    ("e4-pohled-J", None, ((447, -1017), (414, -1052)),
     ((423, -1058), (403, -1064), (408, -1044)), (455, -1021), "J/3.7"),
    ("e4-pohled-K", None, ((227, -393), (205, -350)),
     ((197, -357), (198, -336), (215, -347)), (235, -427), "K/3.9"),
    ("e4-pohled-L", None, ((269, -470), (315, -455)),
     ((310, -446), (330, -450), (316, -465)), (235, -506), "L/4.4"),
    ("e4-pohled-M", None, ((880, -70), (926, -59)),
     ((922, -50), (942, -55), (927, -69)), (872, -110), "M/4.7"),
)
_E4_AB_NUMBERS = (
    ("e3-rez-A-z-cislo", -410, -729, "/3.1"),
    ("e3-rez-A-d-cislo", 16, -445, "/3.1"),
    ("e3-rez-B-z-cislo", 8, -1229, "/3.6"),
    ("e3-rez-B-d-cislo", 312, -961, "/3.6"),
)
_E4_SCALES = (
    ("k-a-meritko", 3904, -2480, 100),
    ("k-b-meritko", 5150, -2490, 87),
    ("k-c-meritko", 4900, -1760, 150),
)
_E4_REGISTER = (
    "0.1 Věž: řez a vstupní podlaží",
    "2.1 Knihovna: sál v patře a pohled F zvenčí · v půdorysu F",
    "3.1 Knihovna: příčný řez A–A · v půdorysu A–A",
    "3.2 Knihovna: řez za severním štítem",
    "3.3 Knihovna: pohled G z nádvoří · v půdorysu G",
    "3.4 Věžička a severní konec patra: pohled H · v půdorysu H",
    "3.5 Věžička: z ochozu do knihovny",
    "3.6 SZ křídlo: příčný řez B–B · v půdorysu B–B",
    "3.7 SZ křídlo: pohled J z nádvoří · v půdorysu J",
    "3.8 Rychta: příčný řez",
    "3.9 Rychta: pohled K z nádvoří · v půdorysu K",
    "4.1 2. patro +3,8 nad jádrem (výřez)",
    "4.2 Kuchyně: příčný řez C–C · v půdorysu C–C",
    "4.3 T1: půdorys +7,0 m a řez E–E′",
    "4.4 Východní křídlo: pohled L z nádvoří · v půdorysu L",
    "4.5 Předhradí: přízemí a patra",
    "4.6 Vjezd: řez D–D · v půdorysu D–D",
    "4.7 Brána a čítárna: pohled M z předhradí · v půdorysu M",
)


# Korekce textu podle výřezů rsvg; stopy a směry šipek se nemění.
_E4_MARK_TEXT_OFFSETS = {
    "e4-rez-C-z": (0, -16),
    "e4-rez-C-v": (-13, -8),
    "e4-rez-D-s": (-2, 10),
    "e4-pohled-F": (-10, 0),
    "e4-pohled-H": (12, 0),
    "e4-pohled-J": (0, -12),
    "e4-pohled-M": (14, 7),
}


def _e4_annotations(els, scale, index):
    start = len(els)

    def key():
        return index + f"Zb{len(els) - start + 1:03d}V"

    def label(ident, x, y, value, size):
        els.append(text_el(ident, x * scale, y * scale, value, size * scale, key()))

    def line(ident, pts, sw, tip=False):
        els.append(line_el(ident, [(x * scale, y * scale) for x, y in pts],
                           key(), None, sw=sw * scale, closed=tip,
                           fill="#1e1e1e" if tip else None, solid=tip))

    label("e4c-a-cast", -888, 5436, "a) Přízemí", 14.4)
    for ident, cut, arrow, tip, (x, y), ref in _E4_MARKS:
        if cut:
            line(ident + "-cara", cut, 4)
        line(ident + "-sipka", arrow, 1.5)
        line(ident + "-hrot", tip, 1, tip=True)
        dx, dy = _E4_MARK_TEXT_OFFSETS.get(ident, (0, 0))
        x, y = x + dx, y + dy
        label(ident + "-t", x, y, ref[0], 24)
        label(ident + "-cislo", x + (22 if ref[0] in "HM" else 20), y + 8, ref[1:], 14.4)
    for ident, x, y, ref in _E4_AB_NUMBERS:
        label(ident, x, y, ref, 14.4)
    for ident, x, y, length in _E4_SCALES:
        end = x + length
        line(ident, ((x, y), (end, y)), 2)
        for suffix, tick in (("-l", x), ("-p", end)):
            line(ident + suffix, ((tick, y - 5), (tick, y + 5)), 1)
        label(ident + "-t", end + 12, y - 10, "1 m", 14)
    l, t, r = (v * scale for v in (2160, -4488, 3560))
    x = 2208
    label("e4-rejstrik-t", x, -4513, "Rejstřík náhledů", 40)
    head = els[-1]
    y = -4424
    for i, row in enumerate(_E4_REGISTER, 1):
        if i > 1 and row[0] != _E4_REGISTER[i - 2][0]:
            y += 24
        label(f"e4-rejstrik-{i:02d}", x, y, row, 40)
        y += 54
    b = (y + 22) * scale
    gap_l = head["x"] - 16 * scale
    gap_r = head["x"] + head["width"] + 16 * scale
    els.append(line_el("e4-rejstrik-ramec",
                       [(gap_r, t), (r, t), (r, b), (l, b), (l, t), (gap_l, t)],
                       key(), None, color="#868e96", sw=2))
