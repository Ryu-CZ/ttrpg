"""Kontrola exportů f3/f4, spouštět z kořene projektu."""
import json
from itertools import combinations
from math import degrees
from pathlib import Path

from shapely.affinity import rotate
from shapely.geometry import LineString, box

here = Path(__file__).parent

def read(path):
    elems = json.loads(path.read_text())["elements"]
    ids = {e["id"]: e for e in elems if not e.get("isDeleted")}
    assert len(ids) == len(elems)
    keys = [e["index"] for e in elems]
    assert keys == sorted(set(keys)) and all(not k.endswith("0") for k in keys)
    return ids

def geometry(es):
    texts, lines = {}, {}
    for k,e in es.items():
        x,y = e["x"],e["y"]
        if e["type"] == "text":
            texts[k] = rotate(box(x,y,x+e["width"],y+e["height"]), degrees(e.get("angle", 0)))
        if len(e.get("points", [])) > 1:
            lines[k] = LineString([(x+a,y+b) for a,b in e["points"]]).buffer(e["strokeWidth"]/2)
    return texts, lines

prev = read(here.parent / "f3/po.excalidraw")
after = read(here / "po.excalidraw")
changed = {k for k in prev.keys() & after.keys()
           if {a:b for a,b in prev[k].items() if a!="index"} !=
              {a:b for a,b in after[k].items() if a!="index"}}
lead_id = "e4-dvur-odtok-odkaz"
route_id = "e4-dvur-kryty-odtok"
floor_labels = ("e4-p2-schody-poklop-t", "e4-p2-leg-plochy", "e4-p2-leg-poklop")
label_id = "e4-dvur-odtok-t"
assert not prev.keys() - after.keys()
assert after.keys() - prev.keys() == {lead_id}
assert all(k.startswith("e4-dvur-") or k in floor_labels for k in changed)
print("Nový prvek:", lead_id)
print("Změněno:", sorted(changed))
for name, es in (("f3", prev), ("f4", after)):
    texts, lines = geometry(es)
    overlaps = [(k,j) for (k,a),(j,b) in combinations(texts.items(),2) if a.intersection(b).area>0]
    print(name, "překryvy textů:", len(overlaps), overlaps[:10])
    assert not overlaps
    for k in (*floor_labels, label_id):
        shape = texts[k]
        other = min((shape.distance(b)*.03, j) for j,b in texts.items() if j != k)
        line = min((shape.distance(b)*.03, j) for j,b in lines.items() if j != lead_id)
        print(f"{k}: text {other[0]:.3f} m ({other[1]}), čára {line[0]:.3f} m ({line[1]})")
        if name == "f4":
            assert min(other[0],line[0]) >= (.25 if k in floor_labels else .001)
    print(f"Popisek–čárkovaná trasa: {texts[label_id].distance(lines[route_id])*.03:.3f} m")
    if name == "f4":
        lead = lines[lead_id]
        hits = {k for k,l in lines.items() if k != lead_id and lead.intersects(l)}
        print(f"Odkaz odtoku: vzdálenost od textu {texts[label_id].distance(lead)*.03:.3f} m; "
              f"dotýká se {sorted(hits)}")
        assert hits == {route_id, "e-cesta"}
        assert not any(l.intersects(a) for k,l in lines.items() if k.startswith("e4-dvur-") for a in texts.values())
