"""Vozovka je část téže triangulace jako podloží, nikoli plovoucí obtisk."""
import shapely
from shapely.geometry import GeometryCollection

def corridor(rows,half):
    a,b=offsets(rows,half)
    return Polygon(np.vstack((a,b[::-1]))).buffer(0)

through=np.vstack((rows1,ward_profile[1:]+[approach.length,0,0,0]))
through_width=1.9-.85*ease((through[:,0]-(approach.length-5))/3.5)
ground_routes=[(through,through_width),(village,1.9),(lower,1.45)]
roadpoly=unary_union([corridor(r,w) for r,w in ground_routes])
grid_xy=np.column_stack((X.ravel(),Y.ravel()))
near_dist=np.minimum.reduce((r1,r0,r2,r3)).ravel()
candidate=np.flatnonzero((near_dist[tri]<5.1).any(axis=1))
triangles=shapely.polygons(grid_xy[tri[candidate]])
onroad=shapely.intersects(triangles,roadpoly)
inside=shapely.covered_by(triangles,roadpoly)
whole=candidate[inside]
split={int(i):p for i,p in zip(candidate[onroad & ~inside],triangles[onroad & ~inside])}
for i in whole:
    krajina['barvy'][i]=11
# Pro každý dotčený trojúhelník rozstřihni vozovku i zbytek a sdílej nové vrcholy.
lut={}
def vertex(p, ti):
    x,y=p
    k=round(x,7),round(y,7)
    for i in ti:
        if math.hypot(grid_xy[i,0]-x,grid_xy[i,1]-y)<1e-7:
            return int(i)
    if k not in lut:
        lut[k]=len(verts)
        verts.append([x,y,float(ground_m(x,y))])
    return lut[k]

endfaces=faces[len(tri):]
newfaces,newcolors=[],[]
for i,face in enumerate(faces[:len(tri)]):
    col=krajina['barvy'][i]
    if i not in split:
        newfaces.append(face)
        newcolors.append(col)
        continue
    t=split[i]
    for poly,mat in ((t.intersection(roadpoly),11),(t.difference(roadpoly),col)):
        for p in parts(poly):
            if p.area<=1e-12:
                continue
            for tp in constrained_delaunay_triangles(p).geoms:
                inds=[vertex(xy,face) for xy in list(orient(tp,1).exterior.coords)[:-1]]
                if len(set(inds))==3:
                    newfaces.append(inds)
                    newcolors.append(mat)
faces[:]=newfaces+endfaces
krajina['barvy']=newcolors

