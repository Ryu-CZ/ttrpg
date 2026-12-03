"""Overlay of Gothic building variants on the key plan v1 (proposal, not canon).
Coordinates are in the pre-scale units of svicov-tom-plan.excalidraw (about 0.1 m),
multiplied by SC=4 for the scaled key version."""
import json, sys, zlib

BASE, OUTDIR = sys.argv[1], sys.argv[2]
SC = 4.0
digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'

class Keys:
    def __init__(self, p): self.p, self.n = p, 0
    def __call__(self):
        self.n += 1
        if self.n % 62 == 0: self.n += 1
        return self.p + digits[self.n // 62] + digits[self.n % 62]

def common(id_, x, y, w, h, key):
    return {"id": id_, "x": x, "y": y, "width": w, "height": h, "angle": 0, "frameId": None,
            "index": key, "seed": zlib.crc32(id_.encode()) % 2**31, "version": 1,
            "versionNonce": zlib.crc32((id_ + 'v').encode()) % 2**31, "isDeleted": False,
            "boundElements": [], "updated": 1796100000000, "created": 1796100000000,
            "link": None, "locked": False, "groupIds": ["goticke-navrhy"], "opacity": 100}

def poly(id_, pts, key, color, dashed=False, closed=True, sw=3):
    pts = [(x * SC, y * SC) for x, y in pts]
    if closed: pts = pts + [pts[0]]
    x0, y0 = pts[0]; xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    e = common(id_, x0, y0, max(xs) - min(xs), max(ys) - min(ys), key)
    e.update({"type": "line", "strokeColor": color, "backgroundColor": "transparent",
              "fillStyle": "solid", "strokeWidth": sw, "strokeStyle": "dashed" if dashed else "solid",
              "roughness": 0, "roundness": None,
              "points": [[round(x - x0, 2), round(y - y0, 2)] for x, y in pts],
              "startBinding": None, "endBinding": None, "startArrowhead": None, "endArrowhead": None,
              "polygon": closed})
    return e

def text(id_, x, y, s, fs, key, color):
    lines = s.split('\n')
    e = common(id_, x * SC, y * SC, max(len(l) for l in lines) * fs * SC * 0.55, len(lines) * fs * SC * 1.25, key)
    e.update({"type": "text", "strokeColor": color, "backgroundColor": "transparent",
              "fillStyle": "solid", "strokeWidth": 1, "strokeStyle": "solid", "roughness": 0,
              "roundness": None, "text": s, "fontSize": fs * SC, "fontFamily": 5, "textAlign": "left",
              "verticalAlign": "top", "containerId": None, "originalText": s, "lineHeight": 1.25,
              "autoResize": True})
    return e

def ellipse_pts(cx, cy, r, n=24):
    import math
    return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)]

GOT = "#1971c2"     # Gothic buildings (proposal)
SVC = "#e8590c"     # kitchen / fire
WAT = "#0c8599"     # water
RES = "#868e96"     # reserve for later

# shared geometry (inner faces of the Romanesque walls, read from the plan)
PALACE_N = [(-18, -249), (45, -307), (192, -286), (176, -226), (117, -233)]     # N palace, S face on the remnant wall
WING_W = [(-90, -124), (-25, -242), (-18, -249), (32, -243), (-27.5, -124)]      # W wing up to the remnant cross walls
N_EAST = [(117, -233), (125, -297), (192, -286), (176, -226)]                     # building on the remnant wall near the inner gate
N_WEST = [(-18, -249), (45, -307), (92, -301), (86, -256), (32, -243)]
KITCHEN_S = [(85, -108), (146.5, -108), (134, -66), (133, -40), (85, -40)]
CISTERN = ellipse_pts(18, -150, 18)

def tower_arc(a0, a1, n=10, gap=1.0):
    import math
    c, rx, ry = (30.9, 36.7), 80.6 + gap, 84.4 + gap      # outer face of the round tower (walls.py)
    return [(c[0] + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
             c[1] + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]

# Igor's workshop: lean-to between the tower and the east wall, grown into the alchemy workshop
WORKSHOP = [(85, -40), (133, -40), (132.5, 30)] + tower_arc(-4.5, -47.9)

VARIANTS = {
 'A': ("Varianta A – severní knihovní palác", [
    (PALACE_N, GOT, False, "knihovní palác: sál knihovny v patře;\npřízemím vede průjezd od vnitřní brány", (30, -292)),
    (WING_W, GOT, False, "západní křídlo\npísárna, čítárna", (-62, -190)),
    (KITCHEN_S, SVC, False, "kuchyně a síň\n(společný oheň),\nčasem ubikace", (88, -98)),
    (WORKSHOP, SVC, False, "Igorova\ndílna\n(alchymie,\nsvíce)", (104, -34)),
    (CISTERN, WAT, False, "cisterna", (3, -155)),
 ], [("věž: Ramonovo první obydlí\na pracovna, krb", (-20, 0))]),
 'B': ("Varianta B – západní palác, knihovna ve věži", [
    (WING_W, GOT, False, "západní palác\nsíň, písárna\nv patře", (-62, -195)),
    (KITCHEN_S, SVC, False, "kuchyně a síň\n(společný oheň),\nčasem ubikace", (88, -98)),
    (WORKSHOP, SVC, False, "Igorova\ndílna\n(alchymie,\nsvíce)", (104, -34)),
    (N_WEST, RES, True, "rezerva pro\npozdější křídlo", (20, -290)),
    (CISTERN, WAT, False, "cisterna", (3, -155)),
 ], [("věž: Ramonovo první obydlí\na knihovna, krb", (-20, 0)), ("vstupní ulička zůstává volná", (100, -262))]),
}

base = json.load(open(BASE))
for name, (title, items, notes) in VARIANTS.items():
    d = json.loads(json.dumps(base))
    k = Keys('c0'); new = []
    for i, (pts, col, dash, label, lp) in enumerate(items):
        new.append(poly(f"got-{name}-{i}", pts, k(), col, dashed=dash))
        new.append(text(f"got-{name}-{i}-t", lp[0], lp[1], label, 6, k(), col))
    for j, (label, lp) in enumerate(notes):
        new.append(text(f"got-{name}-n{j}", lp[0], lp[1], label, 6, k(), GOT))
    new.append(text(f"got-{name}-titul", -200, 200, title + "\n(návrh, není kánon)", 9, k(), GOT))
    d['elements'] += new
    ix = [e['index'] for e in d['elements']]
    assert ix == sorted(ix)
    out = f"{OUTDIR}/svicov-goticke-varianta-{name}.excalidraw"
    json.dump(d, open(out, 'w'), ensure_ascii=False, indent=1)
    print(out, len(new))
