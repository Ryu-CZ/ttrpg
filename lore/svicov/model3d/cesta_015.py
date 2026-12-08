"""015: dvě traverzy po JV boku a jediný stoupající průjezd předhradím."""
from cesty import Cesta
exec(Path('geometrie_cest.py').read_text())

g1=np.array(src('G1'))*[U,-U]
g1_in=np.array(src('G1N'))*[-1,1]
gm=np.array(src('GM'))*[U,-U]
gm_in=np.array(src('GDIR'))*[1,-1]
gate_z=-7.
approach=Cesta([(150,-145),(216,135),gm-34*gm_in,gm],7.,-83.,gate_z)
ramp=Cesta([gm,gm+4*gm_in,(25.6,3),(26.5,10),(28.6,21),g1-3.7*g1_in,g1],2.,gate_z,-1.10)

def trace(route, start, end, slow_turns=False):
    rows=route.samples(.25)
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(rows[:,1:3],axis=0),axis=1))]
    rate=np.ones_like(s)
    if slow_turns:
        # Obraty se projíždějí pomaleji a s mírnějším sklonem. Nájezd
        # od vodorovné mostovky má spojitý přechod.
        for a,b,*_,center,_ in route.parts:
            if center is not None:
                rate*=.46+.54*ease(np.maximum(np.maximum(a-s,s-b),0)/7)
        rate*=ease(s/5)
    else:
        # Pozvolnější esíčko před padacím polem; výškový zisk
        # přebírají přímější části spodního nádvoří.
        rate*=1-.19*(ease((s-25.7)/2.0)-ease((s-31.9)/1.7))
        rate*=.89+.11*ease(abs(s-4.)/2.6)
    run=np.r_[0,np.cumsum(np.diff(s)*(rate[1:]+rate[:-1])/2)]
    rows[:,0]=s
    rows[:,3]=start+(end-start)*run/run[-1]
    return rows

rows1=trace(approach,-83.,gate_z,True)
rows2=trace(ramp,gate_z,-1.10)
through=np.vstack((rows1,rows2[1:]+[rows1[-1,0],0,0,0]))
station=rows1[-1,0]
through_width=1.85-.75*ease((through[:,0]-(station-6))/3.5)
through_width-=.23*ease((through[:,0]-(through[-1,0]-4))/1.4)
village=np.array([[0,154,-227,-85.1],[12,152,-215,-84.4],[32,150,-195,-83.3],
                  [47,150,-180,-83.]])
hinge_s=rows2[-1,0]-2.6
hinge=sample(rows2,hinge_s)
upper=np.vstack((hinge,rows2[rows2[:,0]>hinge_s]))
lower=np.vstack((rows2[rows2[:,0]<hinge_s],hinge))
ground_routes=[(np.vstack((rows1,lower[1:]+[station,0,0,0])),
                np.interp(np.r_[rows1[:,0],lower[1:,0]+station],through[:,0],through_width)),(village,1.9)]

ward_groups={'Vnější brána','Stáje','Čítárna'}
def is_core(m):
    return m[1] in reference and m[0] not in ward_groups|{'Most u G1'} and not m[1].startswith(
        ('Opěrná zeď předhradí','Nízká zeď k bráně','Požární zeď'))

# Skalní bok je široký a překrývá obě ramena. Příčný sklon
# u silnice se doladí až druhým, úzkým řezem v tomto povrchu.
keep_west=(X<=2)&(Y>=-43)
keep_channel=(shore<=0)|(db<=brook_width(sb)/2)
keep_water=(shore<2.8)|~wet|(db<brook_width(sb)/2+1.5)
macro_weight=ease((C-2)/13)*ease((shore-2.8)/10)*wet
macro_weight*=ease((X-2)/24)
r1,road_z,road_s=nearest_grid(through,52.)
startz=ground_m(through[:,1],through[:,2])
num=np.zeros_like(Z)
den=np.zeros_like(Z)
for s in np.linspace(0,through[-1,0],math.ceil(through[-1,0]/3)+1):
    _,x,y,z=sample(through,s)
    delta=z-np.interp(s,through[:,0],startz)
    i,j=xs.searchsorted([x-52,x+52]); k,l=ys.searchsorted([y-52,y+52])
    q=np.s_[k:l,i:j]
    d=np.hypot(X[q]-x,Y[q]-y)
    influence=np.exp(-.5*(d/11.)**2)*(1-ease((d-37)/15))
    num[q]+=influence*delta
    den[q]+=influence
