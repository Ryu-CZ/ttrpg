"""Výšková stopa cest, vodní most a horní most přes nižší rameno."""
from cesty import Cesta
from shapely import intersects_xy

g1=np.array(src('G1'))*[U,-U]
g1_out=np.array(src('G1N'))*[1,-1]
gm=np.array(src('GM'))*[U,-U]
gm_in=np.array(src('GDIR'))*[1,-1]
lead=gm-22*gm_in
ramp_start=(27.3,9.6)
approach=Cesta([(150,-145),(150,-130),(18,-132),(18,-112),(191,-94),
                (191,-75),(17,-75),(17,-55),(183,-39),(183,-18),lead,gm],
               9,-83,-13.8)
if rock_revision:
    approach=Cesta([(150,-145),(232,-148),(207,137),gm-98*gm_in,gm],8,-83,-13.8)
    approach.short_grades({2: [(40,93),(155,208)],4: [(35,88),(156,209)]},
                          .093,-13.8)
ramp=Cesta([ramp_start,(27.1,15),(35,23),(42,51),(56,53),(62,29),
            (61,5),(52,0),g1+22*g1_out,g1],6,-11,-1.10)
rows1,rows2=approach.samples(),ramp.samples()
over=ramp.length-17
# Příjezd před mostem a stávající krátká spojka uvnitř předhradí.
village=np.array([[0,154,-227,-85.1],[12,152,-215,-84.4],[32,150,-195,-83.3],
                  [47,150,-180,-83.]])
ward_profile=np.array([[0,*gm,-13.8],[3.4,*(gm+3.4*gm_in),-13.8+3.4*approach.linear_grade],
                       [11,26.39,3.8,-12.15],[14,27.18,6.6,-11.27],
                       [17,*ramp_start,-11.]])
# Mezi rameny také navazuje spojitý bok ostrohu. Profil se čte ze skutečných
# přímých ramen, nikoli ze samostatných násypů položených na vzdálenou nivu.
arms=[part for part in approach.parts if part[4] is None and abs(part[3][0]-part[2][0])>90]
guide=np.zeros_like(Z)
for i,x in enumerate(xs):
    profile_xy=[(-147,-84.4)]
    for s,t,a,b,o,angle in arms:
        station=s+(t-s)*np.clip((x-a[0])/(b[0]-a[0]),0,1)
        f=(station-s)/(t-s)
        profile_xy.append((float(a[1]+f*(b[1]-a[1])),float(np.interp(station,rows1[:,0],rows1[:,3]))))
    last_y,last_z=profile_xy[-1]
    nearer=1-ease((x-30)/69)
    profile_xy.extend([(-7,last_z+(max(-12.5,last_z)-last_z)*nearer),
                       (16,last_z+(max(-10,last_z)-last_z)*nearer)])
    guide[:,i]=np.interp(ys,*np.array(profile_xy).T)
weight=ease((X+1)/27)*ease((240-X)/61)*ease((Y+150)/24)*ease((12-Y)/33)
if not rock_revision:
    Z+=(guide+2.25*ripples-Z)*weight

upper=np.vstack((np.array([over,*[np.interp(over,rows2[:,0],rows2[:,i]) for i in (1,2,3)]]),
                 rows2[rows2[:,0]>over]))
lower=np.vstack((rows2[rows2[:,0]<over],upper[:1]))

def offsets(rows,half):
    v=rows[:,1:3]
    d=np.gradient(v,axis=0)
    d=np.stack((-d[:,1],d[:,0]),axis=1)/np.linalg.norm(d,axis=1)[:,None]
    return np.array([v+d*np.asarray(half)[...,None],v-d*np.asarray(half)[...,None]])

