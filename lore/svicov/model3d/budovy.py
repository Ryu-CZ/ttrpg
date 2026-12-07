"""Vnější pláště staveb; spouští export.py ve svém souřadném rámci."""

def fr(name):
    return src(name)

def planbounds(geom, label):
    checks.append(f'{label}: zdrojová plocha {geom.area*U**2:.2f} m²')

def walls(group, name, footprint, base, top, openings):
    """Průchozí otvory z půdorysných výřezů; ostění zůstává součástí sítě zdí."""
    lower = ground(*footprint.representative_point().coords[0]) if callable(base) else base
    zs = sorted(set([lower, top] + [z for _, a, b in openings for z in (a, b) if lower < z < top]))
    expected = footprint
    for i, (a,b) in enumerate(zip(zs,zs[1:])):
        active = [p for p,lo,hi in openings if lo < (a+b)/2 < hi]
        f = footprint.difference(unary_union(active))
        if f.area > .0001:
            solid(group, name if i == 0 else f'{name} – pás {i+1}', f, base if i == 0 else a, b,
                  direct_ground=callable(base) and i == 0)
    planbounds(expected, name)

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
wing_base = fr('LIB_SHELL').union(fr('RING').intersection(urect(-10, 0, 0, 62))).buffer(0)
lf0, lf1 = src('LF_U0'), src('LF_U1')
# Vnější řada oken: hradba v úseku sálu dostane průrazy, mimo stavbu zůstává.
win_outer = [src('win_out')(c) for c in src('WIN_U')]
win_inner = [src('win_yard')(c) for c in src('CENT')]
def replace_main(poly):
    global main
    old = next(i for i,m in enumerate(meshes) if m[1] == 'Koruna hradeb jádra')
    meshes.pop(old)
    solid('Hradby','Koruna hradeb jádra',poly,founded,h('hradba'),plan=True,direct_ground=True)

lib_wall_patch = main.intersection(urect(1,-21,src('E_GABLE'),12))
replace_main(main.difference(lib_wall_patch))
lib_high = (wing_base.union(lib_wall_patch).union(urect(1,-1,src('E_GABLE'),3))).buffer(.005).buffer(-.005)
walls(G,'Plášť sálu',lib_high,founded,h('knihovna koruna'),
      [(p,src('H_SILL'),src('H_APEX')) for p in win_outer+win_inner]
      + [(src('SOUTH_DOOR'),-1,2.1),(src('TUR_DOOR'),src('R2_SILL'),src('R2_DOOR_COURT'))])
for i, p in enumerate(src('LF_PAD_Y')+src('LF_PAD_W')):
    if p.area > .01:
        solid(G,f'Opěrák {i+1}',p,founded,7.0,direct_ground=True)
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
       for t in src('LC_WIN')])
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
solid(G,'Opěráky',src('LW_BUTT'),founded,7,plan=True,direct_ground=True)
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
du_wall=main_du.difference(main_du.buffer(-.48/U,join_style=2))
du_gaps=[(urect(src('E_GABLE')-4,a,src('DU_FR1')+4,b),.0,2.1) for _,a,b,_ in src('DU_DOORS')]
for k in ('DF_L1','DF_L2'):
    z,_,apex=src(k)
    for c in (src('DF_AXH'),src('DF_AXJ')):
        du_gaps.append((urect(src('E_GABLE')-4,c-3.1,src('DU_FR1')+4,c+3.1), z,apex))
walls(G,'Obvod hlavní lodi',du_wall,founded,h('Rychta koruna'),du_gaps)
walls(G,'Přístavek',annex.difference(annex.buffer(-.45/U,join_style=2)),
      founded,h('Rychta přístavek'),du_gaps)
a,m,b=src('E_GABLE')-src('DZ_OV')/U,src('DZ_UM'),src('DZ_UN')+src('DZ_OV')/U
dz=h('Rychta okap')
gabled(G,'Střecha Rychty',[
    [(P(a,v),dz),(P(m,v),z),(P(b,v),dz)]
    for v,z in [(src('DF_VN0'),dz+.003),(src('DF_VN1'),h('Rychta hřeben')),
                (src('DY_HIP'),h('Rychta hřeben')),(south_v,src('DY_GTOP'))]])
