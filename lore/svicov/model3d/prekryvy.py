"""Registrace výkresu v4 podle původních ID a afinních převodů generátoru."""
import hashlib
docpath = ROOT/'maps/svicov-plan-v4-etapa4.excalidraw'
docsha = hashlib.sha256(docpath.read_bytes()).hexdigest()
rebuiltsha = hashlib.sha256((CACHE/'kontrolni-plan.json').read_bytes()).hexdigest()
checks.append('Regenerovaný výkres v4: ' + ('bajtově shodný' if docsha==rebuiltsha else 'ODLIŠNÝ od maps/'))
failed |= docsha != rebuiltsha
doc = json.loads(docpath.read_text())
elements = {e['id']:e for e in doc['elements']}
raw_lines = pline('')
panels = {}

def point2(e):
    return [(e['x']+a,e['y']+b) for a,b in e['points']]

def frame(id):
    a=point2(elements[id])
    xs,ys=zip(*a)
    return [min(xs),min(ys),max(xs),max(ys)]

def panel(key, fid, anchor, uvmap, w0, w1, groups, cut=None, clip=None):
    """uvmap: (vodorovná souřadnice, metry výšky) → původní 2D kresba."""
    bb=frame(fid)
    orig = raw_lines[anchor]
    refp = point2(elements[anchor])
    # Kresba po POST_LAYOUT změnila počátek; měřítko je stejné v obou osách.
    j = max(range(1,len(orig)),key=lambda i:math.dist(orig[0],orig[i]))
    scale = math.dist(refp[0],refp[j])/math.dist(orig[0],orig[j])
    assert abs(scale-4) < .02, (key,anchor,scale)
    dx,dy = (a-4*b for a,b in zip(refp[0],orig[0]))
    def onpaper(u,z):
        x,y=uvmap(u,z)
        return x*4+dx,y*4+dy
    xz,yz=onpaper(0,0)
    x1,_=onpaper(1,0)
    _,y1=onpaper(0,1)
    sign=1 if x1>xz else -1
    dist=math.dist(w0,w1)*U
    ppm=abs(x1-xz)/dist
    assert abs(ppm-(yz-y1))<.01,(key,ppm,yz-y1)
    if clip:
        bb=clip(bb,onpaper)
    a=np.asarray(xyz(*w0,0))
    b=np.asarray(xyz(*w1,0))
    p=(b-a)/dist*sign
    right=p[:2]
    # Zarovnání zaručuje, že rozměr rámečku i pozice každého bodu používají
    # stejné jednotky jako výsledný výkres.
    cx,cy=(bb[0]+bb[2])/2,(bb[1]+bb[3])/2
    center=a + p*(cx-xz)/ppm
    center[2]=(yz-cy)/ppm
    view=dict(bbox=bb, center=center.tolist(), right=right.tolist(),
              width=(bb[2]-bb[0])/ppm,height=(bb[3]-bb[1])/ppm, groups=groups,
              ppm=ppm, origin=list(a), sheet0=[xz,yz])
    panels[key]=view
    if cut is not None:
        view['section'] = slice_meshes(view, cut)
    return view

def slice_meshes(view, cut):
    x,y,z=xyz(*cut,0)
    a=np.asarray([x,y])
    right=np.asarray(view['right'])
    normal=np.asarray([-right[1],right[0]])
    plane=a@normal
    bb=view['bbox']
    result=[]
    z0=1.e-6
    origin=np.asarray(view['origin'][:2])
    s0,y0_=view['sheet0']
    f=view['ppm']
    for group,name,kind,coords,faces in meshes:
        if group not in view['groups']:
            continue
        coords=np.asarray(coords)
        offsets=coords[:,:2]@normal-plane
        if offsets.min()>z0 or offsets.max()<-z0:
            continue
        # Jestli rovina sleduje známou řadu vrcholů terénu, stačí
        # posun pod zobrazitelnou mez, aby se nesčítaly hrany dvakrát.
        offsets=offsets+z0
        points=[]
        for face_idx in faces:
            ds=offsets[face_idx]
            if min(ds)>0 or max(ds)<0:
                continue
            hits=[]
            for j,d0 in enumerate(ds):
                idx=(j+1)%len(ds)
                d1=ds[idx]
                if (d0>0)!=(d1>0):
                    v0,v1=coords[face_idx[j]],coords[face_idx[idx]]
                    hits.append(v0+(v1-v0)*d0/(d0-d1))
            for p,q in zip(hits[::2],hits[1::2]):
                line=[(round(s0+((v[:2]-origin)@right)*f,4),round(y0_-v[2]*f,4)) for v in (p,q)]
                if max(v[0] for v in line)<bb[0] or min(v[0] for v in line)>bb[2]:
                    continue
                points.append(line)
        if points:
            result.extend(points)
    return result

lib=['Knihovna','Schodišťová věžička']
north=['Severozápadní křídlo']
land=['Krajina','Hradby']
east=['Východní křídlo','Věž T1']
bailey=['Vnější brána','Stáje','Čítárna']
panel('F','v-ramec','v-meritko',src('Ev'),P(0,0),P(1,0),lib+land,
      clip=lambda bb,f:[bb[0],max(bb[1],f(0,21)[1]),bb[2],bb[3]])
