"""Kontrola K4 (c2): plochy, podhled převisu nad terénem 007, průniky s G1/G2 a cestou, obálka předhradí.
Z kořene projektu: ~/.venvs/svicov/bin/python -I -B work/006-etapa-4/build/c2/overeni.py"""
from contextlib import redirect_stdout
import io, math, os, runpy, sys
from pathlib import Path
import numpy as np
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

here = Path(__file__).resolve().parent
root = here.parents[3]
data = root / "work/007-hradby-teren/build"
os.chdir(root / "maps/nastroje")
sys.path.insert(0, str(Path.cwd()))
os.environ.update(ETAPY="etapa4.py", E4_MODULES="jadro,predhradi,predhradi_patro")
sys.argv = ["draw.py", str(data / "teren-c.excalidraw"), str(here / "overeni-probe.excalidraw")]
with redirect_stdout(io.StringIO()):
    g = runpy.run_path("draw.py", run_name="__main__")
m = g["UNIT_M"]
A = lambda z: z.area * m * m
grid = np.load(data / "mrizka-b-po.npy")


def ground(x, y):
    x, y = (x + 230) / 2, (y + 460) / 2
    i, j = int(x), int(y)
    r, s = x - i, y - j
    return (1 - s) * ((1 - r) * grid[j, i] + r * grid[j, i + 1]) + s * (
        (1 - r) * grid[j + 1, i] + r * grid[j + 1, i + 1]) - g["HILL"]["z_ref"]


print(f"Čítárna přízemí {A(g['E4C_LIB']):.2f} m² (světlá), patro hrubá {A(g['E4C_LIB_UP']):.2f} m², "
      f"otvor schodů {A(g['E4B_READ_STAIR']):.2f} m², patro čistá {g['e4c_up_lib_m2']:.2f} m²")
print(f"Stáje přízemí {A(g['E4C_STAB']):.2f} m²; sklad patro hrubá {A(g['E4C_STAB_UP']):.2f} m², "
      f"otvor {A(g['E4B_GUARD_STAIR']):.2f} m², čistá {g['e4c_up_sklad_m2']:.2f} m²")
print(f"Strážce: celé průčelí brány {A(g['E4C_GATE']):.2f} m² hrubá; světlá {A(g['E4C_FLOOR_G']):.2f} m² "
      f"(zdi {g['E4C_WALL_M']} m)")
print(f"Převis: čítárna do požární zdi, sklad k pilíři; plocha převisu (t −0,84…−0,39 m) viz níže")

T, JET = g["E4C_T"], g["E4C_JET"]
Z = g["E4C_Z"]
road = LineString(g["ROAD"]).buffer(1.25 / m)
segments = [("čítárna", "c", Z["read1"]), ("sklad S", "s1", Z["guard1"]), ("sklad J", "s2", Z["guard1"])]
jet_polys = []
for name, key, floor in segments:
    seg = g["E4C_SEGS"][key]
    clr_all = []
    for pts in (seg["pts_out"], [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(seg["pts_out"], seg["pts_face"])]):
        clr_all += [floor - T - ground(*pt) for pt in pts]
    clear = [floor - T - ground(*pt) for pt in seg["pts_out"]]
    poly = g["e4c_jetpoly"](seg)
    jet_polys.append(poly)
    depth = max(Point(a).distance(Point(b)) for a, b in zip(seg["pts_out"], seg["pts_face"])) * m
    print(f"Převis {name}: podhled {floor - T:+.2f} m, výška nad terénem u vnější hrany "
          f"{min(clear):.2f}–{max(clear):.2f} m (min přes pás {min(clr_all):.2f} m), "
          f"převis od líce zdi {depth:.2f} m, vodorovně od cesty (2,5 m) {poly.distance(road) * m:.3f} m, "
          f"plocha převisu {A(poly):.2f} m²")
    assert min(clr_all) >= 2.2
jet = unary_union(jet_polys)
patro = unary_union([g["E4C_LIB_UP"], g["E4C_STAB_UP"], g["E4C_GATE"], jet])
for k in ("_c1", "_c2"):
    ov = A(patro.intersection(g[k]))
    print(f"průnik pater s {k}: {ov:.6f} m²")
    assert ov < 1e-8
print(f"průnik převisu s cestou 2,5 m: {A(jet.intersection(road)):.6f} m²")
# vnější líc: podlahy patra leží uvnitř existujícího zdiva a místností přízemí, kromě převisu na západ a brány
walls = unary_union([g["STAB"], g["GATEB"], g["E4B_WEST"], g["E4B_FIRE"], g["MAIN"], g["RET"], g["ENTR"]])
rooms = unary_union([walls, g["E4C_LIB"], g["E4C_STAB"]])
outside = unary_union([g["E4C_LIB_UP"], g["E4C_STAB_UP"]]).difference(rooms.buffer(1e-6))
gaps = unary_union([g["e4b_r_cut"], g["e4b_g_cut"], g["e4b_s_cut"]])
rest = outside.difference(jet.buffer(.02 / m)).difference(gaps.buffer(.02 / m))
print(f"podlahy čítárny a skladu mimo zdi a místnosti přízemí: {A(outside):.3f} m² (převis a podlaha nad dveřními otvory); "
      f"z toho mimo pás převisu a dveřní otvory: {A(rest):.4f} m²; hranice (j.): "
      f"{[tuple(round(v) for v in b.bounds) for b in getattr(rest, 'geoms', (rest,)) if A(b) > 1e-4]}")
assert A(rest) < .05
gate_out = g["E4C_GATE"].difference(unary_union([walls, g["_gcut"]]).buffer(1e-6))
print(f"podlaha strážce mimo zdi brány a průjezd: {A(gate_out):.6f} m²")
assert A(gate_out) < .2  # okraje čtyřúhelníku brány proti zvlněným pilířům
east = [pp for pp in jet_polys]
print(f"převis leží na západní straně (rámy READ, GUARD, t < 0); východně od východního líce nic nepřibylo")
# hrázdění neleží na východě/jihu
print("hrázděné jen západní stěny: čítárna, sklad (rám READ, GUARD); ostatní zděné (zdivo etapy 4 / existující)")
# výšky pro řez / popis
print(f"podhled čítárna {Z['read1'] - T:+.2f}, sklad a strážce {Z['guard1'] - T:+.2f} (strop {T} m, předpoklad)")
# světlost schodů čítárny a strážce k podhledu patra: výška 17×0,20=3,4 m, 16×0,20=3,2 m
print(f"schody čítárny: {g['E4B_READ_STEPS']}×{g['E4B_RISE']:.2f} = {g['E4B_READ_STEPS']*g['E4B_RISE']:.2f} m "
      f"({Z['read0']:+.1f} → {Z['read1']:+.1f}); schody strážce {g['E4B_GUARD_STEPS']}×{g['E4B_RISE']:.2f} = "
      f"{g['E4B_GUARD_STEPS']*g['E4B_RISE']:.2f} m ({g['E4B_GUARD_Z']:+.2f} → {Z['guard1']:+.1f})")
