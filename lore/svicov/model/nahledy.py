"""Kontaktní list, samostatné pohledy zůstávají v nahledy/."""
from pathlib import Path

from PIL import Image, ImageDraw

out = Path('nahledy')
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
