"""Vnější pláště staveb; spouští export.py ve svém souřadném rámci."""

def fr(name):
    return src(name)

from plaste import continuous

def walls(group, name, footprint, base, top, openings, arch_specs=()):
    """Souvislý vnější plášť; tmavé výplně se do sítě zdiva neslučují."""
    footprint=set_precision(footprint.buffer(0),.0001)
    openings=[(set_precision(p.buffer(0),.0001),a,b) for p,a,b in openings]
    lower=min(base(*a) for p in parts(footprint) for a in p.exterior.coords) if callable(base) else base
    zs=sorted(set([lower,top]+[z for _,a,b in openings for z in (a,b) if lower<z<top]))
    from shapely.ops import split
    arches=[]
    by_index={}
    for i,axis,c,width,spring in arch_specs:
        p,_,apex=openings[i]
        a,b=(P(c,-100),P(c,300)) if axis==0 else (P(-100,c),P(250,c))
        line=LineString([a,b])
        def peak(x,y,axis=axis,c=c,width=width,spring=spring,apex=apex):
            return spring+(apex-spring)*max(0,1-2*abs(uv((x,y))[axis]-c)/width)
        arches.append((p,apex,line.intersection(p.buffer(.01)),peak))
        by_index[i]=(line,peak)
    continuous(footprint,openings,zs,add,group,name,base if callable(base) else None,arches)
    for i,(p,a,b) in enumerate(openings):
        shape=footprint.intersection(p).buffer(-.018/U)
        cap=min(top,b)
        if i in by_index:
            line,profile=by_index[i]
            shape=split(shape,line)
            cap=lambda x,y:profile(x,y)-.015
        for j,q in enumerate(parts(shape),1):
            if q.area>.06 and min(top,b)>max(a,lower)+.05:
                solid(group,f'{name} – výplň {i+1}.{j}',q,max(a,lower)+.012,cap,'otvor')

def roof(group, name, footprint, z, thickness=.15):
    return solid(group,name,footprint,lambda x,y:z(x,y)-thickness,z,'střecha')

def pline(prefix):
    return {name[len(prefix):]:pts for name, pts, *_ in src('EXTRA_LINES') if name.startswith(prefix)}

def planpoly(key):
    return Polygon(pline('')[key]).buffer(0)

def frontcut(line, station, width, deep=9):
    c = line.interpolate(station)
    a = line.interpolate(max(0,station-width/(2*U)))
    b = line.interpolate(min(line.length,station+width/(2*U)))
    u = src('_unit')(a.coords[0], b.coords[0])
    n = (-u[1],u[0])
    return Polygon([src('_along')(p,n,v) for p,v in [(a.coords[0],-deep),(b.coords[0],-deep),
                                                          (b.coords[0],deep),(a.coords[0],deep)]])

# Knihovna: původní sál, zachovaný jižní štít a ustoupené patro.
G = 'Knihovna'
P, uv, urect = fr('P'), fr('_uv'), fr('urect')
rd,td=src('RD'),src('TD')
def door_xy(s,t):
    return src('_along')(src('_along')(tc,rd,s/U),td,t/U)
def tower_cut(side,width):
    return Polygon([door_xy(side*s,t) for s,t in [(3.9,-width/2),(7.5,-width/2),(7.5,width/2),(3.9,width/2)]])
walls('Hlavní věž','Románský plášť',stone,h('věž příkos'),h('věž koruna'),
      [(tower_cut(-1,1.),src('H_F1'),src('H_F1')+2)]
      + [(tower_cut(sign,.65),src(key)+1.2,src(key)+head) for sign,key,head in
         [(-1,'H_F2',2.6),(1,'H_F3',2.6),(-1,'H_F4',2.2)]])
solid('Hlavní věž','Komín věže',Polygon([door_xy(s,t) for s,t in
      [(4.25,-.45),(5.15,-.45),(5.15,.45),(4.25,.45)]]),h('věž okap'),h('věž komín'))
