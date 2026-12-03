"""Rozmístění náhledů v4 (010a), v jednotkách po zvětšení 4×."""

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
        ("e4c-ramec", -912, 5364), ("d-ramec", 783, 5364),
        ("e4-pohled-predhradi-ramec", 2122, 5364),
    )),
)

_E4_FRAME_SIZE = {
    "c-ramec": (1508, 2296), "k-ramec": (1508, 2696),
    "e4-p2-ramec": (936, 1324), "e4-pohled-dvur-ramec": (1785, 840),
    "e4c-ramec": (1639, 1063), "d-ramec": (1283, 1361),
    "e4-pohled-predhradi-ramec": (1420, 804),
}
_E4_MERGED = {"g-ramec", "j-ramec"}
_E4_TITLES = {
    "t-titul": "0.1 Věž: řez a vstupní podlaží",
    "v-titul": "2.1 Knihovna: sál v patře a pohled zvenčí",
    "r-titul": "3.1 Knihovna: příčný řez A–A",
    "u-titul": "3.2 Knihovna: řez za severním štítem",
    "c-titul": "3.3 Knihovna: pohled z nádvoří",
    "s-titul": "3.4 Věžička a severní konec patra: podélný náčrt",
    "k-titul": "3.5 Věžička: z ochozu do knihovny",
    "q-titul": "3.6 SZ křídlo: příčný řez B–B",
    "w-titul": "3.7 SZ křídlo: pohled z nádvoří",
    "x-titul": "3.8 Rychta: příčný řez",
    "y-titul": "3.9 Rychta: pohled z nádvoří",
    "e4-p2-t-title": "4.1 2. patro +3,8 nad jádrem (výřez, sever nahoře)",
    "e4-c5-nadpis": "4.2 Kuchyně: příčný řez C–C",
    "e4-t1-plan-title": "4.3 T1: půdorys +7,0 m",
    "e4-pohled-dvur-nadpis": "4.4 Východní křídlo: pohled z nádvoří",
    "e4c-a-titul": "4.5 Přízemí předhradí",
    "d-title": "4.6 Vjezd: řez D–D",
    "e4-pohled-predhradi-nadpis": "4.7 Brána a čítárna: pohled z předhradí (od západu)",
}
_E4_DETAIL_TITLES = {
    "g-titul": "Detail: jižní štít, svislý řez",
    "j-titul": "D. Řez schodištěm věžičky",
    "d-staje-title": None,
}


def _e4_bounds(e):
    x, y = e["x"], e["y"]
    if e.get("points"):
        xs, ys = zip(*e["points"])
        return x + min(xs), y + min(ys), x + max(xs), y + max(ys)
    return x, y, x + e["width"], y + e["height"]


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
    map_boxes = []
    for e in els:
        x0, y0, x1, y1 = _e4_bounds(e)
        for (l, t, r, b), dx, dy in regions:
            if l - scale <= x0 and t - scale <= y0 and x1 <= r + scale and y1 <= b + scale:
                e["x"] = round(e["x"] + dx, 2)
                e["y"] = round(e["y"] + dy, 2)
                break
        else:
            map_boxes.append((x0, y0, x1, y1))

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
            text = text_el(ident, e["x"], e["y"], e["text"] if title is None else title,
                           size * scale, e["index"])
            for attr in ("text", "originalText", "width", "height", "fontSize", "fontFamily"):
                e[attr] = text[attr]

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
