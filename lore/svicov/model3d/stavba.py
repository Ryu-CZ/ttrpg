"""Stavba a Workbench; není závislá na balíčcích z venv."""
import argparse
import hashlib
import json
import os
from collections import Counter
from pathlib import Path
import sys

import bpy
from mathutils import Vector

p = argparse.ArgumentParser()
p.add_argument('--jen', nargs='+')
p.add_argument('--kontrola', action='store_true', help='kontroly bez renderů a exportu')
p.add_argument('--rychle', action='store_true', help='náhledy v polovičním rozlišení')
args = p.parse_args(sys.argv[sys.argv.index('--') + 1:])
data = json.loads(Path('.cache/scena.json').read_text())
output = Path('out/008' if os.environ.get('SVICOV_TEREN') == '008' else 'out')
output.mkdir(parents=True,exist_ok=True)
preview = Path('.cache/rychle') / output.name if args.rychle else output
preview.mkdir(parents=True,exist_ok=True)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
palette = {
    'terén': (.59, .61, .63, 1), 'voda': (.035, .46, .95, 1),
    'zdivo': (.96, .95, .93, 1), 'střecha': (.43, .46, .51, 1),
    'otvor': (.15, .15, .15, 1)
}
land = data.get('krajina')
m017 = os.environ.get('SVICOV_TEREN') == '017'
materials = {}
def material(name,color):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = color
    mat.use_nodes = True
    mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value = color
    mat.node_tree.nodes.get('Principled BSDF').inputs['Roughness'].default_value = .88
    return mat

if land:
    palette.update({'voda':(.055,.25,.25,1), 'cesta':(.46,.35,.23,1),
                    'dřevo':(.22,.13,.076,1)})
    materials = {k:material(k,c) for k,c in palette.items()}
    terrain_mats = [material('Údolí – '+str(i),(*c,1)) for i,c in enumerate((
        (.22,.30,.13),(.26,.34,.15),(.30,.37,.17),(.35,.41,.19),(.40,.45,.22),
        (.40,.40,.28),(.35,.33,.28),(.41,.39,.33),(.47,.44,.38),(.54,.51,.44),(.61,.57,.49),
        (.57,.46,.32)))]
vertex_paint=bool(land and land.get('plynula_barva'))
if vertex_paint:
    import numpy as np
    from base64 import b64decode
    rgb=np.frombuffer(b64decode(land['plynula_barva']),dtype='u1').reshape(-1,3)/255.
    paint_material=material('Údolí – spojitá barva', (1,1,1,1))
    nodes=paint_material.node_tree.nodes
    vertex_node=nodes.new('ShaderNodeVertexColor')
    vertex_node.layer_name='Povrch'
    paint_material.node_tree.links.new(vertex_node.outputs['Color'],nodes.get('Principled BSDF').inputs['Base Color'])

if m017:
    palette.update({'terén':(.40,.52,.25,1), 'voda':(.13,.36,.62,1), 'zdivo':(.90,.87,.80,1), 'střecha':(.50,.22,.15,1),
                    'cesta':(.66,.54,.34,1), 'dřevo':(.34,.22,.13,1), 'otvor':(.12,.12,.12,1), 'les':(.14,.30,.14,1), 'balvan':(.56,.52,.45,1)})
    materials = {k:material(k,c) for k,c in palette.items()}
    paint017 = [materials['terén'], materials['balvan'], material('písek',(.74,.64,.42,1))]

def solid_color(mesh,col):
    layer=mesh.color_attributes.new(name='Povrch',type='BYTE_COLOR',domain='POINT')
    layer.data.foreach_set('color',np.tile(col,len(mesh.vertices)).astype('f'))