quota('Rychta hřeben',max(p[2] for p in meshes[-1][3]))
quota('Rychta okap',min(p[2] for p in meshes[-1][3]))
roof(G,'Pult přístavku',annex,lambda x,y:h('Rychta přístavek')+(h('Rychta pult')-h('Rychta přístavek'))*
                              max(0,min(1,(uv((x,y))[0]-src('E_GABLE'))/(src('DZ_UN')-src('E_GABLE')))))
solid(G,'Komín',src('DU_CHIM'),h('Rychta koruna')-.02,src('DZ_CHH'))
solid(G,'Lávka k věži',src('DU_BRIDGE'),6.68,7.)
solid(G,'Venkovní ochoz k prevétu',src('DU_BALC'),6.68,7.)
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
roof(G,'Pult dílny',shop,lambda x,y:h('dílna okap')+(h('dílna střecha')-h('dílna okap'))*
                                      max(0,1-Point(x,y).distance(Point(k))/shopline.length))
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
    return h('východ okap')+pitch*(eaves_dist(x,y)+.85)
outface=ch['strip_out'].difference(ch['strip_in']).intersection(east_foot)
op=[]
for a,b in zip(fline.coords,list(fline.coords)[1:]):
    seg=LineString([a,b])
    length=seg.length*U
    n=max(1,round(length/2.4))
    if length/n>=1.8:
        op.extend((frontcut(seg,seg.length*(i+.5)/n,.9),4.65,6.25) for i in range(n))
walls(G,'Dvorní průčelí patra',outface,h('východ podhled'),h('východ okap'),op)
back=unary_union([ch['back_k'],ch['back_s'],ch['back_v']]).intersection(east_foot).difference(outface)
if back.area:
    solid(G,'Zadní zeď patra',back,h('východ podhled'),lambda x,y:eastz(x,y)-.15)
for i,p in enumerate(parts(east_foot)):
    solid(G,f'Podhled patra {i+1}',p,h('východ podhled'),3.80)
# Pult jako po částech rovinná plocha; přerušený v T1.
ef = east_foot.union(src('_p2strip')(fline,.85/U)).difference(t1).difference(src('CURTAIN_CROWN')).buffer(0)
roof(G,'Pult kuchyně a vjezdu',ef,eastz)
for pos, geom in enumerate([ch['s_wall'],ch['n_band'].intersection(ch['kit_floor']),
                            ch['gw1'].difference(t1),ch['gw2'].difference(t1)]):
    if geom.area > 1:
        solid(G,f'Pohledová část štítu {pos+1}',geom,6.8,lambda x,y:eastz(x,y)-.15)
solid(G,'Sdílený komín kuchyně a dílny',box(78-2.6,-64.0,78+2.6,-58.8),3.3,h('východ komín'))

G='Věž T1'
t_outer,t_wall,_,_,_,_,t_windows,_=src('_t1_build')()
t_ring=t_outer.difference(t_outer.buffer(-src('T1_WALL')/U,join_style=2))
walls(G,'Nadezdění T1',t_ring,7.,h('T1 koruna'),
      [(Polygon([along(p,n,s) for p,s in [(a,4),(b,4),(b,-7),(a,-7)]]),
        src('T1_SILL'),src('T1_HEAD')) for _,_,_,n,(a,b) in t_windows])
from shapely.ops import polylabel
tip=polylabel(t_outer,tolerance=.01).coords[0]
# Pro vrchol mimo jádro nekonvexního mnohoúhelníku použijeme triangulovaný
# půdorys a ponecháme vnější okap spojitý.
if t_outer.convex_hull.difference(t_outer).area<.01:
    loft(G,'Stan T1',[(list(orient(t_outer,1).exterior.coords)[:-1],h('T1 koruna')),([tip],h('T1 špice'))])
