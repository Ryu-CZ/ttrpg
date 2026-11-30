import json,sys,math,html
src,out=sys.argv[1],sys.argv[2]
ids=set(sys.argv[3].split(',')) if len(sys.argv)>3 and sys.argv[3] else None
d=json.load(open(src))
els=[e for e in d['elements'] if not e.get('isDeleted')]
xs=[];ys=[]
for e in els:
    if not e.get('points'): xs+= [e['x'],e['x']+e['width']]; ys+=[e['y'],e['y']+e['height']]
    for p in e.get('points',[]): xs.append(e['x']+p[0]); ys.append(e['y']+p[1])
pad=30;minx,miny=min(xs)-pad,min(ys)-pad;W,H=max(xs)-minx+pad,max(ys)-miny+pad
S=float(__import__("os").environ.get("RS",3))
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{minx} {miny} {W} {H}" width="{W*S}" height="{H*S}"><rect x="{minx}" y="{miny}" width="{W}" height="{H}" fill="white"/>']
pats=set()
for e in els:
    sc=e['strokeColor'];sw=e['strokeWidth']*0.9;da={'dashed':'6,4','dotted':'1.5,3'}.get(e.get('strokeStyle'),'')
    fill=e.get('backgroundColor','transparent'); fill='none' if fill=='transparent' else fill
    if fill!='none' and e.get('fillStyle')=='hachure':
        g=e['strokeWidth']*4; pid=f"h{str(g).replace('.','_')}"
        if pid not in pats:
            pats.add(pid); o.append(f'<defs><pattern id="{pid}" patternUnits="userSpaceOnUse" width="{g}" height="{g}" patternTransform="rotate(-41)"><line x1="0" y1="0" x2="{g}" y2="0" stroke="{fill}" stroke-width="{e["strokeWidth"]/2}"/></pattern></defs>')
        fill=f'url(#{pid})'
    if sc=='transparent': sc='none'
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
