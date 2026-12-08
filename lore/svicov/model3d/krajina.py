"""V-A: krajinná obálka v metrech. Volá export.py po kontrolách zdrojového hradu."""
from shapely import contains_xy, distance, intersects_xy, points
from shapely.affinity import scale

def metric(geom):
    return scale(geom,U,-U,origin=(0,0))

def ease(t):
    t = np.clip(t,0,1)
    return t*t*(3-2*t)

def profile(v, pairs):
    return np.interp(v,*np.asarray(pairs).T)

def project(x,y,line):
    """Kolmá vzdálenost, staničení a znaménko levého břehu lomené osy."""
    best = np.full(np.broadcast(x,y).shape,np.inf)
    s = signed = np.zeros_like(best)
    start = 0.
    for (a,b),(c,d) in zip(line,line[1:]):
        l = math.hypot(c-a,d-b)
        u,v = (c-a)/l,(d-b)/l
        t = np.clip((x-a)*u+(y-b)*v,0,l)
        dd = (x-a-t*u)**2+(y-b-t*v)**2
        ok = dd < best
        s = np.where(ok,start+t,s)
        signed = np.where(ok,np.sign(u*(y-b)-v*(x-a)),signed)
        best = np.minimum(best,dd)
        start += l
    return np.sqrt(best),s,signed

def smooth_axis(controls):
    v=np.array(controls,dtype=float)
    for _ in range(3):
        q=(3*v[:-1]+v[1:])/4
        r=(v[:-1]+3*v[1:])/4
        v=np.vstack((v[:1],np.stack((q,r),axis=1).reshape(-1,2),v[-1:]))
    return v.tolist()

river = smooth_axis([(-66,310),(-59,225),(-54,150),(-49,78),(-46,31),
                     (-45,9),(-40,-31),(-38,-65),(-23,-114),(7,-141),
                     (43,-151),(88,-162),(144,-160),(185,-159),
                     (232,-165),(274,-172),(357,-202)])
brook = smooth_axis([(275,306),(264,258),(276,230),(266,198),(258,151),
                     (258,113),(244,77),(258,36),(245,-11),(254,-42),
                     (249,-72),(259,-98),(253,-134),(260,-170)])
bridge_station = float(project(150,-160,river)[1])
rng=np.random.default_rng(14014)
seeds={i:rng.uniform(-1,1,(180,180)) for i in (0,1,2,3,4,5,6,7,8,9)}

def noise(x,y,scale,band):
    grid=seeds[band]
    u,v=x/scale+75.51,y/scale+77.03
    i,j=np.floor(u).astype(int),np.floor(v).astype(int)
    a,b=ease(u-i),ease(v-j)
    i,j=i%179,j%179
    return (grid[j,i]*(1-a)+grid[j,i+1]*a)*(1-b)+(grid[j+1,i]*(1-a)+grid[j+1,i+1]*a)*b

def river_width(s):
    return 13.6+2.6*noise(s,s*0+25,41,9)+1.2*noise(s,s*0+19,16,5)

def brook_width(s):
    return 3.9+.9*noise(s,s*0+47,21,6)

def water(s):
    return -90 + np.where(s<bridge_station,2*(1-s/bridge_station),
                          -(s-bridge_station)/218)

core = metric(unary_union([src('CURTAIN_CROWN'),added,tower]).convex_hull)
ward = metric(unary_union([src(k) for k in ('GATE','STAB','RET','ENTR','E4B_WEST')]).convex_hull)
# Váhy po skicované stopě, nikoli dělení ostrohu na dvě pravoúhlé desky.
def footprints(x,y):
    ps = points(*np.broadcast_arrays(x,y))
    return distance(ps,core),distance(ps,ward)

def old_surface(x,y):
    i=np.clip((x/U-x0)/step,0,field.shape[1]-1.00001)
    j=np.clip((-y/U-y0)/step,0,field.shape[0]-1.00001)
    a,b=i.astype(int),j.astype(int)
    u,v=i-a,j-b
    p,q,r,s=field[b,a],field[b,a+1],field[b+1,a+1],field[b+1,a]
    return np.where(u>=v,p+(q-p)*u+(r-q)*v,p+(r-s)*u+(s-p)*v)-ref

xs=np.unique(np.r_[np.arange(-250,351,2),np.round(np.arange(-19.92,44,.24),2),
                   np.arange(44.5,66,.5)])
