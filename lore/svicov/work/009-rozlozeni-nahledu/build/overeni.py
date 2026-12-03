from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import json
import re
import subprocess
import tempfile
import os

build = Path(__file__).resolve().parent
render = build.parents[2] / "maps/nastroje/render.py"
before = json.loads((build.parents[2] / "maps/svicov-plan-v4-etapa4.excalidraw").read_text())
after = json.loads((build / "po.excalidraw").read_text())
old, new = ({e["id"]: e for e in d["elements"]} for d in (before, after))


def bounds(e):
    x, y = e["x"], e["y"]
    pts = e.get("points") or [(0, 0), (e["width"], e["height"])]
    return (min(x + px for px, _ in pts), min(y + py for _, py in pts),
            max(x + px for px, _ in pts), max(y + py for _, py in pts))


def enclosing(boxes):
    l, t, r, b = zip(*boxes)
    return min(l), min(t), max(r), max(b)


spec = []
for row in (build.parent / "navrh.md").read_text().splitlines():
    cells = row.replace("−", "-").split("|")
    if len(cells) != 9 or not cells[1].strip().startswith("`"):
        continue
    ident = cells[1].split("`")[1]
    group = cells[3].strip().split(" ")[0]
    w, h = map(int, re.findall(r"\d+", cells[4]))
    ox, oy = map(int, re.findall(r"-?\d+", cells[5]))
    tx, ty = map(int, re.findall(r"-?\d+", cells[6]))
    spec.append((ident, group, (ox, oy, ox+w, oy+h), (tx, ty, tx+w, ty+h)))

counts = dict(zip("v t r s u c q w x y k g j e4-p2 e4-c5 d e4-t1 e4-pohled-dvur e4-pohled-predhradi e4c".split(),
                  [204, 130, 271, 73, 59, 765, 334, 981, 302, 454, 117, 140, 46, 433, 92, 83, 199, 149, 115, 503]))
assert len(spec) == len(counts) == 20
headings = [("01", "0–1", -912, -4272), ("2", "2", 208, -4272),
            ("3", "3", 1776, -4272), ("4", "4", -912, 3580)]
added = {"e4c-ramec"} | {f"e4-skupina-{key}-t" for key, *_ in headings}
assert len(before["elements"]) == len(old) == 7017
assert len(after["elements"]) == len(new) == 7022
assert new.keys() == old.keys() | added
assert [e["id"] for e in before["elements"]] == list(new)[:len(old)]
ix = [e["index"] for e in new.values()]
assert ix == sorted(set(ix))

groups = defaultdict(set)
actual = Counter()
owners = {}
for ident, e in old.items():
    l, t, r, b = bounds(e)
    hits = [(frame, group, dst[0]-x, dst[1]-y)
            for frame, group, (x, y, x1, y1), dst in spec
            if x-1 <= l and y-1 <= t and r <= x1+1 and b <= y1+1]
    assert len(hits) <= 1, (ident, hits)
    frame, group, dx, dy = hits[0] if hits else ("mapa", "mapa", 0, 0)
    actual[frame] += 1
    owners[ident] = frame
    groups[group].add(ident)
    assert new[ident] == dict(e, x=round(e["x"]+dx, 2), y=round(e["y"]+dy, 2)), (ident, hits, new[ident]["x"], new[ident]["y"], spec[:2])
    if group == "mapa":
        assert new[ident] == e, ident

assert owners["e4c-pozn-0"] == owners["e4c-meritko-t5"] == "e4c-ramec"
assert owners["e4-t1-splay-title"] == "e4-t1-frame"
assert len(groups["mapa"]) + sum(counts.values()) == 7017
zones = {"mapa": tuple(round(v, 2) for v in enclosing(bounds(new[i]) for i in groups["mapa"]))}
print("mapa:", actual["mapa"], zones["mapa"])
groups["4"].add("e4c-ramec")
for frame, group, src, dst in spec:
    assert actual[frame] == counts[frame.removesuffix("-ramec").removesuffix("-frame")], frame
    if frame in old:
        assert bounds(old[frame]) == src, frame
    assert bounds(new[frame]) == dst, frame
    zones[frame] = bounds(new[frame])
    print(frame, actual[frame], zones[frame])
assert zones["mapa"] == (-912, -1832, 1720, 3524)
for key, group, x, y in headings:
    ident = f"e4-skupina-{key}-t"
    e = new[ident]
    assert (e["x"], e["y"], e["text"], e["fontSize"], e["fontFamily"], e["strokeColor"],
            e["textAlign"], e["containerId"]) == (x, y, f"Etapa {group}", 40, 5, "#1e1e1e", "left", None)
    groups[group].add(ident)
    # Pás je podle zadání měřen od typografické velikosti (40), ne od řádkové výšky (50).
    zones[ident] = (x, y, x + e["width"], y + e["fontSize"])


def gap(a, b):
    return round(max(b[0]-a[2], a[0]-b[2], b[1]-a[3], a[1]-b[3]), 2)


print("plátno:", enclosing(bounds(e) for e in new.values()))
assert enclosing(bounds(e) for e in new.values()) == (-912, -4272, 6412, 6732)
print("nejmenší mezery po osách:")
measured = sorted((gap(a, b), i, j) for (i, a), (j, b) in combinations(zones.items(), 2))
assert measured[0][0] >= 56, measured[:5]
for d, i, j in measured:
    if d <= 60:
        print(d, i, j)
for name, ids in groups.items():
    subset = dict(after, elements=[e for e in new.values() if e["id"] in ids])
    print("výřez", name, ":", len(ids), enclosing(bounds(e) for e in subset["elements"]))
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "vyrez.excalidraw"
        src.write_text(json.dumps(subset, ensure_ascii=False))
        png = Path(tmp) / "vyrez.png"
        subprocess.run(["python3", "-B", render, src, png], check=True, env=dict(os.environ, RS="1.2"))
        subprocess.run(["rsvg-convert", png.with_suffix(".svg"), "-o", build / f"vyrez-{name}.png"], check=True)
