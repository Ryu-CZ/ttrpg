"""Stavba a Workbench; není závislá na balíčcích z venv."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
import sys

import bpy
from mathutils import Vector

p = argparse.ArgumentParser()
p.add_argument('--jen', nargs='+')
p.add_argument('--kontrola', action='store_true', help='kontroly bez renderů a exportu')
args = p.parse_args(sys.argv[sys.argv.index('--') + 1:])
data = json.loads(Path('.cache/scena.json').read_text())
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
palette = {
    'terén': (.59, .61, .63, 1), 'voda': (.035, .46, .95, 1),
    'zdivo': (.96, .95, .93, 1), 'střecha': (.43, .46, .51, 1),
    'otvor': (.15, .15, .15, 1)
}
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
mesh_errors = len(failures)
spatial = inspect(data['meshes'],data['anchors'],failures)
lines = [f'Sítě: {sum(counts.values())} objektů v {len(counts)} kolekcích',
         'Manifold (incidence hran): ' + ('CHYBA' if mesh_errors else 'OK'),
         'SHA256 geometrie: ' + hashlib.sha256(json.dumps(data['meshes']).encode()).hexdigest()]
lines += data.get('checks', []) + spatial + failures[:mesh_errors]
Path('out/kontroly.txt').write_text('\n'.join(lines) + '\n')
if args.kontrola:
    sys.exit(1 if failures or data.get('failed') else 0)

cam = bpy.data.objects.new('Kamera', bpy.data.cameras.new('Kamera'))
scene.collection.objects.link(cam)
scene.camera = cam
scene.render.engine = 'BLENDER_WORKBENCH'
scene.render.image_settings.file_format = 'PNG'
scene.render.resolution_percentage = 100
scene.display.render_aa = '8'
sh = scene.display.shading
sh.light = 'STUDIO'
sh.studio_light = 'studio.sl'
sh.show_cavity = True
sh.cavity_type = 'SCREEN'
sh.color_type = 'OBJECT'
sh.show_shadows = False
sh.show_object_outline = True
sh.object_outline_color = (.19, .19, .19)
# World-space cavity zvýrazňovalo pravidelné zuby mřížky na prudkých svazích.
sh.curvature_ridge_factor = .10
sh.curvature_valley_factor = .16
sh.background_type = 'VIEWPORT'
sh.background_color = (.91,.91,.91)
scene.world.color = (.9, .9, .9)
scene.view_settings.view_transform = 'Standard'

def camera(pos, target, scale, size, up='Y'):
    cam.location = pos
    cam.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat('-Z', up).to_euler()
    cam.data.type = 'ORTHO' if scale else 'PERSP'
    cam.data.clip_end = 450
    if scale:
        cam.data.ortho_scale = scale
    else:
        cam.data.lens = 19
    scene.render.resolution_x, scene.render.resolution_y = size

def render(name, folder='out'):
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
known = set(views) | set(data.get('panels', {}))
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
            s.shading.color_type = 'OBJECT'
            s.shading.light = 'STUDIO'
            s.shading.show_cavity = sh.show_cavity
            s.shading.cavity_type = sh.cavity_type
            s.shading.curvature_ridge_factor = sh.curvature_ridge_factor
            s.shading.curvature_valley_factor = sh.curvature_valley_factor
            s.shading.show_object_outline = True
            s.shading.background_type = 'VIEWPORT'
            s.shading.background_color = sh.background_color
if not args.jen:
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(Path('svicov.blend').resolve()))
    bpy.ops.object.select_all(action='SELECT')
    cam.select_set(False)
    bpy.ops.export_scene.gltf(filepath=str(Path('svicov.glb').resolve()),
                              use_selection=True, export_materials='NONE')
    bpy.ops.object.select_all(action='DESELECT')
for name, view in views.items():
    if not args.jen or name in args.jen:
        camera(*view, (740, 520))
        if name.startswith('nadvori'):
            cam.data.lens=14
        elif name=='most':
            cam.data.lens=17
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
    if panel.get('section') is not None or (args.jen and name not in args.jen):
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
