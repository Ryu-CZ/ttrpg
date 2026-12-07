"""Vygeneruje v4 dvakrát, změří skutečné profily a uloží náhledy (z kořene repa)."""
from contextlib import redirect_stdout, chdir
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
ROOT = OUT.parents[2]
TOOLS = ROOT / "maps/nastroje"
BASE = ROOT / "maps/svicov-plan-v4-etapa4.excalidraw"
TERRAIN = ROOT / "work/008-teren-sever/build/teren-s.excalidraw"
AFTER = OUT / "po.excalidraw"


def profile_gen(path, log):
    cuts, covers = {}, {}
    callers = {"r": "A–A", "u": "R1-6", "q": "B–B", "x": "Rychta"}

    def trace(frame, event, value):
        if event != "return":
            return
        if frame.f_code.co_name == "curtain_outer":
            p = frame.f_locals
            caller = frame.f_back
            c = caller.f_locals
            if caller.f_code.co_name == "curtain_section":
                # These sections share the helper, but have different plan axes.
                name = dict(Rv="r", Uv="u", Qv="q", Zv="x")[c["view"].__name__]
                sign = math.copysign(1, p["foot"]-p["co"])
                sample = frame.f_globals["curtain_ground_line"]
                ground = sample(c["xy"], p["foot"], p["foot"] + sign*14) if name in ("r", "q") else None
            else:
                name = {"_c5_draw": "e4-c5", "_e4d_draw": "d"}[caller.f_code.co_name]
                ground = frame.f_globals["_c5_terrain"](p["foot"], 210) if name == "e4-c5" else None
            cuts[name] = (p.copy(), c["ci"], value, ground)
        if frame.f_code.co_name == "curtain_cover":
            covers[frame.f_locals["co"]] = value

    with chdir(TOOLS), log.open("w") as stream, redirect_stdout(stream):
        sys.argv = ["draw.py", str(TERRAIN), str(path)]
        sys.path.insert(0, str(TOOLS))
        os.environ["ETAPY"] = "etapa4.py"
        sys.setprofile(trace)
        try:
            runpy.run_path("draw.py", run_name="__main__")
        finally:
            sys.setprofile(None)
            sys.path.pop(0)
    assert set(cuts) == {*callers, "e4-c5", "d"}
    return cuts, covers


def load(path):
    doc = json.loads(path.read_text())
    elements = doc["elements"]
    ids, index = ([e[k] for e in elements] for k in ("id", "index"))
    assert len(set(ids)) == len(ids) and index == sorted(set(index))
    return doc, dict(zip(ids, elements))


def xy(e):
    return [(e["x"]+x, e["y"]+y) for x, y in e["points"]]


def bounds(e):
    if e.get("points"):
        xs, ys = zip(*xy(e))
        return min(xs), min(ys), max(xs), max(ys)
    return e["x"], e["y"], e["x"]+e["width"], e["y"]+e["height"]


def contains(outer, inner, eps=0):
    a, b, c, d = outer
    x, y, z, w = inner
    return a-eps <= x <= z <= c+eps and b-eps <= y <= w <= d+eps


def overlap(a, b):
    return min(a[2], b[2])-max(a[0], b[0]) > 0.1 and min(a[3], b[3])-max(a[1], b[1]) > 0.1


def blind(points, ground, co, foot):
    # 007c: oznamujeme první viditelný bod na vzorkované čáře terénu.
    eye, unit = 8.6, .12
    horizon = min((eye-h)/(abs(x-co)*unit) for x,h in points if abs(x-co)>1e-8)
    prev = None
    for x, h in ground:
        s = abs(x-co)*unit
        q = (eye-h)/s
        if q <= horizon + 1e-9:
            if prev is None:
                return 0.
            s0, q0 = prev
            return s0 + (s-s0)*(q0-horizon)/(q0-q) - abs(foot-co)*unit
        prev = s, q
    raise AssertionError("Mrtvý pás přesahuje vzorky terénu")