counts = Counter()
collections = {}
original_coords = {}
failures = []
for group, name, kind, vs, fs in data['meshes']:
    if group not in collections:
        c = bpy.data.collections.new(group)
        scene.collection.children.link(c)
        collections[group] = c
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vs, [], fs)
    if mesh.validate():
        failures.append(name + ': neplatná síť')
    mesh.update()
    if kind != 'terén':
        vol = 0.
        for face in fs:
            a = Vector(vs[face[0]])
            for i,j in zip(face[1:-1],face[2:]):
                vol += a.dot(Vector(vs[i]).cross(Vector(vs[j])))
        if vol < 0:
            mesh.flip_normals()
    if name == 'Skalní ostroh a údolí':
        for poly in mesh.polygons:
            poly.use_smooth = len(poly.vertices) == 3
    elif name in ('Příkos věže','Románský plášť','Bedněná nástavba',
                  'Kamenná obruba','Koule makovice') or kind=='zdivo' and name in (
                  'Koruna hradeb jádra','Příkos od terénu po svislý líc',
                  'Plášť sálu','Obvod hlavní lodi','Zadní zeď patra'):
        # Zachovat lomené hrany a ostění, ale ne tětivy jedné oblé plochy.
        for poly in mesh.polygons:
            poly.use_smooth = True
        mesh.set_sharp_from_angle(angle=.35 if name.startswith('Příkos od terénu') else .22)
    if land:
        if kind == 'terén':
            for mat in terrain_mats:
                mesh.materials.append(mat)
            colors = land['barvy']
            mesh.polygons.foreach_set('material_index',colors+[6]*(len(mesh.polygons)-len(colors)))
            if vertex_paint:
                mesh.materials.append(paint_material)
                material_ids=np.array(colors+[6]*(len(mesh.polygons)-len(colors)))
                mesh.polygons.foreach_set('material_index',np.where(material_ids==11,11,len(terrain_mats)))
                vertex_ids=np.empty(len(mesh.loops),dtype='i')
                mesh.loops.foreach_get('vertex_index',vertex_ids)
                loop_count=np.empty(len(mesh.polygons),dtype='i')
                mesh.polygons.foreach_get('loop_total',loop_count)
                rgba=np.ones((len(vertex_ids),4),dtype='f')
                rgba[:,:3]=rgb[vertex_ids]
                road=terrain_mats[11].diffuse_color[:3]
                rgba[np.repeat(material_ids==11,loop_count),:3]=1.055*np.asarray(road)**(1/2.4)-.055
                layer=mesh.color_attributes.new(name='Povrch',type='BYTE_COLOR',domain='CORNER')
                layer.data.foreach_set('color_srgb',rgba.ravel())
        else:
            mesh.materials.append(materials[kind])
            if vertex_paint:
                solid_color(mesh,palette[kind])
    if m017:
        if kind == 'terén':
            for mat in paint017:
                mesh.materials.append(mat)
            mesh.polygons.foreach_set('material_index', data['barvy017'])
        else:
            mesh.materials.append(materials[kind])
    obj = bpy.data.objects.new(name, mesh)
    obj.color = palette[kind]
    collections[group].objects.link(obj)
    counts[group] += 1
    original_coords[obj.name] = vs
    edges = Counter(tuple(sorted((a, b))) for face in fs
                    for a, b in zip(face, face[1:] + face[:1]))
    bad = sum(n != 2 for n in edges.values())
    if bad:
        failures.append(f'{name}: {bad} hran s incidencí jinou než 2')

sys.path.insert(0,str(Path(__file__).resolve().parent))
from kontroly_blender import inspect
if land and not args.kontrola:
    from les_blender import trees
    forest = trees(scene,land['les'],material)
    if vertex_paint:
        for mesh in {o.data for o in forest.objects}:
            layer=mesh.color_attributes.new(name='Povrch',type='BYTE_COLOR',domain='CORNER')
            rgba=np.ones((len(mesh.loops),4),dtype='f')
            for poly in mesh.polygons:
                rgba[poly.loop_start:poly.loop_start+poly.loop_total]=mesh.materials[poly.material_index].diffuse_color
            layer.data.foreach_set('color',rgba.ravel())
    collections[forest.name] = forest
mesh_errors = len(failures)
spatial = inspect(data['meshes'],data['anchors'],failures)
lines = [f'Sítě: {sum(counts.values())} objektů v {len(counts)} kolekcích',
         'Manifold (incidence hran): ' + ('CHYBA' if mesh_errors else 'OK'),
         'SHA256 geometrie: ' + hashlib.sha256(json.dumps(data['meshes']).encode()).hexdigest()]
lines += data.get('checks', []) + spatial + failures[:mesh_errors]
cam = bpy.data.objects.new('Kamera', bpy.data.cameras.new('Kamera'))
scene.collection.objects.link(cam)
scene.camera = cam
scene.render.engine = 'BLENDER_WORKBENCH'
scene.render.image_settings.file_format = 'PNG'
scene.render.resolution_percentage = 50 if args.rychle else 100
scene.display.render_aa = '8'
sh = scene.display.shading
sh.light = 'STUDIO'
sh.studio_light = 'studio.sl'
sh.show_cavity = True
sh.cavity_type = 'BOTH' if land else 'SCREEN'
if m017:
    sh.shadow_intensity = .3
    scene.display.light_direction = (.4, -.3, .85)
if land:
    sh.cavity_ridge_factor = .65
    sh.cavity_valley_factor = .82
    scene.display.matcap_ssao_distance = 1.8
