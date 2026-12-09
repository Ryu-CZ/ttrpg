"""Náhled půdorysu každé etapy pro DM: plan/etapy/etapa-N.png, stejný výřez a měřítko.
Spuštění po každé změně plánu: ~/.venvs/svicov/bin/python plan/etapy.py (potřebuje rsvg-convert a magick)."""
import json, os, subprocess, sys, tempfile
from pathlib import Path

PLAN = Path(__file__).resolve().parent
GEN, OUT = PLAN / 'generator', PLAN / 'etapy'
STAGES = (('etapa0.py', 'původní tvrz', {}),
          ('etapy_zastavby.py', 'kuchyně, dílna a dřevěné stavby', {'JEN_ETAPA1': '1'}),
          ('etapy_vez.py', 'gotická knihovna a nadstavba věže', {}),
          ('etapa3.py', 'patro knihovny, SZ křídlo a Rychta', {}),
          ('etapa4.py', 'východní křídlo a předhradí', {}))
WIN = (-900, -1730, 1330, 2900)          # mapa a legenda, jednotky výkresu (4× náčrt)
OUT.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    for n, (script, name, extra) in enumerate(STAGES):
        doc, svg = Path(tmp) / f'{n}.excalidraw', Path(tmp) / f'{n}.svg'
        run = lambda *a, **kw: subprocess.run(a, check=True, stdout=subprocess.DEVNULL, **kw)
        run(sys.executable, '-B', 'draw.py', '../../model/data/teren-s.excalidraw', str(doc), cwd=GEN,
            env={**os.environ, 'ETAPY': script, 'BEZ_ROZLOZENI': '1', **extra})
        d = json.loads(doc.read_text())
        keep = []
        for e in d['elements']:
            xs, ys = zip(*e.get('points') or [(0, 0), (e['width'], e['height'])])
            cx, cy = e['x'] + (min(xs) + max(xs)) / 2, e['y'] + (min(ys) + max(ys)) / 2
            legend = e['id'].startswith(('leg-', 'm-meritko'))
            if not (legend or WIN[0] <= cx <= WIN[2] and WIN[1] <= cy <= WIN[3]): continue
            if '-rez-' in e['id'] or '-pohled-' in e['id'] or e['id'].startswith('leg-teren'): continue
            if e['id'] == 'leg-titul':
                e['text'] = e['originalText'] = f'Svícov – etapa {n}: {name}'
                e['fontSize'] = 48
            keep.append(e)
        d['elements'] = keep
        doc.write_text(json.dumps(d, ensure_ascii=False))
        run(sys.executable, '-B', str(GEN / 'render.py'), str(doc), str(svg.with_suffix('.png')))
        run('rsvg-convert', '-w', '2000', str(svg), '-o', str(OUT / f'etapa-{n}.png'))
        png = str(OUT / f'etapa-{n}.png')
        run('magick', png, '-background', 'white', '-flatten', '-colors', '64', 'png8:' + png)   # menší soubory v gitu
        print('etapa', n, len(keep))
