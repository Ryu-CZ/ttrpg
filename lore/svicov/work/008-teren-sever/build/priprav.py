"""Vytvoří izolované pracovní generátory a patch pro mastera (bez zápisu do maps/)."""
from pathlib import Path
import difflib
import shutil

here = Path(__file__).resolve().parent
src = here.parents[2] / "maps/nastroje"
dst = here / "generator"
dst.mkdir(exist_ok=True)
for path in src.glob("*.py"):
    shutil.copyfile(path, dst / path.name)
shutil.copyfile(here / "sever.py", dst / "sever.py")

def replace(name, *pairs):
    path = dst / name
    text = path.read_text()
    for before, after in pairs:
        assert text.count(before) == 1, (name, before)
        text = text.replace(before, after)
    path.write_text(text)

replace("kopec.py",
    ("import sraz\n","import sraz\nimport sever\n"),
    ("+ bilinear difference of layer 8.", "+ bilinear difference of layer 8, followed by the local northern grade (008)."),
    ("        self.bluff = None", "        self.bluff = None\n        self.north_final = False"),
    ("        return self.bluff.solve(X0, Y0, D, G1)", """        field = self.bluff.solve(X0, Y0, D, G1)
        self.north_final = True
        self.north_base = field
        return [[self.north_grade(z, (X0+i*D, Y0+j*D)) for i, z in enumerate(row)]
                 for j, row in enumerate(field)]

    def north_grade(self, h, p):
        return sever.grade(h, p, *FOOT_NW, NW_AXIS, frame,
                           lambda q: self.bluff.S.nearest(q)[0], self.bluff.S.far)"""),
    ("        return h + self._at(self.bluff.grid, p) if self.bluff and self.bluff.grid else h    # layer 8 after solve()",
     """        if self.bluff and self.bluff.grid:
            h += self._at(self.bluff.grid, p)
        return self.north_grade(h, p) if self.north_final else h"""),
)
replace("terrain.py",
    ("json.dump(d, open(OUT", """    # Exact grid subset for stage-4 sections, including the amended north flank.
    x0, x1, y0, y1 = kopec.sever.BOUNDS
    i0, i1 = math.floor((x0-X0)/D), math.ceil((x1-X0)/D)
    j0, j1 = math.floor((y0-Y0)/D), math.ceil((y1-Y0)/D)
    d['svicov_hill']['north_ground'] = [X0+i0*D, Y0+j0*D, D,
                                      [row[i0:i1+1] for row in grid[j0:j1+1]]]
json.dump(d, open(OUT"""),
)
replace("etapa4_rezy_d.py", (
"""    # Mřížka 007b odpovídá terénu c (ověřeno v teren-c.py); dlaždice
    # curtain_ground sahá jen do x = 29 j., tudíž K05 a stáje nepokrývá.
    grid = np.load(Path(os.environ["ETAPY"]).resolve().parents[2] /
                   "work/007-hradby-teren/build/mrizka-b-po.npy")

    def ground(x, y):
        u, v = (x + 230) / 2, (y + 460) / 2
        i, j = int(u), int(v)
        r, s = u - i, v - j
        return float((1-s)*((1-r)*grid[j, i] + r*grid[j, i+1]) +
                     s*((1-r)*grid[j+1, i] + r*grid[j+1, i+1]) - HILL["z_ref"])""",
"""    # 008 dodává přesnou dlaždici severní opravy; vně ní platí mřížka 007b.
    grid = np.load(Path(os.environ["ETAPY"]).resolve().parents[2] /
                   "work/007-hradby-teren/build/mrizka-b-po.npy")
    north = HILL.get("north_ground")
    if north:
        nx, ny, nd, ng = north
        ng = np.asarray(ng)

    def ground(x, y):
        field, x0, y0, step = grid, -230, -460, 2
        if north and nx <= x < nx + nd*(ng.shape[1]-1) and ny <= y < ny + nd*(ng.shape[0]-1):
            field, x0, y0, step = ng, nx, ny, nd
        u, v = (x-x0)/step, (y-y0)/step
        i, j = int(u), int(v)
        r, s = u-i, v-j
        return float((1-s)*((1-r)*field[j, i] + r*field[j, i+1]) +
                     s*((1-r)*field[j+1, i] + r*field[j+1, i+1]) - HILL["z_ref"])""",
))
patch = []
for name in ("kopec.py", "terrain.py", "sever.py", "etapa4_rezy_d.py"):
    before = (src / name).read_text() if (src / name).exists() else ""
    after = (dst / name).read_text().replace("        self.north_base = field\n", "")
    patch.extend(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
                 f"a/maps/nastroje/{name}" if before else "/dev/null", f"b/maps/nastroje/{name}"))
(here / "generator-008.patch").write_text("".join(patch))
replace("etapa4_rezy_d.py", ('Path(os.environ["ETAPY"]).resolve().parents[2]',
                            f'Path({str(here.parents[2])!r})'))
