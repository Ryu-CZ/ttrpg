"""Diagnostika 014b. Odchylky se nezamlčují a neblokují pracovní rendery."""
from shapely.ops import nearest_points

def record(n,ok,msg):
    checks.append(f'{"OK" if ok else "ODCHYLKA"} 014b.{n}: {msg}')

def at(p):
    return float(ground_m(p.x,p.y))

def old_at(p):
    i=np.clip(np.searchsorted(xs,p.x,side='right')-1,0,len(xs)-2)
    j=np.clip(np.searchsorted(ys,p.y,side='right')-1,0,len(ys)-2)
    u=(p.x-xs[i])/(xs[i+1]-xs[i]); v=(p.y-ys[j])/(ys[j+1]-ys[j])
    a,b,c,d=reference_ground[j,i],reference_ground[j,i+1],reference_ground[j+1,i+1],reference_ground[j+1,i]
    return a+(b-a)*u+(c-b)*v if u>=v else a+(c-d)*u+(d-a)*v

court_delta=float(np.max(abs((Z-reference_ground)[court_lock])))
court_ok=court_delta<=1e-8
checks.append(f'{"OK" if court_ok else "CHYBA"} 014b nádvoří: uvnitř jádra Z = 014; '
              f'{int(court_lock.sum())} uzlů včetně přesahu triangulace, max |ΔZ| {court_delta:.6f} m')
failed|=not court_ok

l=outline.exterior
n=math.ceil(l.length/2)
samples=[]
gate_zone=metric(src('E4_GATES')).buffer(2)
for s in np.linspace(0,l.length,n,endpoint=False):
    a,p,b=[l.interpolate((s+t)%l.length) for t in (-.12,0,.12)]
    dx,dy=b.x-a.x,b.y-a.y
    u,v=np.array([dy,-dx])/math.hypot(dx,dy)
    if outline.contains(Point(p.x+.15*u,p.y+.15*v)):
        u,v=-u,-v
    if (p.x>22 and p.y>19) or gate_zone.distance(p)<.12:
        continue
    pts=[Point(p.x+t*u,p.y+t*v) for t in (0,.25,.5,.75,1,1.5,2,2.5,3)]
    if not any(outline.covers(q) for q in pts[1:5]):
        samples.append((p,pts))
tower_outline=metric(tower)
zshow=[(h('věž příkos') if tower_outline.distance(p)<.12 else h('hradba'))-at(pts[4])
       for p,pts in samples if tower_outline.distance(p)>=.12]
median_show=np.median(zshow)
record(1,5<=median_show<=7 and min(zshow)>=3,
       f'odhalená hradba, {len(zshow)} bodů: medián {median_show:.2f} m, min. {min(zshow):.2f} m')
reach=np.mean([max(at(q)-old_at(q) for q in pts[:5])>=1 for _,pts in samples])
record(2,.4<=reach<=.7,f'{reach:.1%} vzorků do 1 m má nejméně o 1 m vyšší terén oproti terénu 014')
limits=(distwall<=1.5)&outside&~near_access&~north_east
max_excess=float(np.max((Z-cap)[limits]))
prev_excess=float(np.max(Z[prev_mask])+3)
sv=(distwall<1.5)&outside&north_east&~near_access&(r2>5)&(r_upper>3)
max_sv=float(np.max(Z[sv])+1.4) if sv.any() else 0
# Vnější směr pod arkýřem se určí z líce od středu výstupku.
prev_center=metric(src('PREVET')).centroid
prev_face=nearest_points(prev_center,outline.exterior)[1]
normal=np.array([prev_center.x-prev_face.x,prev_center.y-prev_face.y])
normal/=np.linalg.norm(normal)
prev_profile=[at(Point(prev_face.x+normal[0]*t,prev_face.y+normal[1]*t))
              for t in (0,.5,1.,1.5,2.,2.5,3.)]