delta=np.divide(num,den,out=np.zeros_like(Z),where=den>1e-8)
Z+=delta*macro_weight*(1-ease((r1-19)/37))
Z+=(3.3*noise(X+.31*Y,Y,8.5,1)+1.2*grain)*macro_weight*ease((r1-3)/10)*(1-ease((r1-35)/18))

# Pozvolný šikmý dvůr, na něm samostatné vodorovné stupně domů.
yard_z=np.interp(Y,rows2[:,2],rows2[:,3])-.07
yard=(1-ease((P-1.6)/9))*ease((C-.45)/2.5)*(~keep_water)
Z+=(yard_z-Z)*yard
pads=(
    ('Vnější brána',metric(src('GATE')),-7.0,-7.8),
    ('Stáje',metric(src('E4C_STAB')),-5.85,-7.27),
    ('Čítárna',metric(src('E4C_LIB')),-4.65,-6.20),
)
shifts={g:lev-old for g,_,lev,old in pads}
for g,shape,level,old in pads:
    d=distance(points(X,Y),shape)
    Z+=(level-.09-Z)*(1-ease((d-.18)/2))*ease((C-.2)/1.35)
# Ochrana západního srázu a koryt, a přesná reference nádvoří.
west_blend=(1-ease((X-2)/17))*ease((Y+88)/45)
channel_blend=1-ease(np.minimum(shore,db-brook_width(sb)/2)/9)
keep=np.maximum.reduce((west_blend,channel_blend,(~wet).astype(float)))
Z+=(predchozi_teren-Z)*keep
# Rozčlenit nově odkryté rameno jižního čela, nikoliv pevný
# západní sráz. Žebra navazují šikmo na stávající skalní lavice.
spur=ease((X-2)/5)*(1-ease((X-20)/13))*ease((Y+104)/20)*(1-ease((Y+48)/22))
spur*=ease((r1-8)/4)*(1-channel_blend)
Z+=spur*(4.4*noise(X+.31*Y,Y*.47,5.8,4)+2.5*noise(X+Y*.50,Y*.71,3.8,5))
Z[keep_west|keep_channel]=predchozi_teren[keep_west|keep_channel]
Z[court_lock]=reference_ground[court_lock]

# Tvarování pat zachová stavební sítě místo prohlubování zdiva.
# Z zasahujeme jen pod vlastní hranou, nezvyšujeme přilehlou širší skálu.
core_meshes={n:m for n,m in reference.items() if is_core(m)}
def cover_foundations():
    for name in ('Přístavek','Obvod hlavní lodi','Dílna – boční a zadní plášť','Koruna hradeb jádra'):
        coords=np.array(core_meshes[name][3])
        for a,b in reference_beds[name]:
            x,y,z=coords[a]; u,v,w=coords[b]
            if math.hypot(u-x,v-y)<1e-8:
                continue
            i,j=xs.searchsorted([min(x,u)-.65,max(x,u)+.65]); k,l=ys.searchsorted([min(y,v)-.65,max(y,v)+.65])
            q=np.s_[k:l,i:j]
            t=np.clip(((X[q]-x)*(u-x)+(Y[q]-y)*(v-y))/((u-x)**2+(v-y)**2),0,1)
            d=np.hypot(X[q]-x-t*(u-x),Y[q]-y-t*(v-y))
            Z[q]=np.where((d<.65)&~court_lock[q],np.maximum(Z[q],z+t*(w-z)+.31-.87*d),Z[q])

