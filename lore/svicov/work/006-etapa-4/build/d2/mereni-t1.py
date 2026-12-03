"""Kontrola K7 bez extrapolace; výstup v metrech od vnější paty."""
from pathlib import Path
import math
import os
import runpy
import sys
import tempfile

from shapely.geometry import LineString, Point

here = Path(__file__).resolve().parent
os.chdir(here.parents[3] / "maps/nastroje")
sys.path.insert(0, ".")
os.environ.update(ETAPY="etapa4.py", E4_MODULES="jadro,predhradi,jadro_patro,predhradi_patro,t1")
with tempfile.TemporaryDirectory(dir=here) as tmp:
    sys.argv = ["draw.py", "../../work/007-hradby-teren/build/teren-c.excalidraw", f"{tmp}/v4.excalidraw"]
    g = runpy.run_path("draw.py", run_name="__main__")

outer, walls, stair, hole, doors, symbols, windows, route = g["_t1_build"]()
along, unit, m = g["_along"], g["_unit"], g["UNIT_M"]
base, eye, sill = g["T1_FLOOR"], g["T1_EYE"], g["T1_SILL"]
profile, els = g["_t1_profile"], g["els"]
addition = g["_curtain_addition"]()


def toe(p, n, outside):
    """Rozšíření paty na vnější straně; dovnitř nevystupuje."""
    if not outside:
        return 0.0
    end = Point(along(p, n, 14))
    hit = LineString([p, end]).intersection(addition)
    return 0.0 if hit.is_empty else (14 - hit.distance(end)) * m


def visible(points, foot, front, depth):
    """První střet nejstrmějšího paprsku s lineárně rekonstruovaným terénem."""
    slope = (eye - front) / depth
    for (x0, z0), (x1, z1) in zip(points, points[1:]):
        if x1 <= foot:
            continue
        a = max(x0, foot)
        za = z0 + (z1 - z0) * (a - x0) / (x1 - x0)
        da, db = front - slope * a - za, front - slope * x1 - z1
        if da <= 0:
            return ("≤" if a == points[0][0] and foot < a else "="), max(0, a - foot)
        if db <= 0:
            return "=", a - foot + (x1 - a) * da / (da - db)
    return None


def ref_face(p, n):
    """Promítni referenční stanici na líc v3; od koruny měř jako u otvoru."""
    end = Point(along(p, n, 10))
    r = LineString([end, along(p, n, -10)])
    hit = r.intersection(g["CURTAIN_CROWN"])
    return along(p, n, 10 - hit.distance(end))


def oblique(p, tangent, n, ends):
    """Prohledej skutečný otvor SV; oko je v ose, azimut po 1°, + k jihovýchodu."""
    behind = g["T1_EYE_BACK"] + g["T1_WALL"]
    e = along(p, n, -behind / m)
    half = .5 * math.dist(*ends) * m
    limit = math.floor(math.degrees(math.atan(half / behind)))
    results = []
    for angle in range(-limit, limit + 1):
        a = math.radians(angle)
        direction = tuple(math.cos(a) * u + math.sin(a) * v for u, v in zip(n, tangent))
        line = LineString([e, along(e, direction, 16)])
        q = line.intersection(outer.boundary)
        if q.geom_type != "Point" or q.is_empty:
            continue
        start = (q.x, q.y)
        if abs(sum((u-v)*w for u, v, w in zip(start, p, tangent))) * m > half:
            continue
        f = toe(start, direction, True)
        terrain = profile(els, start, direction)
        result = visible(terrain, f, sill, math.dist(e, start) * m)
        if result is not None:
            results.append((result[1], angle, result, f, terrain, start))
    assert results, "SV bez průsečíku i při šikmém profilu"
    return min(results, key=lambda a: a[0])


references = {
    # Nejbližší nezvýšený úsek na téže straně. Dvorní pohled je z vnitřního líce.
    "SV": ((186, -295.5), (-0.145, -0.989), "K05 vně"),
    "JV": ((197.3, -207.2), (.617, .787), "K13 vně"),
    "JZ": ((194.1, -204.0), (.617, .787), "K13 vně"),
    "vjezd": ((184.0, -287.0), (-.145, .989), "K05 dovnitř"),
    "dvůr": ((181.5, -191.0), (-.952, -.306), "K12 dovnitř"),
    "G2": ((181.5, -191.0), (-.952, -.306), "K12 dovnitř"),
}
def fmt(res):
    return "bez průsečíku ve vzorku" if res is None else f"{res[0]} {res[1]:.3f}"

