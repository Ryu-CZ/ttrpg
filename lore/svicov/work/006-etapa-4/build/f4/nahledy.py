"""Výřezy z exportu f4 pomocí stávajícího SVG rendereru."""
import os
from pathlib import Path
import re
import subprocess
import sys

here = Path(__file__).resolve().parent
src = Path("maps/nastroje")
svg = here / "plny.svg"
subprocess.run([sys.executable, "-B", "render.py", str(here/"po.excalidraw"), str(svg)],
               cwd=src, env=dict(os.environ, RS="1"), check=True)
s = svg.read_text()
svg.unlink()
for name,x,y,w,h,rs in (("detail-prizemi",240,-1110,700,460,2), ("detail-patro",6955,-195,1180,1300,1.3),
                         ("odtok",190,-1110,840,1450,1)):
    view = f'viewBox="{x} {y} {w} {h}" width="{w*rs}" height="{h*rs}"'
    crop = re.sub(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"', view, s, count=1)
    subprocess.run(["rsvg-convert", "-o", str(here/f"{name}.png")], input=crop.encode(), check=True)
