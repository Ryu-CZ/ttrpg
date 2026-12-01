"""R2-3 crops and label gaps. Run from maps/nastroje: python3 vyrezy.py <v3.excalidraw> <empty temp dir>"""
import json, os, re, subprocess, sys
src, tmp = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
here = os.path.dirname(os.path.abspath(__file__))
subprocess.run(['python3', 'render.py', src, tmp + '/c.png'], check=True, stdout=subprocess.DEVNULL,
               env=dict(os.environ, RS='1', PYTHONDONTWRITEBYTECODE='1'))
svg = open(tmp + '/c.svg').read()
els = {e['id']: e for e in json.load(open(src))['elements']}
def box(e):
    if 'points' in e:
        xs = [e['x'] + a for a, _ in e['points']]; ys = [e['y'] + b for _, b in e['points']]
        return [min(xs) / 4, min(ys) / 4, max(xs) / 4, max(ys) / 4]
    return [e['x'] / 4, e['y'] / 4, (e['x'] + e['width']) / 4, (e['y'] + e['height']) / 4]
def frame(p):
    b = box(els[p + '-ramec']); return (b[0] - 4, b[1] - 4, b[2] + 4, b[3] + 4)
for name, b, px in (('celo-plan', (-40, -290, 40, -215), 1300), ('celo-pohled', frame('w'), 1600),
                    ('okno-c', frame('c'), 1600)):
    x0, y0, x1, y1 = b; w, h = x1 - x0, y1 - y0
    t = re.sub(r'viewBox="[^"]*" width="[^"]*" height="[^"]*"', 'viewBox="%g %g %g %g" width="%g" height="%g"'
               % (4 * x0, 4 * y0, 4 * w, 4 * h, px, px * h / w), svg, count=1)
    open(tmp + '/crop.svg', 'w').write(t)
    subprocess.run(['rsvg-convert', tmp + '/crop.svg', '-o', os.path.join(here, name + '.png')], check=True)
c = box(els['c-t-chrlic'])
for other in ('c-t-podesta', 'c-pozn'):
    o = box(els[other]); print('c-t-chrlic ->', other, 'svisly odstup j.', round(max(o[1] - c[3], c[1] - o[3]), 2))