def nearest_grid(rows, reach):
    """Spojitá kilometráž z nejbližšího bodu úseku, jen uvnitř pásu."""
    dist=np.full(Z.shape,np.inf)
    ht=np.zeros_like(Z)
    sta=np.zeros_like(Z)
    for (s,x,y,z),(t,u,v,w) in zip(rows,rows[1:]):
        if abs(x-u)+abs(y-v)<1e-8:
            continue
        i,j=xs.searchsorted([min(x,u)-reach,max(x,u)+reach])
        k,l=ys.searchsorted([min(y,v)-reach,max(y,v)+reach])
        if i==j or k==l:
            continue
        section=np.s_[k:l,i:j]
        ex,ey=X[section]-x,Y[section]-y
        abx,aby=u-x,v-y
        f=np.clip((ex*abx+ey*aby)/(abx*abx+aby*aby),0,1)
        dd=(ex-f*abx)**2+(ey-f*aby)**2
        ok=dd<dist[section]
        dist[section][ok]=dd[ok]
        ht[section][ok]=(z+f*(w-z))[ok]
        sta[section][ok]=(s+f*(t-s))[ok]
    return np.sqrt(dist),ht,sta

def grade_bed(rows, half, feather, core_buffer=0, cap=False):
    d,hz,s=nearest_grid(rows,half+feather+.1)
    w=1-ease((d-half)/feather)
    if core_buffer:
        w*=ease(C/core_buffer)
    if cap:
        hz=np.minimum(hz,Z)
    Z[:]+=w*(hz-Z)
    return d

r3=grade_bed(ward_profile,1.46,1.4,.42)
# Navázání výšky je spojité i několik metrů za hraničním průřezem.
access_rows=np.vstack((rows1,ward_profile[1:2]+[approach.length,0,0,0]))
if rock_revision:
    r1,_,_=nearest_grid(access_rows,87)
    # Obálky všech ramen současně: přepnutí nejbližšího ramene
    # nesmí vyrobit svislou hranu uprostřed svahu.
    floor=np.full_like(Z,-np.inf)
    ceiling=np.full_like(Z,np.inf)
    reach=87
    for s in np.linspace(0,approach.length,math.ceil(approach.length/2.5)+1):
        cx,cy,z=[np.interp(s,rows1[:,0],rows1[:,i]) for i in (1,2,3)]
        i,j=xs.searchsorted([cx-reach,cx+reach])
        k,l=ys.searchsorted([cy-reach,cy+reach])
        q=np.s_[k:l,i:j]
        limit=.78*np.maximum(0,np.hypot(X[q]-cx,Y[q]-cy)-2.15)
        floor[q]=np.maximum(floor[q],z-limit)
        ceiling[q]=np.minimum(ceiling[q],z+limit)
    rz=np.minimum(ceiling,np.maximum(Z,floor))
    conflict=floor>ceiling
    rz[conflict]=(floor[conflict]+ceiling[conflict])/2
    w=(1-ease((r1-57)/28))*ease((C-2)/4)*wet*ease((shore-.5)/7)
    # Západní bok pod věží není součást násypu traverzu. Obálka
    # výšek zasahovala až k vodě a postavila stěnu před kamerou.
    west_brow=(1-ease((X-8)/28))*ease((Y+150)/14)*(1-ease((Y+30)/19))
    Z+=(rz-Z)*w*(1-west_brow)
    restore=west_brow*ease((r1-3.1)/3.3)*wet*ease((shore-.5)/7)
    bank_rock=np.minimum(reference_ground,rock_old)+2.5*noise(X+.25*Y,Y,8,2)+1.2*grain
    Z+=(np.minimum(Z,bank_rock)-Z)*restore
    # Nízký skalní bok u řeky: srazit široký vypouklý násep,
    # bok zůstává mezi břehem a cestou, která dostane vlastní profil.
    bulge=(1-ease(np.hypot((X-24)/36,(Y+122)/28)))*ease((r1-5)/8)*wet
    Z-=bulge*np.maximum(0,Z-(reference_ground-2.8+3.1*noise(X,Y,7,5)))
    r1=grade_bed(access_rows,3.05,3.6)
else:
    r1=grade_bed(access_rows,3.45,7.8)
