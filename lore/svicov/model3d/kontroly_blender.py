"""Kontroly skutečných sítí před exportem a změnami geometrie pro rozvinutý pohled."""
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def inspect(meshes, terrain_below, issues):
    report=[]
    def verdict(name, valid, detail):
        report.append(f'{"OK" if valid else "CHYBA"} {name}: {detail}')
        if not valid:
            issues.append(name+' – '+detail)

    records={}
    for group,name,kind,coords,faces in meshes:
        if group=='Krajina':
            continue
        vs=[Vector(v) for v in coords]
        if not vs:
            continue
        lo,hi=[[fn(v[a] for v in vs) for a in range(3)] for fn in (min,max)]
        records[name]=(group,kind,vs,BVHTree.FromPolygons(vs,faces,epsilon=1e-5),lo,hi)

    def neartree(a,b):
        # Overlap catches crossing faces. Nearest catches intended butt joints
        # and a small tolerance for seams which touch without crossing.
        if a[3].overlap(b[3]):
            return True
        for p,q in ((a,b),(b,a)):
            for v in p[2]:
                if all(q[4][i]-.017<=v[i]<=q[5][i]+.017 for i in range(3)):
                    if q[3].find_nearest(v,.017)[0] is not None:
                        return True
        return False

    linked=set(terrain_below)
    remaining=set(records).difference(linked)
    work=list(sorted(linked.intersection(records)))
    while work and remaining:
        a=records[work.pop()]
        for n in sorted(remaining):
            b=records[n]
            if any(a[4][i]-b[5][i]>.017 or b[4][i]-a[5][i]>.017 for i in range(3)):
                continue
            if neartree(a,b):
                remaining.remove(n)
                work.append(n)
    verdict('ukotvení', not remaining, ', '.join(sorted(remaining)) or 'každá hmota dosažitelná z terénu spojením plášťů do 17 mm')

    def hit(names,xyz,v,limit):
        hits=(records[n][3].ray_cast(Vector(xyz),Vector(v),limit)[3] for n in names)
        return min((d for d in hits if d is not None),default=float('inf'))

    back=[n for n in records if n.startswith('Zadní zeď patra')]
    missing=[(y,z) for y in (9,14,16.3,18) for z in (7.60,9.)
             if hit(back,(32,y,z),(-1,0,0),17)==float('inf')]
    verdict('paprsky – zadní zeď východního patra',not missing,
            f'mezery v y,z: {missing}' if missing else '8 průsečíků')

    # U styku C–C vystřelíme od horní koruny zdi vzhůru k rubu střechy.
    back_rec=records.get('Zadní zeď patra')
    ridge_rec=records.get('Pult kuchyně a vjezdu')
    if back_rec and ridge_rec:
        peaks=[v for v in back_rec[2] if v.z>9.]
        # Zakončení zdi je v rubu krytiny; měříme i malé mezery po obvodu.
        holes=sum(ridge_rec[3].ray_cast(v-Vector((0,0,.03)),Vector((0,0,1)),.16)[0] is None
                  for v in peaks)
        verdict('paprsky – spoj zadní zdi a střechy',
                bool(peaks) and holes<=max(1,len(peaks)//8),
                f'{len(peaks)-holes}/{len(peaks)} vrcholů s krytinou do 0,13 m')
    else:
        verdict('paprsky – spoj zadní zdi a střechy',False,'chybí síť')

    # Na vyšším konci dílny střílíme od dvora podle měřicích paprsků
    # exportovaných z půdorysné osy; zkoušíme zděnou výplň, ne sousední hmoty.
    shop=[n for n in records if n.startswith('Dílna – dvorní stěna')]
    rays=terrain_below.get('_rays',[])
    missing=[i+1 for i,(p,d,size) in enumerate(rays) if hit(shop,p,d,size)==float('inf')]
    verdict('paprsky – stěna pod pultem dílny',bool(rays) and not missing,
            f'volné paprsky: {missing}' if missing else f'{len(rays)} průsečíky')

    for wall,roof in [('Byt strážce – horní plášť','Pult nad branou – krytina'),
                      ('Sýpka','Pult nad sýpkou – krytina'),('Horní plášť čítárny','Pult nad čítárnou – krytina')]:
        if roof not in records or wall not in records:
            verdict('průnik '+roof,False,'chybí fasáda nebo krytina')
            continue
        low=records[roof][4][2]
        head=records[wall][5][2]
        verdict('průnik '+roof,low>=head-.155,f'nejnižší spodek krytiny {low:.3f}; koruna fasády {head:.3f} m')
    return report
