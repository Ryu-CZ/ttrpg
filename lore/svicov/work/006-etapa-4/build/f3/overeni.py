"""Kontrola exportů f2/f3, spouštět z kořene projektu."""
from itertools import combinations
import json
from pathlib import Path
from shapely.geometry import LineString, box

here = Path(__file__).parent
def read(path):
    elems = json.loads(path.read_text())["elements"]
    ids = {e["id"]:e for e in elems if not e.get("isDeleted")}
    assert len(ids) == len(elems)
    keys = [e["index"] for e in elems]
    assert keys == sorted(set(keys)) and all(not k.endswith("0") for k in keys)
    return ids

def geometry(es):
    texts, lines = {}, {}
    for k,e in es.items():
        x,y = e["x"],e["y"]
        if e["type"] == "text":
            texts[k] = box(x,y,x+e["width"],y+e["height"])
        if len(e.get("points",[])) > 1:
            lines[k] = LineString([(x+a,y+b) for a,b in e["points"]]).buffer(e["strokeWidth"]/2)
    return texts, lines

prev = read(here.parent / "f2/po.excalidraw")
next_ = read(here / "po.excalidraw")
changed = set()
for k in prev.keys() & next_.keys():
    if {a:b for a,b in prev[k].items() if a!="index"} != {a:b for a,b in next_[k].items() if a!="index"}:
        changed.add(k)
print("Odebráno:", sorted(prev.keys()-next_.keys()))
print("Přidáno:", sorted(next_.keys()-prev.keys()))
print("Změněno:", sorted(changed))
assert all(k not in changed for k in prev if k.startswith(
    ("e4-sachta-dvere", "e4-p2-sachta-", "e4-p2-schody-otvor", "e4-p2-schody-poklop")))

labels = ("e4-p2-t-chodba", "e4-p2-t-sachta", "e4-sachta-zlab-t",
          "e4-sachta-t", "e3-odtok-t", "e4-dvur-odtok-t", "e4-p2-leg-poklop")
for name, es in (("f2", prev), ("f3", next_)):
    texts, lines = geometry(es)
    overlaps = [(k,j) for (k,a),(j,b) in combinations(texts.items(),2) if a.intersection(b).area>0]
    print(name, "překryvy textů:", len(overlaps), overlaps[:10])
    assert not overlaps
    for i,k in enumerate(labels):
        if k not in texts:
            continue
        shape = texts[k]
        other = min((shape.distance(b)*.03, j) for j,b in texts.items() if j != k)
        line = min((shape.distance(b)*.03, j) for j,b in lines.items() if j != "e4-sachta-odkaz")
        print(f"{k}: text {other[0]:.3f} m ({other[1]}), čára {line[0]:.3f} m ({line[1]})")
        if name == "f3":
            assert line[0] > 0
            if i < 3:
                assert min(other[0],line[0]) >= .25

_, after_lines = geometry(next_)
lead = after_lines["e4-sachta-odkaz"]
hits = [k for k,l in after_lines.items() if k != "e4-sachta-odkaz" and lead.intersects(l)]
assert hits == ["e4-sachta-lic-0-0"], hits
print("Odkaz Š1 končí na líci šachty; jiné čáry nekříží.")
for k,l in after_lines.items():
    if k.startswith(("e4-dvur-", "e4-predhradi-spad", "e4-sachta-odkaz")):
        assert not any(l.intersects(a) for a in texts.values()), k