# Prefix řezu či pohledu, rám, hodnoty návrhu Δ/z/H/α (D–D neměl odhad).
regions = {
    "r": ("AA", "r-ramec", "rez4b-hradba-lic-0-0", 1, (.63, -2.44, 4.94, 83)),
    "u": ("R1-6", "u-ramec", "rez16-hradba-lic-0-0", 2, (.64, -1.00, 3.50, 80)),
    "q": ("BB", "q-ramec", "rez5b-hradba-lic-0-0", 2, (.79, -1.32, 3.82, 78)),
    "x": ("Rychta", "x-ramec", "rez6-hradba-lic-0-0", 1.4, (.75, -.47, 2.97, 76)),
    "e4-c5": ("CC", "e4-c5-ramec", "e4-c5-hradba-lic-0-0", 1, (1.12, -.33, 2.83, 68)),
    "d": ("DD", "d-ramec", "d-hradba", 1, None),
    "t": ("vez", "t-ramec", None, 1, None),
    "p": ("knihovna", "v-ramec", None, 1, None),
}
legend = {"leg-koruna-t", "leg-teren-007"}


def render(src, dst, scale, tmp, dark=False):
    svg = tmp / "render.svg"
    subprocess.run([sys.executable, "-B", TOOLS/"render.py", src, svg, *(["--dark"] if dark else [])],
                   check=True, env=os.environ | {"RS": scale})
    subprocess.run(["rsvg-convert", svg, "-o", dst], check=True)