sh.color_type = 'VERTEX' if vertex_paint else 'MATERIAL' if land or m017 else 'OBJECT'
sh.show_shadows = m017
sh.show_object_outline = not (land or m017)
sh.object_outline_color = (.19, .19, .19)
# World-space cavity zvýrazňovalo pravidelné zuby mřížky na prudkých svazích.
sh.curvature_ridge_factor = .10
sh.curvature_valley_factor = .16
sh.background_type = 'VIEWPORT'
sh.background_color = (.69,.78,.85) if land or m017 else (.91,.91,.91)
scene.world.color = (.9, .9, .9)
scene.view_settings.view_transform = 'Standard'

def camera(pos, target, scale, size, up='Y'):
    cam.location = pos
    cam.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat('-Z', up).to_euler()
    cam.data.type = 'ORTHO' if scale else 'PERSP'
    cam.data.clip_end = 1150 if land else 450
    if scale:
        cam.data.ortho_scale = scale
    else:
        cam.data.lens = 19
    scene.render.resolution_x, scene.render.resolution_y = size

def render(name, folder=preview):
    scene.render.filepath = str(Path(folder, name + '.png').resolve())
    bpy.ops.render.render(write_still=True)

target = (8, 8, 5)
views = {
    'SZ': ((-83, 87, 67), target, 94), 'SV': ((81, 84, 66), target, 94),
    'JV': ((86, -73, 65), target, 94), 'JZ': ((-78, -74, 64), target, 94),
    'shora': ((9, 8, 110), (9, 8.00001, 0), 71),
    'nadvori': ((10.3, 20.0, 2.12), (7.4, 31.7, 4.7), None),
    'nadvori-jih': ((8.1, 28.5, 2.45), (7.5, 10.5, 4.8), None),
    'most': ((-43, -32, 23), (6, 7, 5), None)
}
if land:
    views.update({
        'reka-zapad': ((-63,-104,-68),(1,7,-31),None),
        'udoli-jv': ((182,-240,-60),(10,12,-31),None),
        'pred-mostem': ((150,-201,-81),(130,-143,-67),None),
        'protisvah': ((-151,5,0),(7,7,-31),None),
        'krajina': ((-64,-161,415),(105,-5,-44),500) if 'plynula_barva' in land else
                   ((-60,-229,365),(78,-65,-43),365),
        'temeno': ((-43,87,46),(8,15,2),None),
    })
if m017:
    views.update({'zapad': ((-120,5,15),(0,8,-7),50), 'jih': ((45,-140,55),(6,-45,-14),55), 'vychod': ((135,-45,70),(18,-2,-12),55),
                  'cesta': ((-48,-68,14),(0,-25,-11),38), 'krajina': ((0,-10.1,260),(0,-10,-10),62)})
    for name, (pos, at, lens) in list(views.items())[-5:]:
        views[name] = (pos, at, None)
    lens017 = {'zapad':50, 'jih':55, 'vychod':55, 'cesta':38, 'krajina':55}
if os.environ.get('SVICOV_TEREN') == '015':
    views['predhradi'] = ((64,-27,22),(25,9,-2.5),53)
from kamery import corners, LAND_VIEWS, diagnose
corner_views=corners(data.get('rohy',[]))
known = set(views) | set(data.get('panels', {})) | set(corner_views)
if land:
    issues, log = diagnose(scene, cam, views, camera, bpy.data.objects['Skalní ostroh a údolí'])
    failures.extend(issues)
    lines += log
(output/'kontroly.txt').write_text('\n'.join(lines) + '\n')
if args.kontrola:
    sys.exit(1 if failures or data.get('failed') else 0)
if args.jen and not set(args.jen) <= known:
    p.error('neznámý pohled: ' + ', '.join(sorted(set(args.jen) - known)))
if 'SZ' in views:
    camera(*views['SZ'], (740, 520))
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type == 'VIEW_3D':
            s = area.spaces.active
            s.region_3d.view_distance = 88
            s.region_3d.view_location = target
            s.region_3d.view_rotation = cam.rotation_euler.to_quaternion()
            s.shading.color_type = sh.color_type
            if land:
                s.clip_end = 1500
            s.shading.light = 'STUDIO'
            s.shading.show_cavity = sh.show_cavity
            s.shading.cavity_type = sh.cavity_type
            s.shading.curvature_ridge_factor = sh.curvature_ridge_factor
            s.shading.curvature_valley_factor = sh.curvature_valley_factor
            s.shading.show_object_outline = not (land or m017)
            s.shading.background_type = 'VIEWPORT'
            s.shading.background_color = sh.background_color
