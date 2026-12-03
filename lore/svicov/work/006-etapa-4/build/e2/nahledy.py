"""Náhledy RS 0,6 a výřezy RS 1,2 před/po."""
import os
from pathlib import Path
import re
import subprocess
import sys

here = Path(__file__).resolve().parent
src = here.parents[3] / "maps/nastroje"
crops = {
    "dvur": (2046, 2496, 588, 218),
    "predhradi": (2646, 2496, 578, 218),
    "rez-cc": (2046, 1746, 338, 238),
    "schody-citarny": (218, -54, 95, 55),
    "legenda": (-208, 858, 225, 39),
}

for phase, dark in (("pred", False), ("po", False), ("po", True)):
    name = f"{phase}-nahled" + ("-dark" if dark else "")
    svg = here / (name + ".svg")
    subprocess.run([sys.executable, "-B", "render.py", str(here / f"{phase}.excalidraw"),
                    str(svg), *(["--dark"] if dark else [])],
                   cwd=src, env=dict(os.environ, RS="0.6"), check=True)
    if phase == "po":
        subprocess.run(["rsvg-convert", str(svg), "-o", str(here / (name + ".png"))], check=True)
    if not dark:
        drawing = svg.read_text()
        for key, rect in crops.items():
            x, y, w, h = (4 * a for a in rect)
            view = f'viewBox="{x} {y} {w} {h}" width="{w*1.2:.1f}" height="{h*1.2:.1f}"'
            crop = re.sub(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"', view, drawing, count=1)
            subprocess.run(["rsvg-convert", "-o", str(here / f"{key}-{phase}.png")],
                           input=crop.encode(), check=True)
    svg.unlink()
