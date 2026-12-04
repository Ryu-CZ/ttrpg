"""Nezávislá kontrola v4 po 010b (reviewer). Argument: nová v4, předchozí v4 (HEAD~1)."""
import json,sys,re,collections
new=json.load(open(sys.argv[1]))['elements']; old=json.load(open(sys.argv[2]))['elements']
N={e['id']:e for e in new}; O={e['id']:e for e in old}
print('počet',len(new),'(předtím',len(old),') nových',len(new)-len(old),'unik. ID',len(N))
print('zmizelo',[i for i in O if i not in N])
added=[e for e in new if e['id'] not in O]
# 1 pořadí a indexy
idx=[e['index'] for e in new]
print('indexy unikátní',len(set(idx))==len(idx),'vzestupně celé',all(a<b for a,b in zip(idx,idx[1:])))
print('nové na konci',[e['id'] for e in new[-len(added):]]==[e['id'] for e in added])
print('nové indexy končí 0:',[e['id'] for e in added if e['index'].endswith('0')],' formát:',all(re.fullmatch(r'.*Zb\d{3}V',e['index']) for e in added))
# 2 změny existujících
ch=collections.defaultdict(list)
for i,o in O.items():
    n=N[i]
    for k in set(o)|set(n):
        if o.get(k)!=n.get(k): ch[i].append(k)
print('změněné existující',len(ch))
for i,k in ch.items():
    o,n=O[i],N[i]
    print(' ',i,k,{kk:(o.get(kk) if kk!='text' else o[kk][:40],n.get(kk) if kk!='text' else n[kk][:40]) for kk in k})

print('\n=== RÁMY ===')
def bb(e):
    if e.get('points'):
        xs=[e['x']+p[0] for p in e['points']];ys=[e['y']+p[1] for p in e['points']]
    else: xs=[e['x'],e['x']+e['width']];ys=[e['y'],e['y']+e['height']]
    return min(xs),min(ys),max(xs),max(ys)
fr={i:bb(e) for i,e in N.items() if i.endswith('-ramec')}
# skupiny = e4-skupina-*, náhledy = ostatní. Podskupiny = ?
G={i:b for i,b in fr.items() if i.startswith('e4-skupina')}
V={i:b for i,b in fr.items() if i not in G}
def inside(a,b,m=0): return a[0]>=b[0]-m and a[1]>=b[1]-m and a[2]<=b[2]+m and a[3]<=b[3]+m
def gap(a,b):
    dx=max(b[0]-a[2],a[0]-b[2],0);dy=max(b[1]-a[3],a[1]-b[3],0)
    return (dx**2+dy**2)**.5 if dx and dy else max(dx,dy)  # >0 jen když nepřekrývají
for g,b in G.items(): print(g,[round(x) for x in b],'obsahuje',[v for v,vb in V.items() if inside(vb,b)])
own={v:[g for g,b in G.items() if inside(V[v],b)] for v in V}
print('náhledy bez skupiny/ve více:',{v:o for v,o in own.items() if len(o)!=1})
# mezery mezi skupinami
import itertools
print('mezery skupin:',sorted((round(gap(G[a],G[b]),1),a,b) for a,b in itertools.combinations(G,2))[:6])
# podskupiny: skupina m obsahuje 01,2,3 ?
for g in G:
    vs=[v for v in V if own[v]==[g]]
    print(g,'min mezera náhledů',sorted((round(gap(V[a],V[b]),1),a,b) for a,b in itertools.combinations(vs,2))[:3])

print('\n=== PRVKY V RÁMECH ===')
fr['e4-t1-frame']=bb(N['e4-t1-frame']); V['e4-t1-frame']=fr['e4-t1-frame']
own={v:[g for g,b in G.items() if inside(V[v],b)] for v in V}
print('t1 skupiny',own['e4-t1-frame'])
vals=collections.Counter()
for g in G:
    vs=[v for v in V if own[v]==[g]]
    for a,b in itertools.combinations(vs,2):
        d=gap(V[a],V[b])
        if d<400: vals[(g[:12],round(d,1))]+=1
