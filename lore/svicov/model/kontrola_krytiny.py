"""Kontroly skutečných trojúhelníků, v metrech (spouští kontrola_v4.py)."""
from shapely import STRtree

def top_faces(objects):
    for _,_,_,coords,faces in objects:
        for i,*rest in faces:
            x,y,z=coords[i]
            for j,k in zip(rest,rest[1:]):
                a,b,c=(coords[j][l]-coords[i][l] for l in range(3))
                d,e,f=(coords[k][l]-coords[i][l] for l in range(3))
                det=a*e-b*d
                if det>1e-10:  # Horní strana po převodu na pravotočivé osy.
                    plane=((c*e-b*f)/det,(a*f-c*d)/det,x,y,z)
                    yield Polygon([(x,y),coords[j][:2],coords[k][:2]]),plane

def level(plane,x,y):
    a,b,u,v,z=plane
    return z+a*(x-u)+b*(y-v)

def protrusion(walls,roof):
    covering=list(top_faces(roof))
    tree=STRtree([p for p,_ in covering])
    high=0.
    for wall,p in top_faces(walls):
        for i in tree.query(wall,predicate='intersects'):
            tile,q=covering[i]
            for overlap in parts(wall.intersection(tile)):
                high=max(high,max(level(p,x,y)-level(q,x,y) for x,y in overlap.exterior.coords))
    return high

for roof_name,wall_names in {
    'Pult kuchyně a vjezdu': ['Zadní zeď patra','Dvorní průčelí patra',
                              'Pás nad dvorním průčelím','Pohledová část štítu 1','Pohledová část štítu 2'],
    'Pult dílny': ['Dílna – dvorní stěna','Dílna – dvorní stěna pod střechou','Dílna – boční a zadní plášť'],
    'Pult přístavku': ['Přístavek','Přístavek – zvýšené čelo'],
    'Pult nad sýpkou – krytina': ['Sýpka','Pult nad sýpkou – štíty'],
    'Pult nad čítárnou – krytina': ['Horní plášť čítárny','Pult nad čítárnou – štíty'],
    'Pult nad branou – krytina': ['Byt strážce – horní plášť','Pult nad branou – štíty'],
}.items():
    shell=[m for n in wall_names for m in matching(n)]
    roof_mesh=matching(roof_name)
    top_delta=protrusion(shell,roof_mesh)
    check('zdivo nad krytinou '+roof_name,bool(shell and roof_mesh) and top_delta<=.005,
          f'max {top_delta:.4f} m (překryvy projekcí trojúhelníků)')

# Pokrytí staničení v řezu nad korunou hradby. Přerušení mezi úseky
# je skutečná návaznost na T1, nikoli volná mezera mezi kontrolními paprsky.
def section_along_y(objects,z):
    spans=[]
    for _,_,_,coords,faces in objects:
        for face_idx in faces:
            vertices=[coords[i] for i in face_idx]
            points=[]
            for a,b in zip(vertices,vertices[1:]+vertices[:1]):
                if (a[2]<z)!=(b[2]<z):
                    t=(z-a[2])/(b[2]-a[2])
                    points.append(a[1]+(b[1]-a[1])*t)
            if points and max(points)>min(points):
                spans.append(LineString([(min(points),0),(max(points),0)]))
    return unary_union(spans)

# Rozsahy mezi dílnou, T1 a severním čelem odečtené v půdorysu v4.
expected=unary_union([LineString([(a,0),(b,0)]) for a,b in [(6.98,29.00),(29.80,35.50)]])
missing=expected.difference(section_along_y(matching('Zadní zeď patra'),7.60).buffer(.015))
check('zadní zeď po délce',missing.length<=.05,f'bez zdi {missing.length:.3f} m z {expected.length:.2f} m v +7,60'
      + (f'; y = {[(round(g.bounds[0],3),round(g.bounds[2],3)) for g in getattr(missing,"geoms",[missing])]}' if missing.length>.05 else ''))

# V plánu se oba konce opírají o dřík, bez opětovného průniku (viz kontrola v4).
tower_wall=projection(matching('Románský plášť'))
wall_plan=projection(matching('Koruna hradeb jádra'))
cx,cy=xyz(*tc,0)[:2]
for label,zone in [('západní',box(cx-9,cy,cx,cy+9)),
                   ('jihovýchodní',box(cx,cy-9,cx+9,cy))]:
    contact=wall_plan.intersection(zone).distance(tower_wall.intersection(zone))
    check('spára – '+label+' styk hradby s věží',contact<=.005,f'{contact:.4f} m v průmětu')

for name in ('Pult nad sýpkou – krytina','Pult nad čítárnou – krytina','Pult nad branou – krytina'):
    planes=list(top_faces(matching(name)))
    flat=max(planes,key=lambda t:t[0].area)[1] if planes else (0,0,0,0,0)
    error=max((abs(level(p,x,y)-level(flat,x,y))
               for tri,p in planes for x,y in tri.exterior.coords),default=float('inf'))
    check('rovina '+name,error<=.001,f'max odchylka {error:.5f} m')

for name,want in [('krytí A',.721),('krytí R1-6',.693),('krytí Rychta',.434)]:
    sel=matching(name)
    z=[z for _,_,_,vs,_ in sel for _,_,z in vs]
    slopes=[math.hypot(*p[:2]) for tri,p in top_faces(sel) if tri.area>.00001]
    err=max((abs(s-math.sqrt(3)) for s in slopes),default=100.)
    check('výška a sklon '+name,bool(z) and abs(min(z)-7)<.015 and abs(max(z)-7-want)<.015 and err<.025,
          f'{min(z,default=0):.3f} až {max(z,default=0):.3f} m; max chyba tangenty {err:.4f}')