prev_angle=float(np.degrees(np.arctan(max(0,(prev_profile[0]-prev_profile[2])))))
record(3,max(max_excess,prev_excess,max_sv)<=.01 and prev_angle>=75,
       f'max. překročení limitů u jádra {max_excess:+.2f} m, pod prevétem {prev_excess:+.2f} m, SV mimo rampu {max_sv:+.2f} m; spádnice pod prevétem (první metr) {prev_angle:.1f}°')

clear=[]
for grp,name,k,verts,_ in meshes:
    if k!='otvor' or name.startswith(('Dolní plášť čítárny','Stáje a schodišťová přístavba',
                                    'Brána dole','Brána G1','Dílna – dvorní stěna')):
        continue
    vv=np.asarray(verts)
    x,y=vv[:,:2].mean(axis=0)
    p=Point(x,y)
    base=tower_outline if grp=='Hlavní věž' else outline
    face=nearest_points(p,base.exterior)[1]
    if p.distance(face)>1.30 and not grp in ('Stáje','Čítárna','Vnější brána'):
        continue
    if grp in ('Stáje','Čítárna','Vnější brána'):
        footprint=metric({'Stáje':guard,'Čítárna':reader,'Vnější brána':src('GATE')}[grp])
        base=max(parts(footprint),key=lambda q:q.area)
        face=nearest_points(p,base.exterior)[1]
    u,v=face.x-x,face.y-y
    size=math.hypot(u,v)
    if size<.01:
        continue
    u,v=u/size,v/size
    if base.contains(Point(face.x+.2*u,face.y+.2*v)):
        u,v=-u,-v
    gap=float(vv[:,2].min())-max(at(Point(face.x+t*u,face.y+t*v)) for t in (0,.5,1,1.5))
    clear.append((gap,name))
clear.sort()
if clear:
    record(4,min(clear)[0]>=2,f'{len(clear)} výplní vně obrysu po vynechání explicitně známých vstupů: '
           f'min. odstup {clear[0][0]:.2f} m, {clear[0][1]}; {sum(d>=2 for d,_ in clear)} nad 2 m')

gaps=[]
for rr,width in ((rows1,1.90),(lower,1.45),(ward_profile,1.05)):
    for curve in (rr[:,1:3],*offsets(rr,width)):
        # Při řídké spojce nestačí kontrolovat jen její vrcholy.
        worst=0.
        for a,b,lo,hi in zip(curve[:-1],curve[1:],rr[:-1,3],rr[1:,3]):
            t=terrain_crossings(a,b)
            xsamp,ysamp=a[:,None]+(b-a)[:,None]*t
            worst=max(worst,float(np.max(abs(ground_m(xsamp,ysamp)-(lo+(hi-lo)*t)))))
        gaps.append(worst)
record(5,max(gaps)<=.10,f'max. výškový rozdíl střed/okraje jízdní plochy: přístup {gaps[0]:.3f}/{max(gaps[1:3]):.3f} m; '
       f'rampa {gaps[3]:.3f}/{max(gaps[4:6]):.3f} m; spojka {gaps[6]:.3f}/{max(gaps[7:]):.3f} m')

# Komponenty po stranách buněk; z měření vynechat plochu předhradí a zahrady.
zone=(D>river_width(S)/2+4)&(X>-45)&(X<233)&(Y>-149)&(Y<28)&wet&(C>1.5)&(P>1.5)&(r1>2.42)&(r2>2)&(r3>2)
flat=(slope<math.tan(math.radians(10)))&zone
area=np.outer(np.gradient(ys),np.gradient(xs))
visited=set()
largest=0.
for y,x in zip(*np.where(flat)):
    if (y,x) in visited:
        continue
    todo=[(y,x)]
    visited.add((y,x))
    a=0.
    while todo:
        j,i=todo.pop()
        a+=area[j,i]
        for q in ((j-1,i),(j+1,i),(j,i-1),(j,i+1)):
            if 0<=q[0]<ny and 0<=q[1]<nx and flat[q] and q not in visited:
                todo.append(q)
                visited.add(q)
    largest=max(largest,a)
