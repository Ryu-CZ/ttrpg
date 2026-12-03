"""Rozmístění náhledů v4 (009, varianta A), v jednotkách po zvětšení 4×."""

_E4_LAYOUT = (
    ("01", "Etapa 0–1", (("t-ramec", -912, -4176),)),
    ("2", "Etapa 2", (("v-ramec", 208, -4176),)),
    ("3", "Etapa 3", (
        ("r-ramec", 1776, -4176), ("u-ramec", 1776, -3120),
        ("c-ramec", 1776, -1984), ("g-ramec", 1776, -688),
        ("s-ramec", 3340, -4176), ("k-ramec", 3340, -3020),
        ("j-ramec", 3340, -1244), ("q-ramec", 4904, -4176),
        ("w-ramec", 4904, -2560), ("x-ramec", 4904, -1144),
        ("y-ramec", 4904, 952),
    )),
    ("4", "Etapa 4", (
        ("e4-p2-ramec", -912, 3676), ("e4-c5-ramec", 224, 3676),
        ("e4-t1-frame", 1600, 3676), ("e4-pohled-dvur-ramec", 3896, 3676),
        ("e4c-ramec", -912, 5172), ("d-ramec", 783, 5172),
        ("e4-pohled-predhradi-ramec", 2279, 5172),
    )),
)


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
    for e in els:
        x0, y0, x1, y1 = _e4_bounds(e)
        for (l, t, r, b), dx, dy in regions:
            if l - scale <= x0 and t - scale <= y0 and x1 <= r + scale and y1 <= b + scale:
                e["x"] = round(e["x"] + dx, 2)
                e["y"] = round(e["y"] + dy, 2)
                break

    index = els[-1]["index"]
    px, py = next((x, y) for ident, x, y in _E4_LAYOUT[-1][2] if ident == "e4c-ramec")
    px, py, w, h = (v * scale for v in (px, py, 1639, 1270))
    fr = by_id["e4-c5-ramec"].copy()
    fr.update(id="e4c-ramec", x=px, y=py, width=w, height=h,
              points=[[0.0, 0.0], [w, 0.0], [w, h], [0.0, h], [0.0, 0.0]],
              index=index + "V")
    els.append(fr)
    for (key, title, frames), suffix in zip(_E4_LAYOUT, "WXYZ"):
        _, x, y = frames[0]
        els.append(text_el(f"e4-skupina-{key}-t", x * scale, (y - 96) * scale,
                           title, 40 * scale, index + suffix))
