"""Kontrola 012 proti vydané v4 a export náhledů (Python prostředí svicov)."""
from hashlib import sha256
from itertools import combinations
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from shapely import affinity
from shapely.geometry import LineString, box

OUT = Path(__file__).resolve().parent
TOOLS = OUT.parents[2] / "maps/nastroje"
BASE = TOOLS.parent / "svicov-plan-v4-etapa4.excalidraw"
AFTER = OUT / "po.excalidraw"
WINDOW = (-912, -1832, 3488, 4528)
OLD_MAP = (-992, -1912, 1800, 3604)
GROUPS = {
    "01": (-992, -4488, 232, -2040), "2": (360, -4488, 2028, -3248),
    "3": (3696, -4488, 8604, 2016), "4": (3696, 2144, 8464, 6392),
    "m": (-992, -1912, 3568, 6096),
}
ROW_A = ("e4-p2-ramec", "e4-c5-ramec", "e4-t1-frame")
ROW_B = ("e4-pohled-dvur-ramec", "e4c-ramec")
ROW_C = ("d-ramec", "e4-pohled-predhradi-ramec")
TARGETS = dict(zip(ROW_A + ROW_B + ROW_C, (
    (3776, 2224), (4768, 2224), (6144, 2224), (3776, 3776),
    (5617, 3776), (3776, 4951), (5115, 4951),
)))
STAGE_3 = {f"{i}-ramec" for i in "rusckqwxy"}
TOWER = "MzTsiKBz0AsC11sm4P0VU"


def load(path):
    elements = json.loads(path.read_text())["elements"]
    keys = [e["index"] for e in elements]
    assert keys == sorted(set(keys)) and all(not k.endswith("0") for k in keys)
    by_id = {e["id"]: e for e in elements}
    assert len(by_id) == len(elements)
    return by_id


def xy(e):
    return [(e["x"] + x, e["y"] + y) for x, y in e["points"]]


def bounds(e):
    if e.get("points"):
        xs, ys = zip(*xy(e))
        return min(xs), min(ys), max(xs), max(ys)
    return e["x"], e["y"], e["x"] + e["width"], e["y"] + e["height"]


def union(elements):
    ls, ts, rs, bs = zip(*(bounds(e) for e in elements))
    return min(ls), min(ts), max(rs), max(bs)


def inside(outer, inner, eps=0):
    l, t, r, b = outer
    x, y, z, w = inner
    return l-eps <= x <= z <= r+eps and t-eps <= y <= w <= b+eps


def close(got, expected, eps=.011):
    assert len(got) == len(expected) and all(abs(a-b) <= eps for a, b in zip(got, expected)), (got, expected)


def text_rect(e):
    rect = box(*bounds(e))
    return affinity.rotate(rect, e.get("angle", 0), use_radians=True)


def check_no_text_collisions(elements):
    labels = [(e["id"], text_rect(e)) for e in elements if e["type"] == "text"]
    for (i, a), (j, b) in combinations(labels, 2):
        assert a.intersection(b).area < .01, (i, j)
    return len(labels)


