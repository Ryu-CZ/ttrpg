"""Kontrola rozměrů skutečně vykreslených tvarů a výpočet mrtvého úhlu."""
import csv
import json
from pathlib import Path
import runpy

from shapely.geometry import LineString, Point

HERE = Path(__file__).resolve().parent
r = runpy.run_path(str(HERE / "profily-c.py"))
m = r["m"]
env = r["env"]

def elements(filename):
    els = json.loads((HERE / filename).read_text())["elements"]
    assert len({e["id"] for e in els}) == len(els)
    keys = [e["index"] for e in els]
    assert keys == sorted(set(keys)) and all(not k.endswith("0") for k in keys)
    return {e["id"]: e for e in els}

def points(e):
    return [((e["x"]+x)/4, (e["y"]+y)/4) for x, y in e["points"]]

def blind(rows, toe, upper=None):
    """První viditelný bod navazující na patu; roviny terénu a hran ledges."""
    eye = 8.6
    half = toe/2
    horizon = min((eye - 2.5 + 0.08)/toe, (eye - upper + 0.08)/half) if upper is not None else float("inf")
    previous = None
    for s, h in rows:
        if s < toe - 1e-6 or s <= 0:
            continue
        angle = (eye-h)/s
        if angle <= horizon:
            if previous is None:
                return 0.0
            s0, q0 = previous
            return max(0, s0 + (s-s0)*(q0-horizon)/(q0-angle) - toe)
        previous = (s, angle)
    raise AssertionError("Mrtvý úhel sahá za konec profilu")

def width(shape, view, h):
    y = view(0, h)[1]
    hit = shape.intersection(LineString([(shape.bounds[0]-1, y), (shape.bounds[2]+1, y)]))
    x0, _, x1, _ = hit.bounds
    return (x1-x0)*m/abs(view(1, 0)[0]-view(0, 0)[0])

before, after = [elements(f"v3-{stage}.excalidraw") for stage in ("b", "c")]
mapping = [
    ("rez4b", "Rv", "r-teren-zapad", -1, 4.5),
    ("rez5b", "Qv", "q-teren-vne", -1, 5.0),
    ("rez6", "Zv", "x-teren-vne", 0, 5.0),
    ("rez16", "Uv", None, None, 4.5),
    (None, None, None, None, 5.0),
]
print("řez | koruna b → c | pata plán / řez | Δ terén | mrtvý úhel břity bez → s")
for (name, xy, co, ci, sign), (id_, view_name, ground_id, end, upper) in zip(r["cuts"], mapping):
    foot = r["trace"](xy, co, ci, sign)
    depth = abs(co-foot)*m
    plan_width = abs(ci-foot)*m
    assert abs(plan_width-1.9) <= 0.1
    with (HERE / f"profil-c-{name}.csv").open() as f:
        field = [(float(row["d_od_nove_paty_m"]), float(row["z_od_Z_REF_m"])) for row in csv.DictReader(f)]
    rows = [(x+depth, z) for x, z in field]
    z = dict(field)[0]
    old = blind(rows, 0)
    new = blind(rows, depth, upper)
    rendered = ""
    if id_ is not None:
        key = f"{id_}-hradba-lic-0-0"
        view = env[view_name]
        shp = LineString(points(after[key]))
        w0, w1 = width(LineString(points(before[key])), view, 6), width(shp, view, 6)
        assert abs(w0-w1) <= 0.02 and abs(w0-abs(ci-co)*m) <= 0.02
        rendered = f"{w0:.3f} → {w1:.3f}"
        for h in (upper, upper-0.08) + ((2.5, 2.42) if ground_id else ()):
            assert any(abs(y-view(0, h)[1]) < 0.05 for _, y in shp.coords)
        if ground_id:
            w = width(shp, view, 1)
            assert abs(w - plan_width) <= 0.1 and abs(w - 1.9) <= 0.1
            g = points(after[ground_id])[end]
            world_z = (view(0, 0)[1] - g[1])/(view(0, 0)[1] - view(0, 1)[1])
            err = abs(world_z-z)
            assert err <= 0.1 and shp.distance(Point(g))*m <= 0.1
            rendered += f" | {plan_width:.3f}/{w:.3f} | {err:.3f}"
        else:
            assert abs(width(shp, view, 3.8) - (plan_width+w0)/2) <= 0.02
            rendered += f" | {plan_width:.3f}/ořez | —"
    else:
        rendered = f"jen měření {abs(ci-co)*m:.3f} | {plan_width:.3f}/průmět | —"
    print(f"{name} | {rendered} | {old:.2f} → {new:.2f} m (výška terénu u paty {z:+.3f} m)")
for wall, ground in (("pohled-hradba", "p-teren"), ("rez-hradba", "t-teren")):
    polygon = LineString(points(after[f"{wall}-lic-0-0"]))
    line = points(after[ground])
    diff = max(polygon.distance(Point(x, y))*m for x, y in line if polygon.bounds[0] < x < polygon.bounds[2])
    assert diff <= 0.1
    print(f"{wall}: max. mezera průmětu nad zemní čarou {diff:.4f} m")
print(f"Parapety knihovny: {env['H_SILL']-4.5:.2f} m nad horní římsou a {env['H_SILL']-2.5:.2f} m nad spodní.")
assert abs(env['H_SILL']-4.5 - 0.3) < 1e-9
