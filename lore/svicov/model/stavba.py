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
output = Path('nahledy')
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
materials = {}
def material(name,color):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = color
    mat.use_nodes = True
    mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value = color
    mat.node_tree.nodes.get('Principled BSDF').inputs['Roughness'].default_value = .88
    return mat

palette.update({'terén':(.40,.52,.25,1), 'voda':(.13,.36,.62,1), 'zdivo':(.90,.87,.80,1), 'střecha':(.50,.22,.15,1),
                'cesta':(.66,.54,.34,1), 'dřevo':(.34,.22,.13,1), 'otvor':(.12,.12,.12,1), 'les':(.14,.30,.14,1), 'balvan':(.56,.52,.45,1)})
materials = {k:material(k,c) for k,c in palette.items()}
paint = [materials['terén'], materials['balvan'], material('písek',(.74,.64,.42,1))]

counts = Counter()
collections = {}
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
    if kind == 'terén':
        for mat in paint:
            mesh.materials.append(mat)
        mesh.polygons.foreach_set('material_index', data['barvy017'])
    else:
        mesh.materials.append(materials[kind])
    obj = bpy.data.objects.new(name, mesh)
    obj.color = palette[kind]
    collections[group].objects.link(obj)
    counts[group] += 1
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
sh.cavity_type = 'SCREEN'
sh.shadow_intensity = .3
scene.display.light_direction = (.4, -.3, .85)
sh.color_type = 'MATERIAL'
sh.show_shadows = True
sh.show_object_outline = False
# World-space cavity zvýrazňovalo pravidelné zuby mřížky na prudkých svazích.
sh.curvature_ridge_factor = .10
sh.curvature_valley_factor = .16
sh.background_type = 'VIEWPORT'
sh.background_color = (.69,.78,.85)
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
# pohledy s vlastní ohniskovou vzdáleností
views.update({'zapad': ((-120,5,15),(0,8,-7),None), 'jih': ((45,-140,55),(6,-45,-14),None), 'vychod': ((135,-45,70),(18,-2,-12),None),
              'cesta': ((-48,-68,14),(0,-25,-11),None), 'krajina': ((0,-10.1,260),(0,-10,-10),None)})
lenses = {'zapad':50, 'jih':55, 'vychod':55, 'cesta':38, 'krajina':55, 'nadvori':14, 'nadvori-jih':14, 'most':17}
known = set(views)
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
            s.shading.light = 'STUDIO'
            s.shading.show_cavity = sh.show_cavity
            s.shading.cavity_type = sh.cavity_type
            s.shading.curvature_ridge_factor = sh.curvature_ridge_factor
            s.shading.curvature_valley_factor = sh.curvature_valley_factor
            s.shading.show_object_outline = False
            s.shading.background_type = 'VIEWPORT'
            s.shading.background_color = sh.background_color
if not args.jen:
    bpy.context.preferences.filepaths.save_version = 0
    model='svicov'
    bpy.ops.wm.save_as_mainfile(filepath=str(Path(model+'.blend').resolve()))
    bpy.ops.object.select_all(action='SELECT')
    cam.select_set(False)
    glb=Path(model+'.glb').resolve()
    bpy.ops.export_scene.gltf(filepath=str(glb),
                              use_selection=True, export_materials='EXPORT')
    bpy.ops.object.select_all(action='DESELECT')
for name, view in views.items():
    if not args.jen or name in args.jen:
        camera(*view, (740, 520))
        if name in lenses:
            cam.data.lens=lenses[name]
        render(name)

if failures or data.get('failed'):
    sys.exit(1)