else:
    # Bod se vloží do trojúhelníku, ke kterému patří. Výšku po vzdálenosti od obvodu
    # drží polygon, nikoli konvexní obal přetékající do průjezdu.
    from shapely import delaunay_triangles
    tris=delaunay_triangles(t_outer.boundary.union(Point(tip))).geoms
    rr=[]
    for tri in tris:
        rr.extend(parts(tri.intersection(t_outer)))
    rmax=Point(tip).distance(t_outer.boundary)
    for i,tri in enumerate(rr):
        roof(G,f'Krytina T1 – pole {i+1}',tri,
             lambda x,y:h('T1 koruna')+(h('T1 špice')-h('T1 koruna'))*min(1,Point(x,y).distance(t_outer.boundary)/rmax))
quota('T1 špice',max(p[2] for m in meshes if m[0]==G for p in m[3]))

# Předhradí, tři pulty, oddělující požární zeď, průjezd dolní branou.
G='Vnější brána'
gate=src('GATE')
plate=h('strážce okap')
solid(G,'Brána dole – ostění',src('GATEB'),founded,-4.0,plan=True,direct_ground=True)
gate_shell=gate.difference(gate.buffer(-.50/U,join_style=2))
gate_cuts=[]
for frame,a,b in src('E4C_WINDOWS'):
    gate_cuts.append((Polygon([frame(a,-9),frame(b,-9),frame(b,9),frame(a,9)]),-2.75,-1.25))
walls(G,'Byt strážce – horní plášť',gate_shell,-4.0,plate,gate_cuts)
solid(G,'Nadpraží průjezdu',gate.intersection(src('_gcut')),-4.65,-4.)
def slope_z(frame,eave):
    p,q=frame(0,0),frame(1,0)
    d=src('_unit')(p,q)
    n=(d[1],-d[0])
    if n[0]<0:
        n=(-n[0],-n[1])
    return lambda x,y:eave+pitch*((x-p[0])*n[0]+(y-p[1])*n[1])*U
gatez=slope_z(src('E4B_GUARD_XY'),plate)
def baileyroof(group,name,f,z,west):
    wall=f.difference(f.buffer(-.46/U,join_style=2))
    solid(group,name+' – štíty',wall,west,lambda x,y:z(x,y)-.14)
    roof(group,name+' – krytina',f,z)
baileyroof(G,'Pult nad branou',gate,gatez,plate)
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
baileyroof(G,'Pult nad sýpkou',guard,gatez,plate)
G='Čítárna'
reader=src('E4C_LIB_UP').union(src('E4C_JET_POLY').intersection(src('E4C_LIB_UP').buffer(6))).difference(guard)
reader=reader.difference(src('E4C_FIRE_UP'))
walls(G,'Dolní plášť čítárny',reader.difference(reader.buffer(-.6/U,join_style=2)),founded,-3.15,[
    (cut(src('E4B_READ_XY'),src('E4B_READ_DOOR')),-6.2,-4.15)])
solid(G,'Podhled čítárny',reader,-3.15,-2.8)
walls(G,'Horní plášť čítárny',reader.difference(reader.buffer(-.4/U,join_style=2)),-2.8,0,
      list(bailey_windows(('c0','c'),-2.8)))
readerz=slope_z(src('E4B_READ_XY'),0)
baileyroof(G,'Pult nad čítárnou',reader,readerz,0)
solid(G,'Komín čítárny',src('E4B_READ_CHIM'),-3.15,4.2)
solid(G,'Požární zeď',src('E4B_FIRE'),founded,-2.8,plan=True,direct_ground=True)
solid(G,'Požární zeď – nadezdění',src('E4C_FIRE_UP'),-2.8,h('požární zeď koruna'))

G='Studna'
for nm in ('l','p'):
    key='e1-rumpal-sloup-'+nm
    if key in pline(''):
        solid(G,'Stojka rumpálu '+nm,planpoly(key),.62,1.88)
else:
    pts=pline('')['e1-rumpal-val']
    solid(G,'Hřídel rumpálu',LineString(pts).buffer(.10/U,cap_style=2),1.48,1.68)
