"""Kontrola revize 011-3 a výřezy z generátoru."""
from hashlib import sha256
import json
import math
from pathlib import Path
import runpy
import tempfile

from shapely.geometry import LineString, Polygon, box

OUT = Path(__file__).resolve().parent
b = runpy.run_path(str(OUT.parent / "b/overeni.py"))
BASE, generate, load, bounds, contains, overlap, render, xy = (
    b[k] for k in ("BASE", "generate", "load", "bounds", "contains", "overlap", "render", "xy")
)
FRAMES = {"p": ("v-ramec", "F"), "r": ("r-ramec", "AA"), "s": ("s-ramec", "H")}


def check(before, after):
    def without_index(e):
        return {k: v for k, v in e.items() if k != "index"}

    frames = {i for i in before if i.endswith("-ramec") or i == "e4-t1-frame"}
    assert frames == {i for i in after if i.endswith("-ramec") or i == "e4-t1-frame"}
    assert all(without_index(before[i]) == without_index(after[i]) for i in frames)
    changes = {i for i in before.keys() | after.keys()
               if without_index(before.get(i, {})) != without_index(after.get(i, {}))}
    assert changes == (
        {"r-kryti-" + s for s in ("podklad", "za-rezem", "odkaz", "popis", "krouzek", "titul", "koruna",
                                   "nadezdeni", "trojuhelnik", "kota-s", "kota-v", "kota-s-t", "kota-v-t",
                                   "koruna-t", "nadezdeni-t")}
        | {"s-pozn", "s-okno-horni-0", "s-okno-horni-1"}
        | {f"{p}-kryti-{k}-{i}" for p, count in (("p", 6), ("s", 5))
           for k in ("hrana", "plocha") for i in range(count)}
    ), sorted(changes)

    for i in changes:
        frame = FRAMES[i[0]][0]
        assert all(contains(bounds(before[frame]), bounds(src[i])) for src in (before, after) if i in src), i
        if i in after and after[i]["type"] == "text":
            assert not [j for j, e in after.items() if e["type"] == "text" and i != j
                        and overlap(bounds(after[i]), bounds(e))], i
    print(f"{len(after)} unikátních ID, přísně vzestupné indexy; {len(frames)} rámů a mezery shodné.")
    print(f"{len(changes)} změn pouze ve 2.1, 3.1 a 3.4; textové boxy bez průniků.")

    detail = after["r-kryti-trojuhelnik"]
    x0, y0, x1, y1 = bounds(detail)
    scale = 12 / 0.12
    assert round((x1-x0)/scale, 2) == 0.42 and round((y1-y0)/scale, 2) == 0.72
    assert math.isclose(math.degrees(math.atan2(y1-y0, x1-x0)), 60, abs_tol=0.1)
    assert detail["backgroundColor"] == "#e9ecef" and detail["strokeColor"] == "#000000"
    assert after["r-kryti-titul"]["fontSize"] == 14.4
    reference = LineString(xy(after["r-kryti-odkaz"]))
    ring = Polygon(xy(after["r-kryti-krouzek"]))
    for i, e in before.items():
        if i == "r-ramec" or i in changes or not contains(bounds(before["r-ramec"]), bounds(e)):
            continue
        shape = LineString(xy(e)) if e.get("points") else box(*bounds(e))
        assert not reference.intersects(shape) and not ring.intersects(shape), i
    print("A–A: 3×, 0,42 × 0,72 m, 60°, odkaz ani kroužek neprotínají původní kresbu ani kóty.")

    for p, count, scale in (("p", 5, 4), ("s", 2, 8)):
        strips = [e for i, e in after.items() if i.startswith(p + "-kryti-plocha-")]
        assert all(e["backgroundColor"] == "#e9ecef" for e in strips)
        crown = bounds(after["p-kota-2" if p == "p" else "s-hradba"])[1]
        height = 0.42 * math.sqrt(3)
        assert all(math.isclose(crown - bounds(e)[1], height * scale / 0.12, abs_tol=0.15)
                   and abs(crown - bounds(e)[3]) < 0.15 for e in strips)
        for i in range(count):
            window = after[f"p-okno-{i}" if p == "p" else f"s-okno-horni-{i}"]
            hole = Polygon(xy(window))
            assert all(hole.buffer(-0.15).intersection(Polygon(xy(e))).area < 0.01 for e in strips)
            if p == "s":
                f0, _, f1, _ = bounds(after[f"p-okno-{i}"])
                w0, top, w1, bottom = bounds(window)
                f_origin = bounds(after["p-hradba-prikos"])[0] + 18*4
                s_origin = bounds(after["s-nadezdeni"])[0]
                assert abs(w0 - (s_origin + 2 * (f0 - f_origin))) < 0.15
                assert abs(w1 - (s_origin + 2 * (f1 - f_origin))) < 0.15
                assert abs(bottom - crown) < 0.15 and abs((crown-top)*0.12/scale - 0.9) < 0.01
        for i, e in after.items():
            if i.startswith(p + ("-pilir-" if p == "s" else "-vez-drik")):
                left, _, right, _ = bounds(e)
                assert all(min(bounds(s)[2], right) - max(bounds(s)[0], left) < 0.15 for s in strips), i
        print(f"{'F' if p == 'p' else 'H'}: krytí nezasahuje do oken ani překážek; okna v H souhlasí s F.")


def main():
    before_doc, before = load(BASE)
    assert sha256(BASE.read_bytes()).hexdigest() == "395006bb6e349d04aafd888dda39bde27e92d8c9c5924166fbba03b0033f64b3"
    after_path = OUT / "po.excalidraw"
    with tempfile.TemporaryDirectory() as temp:
        tmp = Path(temp)
        generate(after_path, OUT / "generovani-1.log")
        generate(tmp / "opakovani.excalidraw", OUT / "generovani-2.log")
        assert after_path.read_bytes() == (tmp / "opakovani.excalidraw").read_bytes()
        print("Dvojí generování SHA-256:", sha256(after_path.read_bytes()).hexdigest())
        after_doc, after = load(after_path)
        assert before_doc | {"elements": []} == after_doc | {"elements": []}
        check(before, after)
        (OUT / "vyrezy").mkdir(exist_ok=True)
        for dark in (False, True):
            suffix = "-dark" if dark else ""
            render(after_path, OUT / f"po-nahled{suffix}.png", "0.6", tmp, dark)
            for tag, doc, elems in (("pred", before_doc, before), ("po", after_doc, after)):
                for frame, title in FRAMES.values():
                    crop = bounds(before[frame])
                    subset = [e for e in elems.values() if contains(crop, bounds(e))]
                    src = tmp / "crop.excalidraw"
                    src.write_text(json.dumps(doc | {"elements": subset}))
                    render(src, OUT / "vyrezy" / f"{title}-{tag}{suffix}.png", "1.2", tmp, dark)
        print("Hotovo: dva náhledy RS=0,6, dvanáct výřezů RS=1,2.")


if __name__ == "__main__":
    main()