record(6,largest<=20,f'největší souvislá plocha <10° (odhad plochy uzlů): {largest:.1f} m²')

results=[]
for y in (0,18,36):
    toe=float(profile(y,west_axis))
    d=np.arange(0,51,.25)
    z=ground_m(toe-d,y)
    g=-np.gradient(z,.25)
    splits=np.r_[0,np.flatnonzero(np.diff(g>1.12))+1,len(d)]
    drops=[z[i]-z[j-1] for i,j in zip(splits,splits[1:]) if g[i:j].mean()>1.12]
    turns=np.r_[0,np.flatnonzero(abs(np.diff(g))>.16)+1,len(d)]
    longest=np.diff(turns).max()*.25
    results.append((sum(3<=h<=8 for h in drops),longest))
record(7,all(n>=3 and m<=20 for n,m in results),
       'stupně 3–8 m / nejdelší úsek bez zlomu: '+', '.join(
           f'Y={y}: {n} / {m:.1f} m' for y,(n,m) in zip((0,18,36),results)))

# Horní okraj porostu a svědci u pat západní stěny.
band=(tx<-4)&(ty>-56)&(ty<46)&(tz>-73)
tops=[np.max(tz[mask&band&(ty>=y)&(ty<y+8)]) for y in range(-48,40,8)
      if np.any(mask&band&(ty>=y)&(ty<y+8))]
matches=[]
for y in range(-42,39,4):
    x=np.arange(-50,-6,1.)
    z=ground_m(x,y)
    g=np.gradient(z)
    starts=x[1:][(g[:-1]<.85)&(g[1:]>1.15)]
    for u in starts:
        matches.append(bool(np.any((tx[mask]-u)**2+(ty[mask]-y)**2<=4)))
diff=float(np.ptp(tops)) if tops else 0.
cover=np.mean(matches) if matches else 0.
record(8,diff>=10 and cover>=.5,f'rozpětí výšky horního okraje {diff:.1f} m, stromy do 2 m od pat u {sum(matches)}/{len(matches)} vzorků ({cover:.0%})')

actual={m[1]:m for m in meshes if protected(m)}
drift=[n for n in actual.keys() | reference.keys() if actual.get(n)!=reference.get(n)]
same=not drift
record(9,same and all(g<=-.015 for g,_,_ in foot_reports),
       f'{len(actual)-len(drift)}/{len(reference)} nezávisle sestavených sítí shodných s 014; '
       f'nejvýš položená pata vůči terénu {max(g for g,_,_ in foot_reports):+.3f} m')
if drift:
    checks.append('CHYBA změněné chráněné sítě: '+', '.join(sorted(drift)))
failed|=not same
checks.append('014b.10: rohy c1–c10 viz pevné kamery a result-skala.md.')
checks.append(f'014b.12: rovná osa před GM {approach.parts[-1][1]-approach.parts[-1][0]:.2f} m; '
              f'trasa v lese (do 12 m od stromu) {np.mean([np.any((tx[mask]-x)**2+(ty[mask]-y)**2<144) for _,x,y,_ in rows1[::5]]):.0%} vzorků')
defensive=[]
for p,pts in samples:
    z=np.array([at(q) for q in pts])
    if z[4]>-2 and z[4]-old_at(pts[4])>=1:
        summit=max(z[:5])
        width=np.sum(z[:5]>=summit-.18)*.25
        outer=(z[4]-z[5:])/np.array([.5,1.,1.5,2.])
        defensive.append(width<=1 and np.max(outer)>=math.tan(math.pi/3))
record('obrana',all(defensive),f'vzorkované výchozy nad −2 m, temeno ≤1 m a líc ≥60°: {sum(defensive)}/{len(defensive)}')

