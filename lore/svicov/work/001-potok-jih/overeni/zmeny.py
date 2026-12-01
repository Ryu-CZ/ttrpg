"""Map of the changed terrain: mereni/zmenene-oblasti.png (new minus previous height; allowed zone)."""
import sys, math, subprocess
sys.dont_write_bytecode = True
from model import *
t, S, jih = load()
X0, X1, Y0, Y1, D = -230, 430, -460, 500, 3
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{X0-10} {Y0-60} {X1-X0+20} {Y1-Y0+150}" width="1100" height="{int(1100*(Y1-Y0+150)/(X1-X0+20))}" font-family="sans-serif"><rect x="-300" y="-600" width="900" height="1400" fill="white"/>']
for y in range(Y0, Y1, D):
    for x in range(X0, X1, D):
        p = (x + D / 2, y + D / 2)
        if not S.allowed(p): continue
        dh = S.H(p) - t['H'](p)
        a = min(1.0, abs(dh) / 12.0)
        c = (230, 230, 230) if abs(dh) <= 0.05 else tuple(int(230 + (v - 230) * (0.25 + 0.75 * a)) for v in ((200, 40, 40) if dh > 0 else (30, 90, 200)))
        o.append(f'<rect x="{x}" y="{y}" width="{D+0.3}" height="{D+0.3}" fill="rgb{c}"/>')
for poly in (t['CORE'], t['BAILEY'], t['GARDEN']):
    o.append(f'<polygon points="{" ".join(f"{x},{y}" for x,y in poly)}" fill="none" stroke="#000" stroke-width="1.5"/>')
o.append(f'<circle cx="{t["TOWER_C"][0]}" cy="{t["TOWER_C"][1]}" r="{t["TOWER_R"]}" fill="none" stroke="#000" stroke-width="1.5"/>')
pl = lambda pts_, st: o.append(f'<polyline fill="none" {st} points="' + ' '.join(f'{x},{y}' for x, y in pts_) + '"/>')
pl([q for q in S.axis if q[1] >= Y0], 'stroke="#0b3d91" stroke-width="2.5"')
pl(S.data()['road'], 'stroke="#2f9e44" stroke-width="3"')
pl(jih.DECK + jih.DECK[:1], 'stroke="#000" stroke-width="1.5"')
o.append(f'<text x="{X0}" y="{Y0-30}" font-size="13">Změna výšky modelu: červeně zvýšeno, modře sníženo (sytost do 12 kroků)</text>')
o.append(f'<text x="{X0}" y="{Y0-10}" font-size="11">šedě povolená oblast beze změny; bíle mimo povolenou oblast (nezměněno); černě hradní polygony</text>')
o.append(f'<text x="{X0}" y="{Y1+30}" font-size="11">Povolená oblast = South.allowed(): protější strana řeky, hradní strana podél jižní řeky, úzké západní koryto, pruh vnější cesty.</text></svg>')
svg = os.path.join(OUT, 'mereni', 'zmenene-oblasti.svg')
open(svg, 'w').write('\n'.join(o))
subprocess.run(['rsvg-convert', svg, '-o', svg[:-3] + 'png'], check=True)
os.remove(svg)