panel('G','c-ramec','c-meritko',src('Cv'),P(0,0),P(1,0),lib, clip=lambda bb,f:[bb[0],bb[1],bb[2],min(bb[3],f(0,-3)[1])])
panel('H','s-ramec','s-meritko',src('Nv'),P(0,0),P(1,0),lib)
panel('J','w-ramec','w-meritko',src('Wv'),facade_pos(0,0),facade_pos(1,0),north+lib)
panel('K','y-ramec','y-meritko',src('Fv'),P(0,0),P(0,1),['Rychta','Hlavní věž','Knihovna'])
panel('A','r-ramec','r-meritko',src('Rv'),P(src('LS_U'),0),P(src('LS_U'),1),lib+land,cut=P(src('LS_U'),0))
q0=src('_nwq')(src('LQ_S'),0)
q1=src('_nwq')(src('LQ_S'),1)
panel('B','q-ramec','q-meritko',src('Qv'),q0,q1,north+land,cut=q0)
cx0,cy0,_,_=src('C5_FRAME')
panel('C','e4-c5-ramec','e4-c5-meritko',lambda x,z:(cx0+40+x,cy0+140-z/U),
      (0,src('C5_Y')),(1,src('C5_Y')),east+land,cut=(0,src('C5_Y')))
panel('D','d-ramec','d-meritko',lambda y,z:(3152+y,1844-z/U),
      (150,0),(150,1),east+land,cut=(150,0))
mainM=src('GATE').bounds[3]
# Pro M vychází posun z levého kontrolního bodu pultu: stejný bod
# z _e4v_bailey; na papíře je celek zrcadlen.
mRoof=raw_lines['e4-pohled-predhradi-pult-brana']
mOrigin=max(x for x,y in mRoof)
panel('M','e4-pohled-predhradi-ramec','e4-pohled-predhradi-meritko',
      lambda y,z:(mOrigin+(y-mainM),2585-z/U),(0,0),(0,1),bailey,
      clip=lambda bb,f:[min(x for x,y in point2(elements['e4-pohled-predhradi-pult-sever']))-10,
                        bb[1],max(x for x,y in point2(elements['e4-pohled-predhradi-pult-brana']))+10,bb[3]])
# L není jediný ortografický záběr. Rozvineme model po půdorysné ose
# stejnou staniční metodou jako výkres. T1 má vlastní odsazenou projekci.
lOrigin=max(x for x,y in raw_lines['e4-pohled-dvur-dilna-strecha'])
lpanel=panel('L','e4-pohled-dvur-ramec','e4-pohled-dvur-meritko',
      lambda s,z:(lOrigin-s/U,2658-z/U),(0,0),(1/U,0),east)
lpanel['develop'] = {'wing':[xyz(*p,0)[:2] for p in list(shopline.coords)[::-1]+list(fline.coords)[1:]],
                     'workshop':[xyz(*p,0)[:2] for p in list(shopline.coords)[::-1]],
                     'station_t1': (shopline.length+fline.length)*U+4,
                     'south_t1': -t_outer.bounds[3]*U}
# Hlavní mapa má vlastní měřítko po 012; počátek ověřuje stabilní značka.
def map_origin(eid):
    a=point2(elements[eid])[0]
    b=raw_lines[eid][0]
    return [round(x-8*y,3) for x,y in zip(a,b)]
origin=map_origin('sever-hrot-l')
origin2=map_origin('e1-rumpal-val')
assert math.dist(origin,origin2)<.06,(origin,origin2)
mx,my=origin
bb=[mx+8*-222,my+8*-338,mx+8*321,my+8*235]
def canonical_xy(eid):
    return [((x-mx)*U/8, -(y-my)*U/8) for x,y in point2(elements[eid])]

def footprint(names, expected):
    global failed
    polys = []
    for _, name, _, coords, faces in meshes:
        if name not in names:
            continue
        for face_idx in faces:
            p = Polygon([coords[i][:2] for i in face_idx])
            if p.area > 1e-10:
                polys.append(p)
    actual = unary_union(polys)
    delta = actual.boundary.hausdorff_distance(expected.boundary)
    iou = actual.intersection(expected).area/actual.union(expected).area
    checks.append('v4 podklad → síť, '+', '.join(names)+f': IoU {iou:.5f}; obrys Δmax {delta:.4f} m')
    failed |= delta > .20

footprint(['Mostovka'],Polygon(canonical_xy('e0-most-hrana-l')+canonical_xy('e0-most-hrana-p')[::-1]))
footprint(['Kamenná obruba'],Polygon(canonical_xy('etapa0-studna-lic-0-0'),
                                      [canonical_xy('etapa0-studna-lic-0-1')]))
footprint(['Požární zeď'],Polygon(canonical_xy('e4b-pozarni-zed-lic-0-0')))
panels['pudorys']=dict(bbox=bb,center=[(-222+321)*U/2,-(-338+235)*U/2,0],
                       width=(321+222)*U,height=(338+235)*U,
                       groups=[],top=True,ppm=8/U)
