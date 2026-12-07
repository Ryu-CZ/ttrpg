"""Osm malých sdílených korun. GLB používá EXT_mesh_gpu_instancing."""
import math
import bmesh
import bpy
from mathutils import Matrix

def trees(scene, rows, material):
    col=bpy.data.collections.new('Les – sdílené koruny')
    scene.collection.children.link(col)
    trunk=material('Kmen',(.13,.095,.044,1))
    greens=((.106,.198,.060),(.15,.24,.073),(.18,.28,.09),(.22,.31,.10),
            (.073,.146,.069),(.080,.183,.092),(.107,.21,.091),(.126,.23,.087))
    meshes=[]
    for i,c in enumerate(greens):
        bm=bmesh.new()
        def cone(z,depth,r,tip,sides,mat):
            v=bmesh.ops.create_cone(bm,cap_ends=True,cap_tris=False,segments=sides,
                    radius1=r,radius2=tip,depth=depth,matrix=Matrix.Translation((0,0,z)))['verts']
            for face in {f for p in v for f in p.link_faces}:
                face.material_index=mat
        cone(1.09,2.52,.15,.087,6,0)
        if i>=4:
            for z,depth,r in ((3.35,3.72,1.68),(4.85,3.59,1.36),(6.1,3.42,.97)):
                cone(z,depth,r,.055,7,1)
        else:
            for x,y,z,r in ((0.,0.,4.7,1.96),(.9,.28,3.9,1.5),(-.83,.21,4.12,1.61),(.27,-.82,4.01,1.47)):
                vs=bmesh.ops.create_icosphere(bm,subdivisions=1+(x==0),radius=r,
                    matrix=Matrix.Translation((x,y,z)))['verts']
                for face in {f for p in vs for f in p.link_faces}:
                    face.material_index=1
        mesh=bpy.data.meshes.new(f'Koruna {i+1}')
        mesh.materials.append(trunk)
        mesh.materials.append(material(f'Listoví {i+1}',(*c,1)))
        bm.to_mesh(mesh)
        bm.free()
        meshes.append(mesh)
    for i,(x,y,z,s,a,kind) in enumerate(rows):
        obj=bpy.data.objects.new(f'Strom {i+1}',meshes[int(kind)])
        col.objects.link(obj)
        obj.location=(x,y,z)
        obj.rotation_euler.z=a
        obj.scale=(s,s,s)
    return col