wing_base = fr('LIB_SHELL').union(fr('RING').intersection(urect(-10, 0, 0, 62))).buffer(0)
lf0, lf1 = src('LF_U0'), src('LF_U1')
# Vnější řada oken: hradba v úseku sálu dostane průrazy, mimo stavbu zůstává.
win_outer = [src('win_out')(c) for c in src('WIN_U')]
win_inner = [src('win_yard')(c) for c in src('CENT')]
def replace_main(poly):
    global main
    main=poly
    solid('Hradby','Koruna hradeb jádra',main,founded,h('hradba'),direct_ground=True)

lib_wall_patch = main.intersection(urect(1,-21,src('E_GABLE'),12))
replace_main(main.difference(lib_wall_patch))
lib_high = (wing_base.union(lib_wall_patch).union(urect(1,-1,src('E_GABLE'),3))).buffer(.005).buffer(-.005)
walls(G,'Plášť sálu',lib_high,founded,h('knihovna koruna'),
      [(p,src('H_SILL'),src('H_APEX')) for p in win_outer+win_inner]
      + [(src('SOUTH_DOOR'),-1,2.1),(src('TUR_DOOR'),src('R2_SILL'),src('R2_DOOR_COURT'))],
      [(i,0,c,(Polygon([uv(q) for q in p.exterior.coords]).bounds[2]-
               Polygon([uv(q) for q in p.exterior.coords]).bounds[0]),src('H_SPRING'))
       for i,(c,p) in enumerate(zip([*src('WIN_U'),*src('CENT')],win_outer+win_inner))])
for i, p in enumerate(src('LF_PAD_Y')+src('LF_PAD_W')):
    if p.area > .01:
        _,v0,_,v1=Polygon([uv(q) for q in p.exterior.coords]).bounds
        slope=lambda x,y:h('hradba')-.8*max(0,min(1,(uv((x,y))[1]-v0)/(v1-v0)))
        solid(G,f'Opěrák {i+1}',p,founded,slope,direct_ground=True)
for side,axes in [('dvůr',src('LF_AX_Y')),('západ',src('LF_AX_W'))]:
    for i,u in enumerate(axes,1):
        v=src('LF_V_Y')-src('LS_T') if side=='dvůr' else src('lf_west')(u)+src('LS_T')
        d=-.25/U if side=='dvůr' else .25/U
        pier=urect(u-2.5,min(v-.1,v+d),u+2.5,max(v+.1,v+d))
        solid(G,f'Přílož patra {side} {i}',pier,h('knihovna koruna'),h('knihovna patro koruna'))
sg = urect(src('SG_IN'),-3,src('E_GABLE'),62)
def gable(x,y):
    _,v=uv((x,y))
    return h('knihovna štít')-(h('knihovna štít')-h('knihovna koruna'))*abs(v-29.5)/32.5
for lo,hi in [(-3,29.5),(29.5,62)]:
    z=solid(G,'Jižní štít '+('západ' if lo<0 else 'východ'),sg.intersection(urect(src('SG_IN')-1,lo,src('E_GABLE')+1,hi)),
            h('knihovna koruna')-.02,gable)
    if lo<0:
        quota('knihovna štít',z)
lf = src('LF_POLY')
lfwall = lf.difference(lf.buffer(-src('LS_T'),join_style=2))
walls(G,'Ustoupené patro',lfwall,h('knihovna koruna'),h('knihovna patro koruna'),
      [(urect(t-src('LC_WW')/2,src('LF_V_Y')-src('LS_T')-1,
              t+src('LC_WW')/2,src('LF_V_Y')+2),src('LC_SILL'),src('LC_APEX'))
       for t in src('LC_WIN')],
      [(i,0,t,src('LC_WW'),src('LC_SPRING')) for i,t in enumerate(src('LC_WIN'))])