def verify():
    before, after = load(BASE), load(AFTER)
    assert sha256(BASE.read_bytes()).hexdigest() == "a01b7aac4d80cc77cc5587bd74f813c91ff2e4da990ea8783582c1b1e9e34428"
    digest = sha256(AFTER.read_bytes()).hexdigest()
    for n in (1, 2):
        assert digest in (OUT / f"generovani-{n}.log").read_text().split()
    assert (OUT / "regrese.log").read_text().endswith("rc=0\n")
    print("Shodné SHA-256:", digest, "| regrese rc 0 | unikátní ID a přísně vzestupné indexy")

    for group, target in GROUPS.items():
        actual = bounds(after[f"e4-skupina-{group}-ramec"])
        close(actual, target)
        print(f"Rám {group}: {actual}")
    for a, b in combinations(GROUPS.values(), 2):
        assert max(b[0]-a[2], a[0]-b[2], b[1]-a[3], a[1]-b[3]) >= 128
    sheet = union(after.values())
    close(sheet, (-992, -4528, 8604, 6392))
    w, h = sheet[2] - sheet[0], sheet[3] - sheet[1]
    print(f"List {w:g} × {h:g} j.; {min(1920/w, 1080/h):.6f} px/j. na 1920 × 1080")

    members = {i: [] for i in TARGETS.keys() | STAGE_3 | {"t-ramec", "v-ramec"}}
    for i, element in before.items():
        l, t, r, b = bounds(element)
        center = ((l+r)/2, (t+b)/2) * 2
        frames = [j for j in members if inside(bounds(before[j]), center, 8)]
        if frames:
            assert len(frames) == 1, (i, frames)
            members[frames[0]].append(i)
    for frame, ids in sorted(members.items()):
        a, b = before[frame], after[frame]
        dx, dy = b["x"]-a["x"], b["y"]-a["y"]
        if frame in TARGETS:
            close((b["x"], b["y"]), TARGETS[frame])
        else:
            close((dx, dy), (1540 if frame in STAGE_3 else 0, 0))
        for i in ids:
            a, b = before[i], after[i]
            close((b["x"]-a["x"], b["y"]-a["y"]), (dx, dy))
            assert all(b[k] == v for k, v in a.items() if k not in ("x", "y")), i
        print(f"{frame}: {len(ids)} prvků, posun ({dx:g}, {dy:g})")
    for row in (ROW_A, ROW_B, ROW_C):
        for a, b in zip(row, row[1:]):
            close((bounds(after[b])[0]-bounds(after[a])[2],), (56,))
    for a, b in ((ROW_A, ROW_B), (ROW_B, ROW_C)):
        close((min(bounds(after[i])[1] for i in b)-max(bounds(after[i])[3] for i in a),), (112,))
    for frame, prefixes in (("k-ramec", ("k-a-meritko", "k-b-meritko", "k-c-meritko")),
                            ("e4c-ramec", ("e4c-a-cast", "e4c-b-"))):
        assert all(inside(bounds(after[frame]), bounds(e)) for i, e in after.items() if i.startswith(prefixes))

    changed_fields = {i: sorted(k for k in e if e[k] != after[i].get(k)) for i, e in before.items() if i in after}
    for i, fields in changed_fields.items():
        assert "strokeWidth" not in fields and "index" not in fields, (i, fields)
    manifest = [f"{i}\t{', '.join(fields)}" for i, fields in changed_fields.items() if fields]
    manifest += [f"{i}\tsmazáno" for i in sorted(before.keys()-after.keys())]
    manifest += [f"{i}\tnové" for i in sorted(after.keys()-before.keys())]
    (OUT / "zmenena-id.tsv").write_text("ID\tZměněná pole\n" + "\n".join(manifest) + "\n")

    clipped, deleted, added, map_elements = [], [], [], []
    tower = after[TOWER]
    for i, a in before.items():
        if not inside(OLD_MAP, bounds(a)) or i.startswith(("leg", "m-meritko", "e4-skupina-")):
            continue
        l, t, r, b = bounds(a)
        scaled_box = (2*l+848, 2*t+1608, 2*r+848, 2*b+1608)
        if not inside(WINDOW, scaled_box):
            assert a["type"] == "line" and i.startswith(("vrst-", "e-reka-1")), i
            geometry = LineString([(2*x+848, 2*y+1608) for x, y in xy(a)]).intersection(box(*WINDOW))
            if geometry.is_empty:
                assert i not in after
                deleted.append(i)
                continue
            clipped.append(i)
            pieces = [after[i]] + [e for j, e in after.items() if j.startswith(i+"-o")]
            for n, part in enumerate(pieces):
                assert inside(WINDOW, bounds(part), .001)
                assert part["strokeWidth"] == a["strokeWidth"]
                assert LineString(xy(part)).difference(geometry.buffer(.009)).is_empty
                assert part["index"] == a["index"] + (f"V{n}" if n else "")
                if n:
                    added.append(part["id"])
            assert abs(sum(LineString(xy(p)).length for p in pieces) - geometry.length) < .04, i
            continue
        e = after[i]
        rect = text_rect(e).bounds if e["type"] == "text" else bounds(e)
        assert inside(WINDOW, rect, .001), i
        map_elements.append(e)
        if i == TOWER:
            assert e["fontSize"] == 128
            x, y, z, w = bounds(tower)
            px, py, pz, pw = scaled_box
            close(((x+z)/2, (y+w)/2), ((px+pz)/2, (py+pw)/2))
        elif e["type"] == "text":
            assert e["fontSize"] == 2*a["fontSize"] and e["text"] == a["text"]
            close((e["x"], e["y"]), scaled_box[:2])
        else:
            close(bounds(e), scaled_box)
            if a.get("points"):
                assert len(a["points"]) == len(e["points"])
                for (x, y), (px, py) in zip(xy(a), xy(e)):
                    close((px, py), (2*x+848, 2*y+1608))
    assert len(clipped) == 25 and len(deleted) == 2
    assert set(deleted) == before.keys()-after.keys()
    assert set(added) == after.keys()-before.keys()
    print(f"Prvky: {len(before)} − {len(deleted)} + {len(added)} = {len(after)}")
    for name, ids in (("Oříznuté", clipped), ("Smazané", deleted), ("Nové", added)):
        print(f"{name} ({len(ids)}): " + ", ".join(sorted(ids)))
    castle = union(e for e in map_elements if e["id"].startswith("zdivo-"))
    close(castle, (-18, -986, 3258, 2400), 2)
    print("Obal hradu:", tuple(round(x, 2) for x in castle))
    for prefix in ("sever-", "e0-most-", "e-voskovice-", "e-tok-", "e-reka-t", "e-cesta"):
        ids = {e["id"] for e in map_elements if e["id"].startswith(prefix)}
        assert ids and ids == {i for i in before if i.startswith(prefix)}, prefix
    print("Severka, most, cesta, popisek řeky, šipka toku a Voskovice: uvnitř okna a bez ořezu.")

    legend, register = [], []
    for i, a in before.items():
        if not i.startswith(("leg", "m-meritko", "e4-rejstrik-")):
            continue
        b = after[i]
        reg = i.startswith("e4-rejstrik-")
        (register if reg else legend).append(b)
        if a["type"] == "text":
            assert a["fontSize"] == b["fontSize"]
        if not i.startswith("m-meritko"):
            close((b["x"]-a["x"], b["y"]-a["y"]), (176, 7740) if reg else (-112, 2492))
            if i != "leg-titul":
                assert all(a[k] == b[k] for k in a if k not in ("x", "y")), i
    assert after["leg-titul"]["text"] == "Svícov – půdorys v4: etapa 4 (měřítko 2× větší než u řezů a pohledů)"
    assert after["e4-skupina-m-t"]["text"] == "Půdorys (2× větší měřítko)"
    close(bounds(after["leg-titul"])[:2], (-912, 4640))
    close(union(register), (560, 4640, 1070.4, 5150))
    close((union(register)[0]-union(legend)[2],), (112,), 1)
    close((after["m-meritko"]["width"],), (666.7,), .1)
    for n in (0, 5, 10):
        label, tick = after[f"m-meritko-t{n}"], after[f"m-meritko-{n}"]
        close((label["x"] + label["width"]/2,), (tick["x"],))
        assert label["y"] > tick["y"]+tick["height"]  # Viz střet s řádkem legendy v result.md.
    count = check_no_text_collisions(map_elements + legend + register)
    print(f"Měřítko: {after['m-meritko']['width']} j. / 10 m; mapa, legenda, rejstřík: {count} textů bez průniků boxů.")