print(sorted(vals.items()))
frameids=set(fr)
cnt=collections.Counter(); where=collections.defaultdict(list)
for e in new:
    if e['id'] in frameids: continue
    b=bb(e)
    ins=[v for v in V if inside(b,V[v],0.5)]
    inm=inside(b,G['e4-skupina-m-ramec'],0.5)
    key='náhled' if len(ins)==1 else ('mapa' if inm and not ins else ('žádný' if not ins and not inm else 'více'))
    cnt[key]+=1; where[key].append(e['id'])
print(cnt)
print('žádný:',[(i,[round(x) for x in bb(N[i])]) for i in where['žádný']][:60])
print('více:',where['více'][:20])
print('mapa count',cnt['mapa'])

print('\n=== TEXTY B1/B2 ===')
T=lambda i:N[i]['text'] if i in N else None
b1={'v-titul':'2.1 Knihovna: sál v patře a pohled F zvenčí','c-titul':'3.3 Knihovna: pohled G z nádvoří','s-titul':'3.4 Věžička a severní konec patra: pohled H od hradby (náčrt)','w-titul':'3.7 SZ křídlo: pohled J z nádvoří','y-titul':'3.9 Rychta: pohled K z nádvoří','e4-t1-plan-title':'4.3 T1: půdorys +7,0 m a řez E–E′','e4-pohled-dvur-nadpis':'4.4 Východní křídlo: pohled L z nádvoří','e4c-a-titul':'4.5 Předhradí: přízemí a patra','e4-pohled-predhradi-nadpis':'4.7 Brána a čítárna: pohled M z předhradí (od západu)'}
for i,t in b1.items(): print('OK ' if T(i)==t and N[i]['fontSize']==24 else 'ŠPATNĚ',i,repr(T(i)),N[i]['fontSize'])
d2={'e4-t1-sec-title':'Řez E–E′ (jihozápad–severovýchod)','e4c-b-titul':'b) Patra','e4c-a-cast':'a) Přízemí','k-a-titul':'a) řez osou nového otvoru: vlevo ochoz, vpravo vřeteno','k-b-titul':'b) půdorys v podlaze nadstavby','k-c-titul':'c) rozvinutý řez po výstupní čáře: z ochozu po podlahu nadstavby','j-titul':'d) Řez schodištěm věžičky','e2-vez-t':'schodišťová věžička\nviz pohled J, 3.7','s-t-zlab':'žlab pod lávkou +8,29 → +8,09,\nchrlič do dvora, viz řez 3.2','c-t-jih':'jižní štít spodní lodi\ndo +14,6 před ustoupeným\npatrem (viz detail níže)','s-rez-vezicka-t':'Dolní trasu ukazuje řez schodištěm věžičky, 3.5 d).','e4-c5-legenda-predpoklad':'Pracovní profil: zadní zeď nad vyzdívkou; hloubka založení převzata z řezu B–B, 3.6.','e4-pohled-dvur-roof-t':'řez C–C, 4.2: +11,28 u zadní zdi','d-k-pruvlak-t':'h','d-pole':'h: 4,02 m pod průvlakem.'}
for i,t in d2.items(): print('OK ' if T(i)==t else 'ŠPATNĚ',i,repr(T(i)),N[i].get('fontSize'),(N[i]['x'],N[i]['y']))
print('d-staje-sub',N['d-staje-sub']['fontSize'],N['d-staje-sub']['text'])
for i in('e4c-a-sub','e4c-b-sub','e4c-a-cast','e4c-b-titul'): print(i,N[i]['x'],N[i]['y'],N[i].get('fontSize'),N[i]['text'])
print('height e2-vez-t',O['e2-vez-t']['height'],N['e2-vez-t']['height'], 'c-t-jih' ,N['c-t-jih']['height'])
# všechny titulky size 24 — tvar číslo + název
print('--- všechny text 24 ---')
for e in new:
    if e['type']=='text' and e['fontSize']==24: print(e['id'],'|',e['text'])
