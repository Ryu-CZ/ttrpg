import sys,math,json,hashlib
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path('/home/tomt/sandbox/ttrpg/lore/svicov');sys.path.insert(0,str(ROOT/'work/001-potok-jih/overeni'))
from model import load
ns,s,j=load(); H0=s.H
plan=json.loads((ROOT/'maps/svicov-plan-v1-jadro.excalidraw').read_text())
road=next(e for e in plan['elements'] if e['id']=='e-cesta')
RP=[((road['x']+p[0])/4,(road['y']+p[1])/4) for p in road['points']]
well=(87-1/.12,-163+1/.12)
def smooth(t):
 t=max(0.,min(1.,t));return t*t*t*(10+t*(-15+6*t))
def band(d,a,b):return 1-smooth((d-a)/(b-a))
def raw(p):
 x,y=p;dy=y+52;u=(x-(43-.09*dy))/185
 return 12.6-.0064*(math.sqrt(math.dist(p,(43,-52))**2+64)-8)-.4*u*u-4*u**4-.000032*max(0,dy)**2

def H(p):
 x,y=p;rho=math.hypot((x-55)/250,(y+105)/340)
 w=band(rho,.7,1)
 if w<=0:return H0(p)
 d,ss,q=s.nearest(p)
 if s.far(p):return H0(p)
 # preserve river correction and its immediate bank, loosen upper rock
 w*=smooth((H0(p)-s.level(ss)-3)/4)
 # protect constructed surfaces only
 if ns['inside'](p,ns['BAILEY']):return H0(p)
 w*=smooth(ns['dist_poly'](p,ns['BAILEY'])/22)
 w*=smooth((ns['dist_poly'](p,ns['GARDEN'])-12)/20)
 dr=min(ns['seg_proj'](p,a,b)[1] for a,b in zip(RP,RP[1:]))
 w*=1-band(dr,12.5,27.5)
 # yard core: ellipse smooth, well exact
 qyard=math.hypot((x-well[0])/60,(y-well[1])/80)
 w*=1-band(qyard,.7,1.3)
 return H0(p)+(raw(p)-H0(p))*w

print('Local design probe; sketch units before SCALE=4; heights in contour steps.')
print('Columns: (x,y), H0 of the read 001 state, raw N, locally blended test H.')
print('Not a final build: no whole-valley correction, no final doorway or monotone road grading.')
points=[(43,-52),well,(31,37),(-20,-20),(-60,-40),(-81,-48),(-60,-90),(-95,-140),(-60,-200),(-36,-244),(100,-260),(170,-250),(200,-250),(210,-237),(195.4,74.8),(150,-110),(180,-140),(220,-100),(240,-100),(31,97),(-29,37),(31,-24),(91,37)]
for p in points:print(p,round(H0(p),6),round(raw(p),6),round(H(p),6))
# sample the two west wall segments (original outer face)
for a,b in [((-98,-142),(-81,-48)),((-81,-48),(-22,-12))]:
 vals=[H((a[0]+(b[0]-a[0])*k/100,a[1]+(b[1]-a[1])*k/100)) for k in range(101)]
 print('wall',a,b,'range',min(vals),max(vals),'levels',list(range(math.ceil(min(vals)),math.floor(max(vals))+1)))
# Local shape study only: no global valley repair, no doorway patches or new road grading.
# contour functions only, independent preview not official generator
src=(ROOT/'maps/nastroje/terrain.py').read_text()
cont=src[src.index('def contour(level):'):src.index('# --- path profile check ---')]
ns.update({'X0':-170,'X1':320,'Y0':-350,'Y1':165,'D':3,'in_clip':lambda x,y:True})
ns['nx']=int((ns['X1']-ns['X0'])/3)+1;ns['ny']=int((ns['Y1']-ns['Y0'])/3)+1
exec(cont,ns)
from html import escape
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1550" height="940" viewBox="0 0 1550 940"><rect width="1550" height="940" fill="white"/><style>text {font-family: sans-serif} .t{font-size:21px;font-weight:bold}.n{font-size:15px}</style>']
for ix,fn in enumerate((H0,H)):
 tx=38+ix*765;svg.append(f'<g transform="translate({tx},70) scale(1.43)"><g transform="translate(170,350)">')
 ns['grid']=[[fn((ns['X0']+i*3,ns['Y0']+jj*3)) for i in range(ns['nx'])] for jj in range(ns['ny'])]
 for lev in range(-3,13):
  for line in ns['contour'](lev):
   pts=' '.join(f'{x:.2f},{y:.2f}' for x,y in line);svg.append(f'<polyline points="{pts}" fill="none" stroke="#9c6644" stroke-width="{.8 if lev%5==0 else .5}" opacity=".8"/>')
 for e in plan['elements']:
  if e['type']=='line' and (e['id'].startswith('zdivo') or e['id'].startswith('e0-studna') or e['id']=='e-cesta'):
   pp=[((e['x']+p[0])/4,(e['y']+p[1])/4) for p in e['points']]
   if any(y>165 or y < -350 for x,y in pp):continue
   pts=' '.join(f'{x:.2f},{y:.2f}' for x,y in pp);col='#2f9e44' if e['id']=='e-cesta' else '#222'
   svg.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="1.3"/>')
 for p,lab in [(well,'studna'),((43,-52),'temeno'),((-81,-48),'řešený kout')]:
  svg.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="2" fill="#d33"/><text x="{p[0]+5}" y="{p[1]-6}" font-size="8">{escape(lab)}</text>')
 svg.append('</g></g>')
 svg.append(f'<text x="{tx}" y="38" class="t">{["Před · čtený stav 001 (během oprav)","Zkouška · doporučené přirozené temeno"][ix]}</text>')
svg.append('<text x="38" y="845" class="n">Návrhová studie 003: původní zdivo a cesta v1, ne finální plán; D = 3 jednotky, výškový krok přibližně 1 m jen pracovně.</text><text x="38" y="875" class="n">Vpravo je zkouška změny výškového pole; dosud neověřuje stavební prahy, všechny svahy ani konečnou kresbu Excalidraw.</text><text x="38" y="905" class="n">Tmavé čáry: neměnné zdivo. Zelená: neměnná cesta. Hnědá: surové vrstevnice bez maskování pod stavbami.</text></svg>')
(ROOT/'work/003-prirozeny-kopec/design-study.svg').write_text('\n'.join(svg))
