"""Kontrola čistého rozdílu, vzorků 007 a vytvoření podkladu pro detailový náhled."""
import ast
import json
from pathlib import Path

import numpy as np

here = Path(__file__).resolve().parent
repo = here.parents[3]
src = ast.parse((repo / "maps/nastroje/etapa4_rezy_c.py").read_text())
const = {node.targets[0].id: ast.literal_eval(node.value) for node in src.body
         if isinstance(node, ast.Assign) and node.targets[0].id in ("C5_Y", "C5_TERRAIN", "C5_FRAME")}
terrain_dir = repo / "work/007-hradby-teren/build"
terrain = np.load(terrain_dir / "mrizka-b-po.npy")
z_ref = json.loads((terrain_dir / "teren-c.excalidraw").read_text())["svicov_hill"]["z_ref"]
for x, z in const["C5_TERRAIN"]:
    assert z == round(float(terrain[(const["C5_Y"] + 460)//2, (x + 230)//2]) - z_ref, 3)

j = json.loads((here / "v4-d1a.excalidraw").read_text())
elements = j["elements"]
ids = [e["id"] for e in elements]
assert len(ids) == len(set(ids))
indexes = [e["index"] for e in elements]
assert indexes == sorted(set(indexes)) and not any(i.endswith("0") for i in indexes)
new = [e for e in elements if e["id"].startswith("e4-c5-")]
base = json.loads((here / "base-kontrola.excalidraw").read_text())["elements"]

def normalized(elements):
    return {e["id"]: {k: v for k, v in e.items() if k != "index"} for e in elements}

assert new and normalized(base) == normalized(e for e in elements if not e["id"].startswith("e4-c5-"))

def box(e):
    x, y = e["x"], e["y"]
    if "points" in e:
        xx, yy = zip(*e["points"])
        return x + min(xx), y + min(yy), x + max(xx), y + max(yy)
    return x, y, x + e["width"], y + e["height"]

fx0, fy0, fx1, fy1 = (i * 4 for i in const["C5_FRAME"])
for e in new:
    x0, y0, x1, y1 = box(e)
    assert fx0 <= x0 <= x1 <= fx1 and fy0 <= y0 <= y1 <= fy1, e
for e in base:
    x0, y0, x1, y1 = box(e)
    assert x1 < fx0 or x0 > fx1 or y1 < fy0 or y0 > fy1, e

j["elements"] = new
(here / "detail-c5.excalidraw").write_text(json.dumps(j, ensure_ascii=False))
print(f"C–C: {len(new)} nových prvků, {len(base)} beze změny mimo indexy, bez překryvu se starší kresbou.")
print(f"{len(const['C5_TERRAIN'])} vzorků terénu shodných s mřížkou 007 po zaokrouhlení na 0,001 m.")
print("ID unikátní, indexy seřazené.")