ys=np.unique(np.r_[np.arange(-300,301,2),np.round(np.arange(-17.88,45,.24),2),
                   np.arange(45,55,.5)])
X,Y=np.meshgrid(xs,ys)
D,S,B=project(X,Y,river)
W=water(S)
db,sb,_=project(X,Y,brook)
wet=B>0
ripples=(1.34*noise(X,Y,27,0)+.62*noise(X,Y,13,1)+.26*noise(X,Y,6,2))
grain=noise(X,Y,3.8,3)
# Na Z svislejší čelo. Šikmé lavice a žebra v několika měřítkách,
# bez posunu hladiny ani zářezu koryta.
facies=5.8*noise(X*.48+Y*.34,Y,12,4)+2.5*noise(X*.41,Y+X*.56,6.3,5)+grain*.9
wx=X-np.interp(Y,[-120,-60,-10,20,60,150,300],[-20,-38,-42,-45,-48,-55,-60])
zwest=profile(wx+(facies+2.3*ripples)*ease((wx-9)/13),
              [(0,-91),(7,-89),(9,-87),(17,-72),(19.8,-70),(21.2,-64),
               (22.5,-60),(25,-59),(26.3,-50),(27.5,-44),
               (29.5,-43),(31.3,-30),(33,-29),(34.5,-16),
               (37,-14),(41,-4),(48,1),(80,20),(200,85)])
sy=Y-np.interp(X,[-38,-20,40,150,260,350],[-60,-120,-155,-160,-170,-200])
zsouth=profile(sy+1.9*ripples*ease((sy-10)/20),
               [(0,-91),(8,-89),(14,-82),(31,-71),(50,-61),(69,-51),
                (84,-42),(96,-28),(104,-25),(115,-18),(122,-18),(135,-10),(148,-7),(164,1),(190,25)])
# Pod věží je jižní skála kratší a strmější než na JV, kde je podélný bok.
zchin=profile(-Y+3.1*ripples,
              [(0,2),(13,-1),(20,-9),(23,-10),(30,-23),(35,-28),
               (44,-42),(49,-43),(57,-55),(63,-60),(75,-71),(99,-88),(135,-95)])
zsouth=np.minimum(zsouth,zsouth+(zchin-zsouth)*(1-ease((X-8)/55)))
zeast=profile(X,[(0,10),(20,2),(35,-9),(60,-20),(120,-50),(200,-72),(255,-80),(275,-85)])
zeast+=ripples*3.4
znorth=profile(Y,[(15,6),(37,-2),(70,-20),(110,-35),(190,18),(250,88),(274,75),(300,13)])
head=np.minimum(np.minimum(zwest,zsouth),np.minimum(zeast,znorth))
if rock_revision:
    # Široký JV bok místo stupňovitého plošného profilu pod starou silnicí.
    flank=-87+.43*(Y+145)-.13*(X-26)+4.2*ripples+1.2*grain
    q=ease((X-8)/55)*ease((Y+154)/34)*(1-ease((X-213)/46))
    head+=(np.minimum(flank,zeast+14)-head)*q
north=np.exp(-((X-50-25*noise(X,Y,107,6))/65)**2)*(znorth+88)+W+12*noise(X,Y,41,5)
if rock_revision:
    # Vzdálený sever tvoří dvě široká ramena a sedélko, ne špička za hradem.
    spine=(.57*np.exp(-((X-26)/119)**2)+.43*np.exp(-((X-118)/104)**2))
    height=profile(Y,[(110,53),(152,62),(182,91),(213,125),(241,139),(262,131),(300,90)])
    north=W+spine*(height+16*noise(X,Y,54,6)+7*noise(X,Y,24,3))
head += ease((Y-115)/75)*(north-head)
crest=306+9*noise(X,Y,59,6)
ridge=(np.exp(-((X-crest)/48)**2)*ease((Y+173+5*ripples)/109)
       *ease((300-Y)/127)*ease((D-21)/32))
east=-85+(159+34*noise(X,Y,46,7)+7*ripples)*ridge
if rock_revision:
    crest=306+11*noise(X,Y,45,6)+7*noise(X,Y,19,4)
    spine=np.exp(-((X-crest)/63)**2)
    height=139+22*noise(X,Y,49,7)+12*noise(X,Y,21,5)+6*ripples
    east=-85+height*spine*ease((Y+190)/161)*ease((300-Y)/108)*ease((D-24)/48)
    east+=16*np.exp(-((X-326)/33)**2)*noise(X,Y,68,4)*ease((Y+178)/100)
