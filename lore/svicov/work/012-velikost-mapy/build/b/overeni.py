from itertools import combinations
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from shapely import affinity
from shapely.geometry import box

OUT = Path(__file__).resolve().parent
RENDER = OUT.parents[3] / "maps/nastroje/render.py"
AFTER = OUT / "po.excalidraw"


def load(path):
    return json.loads(path.read_text())["elements"]


def bounds(e):
    x, y = e["x"], e["y"]
    if e.get("points"):
        xs, ys = zip(*e["points"])
        return x + min(xs), y + min(ys), x + max(xs), y + max(ys)
    return x, y, x + e["width"], y + e["height"]


before = {e["id"]: e for e in load(OUT.parent / "po.excalidraw")}
elements = load(AFTER)
after = {e["id"]: e for e in elements}
indexes = [e["index"] for e in elements]
assert len(after) == len(elements)
assert all(a < b for a, b in zip(indexes, indexes[1:]))
assert all(not i.endswith("0") for i in indexes)
print(f"{len(elements)} unikátních ID a přísně vzestupných indexů.")

hatch = {
    "leg-mladsi-s": ("leg-mladsi-l", -45, 16.8),
    "leg-etapa1-srafa-0-": ("leg-etapa1-lic-0-0", 0, 16.8),
    "leg-etapa3-srafa-45-": ("leg-etapa3-lic-0-0", -45, 16.8),
    "leg-etapa3-srafa-135-": ("leg-etapa3-lic-0-0", 45, 16.8),
    "leg-e4-zdivo-srafa-": ("leg-e4-zdivo-lic-0-0", 90, 14.4),
}
assert after.keys() - before.keys() == {"e4-rejstrik-ramec"}
assert "vrst--3-10-0" not in after
assert after["vrst--3-10-0-o2"] == before["vrst--3-10-0-o2"]
for ident, e in before.items():
    if ident not in after:
        assert ident == "vrst--3-10-0" or ident.startswith(tuple(hatch)), ident
    elif (not ident.startswith("e4-rejstrik-")
          and ident not in {"leg-titul", "e4-skupina-m-t", "e4-skupina-m-ramec"}):
        assert e == after[ident], ident
print("Všechny náhledy i ostatní nedotčené prvky včetně indexů přesně shodné s předchozí v4.")
assert "(půdorys ≙ 1 : 100; řezy a pohledy mají vlastní měřítka)" in after["leg-titul"]["text"]
assert after["e4-skupina-m-t"]["text"] == "Půdorys"
for prefix, (frame, angle, step) in hatch.items():
    l, t, r, b = bounds(after[frame])
    offsets = []
    a = math.radians(angle)
    for ident, e in after.items():
        if ident.startswith(prefix):
            x0, y0, x1, y1 = bounds(e)
            margin = e["strokeWidth"] / 2
            assert l + margin <= x0 <= x1 <= r - margin, ident
            assert t + margin <= y0 <= y1 <= b - margin, ident
            offsets.append(-math.sin(a) * e["x"] + math.cos(a) * e["y"])
    offsets.sort()
    assert len(offsets) >= 2
    assert all(abs(q - p - step) < .02 for p, q in zip(offsets, offsets[1:])), prefix
print("Rozteče šraf 16,8 / 14,4 j.; všechny čáry uvnitř obdélníků.")

l, t, r, b = bounds(after["e4-rejstrik-ramec"])
assert l - bounds(after["e4-skupina-2-ramec"])[2] >= 128
assert bounds(after["e4-skupina-3-ramec"])[0] - r >= 128
assert bounds(after["e4-skupina-m-ramec"])[1] - b >= 128
register = [e for e in elements if e["id"].startswith("e4-rejstrik-") and e["type"] == "text"]
seq = [bounds(e) for e in register[1:]]
assert len(seq) == 18 and all(e["fontSize"] == 40 for e in register)
assert all(l < x0 <= x1 < r and t < y0 <= y1 < b for x0, y0, x1, y1 in seq)
assert min(q[1] - p[3] for p, q in zip(seq, seq[1:])) >= 4
print(f"Rejstřík v samostatném rámu {l:g}, {t:g} až {r:g}, {b:g}; odstupy od skupin ≥128 j.")

texts = []
for e in elements:
    if e["type"] == "text":
        texts.append((e["id"], affinity.rotate(box(*bounds(e)), e.get("angle", 0), use_radians=True)))
changed_texts = {e["id"] for e in register} | {"leg-titul", "e4-skupina-m-t"}
for (i, a), (j, b) in combinations(texts, 2):
    if i in changed_texts or j in changed_texts:
        assert a.intersection(b).area < .01, (i, j)
print("Žádný nově přemístěný nebo upravený text nekoliduje s ostatním textem.")

cuts = {
    "legenda": (-985, 4550, 1200, 6050),
    "rejstrik": (2100, -4558, 3625, -3285),
    "horni-orez": (-1022, -1982, 3598, -1595),
    "nadpisy-01-2": (-1022, -4558, 2100, -4360),
    "nadpis-3": (3666, -4558, 5030, -4350),
    "nadpis-4": (3666, 2074, 5030, 2210),
    "nadpis-pudorys": (-1022, -1982, 1130, -1770),
}
with tempfile.TemporaryDirectory() as work:
    source = Path(work) / "render.svg"
    for dark in (False, True):
        suffix = "-dark" if dark else ""
        subprocess.run([sys.executable, RENDER, AFTER, source,
                        *(["--dark"] if dark else [])], check=True, env=os.environ | {"RS": "0.6"})
        subprocess.run(["rsvg-convert", source, "-o", OUT / f"po-nahled{suffix}.png"], check=True)
        for name, (l, t, r, b) in cuts.items():
            w, h = r - l, b - t
            cropped = re.sub(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"',
                             f'viewBox="{l} {t} {w} {h}" width="{w*1.2}" height="{h*1.2}"',
                             source.read_text(), count=1)
            subprocess.run(["rsvg-convert", "-o", OUT / "vyrezy" / f"{name}{suffix}.png"],
                           input=cropped.encode(), check=True)
print("14 výřezů RS=1.2; náhledy v obou režimech RS=0.6.")
