"""Výšky a prahy skutečného vnějšího líce v1; bez zápisu, CSV/Markdown na stdout."""
import argparse
import csv
import hashlib
import io
import json
import math
import sys
from contextlib import redirect_stdout
from pathlib import Path

from shapely.geometry import LineString, Point, Polygon

ROOT = Path(__file__).resolve().parents[3]
TOOLS = ROOT / "maps/nastroje"
SCALE = 0.12
OFFSETS = (0, 2, 5, 10)
STEP = 0.25
PARAMS = "t=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4 south=1 hill=1"
V1 = "90a252d8e4452c99e68cc7e7bfd7ffd74d31b02805d9451e5d7666b511db0125"


def terrain(old=True):
    path = TOOLS / "terrain.py"
    source, end, _ = path.read_text().partition("# --- path profile check ---")
    assert end
    env = {"__file__": str(path)}
    saved = sys.argv
    sys.argv = [str(path), str(ROOT / "maps/svicov-tom-plan.excalidraw"), "/dev/null", *PARAMS.split()]
    if old:
        sys.argv.append("hradby_old=1")
    sys.dont_write_bytecode = True
    try:
        # Zastavit před generováním výstupu, zachovat celý výpočet včetně korekcí a gridu.
        with redirect_stdout(io.StringIO()):
            exec(compile(source, str(path), "exec"), env)
    finally:
        sys.argv = saved
    return env


def wall_rings(path, sha256):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != sha256:
        raise ValueError(f"Nesouhlasí SHA-256: {path}")
    return {e["id"]: LineString([((e["x"] + x) / 4, (e["y"] + y) / 4) for x, y in e["points"]])
            for e in json.loads(data)["elements"] if e["id"].startswith("zdivo") and "-lic-" in e["id"]}


def walls():
    # Staničení K1 zůstává ukotvené k v1 před zesílením, i po vydání nové mapy.
    original = ROOT / "work/007-hradby-teren/build/pred-odevzdane/maps/svicov-plan-v1-jadro.excalidraw"
    rings = wall_rings(original, V1)
    # Zjednodušení o 1 jednotku odstraní kreslířskou nepravidelnost při určení
    # makroúseků, ale stanice se promítají zpět na skutečný líc.
    core = rings["zdivo-lic-2-0"]
    cv = list(core.simplify(1).coords)
    ret = rings["zdivo-operna-lic-2-0"]
    rv = list(ret.simplify(1).coords)
    r0, r1 = [rings[f"zdivo-operna-lic-{i}-0"] for i in (0, 1)]
    f0, f1 = [list(r.coords) for r in (r0, r1)]
    # Vnější líc RET běží na východě; oddělené drobné výběžky u
    # napojení evidujeme zvlášť, nikoli jako souvislou zeď přes mezery.
    specs = [
        ("K01", core, cv[0], cv[1]), ("K02", core, cv[1], cv[2]),
        ("K03", core, cv[2], cv[3]), ("K04", core, cv[3], cv[4]),
        ("K05", core, cv[4], cv[5]), ("K06", core, cv[5], cv[6]),
        ("K07", core, cv[6], cv[7]), ("K08", core, cv[7], cv[8]),
        ("K09", core, cv[8], cv[9]), ("V", core, cv[9], cv[25]),
        ("K10", core, cv[25], cv[26]), ("K11", core, cv[26], cv[27]),
        ("K12", core, cv[27], cv[28]), ("K13", core, cv[28], cv[29]),
        ("R01", r0, max(f0, key=lambda p: p[0]), min(f0, key=lambda p: p[1])),
        ("R02", r1, max(f1, key=lambda p: p[0]), min(f1, key=lambda p: p[1])),
        ("R03", ret, rv[4], rv[5]), ("R04", ret, rv[3], rv[4]),
    ]
    solids = [Polygon(r) for name, r in rings.items() if not name.endswith("zdivo-lic-2-1")]
    return specs, solids


def plus(p, v, s):
    return p[0] + v[0] * s, p[1] + v[1] * s


def unit(a, b):
    length = math.dist(a, b)
    return (b[0] - a[0]) / length, (b[1] - a[1]) / length


def points(g):
    if g.geom_type == "Point" and not g.is_empty:
        return [g]
    return [p for part in getattr(g, "geoms", ()) for p in points(part)]


def outside_foot(p, n, rim):
    if rim is None:
        return p
    ray = LineString([plus(p, n, -0.02), plus(p, n, 15)])
    hits = points(rim.intersection(ray))
    return max(hits, key=Point(ray.coords[0]).distance).coords[0] if hits else p