head += ease((X-241)/57)*(east-head)
valley=(-85+3.1*noise(X,Y,53,8)+1.1*noise(X,Y,22,3)
        +profile(D,[(0,0),(21,0),(65,2),(130,4),(172,11),(240,40),(340,116)]))
western=(profile(D,[(0,0),(23,1),(45,10),(100,63),(160,127),(215,176),(270,188)])
         +12*noise(X,Y,54,4)*ease((D-35)/37)
         +5*ripples*ease((D-25)/41))*ease((Y+173)/173)
if rock_revision:
    western*=.69+.22*ease((Y+150)/190)+.10*noise(X,Y,55,2)
Z=np.where(wet,head,valley+western)
shore=D-river_width(S)/2
bank=W-.39+np.clip(shore*.65,-3.0,9.)+grain*.25*ease((shore-.2)/3.2)
if rock_revision:
    taper=(1-ease((Y+72)/63))*ease((Y+150)/27)*ease((X+99)/26)
    Z=np.where(wet,Z,Z+(np.minimum(Z,-84+.17*np.maximum(0,shore))-Z)*taper)
Z=np.where(shore<3.5,bank,bank+(Z-bank)*ease((shore-3.5)/10.5))
# Nepravidelná příčná žebra a nižší suť. Různé fáze v X/Z vedou i šikmo,
# ne pouze svisle pod kótou jedné vrstevnice.
cliff=ease((shore-5)/10)*ease((X+45)/20)*(1-ease((X+10)/35))*ease((Y+110)/25)
Z+=wet*cliff*(5.2*noise(X+Y*.23,Y*.58,9,2)+2.5*noise(X,Y,4.8,0)+.7*grain)
brook_length=LineString(brook).length
wb=-90+55*(1-np.clip(sb/brook_length,0,1))
if rock_revision:
    bankdist=np.maximum(0,db-brook_width(sb)/2)
    # Plynule otevřená údolnice, ne úzký zářez, který ufikne bok hřbetu.
    Z=np.minimum(Z,np.where(wet,wb-.65+bankdist*.59+.0085*bankdist**2,Z))
else:
    Z=np.minimum(Z,np.where(wet,wb-.65+np.maximum(0,db-brook_width(sb)/2)*1.2,Z))
C,P=footprints(X,Y)
fines=old_surface(X,Y)
# Vyhlazení lokálních ostrých vrcholů 008 u pat; historický sklon se zachová.
soft=sum(old_surface(X+i,Y+j) for i in (-.72,0,.72) for j in (-.72,0,.72))/9
local=fines+(soft-fines)*ease((C+.3)/1.8)
# Lokální uhlazení udusaných plošin a skalních výchozů u problematických pat.
for cx,cy,r,level,t in (
    (29.1,29.6,4.7,-1.90,.98),(24.5,36.2,5.5,-3.25,.98),
    (4.8,39.1,4.2,-2.10,.99),(-13,15.9,4.9,-3.35,.96),
    (-10.2,5.3,4.9,-1.47,.96),(-2.1,.2,2.4,-.14,.90),
    (10,-7.8,2.6,-.31,.91),(17.8,-6.1,4.1,-4.26,.93),
    (18.2,11.5,4.0,-.72,.97),(22.8,22.9,4.1,-2.35,.97)):
    out=((X-cx)*(cx-8)+(Y-cy)*(cy-18))/math.hypot(cx-8,cy-18)
    f=t*(1-ease((np.hypot(X-cx,Y-cy)-.83)/(r-.83)))*ease((out+1.6)/1.20)
    local+=(level-.30*np.maximum(0,out)-local)*f
nearward=1-ease((P-2)/8)
nearcore=1-ease((C-2)/14)
near=1-(1-nearcore)*(1-nearward)
local-=6*nearward*ease((C-.8)/3.7)
Z+=(local-Z)*near