def libroof(u):
    v0,v1 = src('lf_west')(u),src('LF_V_Y')
    vm=(v0+v1)/2
    pts=[P(u,v) for v in (v0-src('LS_OV')/U, v1+src('LS_OV')/U)]
    return [(pts[0],h('knihovna patro okap')),(P(u,vm),src('lf_ridge')(u)),
            (pts[1],h('knihovna patro okap'))]
def gabled(group,name,profiles):
    vs = [(x,y,z) for pr in profiles for (x,y),z in pr]
    fs = [[0,2,1], [len(vs)-3,len(vs)-2,len(vs)-1]]
    for i in range(len(profiles)-1):
        a,b=i*3,(i+1)*3
        fs.extend([[a+j,a+(j+1)%3,b+(j+1)%3,b+j] for j in range(3)])
    # Blenderova orientace se sjednotí podle znaménka objemu v Blenderu.
    add(group,name,'střecha',vs,fs)
gabled(G,'Sedlová střecha patra',[libroof(lf0),libroof(lf1)])
quota('knihovna patro hřeben',max(p[2] for p in meshes[-1][3]))
quota('knihovna patro okap',min(p[2] for p in meshes[-1][3]))
solid(G,'Pult nad severní částí sálu',src('R16_POLY'),h('knihovna koruna'),src('R16_HW'),'střecha')
G='Schodišťová věžička'
tur=src('uoct')(src('TUR_C'),src('TUR_R'))
walls(G,'Osmiboká věžička',tur.difference(src('ucirc')(src('TUR_C'),src('TUR_r'))),
      founded,h('věžička zdivo'),[(src('TUR_DOOR'),src('R2_SILL'),src('R2_DOOR_COURT'))])
ct=(src('CXT'),src('TUR_C')[1])
def octagon(r):
    return src('uoct')(ct,r/math.cos(math.pi/8))
solid(G,'Dřevěná nástavba',octagon(src('SW_')),h('věžička zdivo'),h('věžička okap'))
loft(G,'Střecha věžičky',[(list(orient(octagon(src(k)),1).exterior.coords)[:-1],h(z))
                      for k,z in [('EW_','věžička okap'),('KW_','věžička zlom')]]
     +[([P(*ct)],h('věžička špice'))])
quota('věžička špice',max(p[2] for p in meshes[-1][3]))
solid(G,'Venkovní podesta',src('R2_PLAT'),src('R2_SILL')-.32,src('R2_SILL'))
for i in range(src('R2_NO')):
    a = src('R2_PS')+(i-.75)*src('R2_TRO')/U
    p=src('_r2box')(a,a+src('R2_TRO')/U,src('R2_OW'))
    solid(G,f'Venkovní stupeň {i+1}',p,founded,max(.17,src('R2_SILL')-i*src('R2_RO')),direct_ground=True)

# SZ křídlo: výřez skutečného oblouku z pohledu 3.7.
G = 'Severozápadní křídlo'
from shapely import transform
qv=src('Wv')
ox,oy=qv(0,0)
sx=qv(1,0)[0]-ox
sy=oy-qv(0,1)[1]
def to_tz(p):
    def map_coords(xs,ys,*z):
        return [(x-ox)/sx for x in xs],[(oy-y)/sy for y in ys]
    return transform(p,map_coords,interleaved=False)
def facademesh(group,name,shape,point,depth):
    vs,fs=[],[]
    for p in parts(set_precision(shape,.00001)):
        p=orient(p,1)
        ix={}
        def idx(v,k):
            key=(*v,k)
            if key not in ix:
                a,z=v
                x,y=point(a,k*depth)
                ix[key]=len(vs)
                vs.append((x,y,z))
            return ix[key]
        for t in constrained_delaunay_triangles(p).geoms:
            c=list(orient(t,1).exterior.coords)[:-1]
            fs += [[idx(a,0) for a in c], [idx(a,1) for a in c[::-1]]]
        for r in [p.exterior,*p.interiors]:
            c=list(r.coords)
            fs.extend([idx(b,0),idx(a,0),idx(a,1),idx(b,1)] for a,b in zip(c,c[1:]))
    add(group,name,'zdivo',vs,fs)