# Výškopis vozovky se měří skutečným interpolovaným řezem v síti.
def route_check(name,route,rows,ground_rows,min_radius):
    global failed
    v=route.samples(.16)
    dh=np.diff(v[:,3])
    seg=np.diff(v[:,1:3],axis=0)
    lengths=np.linalg.norm(seg,axis=1)
    grade=np.divide(abs(dh),lengths,out=np.zeros_like(dh),where=lengths>1e-7)
    mid=(v[1:,0]+v[:-1,0])/2
    arc=np.zeros(len(mid),dtype=bool)
    radii=[]
    for s,t,a,b,c,h in route.parts:
        if c is not None:
            inside=(mid>s+1e-7)&(mid<t-1e-7)
            arc|=inside
            pts=v[(v[:,0]>=s)&(v[:,0]<=t),1:3]
            a,b,c=pts[0],pts[len(pts)//2],pts[-1]
            u,w=b-a,c-a
            radii.append(np.linalg.norm(u)*np.linalg.norm(w)*np.linalg.norm(c-b)/
                         (2*abs(u[0]*w[1]-u[1]*w[0])))
    # Měření po krátkých, pravidelných úsecích: ne přes duplicitu v tečně.
    s=np.linspace(0,ground_rows[-1,0],math.ceil(ground_rows[-1,0]/.5)+1)
    x,y,w=(np.interp(s,v[:,0],v[:,i]) for i in (1,2,3))
    gz=ground_m(x,y)
    design_gap=float(np.max(abs(gz-w)))
    mesh_grade=abs(np.diff(gz)/np.hypot(np.diff(x),np.diff(y)))
    curved=np.zeros(len(s)-1,dtype=bool)
    for a,b,*_,center,angle in route.parts:
        if center is not None:
            curved|=(s[:-1]>=a)&(s[1:]<=b)
    gline,garc=float(grade.max()),float(grade[arc].max())
    r=min(radii)
    new_access=rock_revision and route is approach
    ceiling=.14 if new_access else .10
    expected_ok=gline<=ceiling+.0001 and garc<=.0501 and r>=min_radius-.001
    mg,ma=float(mesh_grade.max()),float(mesh_grade[curved].max())
    checks.append(f'{"OK" if expected_ok else "CHYBA"} {name}: {route.length:.2f} m; '
                  f'návrh max. {100*gline:.2f} %, oblouky {100*garc:.2f} %, min. R {r:.2f} m')
    checks.append(f'{name}: v ose sítě po ≤0,50 m max. {100*mg:.2f} %, oblouky {100*ma:.2f} %; '
                  f'max. odchylka výšky sítě od návrhu {design_gap:.3f} m; '
                  f'nejstrmější vzorek v ({x[mesh_grade.argmax()]:.2f}, {y[mesh_grade.argmax()]:.2f})')
    # Zvlášť maxima na dílčích lineárních úsecích mezi lomy sítě.
    # Záměrný most má přesnou výšku návrhu a do výškového pole nepatří.
    peaks=[(0.,None),(0.,None)]
    steep,total,continuous,longest=0.,0.,0.,0.
    for aa,bb in zip(v[:-1],v[1:]):
        if bb[0]>ground_rows[-1,0]+1e-8:
            break
        t=terrain_crossings(aa[1:3],bb[1:3])
        if len(t)<2:
            continue
        sx,sy=(aa[i]+t*(bb[i]-aa[i]) for i in (1,2))
        dg=np.diff(ground_m(sx,sy))
        ds=np.hypot(np.diff(sx),np.diff(sy))
        rate=np.divide(abs(dg),ds,out=np.zeros_like(dg),where=ds>1e-6)
        if new_access:
            for length,rate_i in zip(ds,rate):
                total+=length
                if rate_i>.10:
                    steep+=length
                    continuous+=length
                    longest=max(longest,continuous)
                elif length>1e-6:
                    continuous=0.
        k=rate.argmax()
        if rate[k]>peaks[0][0]:
            peaks[0]=(rate[k],(sx[k],sy[k]))
        if any(a<=aa[0]+1e-7 and bb[0]<=b+1e-7 for a,b,*_,c,ang in route.parts if c is not None):
            if rate[k]>peaks[1][0]:
                peaks[1]=(rate[k],(sx[k],sy[k]))
    ml,mc=peaks[0][0],peaks[1][0]
    ok=ml<=ceiling+.0001 and mc<=.0501
    px,py=peaks[0][1]
    ax,ay=peaks[1][1]
    checks.append(f'{"OK" if ok else "ODCHYLKA"} {name} – lomy sítě: {ml*100:.2f} % v ({px:.2f}, {py:.2f}), '
                  f'oblouky {mc*100:.2f} % v ({ax:.2f}, {ay:.2f})')
    if new_access:
        bends=len(radii)
        ok=ok and longest<=60 and 550<=route.length<=750 and bends<=3
        checks.append(f'{"OK" if ok else "ODCHYLKA"} 12 cesta: {bends} oblouky, R min. {r:.2f} m; '
                      f'nad 10 % {steep:.2f}/{total:.2f} m ({100*steep/total:.1f} %), '
                      f'nejdelší souvisle {longest:.2f} m')
    failed|=not expected_ok and not new_access

route_check('Serpentina od řeky',approach,rows1,rows1,8)
route_check('Rampa k G1',ramp,rows2,lower,5)
# Závěrečný rovný úsek má stejnou půdorysnou osu jako původní průchod.
cross=LineString(lower[:,1:3]).intersection(LineString(upper[:,1:3]))
joints=[p for p in getattr(cross,'geoms',[cross]) if p.geom_type=='Point' and p.distance(Point(*upper[0,1:3]))>.02]
for p in joints:
    st0=np.interp(LineString(lower[:,1:3]).project(p),np.r_[0,np.cumsum(
        np.linalg.norm(np.diff(lower[:,1:3],axis=0),axis=1))],lower[:,0])
    st1=np.interp(LineString(upper[:,1:3]).project(p),np.r_[0,np.cumsum(
        np.linalg.norm(np.diff(upper[:,1:3],axis=0),axis=1))],upper[:,0])
    gap=sample(upper,st1)[3]-.31-float(ground_m(p.x,p.y))
    checks.append(f'{"OK" if gap>=3 else "CHYBA"} křížení rampy: průjezdný podhled {gap:.2f} m')
    failed|=gap<3
collide=metric(unary_union([src('STAB'),src('E4B_WEST'),src('GATEB')]))
overlap=corridor(rows2,1.45).intersection(collide).area
checks.append(f'{"OK" if overlap<.001 else "CHYBA"} rampa × stáje a vnější brána: {overlap:.3f} m² v půdorysu')
failed|=overlap>=.001
water_height=float(water(bridge_station))
check_water=abs(water_height+90)<.001
checks.append(f'{"OK" if check_water else "CHYBA"} nádvoří nad hladinou v mostním profilu: {-water_height:.3f} m')
failed|=not check_water
for name,rows,axis,width in (('vnější brána',rows1,gm_in,2.50),('G1',rows2,-g1_out,2.00)):
    direction=rows[-1,1:3]-rows[-2,1:3]
    angle=math.degrees(math.acos(np.clip(np.dot(direction,axis)/np.linalg.norm(direction),-1,1)))
    checks.append(f'{"OK" if angle<.1 else "CHYBA"} osa {name}: rozdíl směru {angle:.3f}°, průchod {width:.2f} m')
    failed|=angle>=.1

# Sklon mezi rameny není sklon vozovky: zaznamenáváme konkrétní překročení.
arm_probes=(X>=18)&(X<=190)&(Y>=-137)&(Y<=-29)&(r1>=3.9)
if rock_revision:
    between=approach.geometry().convex_hull
    arm_probes=contains_xy(between,X,Y)&(r1>3.9)&(r2>4)&(C>4)&(P>3)
dy,dx=np.gradient(Z,ys,xs)
shoulder_grade=np.degrees(np.arctan(np.hypot(dx,dy)[arm_probes]))
max_shoulder=45 if rock_revision else 35
peak_x,peak_y=X[arm_probes][shoulder_grade.argmax()],Y[arm_probes][shoulder_grade.argmax()]
checks.append(f'{"ODCHYLKA" if shoulder_grade.max()>max_shoulder else "OK"} terén mezi rameny: '
              f'max. {shoulder_grade.max():.1f}° v ({peak_x:.2f}, {peak_y:.2f}), '
              f'{(shoulder_grade>max_shoulder).sum()}/{len(shoulder_grade)} uzlů nad {max_shoulder}°.')

# Klínové opěry pouze tam, kde zářez nebo násyp u kraje přechází do prudkého svahu.
for typ,trace,w in (('serpentiny',rows1,1.90),('rampy',lower,1.55)):
    ss=np.arange(4,trace[-1,0]-3,2.)
    rr=np.array([sample(trace,s) for s in ss])
    for side,path in enumerate(offsets(rr,w+1.85)):
        basez=ground_m(*path.T)
        dz=rr[:,3]-basez
        take=np.flatnonzero((abs(dz)>.95)&(abs(dz)<4.4))
        for seq in np.split(take,np.where(np.diff(take)!=1)[0]+1):
            if len(seq)<3:
                continue
            line=LineString(path[seq])
            poly=line.buffer(.26,cap_style=2,join_style=2)
            if poly.distance(core)<1.5 or poly.intersects(roadpoly):
                continue
            def wtop(x,y):
                s=line.project(Point(x,y))
                stations=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path[seq],axis=0),axis=1))]
                z=float(np.interp(s,stations,rr[seq,3]))
                return max(z,float(ground_m(x,y)))+.25
            draw_solid('Opěrky cest',f'Opěrka {typ} {side+1}.{seq[0]}',poly,
                       lambda x,y:ground_m(x,y)-.60,wtop)