def ground_m(x,y,field=None):
    if field is None:
        field=Z
    i=np.clip(np.searchsorted(xs,x,side='right')-1,0,len(xs)-2)
    j=np.clip(np.searchsorted(ys,y,side='right')-1,0,len(ys)-2)
    u=(x-xs[i])/(xs[i+1]-xs[i]); v=(y-ys[j])/(ys[j+1]-ys[j])
    p,q,r,s=field[j,i],field[j,i+1],field[j+1,i+1],field[j+1,i]
    # Stejná úhlopříčka jako v síti (Y roste na sever).
    return np.where(u>=v,p+(q-p)*u+(r-q)*v,p+(r-s)*u+(s-p)*v)

def terrain_crossings(a,b):
    """Parametry průsečíků úsečky s hranami skutečné výškové mřížky."""
    x,y=a[:2]; u,v=b[:2]
    stride=[0.,1.]
    for p,q,grid in ((x,u,xs),(y,v,ys)):
        if abs(q-p)>1e-10:
            i,j=grid.searchsorted([min(p,q),max(p,q)])
            stride.extend(t for s in grid[i:j] if 0<(t:=(s-p)/(q-p))<1)
    stride=np.unique(stride)
    mid=(stride[1:]+stride[:-1])/2
    ii=np.clip(xs.searchsorted(x+mid*(u-x))-1,0,len(xs)-2)
    jj=np.clip(ys.searchsorted(y+mid*(v-y))-1,0,len(ys)-2)
    sx,sy=xs[ii+1]-xs[ii],ys[jj+1]-ys[jj]
    da=(x-xs[ii])/sx-(y-ys[jj])/sy
    db=(u-x)/sx-(v-y)/sy
    td=np.divide(-da,db,out=np.full_like(db,-1.),where=abs(db)>1e-10)
    return np.unique(np.r_[stride,td[(td>stride[:-1])&(td<stride[1:])]])

def mesh_m(group,name,kind,vertices,faces):
    meshes.append((group,name,kind,vertices,faces))

meshes[:]=[(g,n,k,v,f) for g,n,k,v,f in meshes if g not in ('Krajina','Most')]
original_tops={n:max(z for _,_,z in v) for g,n,k,v,f in meshes if k=='střecha'}
ward_roofs={n for g,n,k,v,f in meshes if k=='střecha' and g in ('Vnější brána','Stáje','Čítárna')}
if not cesta_015:
    for g,n,k,v,f in meshes:
        if g in ('Vnější brána','Stáje','Čítárna') or n in ('Opěrná zeď předhradí','Nízká zeď k bráně','Požární zeď','Požární zeď – nadezdění'):
            for p in v:
                p[2]-=6

if rock_revision:
    exec(Path('skala.py').read_text())
exec(Path('cesta_015.py' if cesta_015 else 'doprava.py').read_text())
if rock_revision and os.getenv('SVICOV_TEST_NADVORI')=='1':
    # Konzervativní svědek uvnitř obrysu, až po všech úpravách terénu.
    iy,ix=np.argwhere(intersects_xy(outline.buffer(-2),X,Y))[0]
    Z[iy,ix]+=.25

nx,ny=len(xs),len(ys)
idx=np.arange(nx*ny).reshape(ny,nx)
a,b,c,d=idx[:-1,:-1].ravel(),idx[:-1,1:].ravel(),idx[1:,1:].ravel(),idx[1:,:-1].ravel()
tri=np.stack((np.stack((a,b,c),axis=1),np.stack((a,c,d),axis=1)),axis=1).reshape(-1,3)
rim=idx[0,:].tolist()+idx[1:,-1].tolist()+idx[-1,-2::-1].tolist()+idx[-2:0:-1,0].tolist()
verts=np.stack((X.ravel(),Y.ravel(),Z.ravel()),axis=1).round(5).tolist()
base=len(verts)
verts += [[verts[i][0],verts[i][1],-98] for i in rim]
faces=tri.tolist()+[list(range(base+len(rim)-1,base-1,-1))]
faces.extend([b,a,base+i,base+(i+1)%len(rim)] for i,(a,b) in enumerate(zip(rim,rim[1:]+rim[:1])))
mesh_m('Krajina','Skalní ostroh a údolí','terén',verts,faces)
dy,dx=np.gradient(Z,ys,xs)
slope=np.hypot(dx,dy)
rock=ease((slope-1.05)/1.05)*ease((Z+83)/19)
if rock_revision:
    rock=ease((slope-.79)/1.31+.25*noise(X,Y,7.3,1))*ease((Z+83)/19)