r0=grade_bed(village,3.15,7)
lead_ramp=np.vstack((ward_profile[-2:-1]-[17,0,0,0],lower,upper[1:10]))
if rock_revision:
    # Odlehčit vnější rameno násypu u rampy, nikoli vozovku ani nadloží domu.
    ramp_dist,_,_=nearest_grid(lead_ramp,29)
    rim=(1-ease(np.hypot((X-58)/35,(Y-11)/37)))*ease((ramp_dist-1.6)/2.5)
    crown=-26+.16*(Y-4)+4.8*noise(X+.31*Y,Y,4.9,4)+1.2*grain
    Z-=rim*np.maximum(0,Z-crown)
r2=grade_bed(lead_ramp,2.15 if rock_revision else 2.85,3.8 if rock_revision else 5.5,.78)
# U volně neseného horního mostu odřízneme jen skálu vyčnívající do mostovky.
r_upper=grade_bed(upper,1.4,1.2,0,True)
if rock_revision:
    # Na zastavěném obvodu zachovat minimální krytí základů 014,
    # na rampě převzít původní terén včetně návaznosti jejího mostku.
    near_foundations=1-ease((np.minimum(distwall,P)-.25)/1.2)
    near_foundations*=~prev_mask
    Z+=np.maximum(0,reference_ground-Z)*near_foundations
    fixed=(1-ease((np.minimum.reduce((r2,r3,r_upper)) - 1.65)/1.12))*ease((r1-2.)/3)
    Z+=(reference_ground-Z)*fixed
    # Pouze skutečné hrany mělce založených plášťů. Terén nesmí
    # odejít pod referenční patu při změně vnějšího skalního profilu.
    for name in ('Přístavek','Obvod hlavní lodi','Dílna – boční a zadní plášť','Koruna hradeb jádra'):
        coords=np.asarray(reference[name][3])
        for a,b in reference_beds[name]:
            vx,vy,vz=coords[a]
            ux,uy,uz=coords[b]
            dl=math.hypot(ux-vx,uy-vy)
            if dl<1e-8:
                continue
            reach=.58
            i,j=xs.searchsorted([min(vx,ux)-reach,max(vx,ux)+reach])
            k,l=ys.searchsorted([min(vy,uy)-reach,max(vy,uy)+reach])
            idx=np.s_[k:l,i:j]
            xx,yy=X[idx]-vx,Y[idx]-vy
            t=np.clip((xx*(ux-vx)+yy*(uy-vy))/(dl*dl),0,1)
            dist=np.hypot(xx-t*(ux-vx),yy-t*(uy-vy))
            envelope=vz+t*(uz-vz)+.19-1.10*dist
            Z[idx]=np.where(dist<reach,np.maximum(Z[idx],envelope),Z[idx])
    # Horní meze po obnově krytí pat; vnější prevét dostane úzký zářez,
    # nikoli plošné snížení celého okolí.
    z_limit=cap-.015
    enforce=(prev_mask|(outside&(distwall<=1.5)))&~near_access&~court_lock
    enforce&=(~north_east|((r2>5)&(r_upper>3)))
    Z[enforce]=np.minimum(Z[enforce],z_limit[enforce])
    # Spojka se tvaruje nakonec. Společná osa s oběma sousedy
    # má proměnlivou šířku, aby se u brány nepřekrývaly dva profily.
    link_profile=np.vstack((rows1[rows1[:,0]>approach.length-7][:-1]-[approach.length,0,0,0],
                            ward_profile,lower[1:14]+[17,0,0,0]))
    grade_bed(access_rows,2.38,.67)
    r3,link_height,link_station=nearest_grid(link_profile,4.)
    lane=np.interp(link_station,[-7,0,3.4,14,17,22],[2.38,2.38,1.59,1.59,1.85,1.85])
    ends=ease((link_station+7)/3)*ease((link_profile[-1,0]-link_station)/2)
    Z+=(link_height-Z)*(1-ease((r3-lane)/.87))*ends
    Z[court_lock]=reference_ground[court_lock]

def building_ground(x,y):
    return ground_m(x,y,reference_ground if rock_revision else None)

def draw_solid(group,name,geom,lo,hi,kind='zdivo'):
    from shapely.affinity import scale
    def conv(v):
        return (lambda x,y:float(v(x*U,-y*U))) if callable(v) else v
    solid(group,name,scale(geom,1/U,-1/U,origin=(0,0)),conv(lo),conv(hi),kind)

