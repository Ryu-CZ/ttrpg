"""Kontrola revize 011-2 a render před/po z kořene repozitáře."""
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

OUT = Path(__file__).resolve().parent
helpers = runpy.run_path(str(OUT.parent / "overeni.py"))
load, bounds, contains, overlap, render, xy = [
    helpers[k] for k in ("load", "bounds", "contains", "overlap", "render", "xy")
]
BASE, TOOLS, TERRAIN = [helpers[k] for k in ("BASE", "TOOLS", "TERRAIN")]
AFTER = OUT / "po.excalidraw"
FRAMES = {"t": ("t-ramec", "vez"), "p": ("v-ramec", "F"), "r": ("r-ramec", "AA"),
          "s": ("s-ramec", "H")}


def generate(path, log):
    with log.open("w") as stream:
        subprocess.run([sys.executable, "-B", "draw.py", TERRAIN, path],
                       cwd=TOOLS, env=os.environ | {"ETAPY": "etapa4.py"},
                       stdout=stream, check=True)


def check(before, after):
    def without_index(e):
        return {k: v for k, v in e.items() if k != "index"}

    frames = {i for i in before if i.endswith("-ramec") or i == "e4-t1-frame"}
    assert frames == {i for i in after if i.endswith("-ramec") or i == "e4-t1-frame"}
    assert all(without_index(before[i]) == without_index(after[i]) for i in frames)
    changes = {i for i in before.keys() | after.keys()
               if without_index(before.get(i, {})) != without_index(after.get(i, {}))}
    expected = {"t-prikos-popis", "p-prikos-popis", "p-prikos-odkaz",
                "r-kryti-za-rezem", "r-kryti-podklad", "r-t-pata-z"}
    expected |= {f"{p}-kryti-{k}" for p in ("p", "s") for k in ("popis", "odkaz")}
    expected |= {f"{p}-kryti-hrana-{i}" for p, count in (("p", 6), ("s", 5))
                 for i in range(count)}
    assert changes == expected, changes ^ expected
    for i in sorted(changes):
        frame = FRAMES[i.split("-")[0]][0]
        assert all(contains(bounds(before[frame]), bounds(src[i])) for src in (before, after) if i in src), i
        if after[i]["type"] == "text":
            assert not [j for j, e in after.items() if e["type"] == "text" and i != j
                        and overlap(bounds(after[i]), bounds(e))], i
    print(f"{len(after)} unikátních ID, přísně vzestupné indexy; {len(frames)} rámů 010 a mezery shodné.")
    print(f"{len(changes)} změn pouze uvnitř čtyř dotčených náhledů; textové boxy bez průniků.")

    assert after["r-kryti-za-rezem"]["strokeStyle"] == "solid"
    assert after["r-kryti-podklad"]["backgroundColor"] == "#ffffff"
    assert list(after).index("r-kryti-podklad") < list(after).index("r-kryti-za-rezem")
    assert "stupňovaná" not in after["r-t-pata-z"]["text"]
    assert after["t-prikos-popis"]["x"] - before["t-prikos-popis"]["x"] > 15
    assert xy(after["p-prikos-odkaz"])[-1] == xy(after["p-hradba-prikos"])[0]

    for p, scale in (("p", 4), ("s", 8)):
        edge = sorted([bounds(e) for i, e in after.items() if i.startswith(p + "-kryti-hrana-")])
        crown = (bounds(after["p-kota-2"] if p == "p" else after["s-hradba"]))[1]
        height = (crown - edge[0][1]) / scale * 0.12
        assert math.isclose(height, 0.42 * math.sqrt(3), abs_tol=0.001)
        assert all(a[1] == a[3] == edge[0][1] for a in edge)
        x, y = xy(after[p + "-kryti-odkaz"])[-1]
        assert math.isclose(y, edge[0][1], abs_tol=0.01)
        assert any(a[0] < x < a[2] for a in edge)

        if p == "p":
            apex = min(bounds(after[f"p-okno-{i}"])[1] for i in range(5))
            print(f"F: hrana +{7+height:.3f}, hrot okna +{7+(crown-apex)/scale*0.12:.2f} m.")
        # H is the same elevation direction, at twice the scale and a different origin.
        def x_at(x):
            if p == "p":
                return x
            return bounds(after["s-nadezdeni"])[0] + 2 * (x - (bounds(after["p-hradba-prikos"])[0] + 18*4))

        def in_gap(left, right):
            # The export rounds point origins and offsets separately to 0.04 units.
            return all(min(a[2], right) - max(a[0], left) < 0.08 for a in edge)

        for i in range(5 if p == "p" else 2):
            window = xy(after[f"p-okno-{i}"])
            # Intersect the lancet's two sloping sides at the top edge of the coping.
            y = bounds(after["p-kota-2"])[1] - height / 0.12 * 4
            intersections = [a + (y-b) * (c-a) / (d-b)
                             for (a,b), (c,d) in zip(window, window[1:]) if min(b,d) < y < max(b,d)]
            assert len(intersections) == 2, (p, i, window)
            left, right = sorted(map(x_at, intersections))
            assert in_gap(left, right), (p, i, left, right, edge)
        for i, e in after.items():
            if i.startswith(p + ("-pilir-" if p == "s" else "-vez-drik")):
                left, _, right, _ = bounds(e)
                assert in_gap(left, right), i
        print(f"{'F' if p == 'p' else 'H'}: hrana krytí neprochází okny ani vyznačenými překážkami.")


def main():
    before_doc, before = load(BASE)
    assert sha256(BASE.read_bytes()).hexdigest() == "04ed686b29cb3849427c42f0620666ab595efc27a4330750ebbd494292d72f92"
    with tempfile.TemporaryDirectory() as temp:
        tmp = Path(temp)
        generate(AFTER, OUT / "generovani-1.log")
        generate(tmp / "opakovani.excalidraw", OUT / "generovani-2.log")
        assert AFTER.read_bytes() == (tmp / "opakovani.excalidraw").read_bytes()
        print("Dvojí generování SHA-256:", sha256(AFTER.read_bytes()).hexdigest())
        after_doc, after = load(AFTER)
        assert {k:v for k,v in before_doc.items() if k != "elements"} == {
            k:v for k,v in after_doc.items() if k != "elements"}
        check(before, after)
        (OUT / "vyrezy").mkdir(exist_ok=True)
        for dark in (False, True):
            suffix = "-dark" if dark else ""
            render(AFTER, OUT / f"po-nahled{suffix}.png", "0.6", tmp, dark)
            for tag, doc, elems in (("pred", before_doc, before), ("po", after_doc, after)):
                for frame, title in FRAMES.values():
                    crop = bounds(before[frame])
                    subset = [e for e in elems.values() if contains(crop, bounds(e))]
                    src = tmp / "crop.excalidraw"
                    src.write_text(json.dumps(doc | {"elements": subset}))
                    render(src, OUT / "vyrezy" / f"{title}-{tag}{suffix}.png", "1.2", tmp, dark)
        print("Hotovo: dva náhledy RS=0.6, šestnáct výřezů RS=1.2.")


if __name__ == "__main__":
    main()
