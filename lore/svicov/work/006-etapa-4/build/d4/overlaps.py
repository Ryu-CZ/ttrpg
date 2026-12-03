"""Kontrola textových obdélníků řezu E–E′ a detailu proti grafice."""
import json
from itertools import combinations
from pathlib import Path
import sys

from shapely.geometry import LineString, Polygon, box

es = json.loads(Path(sys.argv[1]).read_text())["elements"]
prefix = "e4-t1-"
scope = [e for e in es if e["id"].startswith((prefix + "sec-", prefix + "splay-"))]
texts, shapes = {}, {}
for e in scope:
    x, y = e["x"], e["y"]
    name = e["id"].removeprefix(prefix)
    if e["type"] == "text":
        texts[name] = box(x, y, x + e["width"], y + e["height"])
    elif e["type"] == "line":
        points = [(x + dx, y + dy) for dx, dy in e["points"]]
        shape = (Polygon(points) if name.startswith(("sec-okno-", "sec-zed-", "sec-podlaha-7-", "splay-wall"))
                 else LineString(points))
        shapes[name] = shape.buffer(e["strokeWidth"] / 2)

hits = [(name, item) for name, rect in texts.items() for item, shape in shapes.items()
        if rect.intersects(shape)]
hits += [(a, b) for a, b in combinations(texts, 2) if texts[a].intersects(texts[b])]
print(f"{len(texts)} textů, {len(shapes)} prvků, překryvy: {len(hits)}")
for a, b in hits:
    print(f"{a} × {b}")
sys.exit(bool(hits))