def main():
    before_doc, before = load(BASE)
    assert sha256(BASE.read_bytes()).hexdigest() == "e19d7e8620f5bb9b0fcbe3ff57b6f8a7cb63889e82cce2c593637d719aab7bd1"
    with tempfile.TemporaryDirectory() as temp:
        tmp = Path(temp)
        cuts, covers = profile_gen(AFTER, OUT/"generovani-1.log")
        profile_gen(tmp/"opakovani.excalidraw", OUT/"generovani-2.log")
        assert AFTER.read_bytes() == (tmp/"opakovani.excalidraw").read_bytes()
        print("Dvojí generování SHA256:", sha256(AFTER.read_bytes()).hexdigest())
        after_doc, after = load(AFTER)
        print(f"ID a indexy bez duplicit, indexy vzestupné: {len(after)} prvků")
        assert (before_doc.keys() == after_doc.keys()
                and all(before_doc[k] == after_doc[k] for k in before_doc.keys()-{"elements"}))
        frames = {fr: bounds(before[fr]) for _, fr, *_ in regions.values()}
        frame_ids = [k for k in before if k.endswith("-ramec") or k == "e4-t1-frame"]
        assert all({k:v for k,v in before[i].items() if k != "index"} ==
                   {k:v for k,v in after[i].items() if k != "index"} for i in frame_ids)
        print(f"Rámy 010 a jejich mezery: {len(frame_ids)} rámů beze změny")
        changes = set()
        for i in before.keys() | after.keys():
            a, b = [{k:v for k,v in doc.get(i, {}).items() if k != "index"} for doc in (before,after)]
            if a == b:
                continue
            changes.add(i)
            if i in legend:
                assert a["type"] == b["type"] == "text"
                continue
            frame = [fr for _, fr, *_ in regions.values()
                     if all(contains(frames[fr], bounds(e)) for e in (a,b) if e)]
            assert len(frame) == 1, (i, frame)
        assert legend <= changes
        assert not any(i.startswith("zdivo-") for i in changes)
        print(f"{len(changes)} změn jen uvnitř určených rámů a ve dvou textech legendy; půdorys shodný.")
        for i in changes & after.keys():
            if after[i]["type"] == "text":
                near = [j for j,e in after.items() if j != i and e["type"] == "text"
                        and overlap(bounds(e), bounds(after[i]))]
                assert not near, (i, near)
        print("Nové popisky a kóty: bez průniku s boxy ostatních textů.")

        print("Řez | Δ [m] | terén [m] | H [m] | α [°] | mrtvý pás 007 → 011 [m]")
        for key, (title, fr, wall, scale, expected) in regions.items():
            if not wall:
                e = after[key+"-hradba-prikos"]
                assert e["strokeStyle"] == "solid" and len(xy(e)) == 2 and e["height"] == 0
                assert after[key+"-prikos-popis"]["text"] == "příkos do +2,50"
                assert not any(i.startswith(key+"-rimsa") for i in after)
                continue
            p, ci, verts, ground = cuts[key]
            co, foot, z, upper = [p[k] for k in ("co", "foot", "z_toe", "upper")]
            assert verts == [(foot, p["founded"]), (foot, z), (co, 2.5)] and p["founded"] < z
            # R1-6 clips below +3,5; all other exports must contain the actual sloping edge
            # and the continuation from the talus top to the crown.
            if key != "u":
                pts = xy(after[wall])
                dx, dy = (co-foot)*4*scale, -(2.5-z)*4*scale/.12
                assert any(abs((b[0]-a[0])*sign-dx)<.04 and abs((b[1]-a[1])*sign-dy)<.04
                           for a,b in zip(pts, pts[1:]) for sign in (-1,1)), key
                assert any(abs(a[0]-b[0])<.04 and abs(abs(a[1]-b[1])-4.5*4*scale/.12)<.04
                           for a,b in zip(pts, pts[1:])), key
            delta, height = abs(co-foot)*.12, 2.5-z
            angle = math.degrees(math.atan2(height, delta))
            if expected:
                assert all(abs(a-e)<=tol for a,e,tol in zip((delta,z,height,angle),expected,(.05,.05,.05,1))), (key,angle)
            assert 60 <= angle <= 86
            shadow = "—"
            if ground:
                old = blind([(foot,2.42), ((foot+co)/2,upper-.08)], ground, co, foot)
                new = blind(verts, ground, co, foot)
                assert old>0 and new==0
                shadow = f"{old:.3f} → {new:.3f}"
            print(f"{title} | {delta:.3f} | {z:+.3f} | {height:.3f} | {angle:.2f} | {shadow}")
        for (start, end, top) in sorted(covers.values()):
            assert start[1] == end[1] == 7 and top[0] == end[0]
            assert math.isclose(math.degrees(math.atan2(top[1]-end[1],abs(end[0]-start[0])*.12)),60)
            print(f"W 60°: šířka {abs(end[0]-start[0])*.12:.3f}, výška {top[1]-end[1]:.3f} m")
        assert len(covers)==3
        assert not any(i.startswith(("r-rimsa", "u-rimsa", "q-rimsa", "x-rimsa", "e4-c5-kota-rimsa")) for i in after)
        rimsy = {i: e["text"] for i,e in after.items() if "říms" in e.get("text", "").lower()}
        assert rimsy.keys() == {"p-kota-t3", "d-stit-t", "leg-teren-007"}
        for ident, label in rimsy.items():
            print(f"{ident}: {label!r}")

        (OUT/"vyrezy").mkdir(exist_ok=True)
        for dark in (False, True):
            suffix = "-dark" if dark else ""
            render(AFTER, OUT/f"po-nahled{suffix}.png", "0.6", tmp, dark)
            for tag,doc,by_id in (("pred",before_doc,before), ("po",after_doc,after)):
                for key,(title,fr,*_) in regions.items():
                    crop = frames[fr]
                    if key == "x":
                        crop = (*crop[:3], crop[1]+4*280)  # vynech rozvinutý řez podél lávky
                    els = [e for e in by_id.values() if contains(crop,bounds(e))]
                    if fr not in {e["id"] for e in els}:
                        els.append(by_id[fr])
                    src = tmp/"crop.excalidraw"
                    src.write_text(json.dumps(doc | {"elements":els}))
                    render(src, OUT/"vyrezy"/f"{title}-{tag}{suffix}.png", "1.2", tmp, dark)
        print("Náhledy: 2 plány RS=0.6, 32 výřezů RS=1.2.")


if __name__ == "__main__":
    main()