for name, p, tangent, n, ends in windows:
    raw, n0, which = references[name]
    n0 = unit((0, 0), n0)
    ref = ref_face(raw, n0)
    ext = name in ("SV", "JV", "JZ")
    f, f0 = toe(p, n, ext), toe(ref, n0, ext)
    a, b = profile(els, p, n), profile(els, ref, n0)
    depth = g["T1_EYE_BACK"] + g["T1_WALL"]
    if name in g["T1_SPLAY"]:
        edge = g["T1_EYE_BACK"] + g["T1_SPLAY_LIP"]
        front = eye - (eye - base) * depth / edge
        assert front >= base - g["T1_SPLAY_DROP"], "špaleta zakrývá paprsek"
        measured = visible(a, f, front, depth)
        print(f"{name}: hrana +{base:.2f} {g['T1_SPLAY_LIP']:.2f} m od vnitřního líce;"
              f" paprsek na vnějším líci +{front:.3f} m")
    elif name == "SV":
        normal = visible(a, f, sill, depth)
        _, angle, measured, f, a, start = oblique(p, tangent, n, ends)
        print(f"SV: kolmo {fmt(normal)}; nejlepší změřený šikmý profil {angle:+}°,"
              f" výstup na vnějším líci ({start[0]:.3f}; {start[1]:.3f}) j.")
    else:
        measured = visible(a, f, sill, depth)
    compared = visible(b, f0, base, .6)
    delta = "nelze určit"
    if measured and compared and measured[0] == compared[0] == "=":
        delta = f"{measured[1] - compared[1]:+.3f}"
    elif measured and compared and measured[0] == "≤" and compared[0] == "=":
        delta = f"≤ {measured[1] - compared[1]:+.3f}"
    print(f"{name}: otvor ({p[0]:.2f}; {p[1]:.2f}) j., pata {f:.3f}, prof. {len(a)}, výhled {fmt(measured)};"
          f" v3 {which} ({ref[0]:.2f}; {ref[1]:.2f}) j., pata {f0:.3f}, prof. {len(b)}, výhled {fmt(compared)};"
          f" rozdíl {delta} m")
    print("  vrstevnice T1:", [(round(d, 2), round(z, 2)) for d, z in a[:6]],
          "v3:", [(round(d, 2), round(z, 2)) for d, z in b[:6]])
    if name in g["T1_SPLAY"]:
        assert measured and compared and compared[0] == "=" and measured[1] - compared[1] <= .5, name
    if name == "SV":
        # Jen návrh pro mastera: přesun k severnímu zlomu a hlubší zásah do zdiva.
        first, last = (199.39, -293.82), (242.13, -244.72)
        probe = along(first, tangent, 0.10 * math.dist(first, last))
        q = LineString([along(probe, n, -5), along(probe, n, 5)]).intersection(outer.boundary)
        cand = (q.x, q.y)
        lip = .15
        front = eye - (eye - base) * depth / (g["T1_EYE_BACK"] + lip)
        trial = visible(profile(els, cand, n), toe(cand, n, True), front, depth)
        print(f"SV, nenakreslená varianta u zlomu ({cand[0]:.2f}; {cand[1]:.2f}) j.:"
              f" hrana +{base:.2f} {lip:.2f} m od vnitřního líce;"
              f" paprsek na vnějším líci +{front:.3f} m, výhled {fmt(trial)}")

# Osa vjezdu: po 0,10 m proměř svislé i vodorovné zorné pole, pak průnik
# s knihami c1 v +3,8. Výšku cesty odvozujeme jen mezi průsečíky s vrstevnicemi.
road = LineString(g["ROAD_PTS"])
section = g["_t1_contours"](els, road)
room_v = g["_p2build"]()["room_v"]
for name, p, tangent, n, ends in windows:
    if name not in ("vjezd", "G2"):
        continue
    eye_xy = along(p, n, -.8 / m)
    half = .5 * math.dist(*ends) * m
    total = admitted = blocked = 0
    open_samples = []
    for i in range(math.floor(road.length * m / .10)):
        dist = i * .10
        q = road.interpolate(dist / m)
        if not (125 <= q.x <= 206 and -260 <= q.y <= -230):
            continue
        z = next((z0 + (z1-z0) * (dist-x0)/(x1-x0)
                  for (x0,z0), (x1,z1) in zip(section, section[1:]) if x0 <= dist <= x1), None)
        if z is None:
            continue
        total += 1
        dx, dy = (q.x - eye_xy[0]) * m, (q.y - eye_xy[1]) * m
        ahead, side = dx*n[0] + dy*n[1], dx*tangent[0] + dy*tangent[1]
        if ahead <= .8 or abs(side * .8 / ahead) > half or eye - (eye-z)*.8/ahead < sill:
            continue
        admitted += 1
        t = (eye - 3.8) / (eye - z)
        f = (eye_xy[0] + dx/m*t, eye_xy[1] + dy/m*t)
        if room_v.covers(Point(f)):
            blocked += 1
        else:
            open_samples.append((round(q.x, 2), round(q.y, 2), round(z, 2)))
    print(f"Cesta, otvor {name}: {total} výškově podložených vzorků, {admitted} projde ostěním,"
          f" {blocked} z nich zakryje patro c1, zbytek (první, poslední)"
          f" {open_samples[:1]} {open_samples[-1:]}")

for (name, end, inner, _, away, _), (_, h, across, _, width) in zip(doors, symbols):
    mid = along(h, across, width / 2)
    approach = LineString([mid, along(mid, away, -.5 / m)]).buffer(.4 / m, cap_style=2)
    print(f"Podesta {name} 0,80 × 0,50 m: mimo korunu"
          f" {approach.difference(g['CURTAIN_CROWN']).area*m*m:.4f} m²")
print(f"C1 schody: {(base-g['T1_LOWER'])/15:.4f} m výška stupně, 14 nášlapů × 0,20 m;"
      f" světlá výška pod podlahou u 3. nášlapu {(base - .35) - (g['T1_LOWER'] + 3*(base-g['T1_LOWER'])/15):.3f} m")
