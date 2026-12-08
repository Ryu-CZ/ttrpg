"""Pět dvojic renderu a referencí pro revizi 014b."""
from pathlib import Path
import sys
from PIL import Image, ImageDraw, ImageFont

out=Path(sys.argv[1])
work=Path('../work/014-krajina')
items=(
    ('protisvah','ref/foto-strecno-03-*.jpg','Strečno · Simo Räsänen'),
    ('udoli-jv','ref/foto-orava-06-*.jpg','Orava · Lukkon'),
    ('reka-zapad','ref2/krajina-orava-zapad-*.jpg','Orava · Garbiar'),
    ('c6','ref2/detail-strecno-vez-*.jpg','Strečno · Matusberak'),
    ('temeno','ref2/detail-orava-28-*.jpg','Orava · Korom'),
)
try:
    font=ImageFont.truetype('DejaVuSans.ttf',16)
except OSError:
    font=ImageFont.truetype('NotoSans-Regular.ttf',16)
sheet=Image.new('RGB',(1080,330*len(items)),'#eeeae1')
draw=ImageDraw.Draw(sheet)
for i,(name,pattern,credit) in enumerate(items):
    for j,(p,caption) in enumerate(((out/(name+'.png'),'Svícov · '+name),(next(work.glob(pattern)),credit))):
        x,y=540*j,330*i
        with Image.open(p) as im:
            im.thumbnail((525,298),Image.Resampling.LANCZOS)
            sheet.paste(im,(x+(540-im.width)//2,y+26+(298-im.height)//2))
        draw.text((x+8,y+5),caption,font=font,fill='#232b23')
sheet.save(work/'srovnani-skala.png')