if not args.jen:
    bpy.context.preferences.filepaths.save_version = 0
    model='svicov-008' if output.name=='008' else 'svicov'
    bpy.ops.wm.save_as_mainfile(filepath=str(Path(model+'.blend').resolve()))
    bpy.ops.object.select_all(action='SELECT')
    cam.select_set(False)
    glb=Path(model+'.glb').resolve()
    bpy.ops.export_scene.gltf(filepath=str(glb),
                              use_selection=True, export_materials='EXPORT' if land or m017 else 'NONE',
                              export_gpu_instances=bool(land))
    if land:
        size=glb.stat().st_size
        msg=f'{"OK" if size<=30_000_000 else "CHYBA"} GLB: {size:,} bajtů (limit 30 MB)'
        with (output/'kontroly.txt').open('a') as f:
            print(msg, file=f)
        if size>30_000_000:
            failures.append(msg)
    bpy.ops.object.select_all(action='DESELECT')
for name, view in views.items():
    if not args.jen or name in args.jen:
        landscape_view = name in LAND_VIEWS
        camera(*view, (1050, 700) if landscape_view else (740, 520))
        if name.startswith('nadvori'):
            cam.data.lens=14
        elif name=='most':
            cam.data.lens=17
        elif m017 and name in lens017:
            cam.data.lens=lens017[name]
        elif landscape_view and not view[2]:
            cam.data.lens=LAND_VIEWS[name]
        render(name)

if (land and not args.jen) or (args.jen and set(args.jen)&corner_views.keys()):
    # Původní audit c1–c10: kromě postoje opakujeme i paletu a stíny.
    sh.color_type='OBJECT'
    sh.show_shadows=True
    sh.cavity_type='BOTH'
    sh.show_object_outline=True
    sh.background_color=(.91,.91,.91)
    for obj in bpy.data.objects:
        if obj.type=='MESH':
            obj.color=((.20,.45,.80,1) if obj.name=='Řeka' else
                       (.55,.62,.48,1) if obj.users_collection[0].name=='Krajina' else
                       (.24,.34,.15,1) if obj.name.startswith('Strom ') else (.85,.83,.78,1))
    for name,(pos,at,lens,size) in corner_views.items():
        if not args.jen or name in args.jen:
            camera(pos,at,None,size)
            cam.data.lens=lens
            render(name)

def develop(wing, xy):
    x,y=xy
    best=float('inf')
    s=0.
    ans=(0.,0.)
    for (a,b),(c,d) in zip(wing,wing[1:]):
        dx,dy=c-a,d-b
        length=(dx*dx+dy*dy)**.5
        u,v=dx/length,dy/length
        t=max(0.,min(length,(x-a)*u+(y-b)*v))
        px,py=a+t*u,b+t*v
        err=(x-px)**2+(y-py)**2
        if err<best:
            ans=(s+t,(y-py)*u-(x-px)*v)
            best=err
        s+=length
    return ans

for name,panel in data.get('panels',{}).items():
    if land or panel.get('section') is not None or (args.jen and name not in args.jen):
        continue
    for group,c in collections.items():
        c.hide_render = bool(panel['groups']) and group not in panel['groups']
    if name=='F':
        collections['Krajina'].hide_render = True
        collections['Hradby'].hide_render = True
    target=Vector(panel['center'])
    sh.light = 'STUDIO'
    sh.show_cavity = False
    sh.object_outline_color = (.08,.08,.08)
    scene.display.render_aa = '8'
    close = panel.get('develop')
    changed = []
    if close:
        for group in panel['groups']:
            for obj in collections[group].objects:
                source=original_coords[obj.name]
                vs=[]
                for x,y,z in source:
                    if group=='Věž T1':
                        s=close['station_t1']+(y-close['south_t1'])
                        d=-x*.1+3
                    else:
                        s,d=develop(close['workshop'] if 'díln' in obj.name else close['wing'],(x,y))
                    vs.extend((s,d,z))
                obj.data.vertices.foreach_set('co',vs)
                obj.data.update()
                changed.append(obj)
    if panel.get('top'):
        direction=Vector((0,0,1))
        up=Vector((0,1,0))
    else:
        rx,ry=panel['right']
        direction=Vector((ry,-rx,0))
        up=Vector((0,0,1))
    w,h=panel['width'],panel['height']
    size=(round(36*w),round(36*h))
    camera(target+direction*100,target,max(w,h),size)
    # Přímé zadání osy kamery, aby žádný pohled nebyl nakloněný.
    from mathutils import Matrix
    right=up.cross(direction)
    cam.rotation_euler=Matrix((right,up,direction)).transposed().to_euler()
    render('orto-'+name, '.cache')
    for obj in changed:
        obj.data.vertices.foreach_set('co',[v for p in original_coords[obj.name] for v in p])
        obj.data.update()

if failures or data.get('failed'):
    sys.exit(1)