def render():
    cuts = {}
    xs, ys = (-942, 1288, 3518), (-1862, 288, 2408, 4558)
    for row, (t, b) in enumerate(zip(ys, ys[1:]), 1):
        for col, (l, r) in enumerate(zip(xs, xs[1:]), 1):
            cuts[f"mapa-{row}-{col}"] = (l-30, t-30, r+30, b+30)
    cuts.update({
        "vez": (470, 1390, 1510, 2440),
        "rezy-pohledy": (-210, -1140, 2810, 1620),
        "most-a-voskovice": (-942, 2550, 1520, 3690),
        "legenda-rejstrik": (-985, 4590, 1150, 6050),
        "etapa4-rada-C": (3730, 4910, 6585, 6350),
        "nadpisy-01-2": (-1022, -4558, 2100, -4360),
        "nadpis-3": (3666, -4558, 5030, -4350),
        "nadpis-4": (3666, 2074, 5030, 2210),
        "nadpis-pudorys": (-1022, -1982, 1130, -1770),
    })
    (OUT / "vyrezy").mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as work:
        source = Path(work) / "render.svg"
        for dark in (False, True):
            suffix = "-dark" if dark else ""
            subprocess.run([sys.executable, TOOLS / "render.py", AFTER, source,
                            *(["--dark"] if dark else [])], check=True, env=os.environ | {"RS": "0.6"})
            subprocess.run(["rsvg-convert", source, "-o", OUT / f"po-nahled{suffix}.png"], check=True)
            svg = source.read_text()
            for name, (l, t, r, b) in cuts.items():
                w, h = r-l, b-t
                cropped = re.sub(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"',
                                 f'viewBox="{l} {t} {w} {h}" width="{w*1.2}" height="{h*1.2}"', svg, count=1)
                subprocess.run(["rsvg-convert", "-o", OUT / "vyrezy" / f"{name}{suffix}.png"],
                               input=cropped.encode(), check=True)
    print("Náhledy RS=0.6 v obou režimech a", 2*len(cuts), "výřezů RS=1.2.")


if __name__ == "__main__":
    verify()
    render()