along=src('_along')
facade_pos=lambda t,d:along(along(src('LW_S'),src('LW_CD'),t/U),src('LW_CN'),d/U)
fac = box(0,0,src('LQ_LEN'),h('SZ koruna')+.25).difference(
    unary_union([to_tz(src(k)) for k in ('_w_arch','_w_win','_w_mwin')]))
facademesh(G,'Podloubí a dvorní průčelí',fac,facade_pos,src('LQ_T'))
for i,p in enumerate(src('LW_PIERS')):
    solid(G,f'Základ pilíře {i+1}',p,founded,.05,direct_ground=True)
solid(G,'Opěráky',src('LW_BUTT'),founded,7,direct_ground=True)
solid(G,'Zadní stěna',src('LW_SUPP'),founded,
      lambda x,y:src('lq_h')(src('lq_td')((x,y))[1])-.12,direct_ground=True)
for i,p in enumerate(src('LW_FILLS')):
    solid(G,f'Boční výplň {i+1}',p,3.8,lambda x,y:src('lq_h')(src('lq_td')((x,y))[1])-.15)
quota('SZ zadní',roof(G,'Pultová střecha',src('LQ_ROOF'),lambda x,y:src('lq_h')(src('lq_td')((x,y))[1])))

# Rychta: příčné vazby nad obvodem, valba a polovalba z pohledu K.
G='Rychta'
du=src('DU_FOOT')
south_v=src('DU_GV1')
main_du=du.intersection(urect(src('E_GABLE')-.1,src('DF_HIPV'),180,south_v))
annex=du.difference(main_du)
du_wall=main_du.difference(main_du.buffer(-.48/U,join_style=2)).union(src('DU_BODY').intersection(main_du))
du_gaps=[(urect(src('E_GABLE')-4,a,src('DU_FR1')+4,b),.0,2.1) for _,a,b,_ in src('DU_DOORS')]
du_arches=[]
for k in ('DF_L1','DF_L2'):
    z,spring,apex=src(k)
    w=src('DF_LW')
    for c in (src('DF_AXH'),src('DF_AXJ')):
        du_arches.append((len(du_gaps),1,c,w,spring))
        du_gaps.append((urect(src('E_GABLE')-4,c-w/2,src('DU_FR1')+4,c+w/2),z,apex))
for c in (src('DF_AXJ'),src('DF_AXA')):
    w=src('DF_SW')
    du_gaps.append((urect(src('E_GABLE')-4,c-w/2,src('DU_FR1')+4,c+w/2),1.5,2.4))
walls(G,'Obvod hlavní lodi',du_wall,founded,h('Rychta koruna'),du_gaps,du_arches)
walls(G,'Přístavek',annex.difference(annex.buffer(-.45/U,join_style=2)).union(src('DU_BODY').difference(main_du)),
      founded,h('Rychta přístavek'),du_gaps)
a,m,b=src('E_GABLE')-src('DZ_OV')/U,src('DZ_UM'),src('DZ_UN')+src('DZ_OV')/U
dz=h('Rychta okap')
gabled(G,'Střecha Rychty',[
    [(P(a,v),dz),(P(m,v),z),(P(b,v),dz)]
    for v,z in [(src('DF_VN0'),dz+.003),(src('DF_VN1'),h('Rychta hřeben')),
                (src('DY_HIP'),h('Rychta hřeben')),(south_v,src('DY_GTOP'))]])
quota('Rychta hřeben',max(p[2] for p in meshes[-1][3]))
quota('Rychta okap',min(p[2] for p in meshes[-1][3]))
annex_roof=annex.difference(tower.buffer(.1))
def annex_z(x,y):
    u,v=uv((x,y))
    t=max(0,min(1,(v-south_v)/(src('DY_ST')-south_v)))
    chord=annex_roof.intersection(LineString([P(-180,v),P(240,v)]))
    points=[uv(q)[0] for g in getattr(chord,'geoms',(chord,)) if not g.is_empty for q in g.coords]
    low=src('E_GABLE')
    wide=max(.1,max(points,default=u)-low,u-low)
    return h('Rychta přístavek')+(h('Rychta pult')-h('Rychta přístavek'))*t*max(0,min(1,(u-low)/wide))