cover_foundations()
new_flank=Z.copy()
r1,bed_z,bed_s=nearest_grid(through,12.)
lane=np.interp(bed_s,through[:,0],through_width)
w=(1-ease((r1-lane-.48)/4.3))*(~court_lock&~keep_channel&~keep_west)
Z+=(bed_z-Z)*w
r0,_,_=nearest_grid(village,6.)
# Konec cesty přechází do krátkého padacího pole; příkop nikudy nevede do vozovky.
r2,_,s2=nearest_grid(rows2,7.)
gate_gap=(1-ease((r2-1.5)/1.5))*ease((s2-hinge_s-.39)/.65)*(~court_lock)
Z-=1.35*gate_gap
cover_foundations()
r3=r2

# Použít binárně shodné stavební sítě jádra. Budovy předhradí posunout
# vždy jako celek, vystupující základové hrany pouze prohloubit.
for i,(g,n,k,v,f) in enumerate(meshes):
    if n in core_meshes:
        meshes[i]=core_meshes[n]
    elif g in shifts:
        for a in v:
            a[2]+=shifts[g]
        beds=reference_beds.get(n,())
        for a,b in beds:
            va,vb=np.asarray(v[a]),np.asarray(v[b])
            t=terrain_crossings(va,vb)
            x,y,z=(va[i]+t*(vb[i]-va[i]) for i in range(3))
            gap=float(np.max(z-ground_m(x,y)))+.26
            if gap>0:
                v[a][2]-=gap
                v[b][2]-=gap
meshes[:]=[m for m in meshes if m[1] not in ('Nízká zeď k bráně','Opěrná zeď předhradí')]
floors={}
for g,shape,level,_ in pads[1:]:
    name=f'Vodorovná podlaha – {g.lower()}'
    draw_solid(g,name,shape.buffer(.04,join_style=2),level-.18,level)
    floors[name]=level
name='Vodorovná podlaha – byt strážce'
level=-4.+shifts['Vnější brána']
draw_solid('Vnější brána',name,metric(src('E4C_FLOOR_G')).buffer(.04,join_style=2),level-.18,level)
floors[name]=level
def wall_at(geometry, name, collar, roof):
    draw_solid('Hradby',name,geometry.segmentize(.32),
               lambda x,y:float(ground_m(x,y))-.42,
               lambda x,y:max(float(ground_m(x,y)),roof(x,y))+collar)

road_ground=LineString(through[:,1:3])
def road_level(x,y):
    return np.interp(road_ground.project(Point(x,y)),through[:,0],through[:,3])

wall_at(metric(src('ENTR')),'Nízká zeď k bráně',.55,lambda x,y:gate_z+.16*(y-gm[1]))
ret=metric(src('RET')).difference(LineString(rows2[:,1:3]).buffer(1.47))
for i,unit in enumerate(parts(ret)):
    wall_at(unit,f'Opěrná zeď předhradí {i+1}',.18,road_level)

deck_rows=np.array([[0,150,-180,-83.],[35,150,-145,-83.]])
prism('Most přes řeku','Říční mostovka',deck_rows,2.20,.52,'dřevo')
parapets('Most přes řeku',deck_rows,2.04)
for i,y in enumerate((-179.2,-166.9,-157.0,-146.0)):
    fp=Point(150,y).buffer(1.05,quad_segs=1).union(box(147.95,y-.67,152.05,y+.67)).convex_hull
    draw_solid('Most přes řeku',f'Pilíř nebo opěra {i+1}',fp,lambda x,y:ground_m(x,y)-.62,-83.50)
prism('Most u G1','Zvedací pole u G1',upper,.87,.24,'dřevo')
for i,s in enumerate((hinge_s+.17,rows2[-1,0]-.21),1):
    _,x,y,z=sample(upper,s)
    draw_solid('Most u G1',f'Opěra padacího pole {i}',Point(x,y).buffer(.37,quad_segs=2),
               lambda x,y:min(float(ground_m(x,y))-.30,z-.35),z-.22)
