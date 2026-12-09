"""blender -b --factory-startup --python render3d.py -- vystup.json slozka"""
import bpy, json, sys
from pathlib import Path
from mathutils import Vector
src, out = sys.argv[sys.argv.index('--') + 1:]
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
sc = bpy.context.scene
for name, col, v, f in json.load(open(src)):
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update()
    o = bpy.data.objects.new(name, me); o.color = (*col, 1); sc.collection.objects.link(o)
cam = bpy.data.objects.new('k', bpy.data.cameras.new('k')); sc.collection.objects.link(cam); sc.camera = cam
sc.render.engine = 'BLENDER_WORKBENCH'
sh = sc.display.shading
sh.light = 'STUDIO'; sh.color_type = 'OBJECT'; sh.show_shadows = True; sh.shadow_intensity = .35
sh.show_cavity = True; sh.background_type = 'VIEWPORT'; sh.background_color = (.85, .88, .92)
sc.display.light_direction = (.4, -.3, .85)
sc.view_settings.view_transform = 'Standard'
for name, pos, tgt, lens in (('JIH', (45, -140, 55), (6, -45, -14), 55), ('V', (135, -45, 70), (18, -2, -12), 55), ('Z', (-120, 5, 15), (0, 8, -7), 50), ('JZ', (-95, -110, 60), (0, -12, -10), 55), ('J', (12, -125, 38), (0, -10, -9), 55),
                             ('JV', (95, -100, 65), (2, -10, -10), 55), ('shora', (0, -10.1, 190), (0, -10, -10), 62),
                             ('cesta', (-48, -68, 14), (0, -25, -11), 38)):
    cam.location = pos; cam.rotation_euler = (Vector(tgt) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
    cam.data.lens = lens; cam.data.clip_end = 600
    sc.render.resolution_x, sc.render.resolution_y = 1200, 850
    sc.render.filepath = str(Path(out, f'3d-{name}.png').resolve()); bpy.ops.render.render(write_still=True)