def profiles(spec, solids, h, rim=None):
    name, ring, a, b = spec
    t = unit(a, b)
    n = (-t[1], t[0])
    length = math.dist(a, b) * SCALE
    start, sweep = 0, 0
    if name == "V":
        cx, cy = 30.9, 36.7
        start = math.atan2(a[1] - cy, a[0] - cx)
        sweep = (start - math.atan2(b[1] - cy, b[0] - cx)) % math.tau
        length = 7.25 * sweep
    count = max(1, math.ceil(length / 1.0))
    rows = []
    for i in range(count):
        st = length * (i + 0.5) / count
        p = plus(a, t, st / SCALE)
        if name == "V":
            phi = start - sweep * st / length
            n = math.cos(phi), math.sin(phi)
            p = plus((cx, cy), n, 7.25 / SCALE)
        hits = points(ring.intersection(LineString([plus(p, n, -3), plus(p, n, 3)])))
        assert hits, (name, p)
        foot = min(hits, key=Point(p).distance).coords[0]
        if name.startswith("K"):
            foot = outside_foot(foot, n, rim)
        origin = Point(foot)
        probe = Point(plus(foot, n, 0.02))
        if any(pg.contains(probe) for pg in solids):
            occ = 0.0
        else:
            ray = LineString([probe, plus(foot, n, 10 / SCALE)])
            occ = min((seg.distance(origin) * SCALE
                       for pg in solids for g in [pg.intersection(ray)]
                       for seg in getattr(g, "geoms", (g,))
                       if seg.geom_type == "LineString" and seg.length > 0.04), default=math.inf)
        z = [h(plus(foot, n, j * STEP / SCALE)) for j in range(41)]
        grades = [(z[b * 4] - z[a * 4]) / (b - a) for a, b in zip(OFFSETS, OFFSETS[1:])]
        # Místní |sklon| přes 1m okno. První okno [0,1] přiřadíme patě;
        # další okna centru; hranice se vzorkují po 0,25 m.
        local = []
        for j in range(39):
            k = min(36, max(0, j - 2))
            if (k + 4) * STEP >= occ:
                break
            slope = abs(z[k + 4] - z[k])
            local.append("P" if slope < 0.15 else "S" if slope > 0.5 else "M")
        change = next(((j * STEP, v) for j, v in enumerate(local[1:], 1)
                       if v != local[j-1] and v != "M" and local[j:j+4] == [v] * 4), None)
        if rim is not None and local and local[0] == "S":
            change = (0.0, "S")
        flat = (next((j * STEP for j, v in enumerate(local) if v != "P"),
                     (len(local) - 1) * STEP) if local else 0)
        rows.append((st, *foot, occ, *[z[d * 4] for d in OFFSETS], *grades,
                     local[0] if local else "-", change, flat))
    return length, rows


def span(seq):
    seq = list(seq)
    if not seq:
        return "—"
    lo, hi = min(seq), max(seq)
    return f"{lo:.2f}" if abs(hi - lo) < 0.005 else f"{lo:.2f} až {hi:.2f}"


def report(data, as_csv):
    writer = csv.writer(sys.stdout, lineterminator="\n")
    if as_csv:
        writer.writerow("usek st_m x_j y_j zdivo_od_m z0_krok z2_krok z5_krok z10_krok s02_m_m s25_m_m s510_m_m trida_pata zlom_m trida_zlom plosina_od_zdi_m".split())
    else:
        print("| Úsek | A → B [j] | Délka [m] | n | z₀ [krok] | z₂ [krok] | z₅ [krok] | z₁₀ [krok] | s₀–₂ [m/m] | s₂–₅ [m/m] | s₅–₁₀ [m/m] | Pata P/M/S/? (n) | První zlom [m] (n) | Plošina >3 m (n; šířka [m]) | Průnik zdiva (n) |")
        print("|" + "---|" * 15)
    for spec, length, rows in data:
        name, _, a, b = spec
        if as_csv:
            for row in rows:
                br = row[-2] or ("", "")
                writer.writerow([name, *[round(v, 4) if math.isfinite(v) else "" for v in row[:11]], row[11], *br, row[-1]])
            continue
        def xy(p):
            return f"({p[0]:.1f}; {p[1]:.1f})"
        breaks = [f"{c}: {span(ds)} ({len(ds)})" for c in ("P", "S")
                  if (ds := [r[-2][0] for r in rows if r[-2] and r[-2][1] == c])]
        flat = [r[-1] for r in rows if r[-1] > 3]
        metrics = [span(r[i] for r in rows) for i in range(4, 11)]
        classes = "/".join(str(sum(r[11] == c for r in rows)) for c in "PMS-")
        print("| " + " | ".join([name, f"{xy(a)} → {xy(b)}", f"{length:.2f}", str(len(rows)),
                                 *metrics, classes, "; ".join(breaks) or "—",
                                 f"{len(flat)}; {span(flat)}" if flat else "—",
                                 str(sum(math.isfinite(r[3]) for r in rows))]) + " |")