def prism(group,name,rows,half,thick,kind):
    """Spojitá mostovka s příčnými profily."""
    vv=offsets(rows,half).transpose(1,0,2).reshape(-1,2)
    zz=np.repeat(rows[:,3],2)
    nv=len(vv)
    vs=np.column_stack((vv,zz)).tolist()+np.column_stack((vv,zz-thick)).tolist()
    fs=[[i,i+1,i+3,i+2] for i in range(0,nv-2,2)]
    fs += [[v+nv for v in f[::-1]] for f in fs]
    rim=list(range(0,nv,2))+list(range(nv-1,0,-2))
    fs += [[i,j,j+nv,i+nv] for i,j in zip(rim,rim[1:]+rim[:1])]
    mesh_m(group,name,kind,vs,fs)

def sample(rows,s):
    return np.array([np.interp(s,rows[:,0],rows[:,i]) for i in range(4)])

def parapets(group,rows,half,last_gap=0):
    for k,path in enumerate(offsets(rows,half)):
        rail=np.column_stack((rows[:,0],path,rows[:,3]+.96))
        rail=rail[rail[:,0]<=rows[-1,0]-last_gap]
        prism(group,f'Madlo {k+1}',rail,.07,.12,'dřevo')
        for i,s in enumerate(np.linspace(rail[0,0],rail[-1,0],max(3,round((rail[-1,0]-rail[0,0])/2)))):
            q=sample(rail,s)
            draw_solid(group,f'Sloupek {k+1}.{i+1}',Point(*q[1:3]).buffer(.09,quad_segs=1),
                       q[-1]-.99,q[-1]-.04,'dřevo')

deck_rows=np.array([[0,150,-180,-83.],[35,150,-145,-83.]])
# Pevný kamenný spodek, dřevěná mostovka ve třech polích; voda skutečně pod ní.
prism('Most přes řeku','Říční mostovka',deck_rows,2.20,.52,'dřevo')
parapets('Most přes řeku',deck_rows,2.04)
for i,y in enumerate((-179.2,-166.9,-157.0,-146.0)):
    fp=Point(150,y).buffer(1.05,quad_segs=1).union(box(147.95,y-.67,152.05,y+.67)).convex_hull
    draw_solid('Most přes řeku',f'Pilíř nebo opěra {i+1}',fp,lambda x,y:ground_m(x,y)-.62,-83.50)
# Prah napojuje osu průchodu. Poslední pole 2,6 m je zvedací, zobrazené spuštěné.
split=ramp.length-2.6
hinge=sample(upper,split)
span=np.vstack((upper[upper[:,0]<split],hinge))
lift=np.vstack((hinge,upper[upper[:,0]>split]))
half=lambda rr: .87+.64*ease((ramp.length-rr[:,0]-1.15)/5.5)
prism('Most u G1','Pevná lávka k G1',span,half(span),.31,'dřevo')
prism('Most u G1','Zvedací pole u G1',lift,half(lift),.24,'dřevo')
parapets('Most u G1',span,half(span)-.16,.5)
# Podpěry nesmí obsadit spodní jízdní pás.
for i,s in enumerate((over+.55,ramp.length-4.1,ramp.length-.44)):
    _,x,y,z=sample(upper,s)
    fp=Point(x,y).buffer(.48,quad_segs=2)
    draw_solid('Most u G1',f'Podpěra G1.{i+1}',fp,lambda x,y:building_ground(x,y)-.72,z-.23)

# Z úzké opěrky u rampy se v místě výjezdu odsekne otvor.
ret=metric(src('RET'))
cutline=LineString(lower[lower[:,0]<18,1:3])
outret=ret.difference(cutline.buffer(1.67))
meshes[:]=[m for m in meshes if m[1]!='Opěrná zeď předhradí']
for i,unit in enumerate(parts(outret)):
    draw_solid('Hradby',f'Opěrná zeď předhradí {i+1}',unit,
               lambda x,y:building_ground(x,y)-1.0,lambda x,y:building_ground(x,y)+.77)