patch=.52+.36*noise(X,Y,28,8)+.13*noise(X,Y,8,7)
colors=np.where(rock>.36,6+np.clip(((rock-.36)*5.2+grain*.52+1).astype(int),0,4),
        np.where((D<24)&(Z<-75)&(wet),5,np.clip((patch*4.8).astype(int),0,4)))
krajina={'barvy':np.repeat(colors[:-1,:-1].ravel(),2).tolist()}
if not reference_only:
    exec(Path('povrch.py').read_text())
if rock_revision:
    from base64 import b64encode
    # Spojitá vertex barva i na nových hranách střihu vozovky.
    moss=np.clip(.52+.27*noise(X,Y,21,6)+.19*noise(X,Y,6,9),0,1)
    grass=np.array([.22,.29,.135])+moss[...,None]*np.array([.14,.14,.08])
    stone=np.array([.39,.38,.32])+np.clip(.48+.22*grain+.21*noise(X,Y,8,2),0,1)[...,None]*.16
    exposure=(ease((slope-.71)/1.07+.32*noise(X,Y,6.1,2))
              *ease((Z+82)/20))
    surface=grass+(stone-grass)*exposure[...,None]
    vx,vy=np.asarray(verts[base:])[:,:2].T
    i=np.clip(xs.searchsorted(vx)-1,0,len(xs)-2)
    j=np.clip(ys.searchsorted(vy)-1,0,len(ys)-2)
    u=((vx-xs[i])/(xs[i+1]-xs[i]))[:,None]
    v=((vy-ys[j])/(ys[j+1]-ys[j]))[:,None]
    extra=(surface[j,i]*(1-u)+surface[j,i+1]*u)*(1-v)+(surface[j+1,i]*(1-u)+surface[j+1,i+1]*u)*v
    rgb=np.vstack((surface.reshape(-1,3),extra))
    srgb=np.asarray(np.clip((1.055*rgb**(1/2.4)-.055)*255+.5,0,255),dtype='u1')
    krajina['plynula_barva']=b64encode(srgb.tobytes()).decode('ascii')
if not cesta_015:
    exec(Path('podlozi.py').read_text())
if not reference_only:
    exec(Path('les.py').read_text())
if not cesta_015:
    err=max(abs(max(z for _,_,z in v)-original_tops[n]+(6 if n in ward_roofs else 0))
            for g,n,k,v,f in meshes if n in original_tops)
    checks.append(f'{"OK" if err<=1e-5 else "CHYBA"} zachování nejvyšších bodů střech jádra a posun předhradí −6 m: max. odchylka {err:.6f} m')
    failed|=err>1e-5

def water_mesh(name,line,width,height):
    axis=LineString(line)
    coords=list(axis.coords)
    stations=[0.]
    for a,b in zip(coords,coords[1:]):
        stations.append(stations[-1]+math.dist(a,b))
    n=math.ceil(axis.length/2)
    stations=sorted(set(stations+np.linspace(0,axis.length,n+1).tolist()))
    vs=[]
    for s in stations:
        x,y=axis.interpolate(s).coords[0]
        a,b=axis.interpolate(max(0,s-.3)),axis.interpolate(min(axis.length,s+.3))
        dx,dy=b.x-a.x,b.y-a.y
        t=width(s)/math.hypot(dx,dy)/2
        vs.extend([[x-dy*t,y+dx*t,float(height(s))],[x+dy*t,y-dx*t,float(height(s))]])
    fs=[[i,i+1,i+3,i+2] for i in range(0,len(vs)-2,2)]
    nv=len(vs)
    vs += [[x,y,z-.3] for x,y,z in vs]
    fs += [[v+nv for v in f[::-1]] for f in fs]
    rim=list(range(0,nv,2))+list(range(nv-1,0,-2))
    fs += [[i,j,j+nv,i+nv] for i,j in zip(rim,rim[1:]+rim[:1])]
    mesh_m('Krajina',name,'voda',vs,fs)

water_mesh('Řeka',river,river_width,water)
water_mesh('Východní potok',brook,brook_width,lambda s:-90+55*(1-s/brook_length))
ground=lambda x,y:float(ground_m(x*U,-y*U))
if cesta_015:
    exec(Path('kontrola_cesty_015.py').read_text())
elif rock_revision and not reference_only:
    exec(Path('kontrola_skaly.py').read_text())
