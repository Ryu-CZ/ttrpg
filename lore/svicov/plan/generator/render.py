import json,sys,math,html
args=[a for a in sys.argv[1:] if a!='--dark']
dark='--dark' in sys.argv[1:]
src,out=args[0],args[1]
ids=set(args[2].split(',')) if len(args)>2 and args[2] else None
d=json.load(open(src))
els=[e for e in d['elements'] if not e.get('isDeleted')]
xs=[];ys=[]
for e in els:
    if not e.get('points'): xs+= [e['x'],e['x']+e['width']]; ys+=[e['y'],e['y']+e['height']]
    for p in e.get('points',[]): xs.append(e['x']+p[0]); ys.append(e['y']+p[1])
pad=30;minx,miny=min(xs)-pad,min(ys)-pad;W,H=max(xs)-minx+pad,max(ys)-miny+pad
S=float(__import__("os").environ.get("RS",3))
def col(c):
    # tmavý režim Excalidraw: applyDarkModeFilter z packages/common/src/colors.ts (commit 4a12effe, MIT)
    if not dark or c in ('none','transparent') or c.startswith('url('): return c
    h=c[1:]
    if len(h) in (3,4): h=''.join(x*2 for x in h)
    if not c.startswith('#') or len(h) not in (6,8) or set(h.lower())-set('0123456789abcdef'):
        sys.exit(f'--dark: nepodporovaný zápis barvy {c!r} (jen hex)')
    rnd=lambda x:math.floor(x+0.5)  # Math.round
    clamp=lambda x,hi:max(0,min(hi,x))
    # invert(93%)
    r,g,b=(rnd(clamp(v*(1-0.93)+(255-v)*0.93,255))/255 for v in bytes.fromhex(h[:6]))
    # hue-rotate(180deg)
    a=180*math.pi/180; cs,sn=math.cos(a),math.sin(a)
    m=((0.213+cs*0.787-sn*0.213, 0.715-cs*0.715-sn*0.715, 0.072-cs*0.072+sn*0.928),
       (0.213-cs*0.213+sn*0.143, 0.715+cs*0.285+sn*0.14,  0.072-cs*0.072-sn*0.283),
       (0.213-cs*0.213-sn*0.787, 0.715-cs*0.715+sn*0.715, 0.072+cs*0.928+sn*0.072))
    res='#'+''.join(f'{rnd(clamp(r*x+g*y+b*z,1)*255):02x}' for x,y,z in m)
    alpha=h[6:].lower()
    return res+(alpha if alpha!='ff' else '')
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{minx} {miny} {W} {H}" width="{W*S}" height="{H*S}">']
bg=d.get('appState',{}).get('viewBackgroundColor','#ffffff') if dark else 'white'
if not (dark and bg=='transparent'):
    o[0]+=f'<rect x="{minx}" y="{miny}" width="{W}" height="{H}" fill="{col(bg)}"/>'
pats=set()
for e in els:
    sc=e['strokeColor'];sw=e['strokeWidth']*0.9;da={'dashed':'6,4','dotted':'1.5,3'}.get(e.get('strokeStyle'),'')
    fill=e.get('backgroundColor','transparent'); fill='none' if fill=='transparent' else fill
    fill=col(fill)
    if fill!='none' and e.get('fillStyle')=='hachure':
        g=e['strokeWidth']*4; pid=f"h{str(g).replace('.','_')}"
        if pid not in pats:
            pats.add(pid); o.append(f'<defs><pattern id="{pid}" patternUnits="userSpaceOnUse" width="{g}" height="{g}" patternTransform="rotate(-41)"><line x1="0" y1="0" x2="{g}" y2="0" stroke="{fill}" stroke-width="{e["strokeWidth"]/2}"/></pattern></defs>')
        fill=f'url(#{pid})'
    if sc=='transparent': sc='none'
    sc=col(sc)
    op=e.get('opacity',100)/100
    cx=e['x']+e['width']/2;cy=e['y']+e['height']/2
    tr=f' transform="rotate({math.degrees(e.get("angle",0))} {cx} {cy})"' if e.get('angle') else ''
    common=f'stroke="{sc}" stroke-width="{sw}" stroke-dasharray="{da}" fill="{fill}" opacity="{op}" stroke-linecap="round" stroke-linejoin="round"{tr}'
    if e['type'] in('line','arrow','freedraw'):
        pts=' '.join(f"{e['x']+p[0]},{e['y']+p[1]}" for p in e['points'])
        o.append(f'<polyline points="{pts}" {common}/>')
    elif e['type']=='ellipse':
        o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{e["width"]/2}" ry="{e["height"]/2}" {common}/>')
    elif e['type']=='rectangle':
        o.append(f'<rect x="{e["x"]}" y="{e["y"]}" width="{e["width"]}" height="{e["height"]}" {common}/>')
    elif e['type']=='text':
        fs=e.get('fontSize',20)
        for i,l in enumerate(e['text'].split('\n')):
            o.append(f'<text x="{e["x"]}" y="{e["y"]+fs*(i+1)}" font-size="{fs}" font-family="sans-serif" fill="{sc}"{tr}>{html.escape(l)}</text>')
o.append('</svg>')
open(out.replace('.png','.svg'),'w').write('\n'.join(o))