for aa,bb in [(south_v-1,src('DY_ST')),(src('DY_ST'),250)]:
    f=annex_roof.intersection(urect(-200,aa,210,bb))
    if f.area>1:
        roof(G,'Pult přístavku',f,annex_z)
solid(G,'Přístavek – zvýšené čelo',annex_roof.difference(annex_roof.buffer(-.45/U,join_style=2)),
      h('Rychta přístavek')-.16,lambda x,y:annex_z(x,y)-.15)
solid(G,'Komín',src('DU_CHIM'),h('Rychta koruna')-.02,src('DZ_CHH'))
solid(G,'Lávka k věži',src('DU_BRIDGE'),6.68,7.)
balcony=src('DU_BALC')
solid(G,'Venkovní ochoz k prevétu',balcony,6.68,7.)
# Krátká stropnice přes projektovanou spáru mezi ochozem a lícem.
from shapely.ops import nearest_points
def tie(label,a,b,z,span):
    p,q=nearest_points(a,b)
    if p.distance(q)>.001:
        solid(G,label,LineString([p,q]).buffer(span/U,cap_style=3),z-.22,z)
tie('Nosník ochozu',balcony,main,6.84,.12)
tie('Krakorec prevétu',src('PREVET'),main,6.66,.15)
solid('Hradby','Prevét',src('PREVET'),6.60,9.24)

# Východní křídlo: skutečná zalomená čára průčelí a půdorys patra.
G='Východní křídlo'
ch=src('_p2build')()
fline=ch['fline']
east_foot=ch['floor_front'].buffer(.035).buffer(-.035)
east_foot=unary_union([p for p in parts(east_foot) if p.area>2])
t1=src('_t1_build')()[0]
east_foot=east_foot.difference(t1)
shop=src('WORKSHOP').difference(tower).difference(main)
shop_wall=src('WS_WALL').difference(main)
walls(G,'Dílna – dvorní stěna',shop_wall,founded,h('dílna okap'),
      [(src('WS_DOOR'),.13,2.18),(src('WS_WIN'),1.10,2.55)])
shopline=src('_wface')
workends=list(shopline.coords)
k=workends[0]
def shopz(x,y):
    return h('dílna střecha')-(h('dílna střecha')-h('dílna okap'))*shopline.project(Point(x,y),normalized=True)
roof(G,'Pult dílny',shop,shopz)
cap=shop_wall.intersection(shop)
solid(G,'Dílna – dvorní stěna pod střechou',cap,h('dílna okap')-.003,lambda x,y:shopz(x,y)-.15)
returns=shop.difference(shop.buffer(-.42/U,join_style=2)).difference(shop_wall)
solid(G,'Dílna – boční a zadní plášť',returns,founded,lambda x,y:shopz(x,y)-.15,direct_ground=True)
kit=src('KIT3_OUT').difference(src('KIT3_IN')).difference(main)
walls(G,'Přízemní stěny kuchyně a skladu',kit.union(src('SK_WALL')).difference(main),
      founded,h('východ podhled'),[(src('KIT_DOOR_Y'),-.20,1.85),(src('SK_DOOR'),-.48,1.57),
      (src('E4_SACHTA_ENTRY'),src('E4_SACHTA_PRAH_Z'),1.80)]+[(p,1.1,2.65) for p in src('KIT_WINS')+[src('K3_WIN')]])
for name,p in src('E4_GROUND'):
    p=p.difference(main)
    if p.area > .01:
        solid(G,name.replace('e4-','').replace('-',' '),p,founded,h('východ podhled'),direct_ground=True)
