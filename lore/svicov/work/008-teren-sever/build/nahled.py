"""Výřezy nad souřadnicemi finálního (4×) plánu."""
import os
from pathlib import Path
import re
import subprocess
import sys

plan, output, mode, *flags = sys.argv[1:]
rs = {"sever": 1.4, "hradby": .6, "plan": .6}[mode]
svg = Path(output).with_suffix(".svg")
root = Path(__file__).resolve().parents[3]
subprocess.run([sys.executable, root / "maps/nastroje/render.py", plan, output, *flags],
               env=dict(os.environ, RS=str(rs)), check=True, stdout=subprocess.DEVNULL)
data = svg.read_text()
if mode != "plan":
    x, y, w, h = {"sever": (-450, -1500, 1330, 580), "hradby": (-710, -1520, 2180, 1880)}[mode]
    data = re.sub(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"',
                  f'viewBox="{x} {y} {w} {h}" width="{w*rs}" height="{h*rs}"', data, count=1)
subprocess.run(["rsvg-convert", "-o", output], input=data.encode(), check=True)
svg.unlink()
