import json,sys,re,math,collections
from shapely.geometry import LineString,Polygon,box,Point
from shapely.ops import unary_union
d=json.load(open('maps/svicov-plan-v4-etapa4.excalidraw'));els=d['elements'];N={e['id']:e for e in els}
prev={e['id'] for e in json.load(open('/tmp/claude-1000/s/837745288536/scratchpad/v4-prev.json'))['elements']}
MAP=(-992,-1912,1800,3604)  # skupina m
def pts(e): return [(e['x']+p[0],e['y']+p[1]) for p in e['points']]
def shape(e,k=0.62):
    if e['type']=='text':
        rows=e['text'].split('\n');w=max(len(r) for r in rows)*e['fontSize']*k;h=len(rows)*e['fontSize']*1.25
        return box(e['x'],e['y'],e['x']+w,e['y']+h)
    p=pts(e)
    return LineString(p).buffer(e['strokeWidth']/2) if len(p)>1 else Point(p[0]).buffer(1)
mark=lambda i:re.match(r'e4-(rez-[CD]|pohled-[F-M]-)|e3-rez-[AB]-[zd]-cislo',i) and i not in prev
newm=[e for e in els if e['id'] not in prev and re.match(r'e4-(rez-[CD]|pohled-[F-M])-',e['id'])]
newm+= [N[i] for i in N if i not in prev and i.startswith('e3-rez-') ]
ids_new={e['id'] for e in els if e['id'] not in prev}
mapels=[e for e in els if e['id'] in prev and (MAP[0]<=e['x']<=MAP[2] and MAP[1]<=e['y']<=MAP[3]) and e['id']!='e4-skupina-m-ramec' and not e['id'].endswith('-ramec')]
print(len(newm),len(mapels))
from shapely.strtree import STRtree
ms=[shape(e) for e in mapels]; tree=STRtree(ms)
groups=collections.defaultdict(list)
for e in newm:
    g=re.sub(r'-(cara|sipka|hrot|t|cislo)$','',e['id']); groups[g].append(e)
for g,es in groups.items():
    parts=[]
    for e in es:
        s=shape(e); 
        near=tree.query(s.buffer(30))
        best=min(((s.distance(ms[j]),mapels[j]['id'],mapels[j]['type'],mapels[j].get('text','')[:15] if mapels[j]['type']=='text' else mapels[j].get('strokeWidth')) for j in near),default=(999,'',0,0))
        parts.append((e['id'].replace(g+'-',''),round(best[0],1),best[1],best[2],best[3]))
    print(g,[p for p in parts])
