"""R2-1b: headroom of the turret stair from the ground to the +3.8 landing. Pure calculation, no generator.
Angles in deg in (u, v), growing = direction of climb. Values of R2-1: landing, flight above, soffit, doors.
A flight of n risers has n - 1 treads; the last riser arrives at the landing edge."""
import math
SOFFIT, NEED, TREAD = 0.2, 2.0, 0.22            # thickness under a tread, headroom, least tread (m)
RW = 6.1 * 0.12                                 # radius of the walking line (m)
LAND0, LAND1, H = -26.0, 156.0, 3.8
UP_STEP, UP_RISE = 18.5, (7.0 - H) / 14         # flight above the landing (R2-1)
DOOR0, DOOR1, LINTEL = 100.0, 150.7, 2.1        # courtyard door as angles at the inner face
def inside(th, a, b): return (th - a) % 360 <= (b - a) % 360
def surfaces(th, start, sweep, n, base, entry):
    """walking surfaces over the angle th: (height, name)"""
    out = []
    if entry and inside(th, entry[0], entry[1]): out.append((base, 'vstup'))
    s = (th - start) % 360
    while s < sweep - 1e-9:
        if s > 1e-9: out.append((base + math.ceil(s / sweep * (n - 1) - 1e-9) * (H - base) / n, f'rameno s={s:.0f}'))
        s += 360
    if inside(th, LAND0, LAND1): out.append((H, 'podesta'))
    u = (th - LAND1) % 360
    if 1e-9 < u <= 14 * UP_STEP: out.append((H + math.ceil(u / UP_STEP - 1e-9) * UP_RISE, f'horni u={u:.0f}'))
    return sorted(out)
def check(start, sweep, n, base=0.0, entry=(DOOR0, DOOR1), lintel=LINTEL, show=False):
    worst, door, bad = (99, None), (99, None), []
    for k in range(3600):
        th = k / 10 + 0.05
        sf = surfaces(th, start, sweep, n, base, entry)
        for (h0, a), (h1, b) in zip(sf, sf[1:]):
            if a.startswith('horni'): continue           # above the landing: checked in R2-1
            head = h1 - SOFFIT - h0
            if head < worst[0]: worst = (head, (round(th, 1), a, round(h0, 2), b, round(h1, 2)))
            if head < NEED - 1e-9: bad.append((th, a.split()[0], b.split()[0], head))
        if inside(th, DOOR0, DOOR1):                      # everything that crosses the doorway above its floor
            for h, a in sf:
                if a != 'vstup' and not (a.startswith('rameno') and h - base < 0.5) and h - SOFFIT - lintel < door[0]:
                    door = (h - SOFFIT - lintel, (round(th, 1), a, round(h, 2)))
    tread = math.radians(sweep / (n - 1)) * RW
    if show:
        print(f'  vysek {n} stupnu po {(H - base) / n:.3f} m, {n - 1} naslapu po {sweep / (n - 1):.1f} deg = {tread:.3f} m')
        print(f'  nejmensi podchozi vyska {worst[0]:.2f} m: uhel, spodni plocha, +m, horni plocha, +m = {worst[1]}')
        print(f'  nad nadprazim +{lintel}: nejmensi rezerva {door[0]:+.2f} m {door[1]}')
        groups = {}
        for th, a, b, h in bad:
            g = groups.setdefault((a, b), [h, h, []]); g[0] = min(g[0], h); g[1] = max(g[1], h); g[2].append(th)
        for (a, b), (lo, hi, ths) in groups.items():
            print(f'  NEVYHOVUJE {a} pod "{b}": {lo:.2f} az {hi:.2f} m, v uhlovem rozsahu {len(ths) / 10:.0f} deg')
    check.head = worst[0]
    return worst[0] >= NEED - 1e-9 and door[0] >= -1e-9 and tread >= TREAD - 1e-9
print('A) zadani mastera: od 151 deg, 543 deg, 30 stupnu')
ok = check(151.0, 543.0, 30, show=True); print('  vyhovuje:', ok)
print('  vyska otacky', round(3.8 * 360 / 543, 2), 'm')
print('B) tyz tvar, jiny pocet stupnu a zacatek (rovnomerne rameno koncici u 334 deg, delka 1 az 2 otacky)')
cnt, best, passing = 0, (0, None), 0
for st in range(140, 201, 2):
    sw = float((334 - st) % 360 + 360)
    for n in range(17, 46):
        check(float(st), sw, n, lintel=0.0); cnt += 1          # headroom only: lintel and tread not required
        passing += check.head >= NEED - 1e-9
        best = max(best, (check.head, (st, sw, n)))
print(f'  zkouseno {cnt} kombinaci: podchozi vysku splni {passing}; nejlepsi {best[0]:.2f} m (zacatek, delka, stupnu) {best[1]}')
print('C) navrh: prah dveri do dvora +1,5, uvnitr rovny vysek 100-156 deg a 10 stupnu 156 -> 334 deg')
for lint in (3.3, 3.5):
    ok = check(156.0, 178.0, 10, base=1.5, entry=(DOOR0, 156.0), lintel=lint, show=False)
    print(f'  nadprazi +{lint}: nejmensi podchozi vyska {check.head:.3f} m, vyhovuje {ok} | svetla vyska dveri {lint - 1.5:.2f} | '
          f'nad otvorem do spodku podesty {3.6 - lint:.2f}, do spodku tramu {3.55 - lint:.2f}')
check(156.0, 178.0, 10, base=1.5, entry=(DOOR0, 156.0), lintel=3.3, show=True)
print('  rozsah prahu: nejvys', round(3.6 - NEED, 2), '| nejniz pri 10 stupnich po 0,23:', round(3.8 - 10 * 0.23, 2))
print('  venkovni schody: 7 stupnu po', round(1.5 / 7, 3), 'm, delka pri naslapu 0,26 m:', round(6 * 0.26, 2), 'm + podesta 0,9 m')
