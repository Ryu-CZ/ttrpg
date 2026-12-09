"""Vnější plášť ze svislých buněk; společná víčka a stěny se nevytvářejí."""
from shapely.ops import polygonize

def continuous(footprint, cuts, zs, add, group, name, bed, arches):
    from shapely import unary_union, constrained_delaunay_triangles
    from shapely.geometry.polygon import orient

    # Rozklad je společný všem hladinám: protilehlé plochy jsou totožné.
    edges=unary_union([footprint.boundary]+[p.boundary for p,_,_ in cuts]+[line for _,_,line,_ in arches])
    vs,node,faces=[],{},{}
    def vert(p,z):
        x,y=p
        if bed is not None and z==zs[0]:
            z=bed(x,y)
        elif arches:
            from shapely import Point
            q=Point(x,y)
            for poly,apex,_,profile in arches:
                if z==apex and poly.distance(q)<1e-7:
                    z=profile(x,y)
                    break
        key=(round(x,9),round(y,9),round(z,9))
        if key not in node:
            node[key]=len(vs)
            vs.append(key)
        return node[key]
    def face(indices):
        key=tuple(sorted(indices))
        if key in faces:
            del faces[key]
        else:
            faces[key]=indices
    for p in polygonize(edges):
        w=p.representative_point()
        if not footprint.covers(w) or p.area<1e-8:
            continue
        p=orient(p,1)
        tris=[list(orient(t,1).exterior.coords)[:-1] for t in constrained_delaunay_triangles(p).geoms]
        for lo,hi in zip(zs,zs[1:]):
            if any(a<(lo+hi)/2<b and q.covers(w) for q,a,b in cuts):
                continue
            for tri in tris:
                face([vert(c,lo) for c in tri])
                face([vert(c,hi) for c in tri[::-1]])
            for r in (p.exterior,*p.interiors):
                for a,b in zip(r.coords,list(r.coords)[1:]):
                    face([vert(b,lo),vert(a,lo),vert(a,hi),vert(b,hi)])
    used=sorted({i for f in faces.values() for i in f})
    index={j:i for i,j in enumerate(used)}
    add(group,name,'zdivo',[vs[i] for i in used],[[index[i] for i in f] for f in faces.values()])