def corners(data, env, rim=None):
    """Srovnání s rohem: izolinie protne vnější bisektor a odchází souběžně s oběma líci."""
    lines = [(z, LineString(line)) for z in range(-7, 13) for line in env["contour"](z)
             if len(line) > 2]
    print("roh,x_j,y_j,vrstevnice_krok,odsazeni_m,R_m,odchylka_od_licu_deg,shoda_prahu_na_obou_licich")
    starts = {s[2]: (s, rows) for s, _, rows in data}
    for s, length, left in data:
        name, _, a, b = s
        if b not in starts:
            continue
        (other, _, c, d), right = starts[b]
        u, v = unit(a, b), unit(c, d)
        if "V" in (name, other):
            radial = unit((30.9, 36.7), b)
            tangent = (radial[1], -radial[0])
            if name == "V":
                u = tangent
            else:
                v = tangent

        def angle(k, l):
            return math.degrees(math.acos(max(-1, min(1, sum(x*y for x,y in zip(k,l))))))

        if angle(u, v) < 10:
            continue
        n = unit((0, 0), (-u[1]-v[1], u[0]+v[0]))
        base = outside_foot(b, n, rim) if name.startswith("K") else b
        ray = LineString([base, plus(base, n, 10 / SCALE)])
        for z, line in lines:
            for p in points(line.intersection(ray)):
                st = line.project(p)
                reach = 2 / SCALE
                if st < reach or line.length - st < reach:
                    continue
                q, r = [line.interpolate(st + delta).coords[0]
                        for delta in (-reach, reach)]
                m = p.coords[0]
                v1, v2 = unit(m, q), unit(m, r)
                ra, rb = (-u[0], -u[1]), v
                err = min(max(angle(v1, ra), angle(v2, rb)), max(angle(v2, ra), angle(v1, rb)))
                near = 0.75 / SCALE
                tri = [line.interpolate(st - near).coords[0], m, line.interpolate(st + near).coords[0]]
                xy, xz, yz = (math.dist(tri[i], tri[j]) for i,j in ((0,1),(0,2),(1,2)))
                dx, dy = tri[0][0]-m[0], tri[0][1]-m[1]
                ex, ey = tri[2][0]-m[0], tri[2][1]-m[1]
                area2 = abs(dx*ey - dy*ex)
                radius = xy*xz*yz / (2*area2) * SCALE if area2 > 1e-10 else math.inf
                offset = p.distance(Point(base)) * SCALE
                expected = offset * sum(x*y for x,y in zip(n, (-u[1], u[0])))
                left_types = {r[-2][1] for r in left if length-r[0] <= 4 and r[-2] and abs(r[-2][0]-expected) <= 2}
                right_types = {r[-2][1] for r in right if r[0] <= 4 and r[-2] and abs(r[-2][0]-expected) <= 2}
                print(f"{name}/{other},{b[0]:.2f},{b[1]:.2f},{z},{offset:.2f},{radius:.2f},{err:.1f},{''.join(sorted(left_types & right_types))}")


def measure(env, folder=None, plan=None, sha256=None, selected_name=None, as_csv=False):
    specs, solids = walls()
    rim = None
    if plan is not None:
        rings = wall_rings(plan, sha256)
        rim = rings["zdivo-lic-2-0"]
        solids = [g for g in solids if not g.equals(Polygon(specs[0][1]))] + [Polygon(rim).buffer(0)]
    data = [(s, *profiles(s, solids, env["HF"], rim)) for s in specs
            if selected_name is None or s[0] == selected_name]
    if not data:
        raise ValueError(f"Neznámý úsek: {selected_name}")
    report(data, as_csv)
    if folder is not None:
        folder.mkdir(parents=True, exist_ok=True)
        for name, run in (("tabulka.md", lambda: report(data, False)),
                          ("stanice.csv", lambda: report(data, True)),
                          ("rohy.csv", lambda: corners(data, env, rim))):
            with (folder / name).open("w") as f, redirect_stdout(f):
                run()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--usek")
    parser.add_argument("--csv", action="store_true")
    parser.add_argument("--vse", action="store_true", help="tabulka, CSV a rohy v adresáři měření")
    parser.add_argument("--vystup", type=Path, help="adresář pro tabulku, stanice a rohy")
    parser.add_argument("--plan", type=Path, help="pracovní plán s novou patou a terénem 007; vyžaduje --sha256")
    parser.add_argument("--sha256")
    args = parser.parse_args()
    if bool(args.plan) != bool(args.sha256):
        parser.error("--plan a --sha256 se používají společně")
    folder = args.vystup or (Path(__file__).resolve().parent if args.vse else None)
    if folder and args.usek:
        parser.error("celý výstup nelze kombinovat s --usek")
    measure(terrain(old=args.plan is None), folder, args.plan, args.sha256, args.usek, args.csv)


if __name__ == "__main__":
    main()
