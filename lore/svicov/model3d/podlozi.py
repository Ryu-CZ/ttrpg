"""Doladění pat a styků. Změny podzemních vrcholů nezasahují hmoty nad dvorem."""
old_ward_groups={'Vnější brána','Stáje','Čítárna'}
old_ward_names={'Nízká zeď k bráně','Požární zeď','Požární zeď – nadezdění'}
old_count=next(i for i,m in enumerate(meshes) if m[0]=='Most přes řeku')

def protected(mesh):
    return mesh[0] not in ('Krajina','Most přes řeku') and not mesh[1].startswith('Opěrka ')

foundation_edges={}
toe_name='Příkos od terénu po svislý líc'
i=next(i for i,m in enumerate(meshes) if m[1]==toe_name)
# Stejná výšková hrana +2,50, ale líc nesleduje zub v každém vzorku
# terénu. Před věží je přesah do tělesa, ne štěrbina mezi tečnými plochami.
seam=main.intersection(tower.buffer(.72/U)).buffer(.27/U,join_style=2).intersection(tower.buffer(.93/U))
shape=added.union(seam).buffer(.026/U,join_style=2).buffer(-.026/U,join_style=2).simplify(.035/U)
for x,y in ((18.2,11.5),(22.8,22.9)):
    zone=Point(x/U,-y/U).buffer(3.2/U)
    joined=shape.buffer(.31/U,join_style=2).buffer(-.31/U,join_style=2)
    shape=shape.difference(zone).union(joined.intersection(zone))
shape=shape.difference(src('E4_GATES'))
face_curve=crown_foot.union(main).simplify(.065/U)
def talus_z(x,y):
    # Přímé plochy vlastních stěn; v lomech zaoblení pod zemí.
    return h('příkos')-2.20*Point(x,y).distance(face_curve)*U
draw_solid('Hradby',toe_name,metric(shape),lambda x,y:min(float(building_ground(x,y))-.58,-4.8),
           lambda x,y:talus_z(x/U,-y/U))
meshes[i]=meshes.pop()

# Stejný půdorys nízké zdi, ale koruna se ve třech kamenných stupních
# zvedá od snížené brány ke skále. Výšky stupňů jsou modelářský odhad.
wall=metric(src('ENTR'))
wx0,wy0,wx1,wy1=wall.bounds
i=next(i for i,m in enumerate(meshes) if m[1]=='Nízká zeď k bráně')
del meshes[i]
old_count-=1
for j,(limit0,limit1,z) in enumerate(((wx0-.1,wx0+1.12,-.55),(wx0+1.12,wx0+2.36,-2.62),
                                    (wx0+2.36,wx1+.1,-4.55)),1):
    p=wall.intersection(box(limit0,wy0-1,limit1,wy1+1))
    draw_solid('Hradby',f'Nízká zeď k bráně – stupeň {j}',p,
               lambda x,y:min(float(building_ground(x,y))-.6,z-.6),z)

def bed_clearance(verts,edges,surface=ground_m):
    worst=-np.inf
    need={}
    for i,j in edges:
        a,b=verts[i],verts[j]
        t=terrain_crossings(a,b)
        vx,vy,vz=(a[k]+t*(b[k]-a[k]) for k in range(3))
        m=float(np.max(vz-surface(vx,vy)))
        worst=max(worst,m)
        if m>-.22:
            for k in (i,j):
                need[k]=max(need.get(k,0),m+.27)
    return worst,need

foot_reports=[]
for ix,(grp,name,kind,coords,ff) in enumerate(meshes):
    if grp=='Krajina':
        continue
    shifted=6 if grp in old_ward_groups or name in old_ward_names else 0
    v=np.asarray(coords)
    px,py,pz=v.T
    if ix<old_count and name!=toe_name:
        bed=(abs(pz+shifted-(old_surface(px,py)-.35))<1.6e-4)
        if name=='Příkos věže':
            bed|=pz<pz.min()+.005
    elif name.startswith(('Opěrná zeď předhradí','Nízká zeď k bráně','Pilíř nebo opěra','Podpěra G1','Opěrka ')) or name==toe_name:
        # Základní prstenec nových extruzí: dvojice dolní/horní v téže XY.
        low={}
        for k,(x,y,z) in enumerate(coords):
            p=(x,y)
            if p not in low or z<coords[low[p]][2]:
                low[p]=k
        bed=np.isin(np.arange(len(v)),list(low.values()))
    else:
        continue
    edges={tuple(sorted((a,b))) for f in ff for a,b in zip(f,f[1:]+f[:1]) if bed[a] and bed[b]}
    if not edges:
        continue
    foundation_edges[name]=edges
    surface=building_ground if protected(meshes[ix]) else ground_m
    _,deep=bed_clearance(v,edges,surface)
    for k,m in deep.items():
        coords[k][2]-=m
        v[k,2]-=m
    gap,_=bed_clearance(v,edges)
    foot_reports.append((gap,name,len(edges)))
    # U nezměnitelných pat je referenční krytí tvrdá podmínka.
    # Konflikt s novou vnější obálkou ukáže zvlášť podmínka 9.
    failed|=bed_clearance(v,edges,surface)[0]>-.015

checks.append(f'014 podloží: {len(foot_reports)} základových sítí; přesné zlomy všech '
              f'{sum(n for _,_,n in foot_reports)} hran dolního víka a paty')
for gap,name,n in sorted(foot_reports,reverse=True):
    status='OK' if gap<=-.015 else 'ODCHYLKA' if rock_revision and name in reference else 'CHYBA'
    checks.append(f'{status} 014 pata {name}: max {gap:+.3f} m ({n} hran)')
