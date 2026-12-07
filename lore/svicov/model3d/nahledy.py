"""Kontaktní list, samostatné pohledy zůstávají v out/."""
import json
import os
from pathlib import Path
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter

out = Path('out/008' if os.environ.get('SVICOV_TEREN') == '008' else 'out')
views = ('SZ', 'SV', 'JV', 'JZ', 'shora', 'nadvori', 'nadvori-jih', 'most')
if all((out / (v + '.png')).exists() for v in views):
    sheet = Image.new('RGB', (1480, 4 * 548), '#eeeeee')
    draw = ImageDraw.Draw(sheet)
    for i, v in enumerate(views):
        x, y = i % 2 * 740, i // 2 * 548
        with Image.open(out / (v + '.png')) as im:
            sheet.paste(im.convert('RGB'), (x, y + 23))
        draw.text((x + 10, y + 5), v, fill='#222222')
    sheet.save(out / 'prehled.png')

panels = json.loads(Path('.cache/scena.json').read_text())['panels']
chosen = set(sys.argv[sys.argv.index('--jen')+1:]) if '--jen' in sys.argv else set(panels)
active = [(k,p) for k,p in panels.items() if k in chosen]
if active:
    subprocess.run([sys.executable,'-B','../maps/nastroje/render.py',
                    '../maps/svicov-plan-v4-etapa4.excalidraw','.cache/v4.svg'],check=True)
    source = Path('.cache/v4.svg').read_text()
    svgbody = source[source.index('>')+1:]
for key,p in active:
    ax,ay,bx,by=p['bbox']
    w,h=bx-ax,by-ay
    size=(round(36*p['width']),round(36*p['height']))
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{ax} {ay} {w} {h}" width="{size[0]}" height="{size[1]}">'+svgbody
    dst = subprocess.run(['rsvg-convert'],input=svg.encode(),capture_output=True,check=True)
    from io import BytesIO
    base = Image.open(BytesIO(dst.stdout)).convert('RGB')
    # Draw view in blue, plane intersections in red.
    if 'section' in p:
        draw=ImageDraw.Draw(base)
        for seg in p['section']:
            draw.line([((x-ax)*base.width/w,(y-ay)*base.height/h) for x,y in seg],
                      fill='#db3d53',width=2)
    else:
        with Image.open(Path('.cache') / ('orto-'+key+'.png')) as im:
            # Exclude the image-border response from FIND_EDGES.
            edge = im.convert('L').filter(ImageFilter.FIND_EDGES)
        edge = edge.point(lambda n: min(220,max(0,(n-23)*8)))
        ImageDraw.Draw(edge).rectangle((0,0,edge.width-1,edge.height-1),outline=0,width=2)
        base.paste('#086bc0',(0,0),edge)
    base.save(out / ('prekryv-'+key+'.png'))