a,b=src('E4_PIER_CENTRES')
u=along(a,src('_unit')(a,b),100)
end=LineString([a,u]).intersection(src('CURTAIN_CROWN')).geoms[0].coords[-1]
beam=LineString([along(a,src('_unit')(a,b),-.30/U),end]).buffer(.15/U,cap_style=2)
solid(G,'Průvlak nad vjezdem',beam,h('východ průvlak'),h('východ podhled'))
pitch=math.tan(math.pi/6)
# Podélné osy dvou doložených příčných profilů z C–C a D–D.
eastsegs = [LineString([a,b]) for a,b in zip(fline.coords,list(fline.coords)[1:])]
def eaves_dist(x,y):
    p=Point(x,y)
    seg=min(eastsegs,key=p.distance)
    a,b=seg.coords
    dx,dy=src('_unit')(a,b)
    return (-(x-a[0])*dy+(y-a[1])*dx)*U
def eastz(x,y):
    # Horní mez podle L: od řezu C–C ke konci nad vjezdem klesá.
    pos=max(0,min(1,(-y-224)/66))
    limit=(1-pos)*h('východ hřbet C')+pos*h('východ hřbet D')
    return min(limit,h('východ okap')+pitch*(eaves_dist(x,y)+.85))
outface=ch['strip_out'].difference(ch['strip_in']).intersection(east_foot)
op=[]
for a,b in zip(fline.coords,list(fline.coords)[1:]):
    seg=LineString([a,b])
    length=seg.length*U
    n=max(1,round(length/2.4))
    if length/n>=1.8:
        op.extend((frontcut(seg,seg.length*(i+.5)/n,.9),4.65,6.25) for i in range(n))
walls(G,'Dvorní průčelí patra',outface,h('východ podhled'),h('východ okap'),op)
crown=src('CURTAIN_CROWN')
ef = east_foot.union(src('_p2strip')(fline,.85/U)).difference(t1).difference(crown).buffer(0)
# 4.2/C: 0,50 m při vnitřním líci hradby. Před G2 obvod uzavírá
# vlastní zeď T1; tam tuto stěnu ani střechu nezdvojujeme.
back=ef.intersection(crown.buffer(.50/U,join_style=2)).difference(outface)
back=unary_union([p for p in parts(back) if p.area>.25])
solid(G,'Zadní zeď patra',back,3.8,lambda x,y:eastz(x,y)-.15)
for i,p in enumerate(parts(east_foot.difference(crown))):
    if p.area>.08:
        solid(G,f'Podhled patra {i+1}',p,h('východ podhled'),3.80)
roof(G,'Pult kuchyně a vjezdu',ef,eastz)
solid(G,'Pás nad dvorním průčelím',outface,h('východ okap'),lambda x,y:eastz(x,y)-.15)
# Čela jen na koncích dlouhého pultu, bez vnitřních stěn z plného podlaží.
s_end=LineString([fline.coords[0],(147,-60)])
n_end=LineString([fline.coords[-1],(195,-288)])
for pos, edge in enumerate([s_end,n_end],1):
    geom=ef.intersection(edge.buffer(.35/U,cap_style=2)).difference(back).difference(outface)
    if geom.area > 1:
        solid(G,f'Pohledová část štítu {pos}',geom,3.8,lambda x,y:eastz(x,y)-.15)
solid(G,'Sdílený komín kuchyně a dílny',box(78-2.6,-64.0,78+2.6,-58.8),3.3,h('východ komín'))

G='Věž T1'
t_outer,t_wall,_,_,_,_,t_windows,_=src('_t1_build')()
t_ring=t_outer.difference(t_outer.buffer(-src('T1_WALL')/U,join_style=2))
walls(G,'Nadezdění T1',t_ring,7.,h('T1 koruna'),
      [(Polygon([along(p,n,s) for p,s in [(a,4),(b,4),(b,-7),(a,-7)]]),
        src('T1_SILL'),src('T1_HEAD')) for _,_,_,n,(a,b) in t_windows])
