"""R2R crops from the light preview. Use from the project root: python3 vyrezy.py <v3.excalidraw> <empty temp dir>"""
import json, os, re, subprocess, sys
src, tmp = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.normpath(os.path.join(here, '../../../../maps/nastroje'))
subprocess.run(['python3', 'render.py', src, tmp + '/c.png'], cwd=root, check=True, stdout=subprocess.DEVNULL,
               env=dict(os.environ, RS='1', PYTHONDONTWRITEBYTECODE='1'))
svg = open(tmp + '/c.svg').read()
els = {e['id']: e for e in json.load(open(src))['elements']}
def frame(p):
    e = els[p + '-ramec']; xs = [(e['x'] + a) / 4 for a, _ in e['points']]; ys = [(e['y'] + b) / 4 for _, b in e['points']]
    return (min(xs) - 4, min(ys) - 4, max(xs) + 4, max(ys) + 4)
PLAN = {'mezipatro-dvere': ((-55, -295, 50, -215), 1500), 'celo-plan': ((-40, -290, 40, -215), 1300)}
FRAMES = {'okno-c': 'c', 'pohled-prijimna': 'y', 'celo-pohled': 'w', 'rez-stit': 'g', 'trasa-naert': 's'}
for name, (b, px) in list(PLAN.items()) + [(n, (frame(p), 1600)) for n, p in FRAMES.items()]:
    x0, y0, x1, y1 = b; w, h = x1 - x0, y1 - y0
    t = re.sub(r'viewBox="[^"]*" width="[^"]*" height="[^"]*"', 'viewBox="%g %g %g %g" width="%g" height="%g"'
               % (4 * x0, 4 * y0, 4 * w, 4 * h, px, px * h / w), svg, count=1)
    open(tmp + '/crop.svg', 'w').write(t)
    subprocess.run(['rsvg-convert', tmp + '/crop.svg', '-o', os.path.join(here, name + '.png')], check=True)
subprocess.run(['magick', os.path.join(root, '../svicov-plan-v3-etapa3-nahled.png'), '-resize', '1600x',
                os.path.join(here, 'mapa.png')], check=True)
print('vyrezu', len(PLAN) + len(FRAMES) + 1)
