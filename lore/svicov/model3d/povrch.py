"""Vozovka je část téže triangulace jako podloží, nikoli plovoucí obtisk."""
import shapely
from shapely.geometry import GeometryCollection

def corridor(rows,half):
    a,b=offsets(rows,half)
    return Polygon(np.vstack((a,b[::-1]))).buffer(0)

if not cesta_015:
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

if not cesta_015:
    exec(Path('kontrola_cest_014.py').read_text())