# Špice nad středem T1 z řezu E–E′. Vějíř se nejdřív ořízne
# skutečným obvodem; jeho vpadlé rohy ukončí roviny zase na okapu.
from shapely.ops import polylabel, polygonize
outline=orient(set_precision(t_outer.simplify(.025),.0001),1)
tip=polylabel(outline,.01).coords[0]
spokes=[LineString([tip,p]) for p in list(outline.convex_hull.exterior.coords)[:-1]]
edges=unary_union([outline.boundary,*spokes])
segments={}
vs,fs,node=[],[],{}
def r_id(p,top):
    key=(round(p[0],8),round(p[1],8),top)
    if key not in node:
        z=h('T1 koruna') if top else h('T1 koruna')-.12
        if top and math.dist(tip,p)<1e-6:
            z=h('T1 špice')
        elif top and outline.boundary.distance(Point(p))>1.e-6:
            radius=outline.boundary.distance(Point(tip))
            z+=min(1,outline.boundary.distance(Point(p))/radius)*(h('T1 špice')-z)
        node[key]=len(vs)
        vs.append((*p,z))
    return node[key]
for panel_part in polygonize(edges):
    if not outline.covers(panel_part.representative_point()):
        continue
    for tri in constrained_delaunay_triangles(orient(panel_part,1)).geoms:
        cs=list(orient(tri,1).exterior.coords)[:-1]
        top=[r_id(p,True) for p in cs]
        base=[r_id(p,False) for p in cs]
        fs.extend([top,base[::-1]])
        for i,j in [(0,1),(1,2),(2,0)]:
            k=tuple(sorted((top[i],top[j])))
            if k in segments:
                del segments[k]
            else:
                segments[k]=[base[i],base[j],top[j],top[i]]
fs.extend(segments.values())
add(G,'Stan T1','střecha',vs,fs)
quota('T1 špice',max(p[2] for m in meshes if m[0]==G for p in m[3]))

# Předhradí, tři pulty, oddělující požární zeď, průjezd dolní branou.
G='Vnější brána'
gate=src('GATE')
plate=h('strážce okap')
solid(G,'Brána dole – ostění',src('GATEB'),founded,-4.0,direct_ground=True)
gate_shell=gate.difference(gate.buffer(-.50/U,join_style=2))
gate_cuts=[]
for frame,a,b in src('E4C_WINDOWS'):
    gate_cuts.append((Polygon([frame(a,-9),frame(b,-9),frame(b,9),frame(a,9)]),-2.75,-1.25))
walls(G,'Byt strážce – horní plášť',gate_shell,-4.0,plate,gate_cuts)
solid(G,'Nadpraží průjezdu',gate.intersection(src('_gcut')),-4.65,-4.)
def baileyroof(group,name,f,frame,west,high):
    p,q=frame(0,0),frame(1,0)
    # Na šikmém půdorysu je výška nezávislá na podélné poloze:
    # v každém příčném řezu je západní hrana okap a východní hřbet.
    d=src('_unit')(p,q)
    n=(d[1],-d[0])
    if n[0]<0:
        n=(-n[0],-n[1])
    def along_axis(x,y):
        return (x-p[0])*d[0]+(y-p[1])*d[1]
    vertices=[v for poly in parts(f) for v in poly.exterior.coords]
    start,end=min(along_axis(*v) for v in vertices),max(along_axis(*v) for v in vertices)
    def z(x,y):
        s=max(start+.002,min(end-.002,along_axis(x,y)))
        base=along(p,d,s)
        band=f.intersection(LineString([along(base,n,-200),along(base,n,250)]))
        span=[(v[0]-base[0])*n[0]+(v[1]-base[1])*n[1]
              for g in getattr(band,'geoms',(band,)) if not g.is_empty for v in g.coords]
        if not span or max(span)-min(span)<.02:
            return west
        t=((x-base[0])*n[0]+(y-base[1])*n[1]-min(span))/(max(span)-min(span))
        return west+(high-west)*max(0,min(1,t))
    wall=f.difference(f.buffer(-.46/U,join_style=2))
    # Na okapu fasáda doběhne až k hornímu líci hmotové krytiny,
    # na štítech do spodního líce. Nikde se nezakryje otvor pod korunou.
    solid(group,name+' – štíty',wall,west-.155,lambda x,y:z(x,y)-.149)
    roof(group,name+' – krytina',f,z)
    return z
