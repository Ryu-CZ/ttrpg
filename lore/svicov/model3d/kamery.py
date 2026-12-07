"""Kontrola pěti pohledů V-A a pevné kamery rohů podle předlohy 014."""
import math

LAND_VIEWS={'reka-zapad':22,'udoli-jv':33,'pred-mostem':19,'protisvah':27,'krajina':None}
CORNERS_XY=[(29.1,29.6),(24.5,36.2),(4.8,39.1),(-13,15.9),(-10.2,5.3),
            (-2.1,.2),(10,-7.8),(17.8,-6.1),(18.2,11.5),(22.8,22.9)]

def corners(levels):
    radius=13*math.cos(math.radians(18))
    result={}
    for i,((x,y),z) in enumerate(zip(CORNERS_XY,levels),1):
        az=math.atan2(x-8,y-18)
        at=(x,y,z+1.5)
        pos=(x+radius*math.sin(az),y+radius*math.cos(az),at[2]+13*math.sin(math.radians(18)))
        result[f'c{i}']=pos,at,28,(900,700)
    return result

def diagnose(scene, cam, views, camera, terrain):
    import bpy
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    tree=BVHTree.FromObject(terrain,bpy.context.evaluated_depsgraph_get())
    crown=[Vector(co) for co in ((3.7,-4.4,32),(3.7,-4.4,26),(1,20,13),(15,14,9),(22.3,30.5,12))]
    lines,issues=[],[]
    for name,lens in LAND_VIEWS.items():
        camera(*views[name],(1050,700))
        if lens:
            cam.data.lens=lens
        bpy.context.view_layer.update()
        p=cam.location
        hit=tree.ray_cast(Vector((p.x,p.y,210)),Vector((0,0,-1)),310.)[0]
        height=p.z-hit.z if hit is not None else -1000
        count=0
        for top in crown:
            q=world_to_camera_view(scene,cam,top)
            if not (0<q.x<1 and 0<q.y<1 and q.z>0):
                continue
            d=top-p
            if tree.ray_cast(p,d.normalized(),d.length-.1)[0] is None:
                count+=1
        frame=cam.data.view_frame(scene=scene)
        left,right=min(v.x for v in frame),max(v.x for v in frame)
        bottom,top=min(v.y for v in frame),max(v.y for v in frame)
        rotation=cam.rotation_euler.to_matrix()
        cut=0
        for row in range(32):
            for col in range(48):
                d=rotation@Vector((left+(right-left)*(col+.5)/48,
                                   bottom+(top-bottom)*(row+.5)/32,frame[0].z))
                hit,normal,_,_=tree.ray_cast(p,d.normalized())
                if hit is not None and abs(normal.z)<1e-5 and (
                        min(abs(hit.x+250),abs(hit.x-350),abs(hit.y+300),abs(hit.y-300))<.002):
                    cut+=1
        msg=(f'kamera {name}: {height:+.2f} m nad terénem, {count}/{len(crown)} bodů hradu v záběru '
             f'bez zakrytí terénem; řez terénu {cut}/1536 paprsků')
        ok=height>.40 and count>0 and cut==0
        lines.append(('OK ' if ok else 'CHYBA ')+msg)
        if not ok:
            issues.append(msg)
    return issues,lines
