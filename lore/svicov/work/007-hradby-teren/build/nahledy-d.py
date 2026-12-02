"""Výřezy 007d z plného SVG: souřadnice na čtyřnásobném plátně."""
import json
import re
import subprocess
import sys
from pathlib import Path

src, tmp, out = map(Path, sys.argv[1:])
svg = tmp.with_suffix(".svg").read_text()
elements = {e["id"]: e for e in json.loads(src.read_text())["elements"]}
v = src.name.split("-")[2]
note = elements["leg-teren-007"]
crops = {
    "K05-K06": (-370, -1430, 1220, 530),
    "K07-K08": (-700, -780, 480, 470),
    "G1": (515, -1110, 685, 420),
    "vez-pudorys": (-250, -360, 750, 690),
    "zahrada": (490, -830, 420, 660),
    "poznamka": (note["x"] - 16, note["y"] - 16, note["width"] + 32, note["height"] + 32),
}
if v in ("v2", "v3"):
    crops.update({
        "vez-rez": (1640, -1888, 1064, 1630),
        "knihovna-pohled": (2380, 490, 1010, 915),
    })
if v == "v3":
    for name, key in (("AA", "r"), ("BB", "q"), ("xx", "x"), ("pod-lavkou", "u")):
        frame = elements[f"{key}-ramec"]
        crops[name] = tuple(frame[k] for k in ("x", "y", "width", "height"))
for name, (x, y, w, h) in crops.items():
    header = f'viewBox="{x} {y} {w} {h}" width="{w}" height="{h}"'
    crop = re.sub(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"', header, svg, count=1)
    subprocess.run(["rsvg-convert", "-o", out / f"{v}-{name}.png"], input=crop.encode(), check=True)