gatez=baileyroof(G,'Pult nad branou',gate,src('e4c_gw'),plate,h('brána vysoká hrana'))
solid(G,'Komín strážce',src('E4B_GUARD_CHIM'),plate-.22,4.0)
G='Stáje'
guard=src('E4C_STAB_UP').union(src('E4C_JET_POLY').intersection(src('E4C_STAB_UP').buffer(6))).difference(gate)
stablewall=unary_union([src('STAB'),src('E4B_WEST')])
def cut(frame,bounds):
    a,b=bounds
    return Polygon([frame(a,-12),frame(b,-12),frame(b,12),frame(a,12)])
walls(G,'Stáje a schodišťová přístavba',stablewall,founded,-3.95,[
    (cut(src('E4B_GUARD_XY'),src('E4B_GUARD_DOOR')),-6.8,-4.75),
    (cut(src('E4B_GUARD_XY'),src('E4B_STABLE_DOOR')),-7.27,-4.87)])
solid(G,'Podhled sýpky',guard,-3.95,-3.6)
def bailey_windows(tags,z):
    for tag in tags:
        seg=src('E4C_SEGS')[tag]
        a,b=seg['s'][0],seg['s'][-1]
        n=max(1,round((b-a)/2.4))
        for i in range(n):
            t=a+(b-a)*(i+.5)/n
            yield cut(seg['fr'],(t-.375,t+.375)),z+.85,z+2.35
walls(G,'Sýpka',guard.difference(guard.buffer(-.46/U,join_style=2)),-3.6,plate,
      list(bailey_windows(('s1','s2'),-3.6)))
baileyroof(G,'Pult nad sýpkou',guard,src('E4B_GUARD_XY'),plate,h('sýpka vysoká hrana'))
G='Čítárna'
reader=src('E4C_LIB_UP').union(src('E4C_JET_POLY').intersection(src('E4C_LIB_UP').buffer(6))).difference(guard)
reader=reader.difference(src('E4C_FIRE_UP'))
walls(G,'Dolní plášť čítárny',reader.difference(reader.buffer(-.6/U,join_style=2)),founded,-3.15,[
    (cut(src('E4B_READ_XY'),src('E4B_READ_DOOR')),-6.2,-4.15)])
solid(G,'Podhled čítárny',reader,-3.15,-2.8)
walls(G,'Horní plášť čítárny',reader.difference(reader.buffer(-.4/U,join_style=2)),-2.8,0,
      list(bailey_windows(('c0','c'),-2.8)))
baileyroof(G,'Pult nad čítárnou',reader.buffer(.03/U,join_style=2),src('E4B_READ_XY'),0,h('čítárna vysoká hrana'))
solid(G,'Komín čítárny',src('E4B_READ_CHIM'),-3.15,4.2)
solid(G,'Požární zeď',src('E4B_FIRE'),founded,-2.8,direct_ground=True)
solid(G,'Požární zeď – nadezdění',src('E4C_FIRE_UP'),-2.8,h('požární zeď koruna'))

G='Studna'
for nm in ('l','p'):
    key='e1-rumpal-sloup-'+nm
    if key in pline(''):
        solid(G,'Stojka rumpálu '+nm,planpoly(key),founded,1.88,direct_ground=True)
else:
    pts=pline('')['e1-rumpal-val']
    solid(G,'Hřídel rumpálu',LineString(pts).buffer(.10/U,cap_style=2),1.48,1.68)
