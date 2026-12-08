"""Kontaktní listy 014: původní pohledy se vkládají bez ořezu."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root=Path(__file__).resolve().parents[1]
place=root/'work/014-krajina'
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'model3d/out'
try:
    font=ImageFont.truetype('DejaVuSans.ttf',16)
except OSError:
    font=ImageFont.truetype('NotoSans-Regular.ttf',16)

def cell(sheet, path, x,y,w,h,label):
    with Image.open(path) as a:
        a.thumbnail((w-10,h-32),Image.Resampling.LANCZOS)
        sheet.paste(a.convert('RGB'),(x+(w-a.width)//2,y+26+(h-26-a.height)//2))
    ImageDraw.Draw(sheet).text((x+7,y+5),label,font=font,fill='#232b23')

pairs=[
 ('reka-zapad','03','Od řeky ze Z','Strečno · Simo Räsänen · CC BY-SA 4.0'),
 ('udoli-jv','09','Údolí od JV','Orava · Radosław Botev · CC BY 3.0 PL'),
 ('pred-mostem','01','Od cesty před mostem','Strečno · Marzper · CC BY-SA 3.0'),
 ('protisvah','06','Z protějšího svahu','Orava · Lukkon · CC BY-SA 4.0'),
 ('krajina','10','Ptačí pohled','Orava · Civertan · CC BY-SA 2.5'),
]
sheet=Image.new('RGB',(1260,len(pairs)*388),'#eeeae1')
for i,(name,no,label,caption) in enumerate(pairs):
    photo=next((place/'ref').glob(f'foto-*-{no}-*.jpg'))
    cell(sheet,out/(name+'.png'),0,i*388,630,388,'Svícov V-A · '+label)
    cell(sheet,photo,630,i*388,630,388,caption)
sheet.save(place/'srovnani.png',optimize=True)
if len(sys.argv)>1:  # Jen obnovení popisků z uložených renderů 014.
    sys.exit()

w,h=370,302
sheet=Image.new('RGB',(4*w,5*h),'#eeeae1')
for n in range(1,11):
    x,y=((n-1)%2)*2*w,((n-1)//2)*h
    label=f'c{n} · '
    cell(sheet,place/f'vady/c{n}.png',x,y,w,h,label+'008')
    cell(sheet,out/f'c{n}.png',x+w,y,w,h,label+'V-A')
sheet.save(place/'rohy-pred-po.png',optimize=True)
