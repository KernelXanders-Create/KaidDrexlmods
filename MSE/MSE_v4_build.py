"""
MSE v4: MSE v3 made test-ready in game. Same exterior, plus:

  * one texture atlas per paint section (camo1 hull, camo2 turret, camo3 gun): a new
    "atlas" UV layer, then the material colours and ambient occlusion baked into it with
    Cycles. Written as PNG sources (MSE/textures/) and as Arma PAA textures (addon Data/).
  * LOD_View_Shell: a closed, inward-facing crew compartment with a windscreen, used by the
    first-person view LOD so the crew see a cabin instead of looking through the hull.

    blender --background --python MSE_v4_build.py -- [--size 2048] [--samples 48]

Reads MSE_v3.blend next to this script and writes MSE_v4.blend. Needs Blender 4.2+ (Cycles).
"""

import math
import os
import sys

import bpy
import bmesh
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "Arma"))
from write_paa import write_paa_dxt1                      # noqa: E402

ADDON_DATA = os.path.join(HERE, "Arma", "FST_Vehicles_Land_APC_MSE", "Data")
PNG_DIR = os.path.join(HERE, "textures")
ARMA_DATA = r"fst\fst_vehicles\fst_vehicles_land\fst_vehicles_land_apc\fst_vehicles_land_apc_mse\data"

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
SIZE = int(argv[argv.index("--size") + 1]) if "--size" in argv else 2048
SAMPLES = int(argv[argv.index("--samples") + 1]) if "--samples" in argv else 48

SECTIONS = [("camo1", "mse_hull_co", SIZE), ("camo2", "mse_turret_co", SIZE), ("camo3", "mse_gun_co", SIZE // 2)]
AO_DISTANCE = 0.45          # m: crevices and panel gaps darken, broad faces stay clean
AO_FLOOR = 0.28             # darkest an occluded texel gets

# crew compartment shell (Blender coordinates: x right, y forward, z up), see MSE_v3_build.py
SHELL = dict(x=1.08, y0=-3.10, y1=1.85, z0=0.53, z1=2.43)
WINDSCREEN = dict(x=0.95, z0=1.62, z1=2.02)


def srgb(c):
    return np.where(c <= 0.0031308, c * 12.92, 1.055 * np.power(np.clip(c, 0, None), 1 / 2.4) - 0.055)


def res_objects():
    return [o for o in bpy.data.collections["LOD_Resolution_0"].all_objects if o.type == 'MESH']


def atlas_uvs(objs):
    for o in objs:
        uv = o.data.uv_layers.get("atlas") or o.data.uv_layers.new(name="atlas")
        o.data.uv_layers.active = uv
        uv.active_render = True
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.hide_set(False)
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.004, area_weight=0.0,
                             correct_aspect=True, scale_to_bounds=False)
    bpy.ops.object.mode_set(mode='OBJECT')


def bake(objs, img, kind):
    nodes = []
    for mat in {s.material for o in objs for s in o.material_slots if s.material}:
        n = mat.node_tree.nodes.new("ShaderNodeTexImage")
        n.image = img
        mat.node_tree.nodes.active = n
        nodes.append((mat, n))
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    if kind == "COLOR":
        bpy.ops.object.bake(type='DIFFUSE', pass_filter={'COLOR'}, margin=8, use_clear=True)
    else:
        bpy.ops.object.bake(type='AO', margin=8, use_clear=True)
    for mat, n in nodes:
        mat.node_tree.nodes.remove(n)
    return np.array(img.pixels[:], dtype=np.float32).reshape(img.size[1], img.size[0], 4)[..., :3]


def shell_object():
    s, w = SHELL, WINDSCREEN
    x, y0, y1, z0, z1 = s["x"], s["y0"], s["y1"], s["z0"], s["z1"]
    quads = [
        # (corners, inward normal)
        ([(-x, y0, z0), (x, y0, z0), (x, y1, z0), (-x, y1, z0)], (0, 0, 1)),     # floor
        ([(-x, y0, z1), (x, y0, z1), (x, y1, z1), (-x, y1, z1)], (0, 0, -1)),    # ceiling
        ([(-x, y0, z0), (-x, y1, z0), (-x, y1, z1), (-x, y0, z1)], (1, 0, 0)),   # left wall
        ([(x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1)], (-1, 0, 0)),      # right wall
        ([(-x, y0, z0), (x, y0, z0), (x, y0, z1), (-x, y0, z1)], (0, 1, 0)),     # rear wall (ramp)
        # front wall around the windscreen opening
        ([(-x, y1, z0), (x, y1, z0), (x, y1, w["z0"]), (-x, y1, w["z0"])], (0, -1, 0)),
        ([(-x, y1, w["z1"]), (x, y1, w["z1"]), (x, y1, z1), (-x, y1, z1)], (0, -1, 0)),
        ([(-x, y1, w["z0"]), (-w["x"], y1, w["z0"]), (-w["x"], y1, w["z1"]), (-x, y1, w["z1"])], (0, -1, 0)),
        ([(w["x"], y1, w["z0"]), (x, y1, w["z0"]), (x, y1, w["z1"]), (w["x"], y1, w["z1"])], (0, -1, 0)),
    ]
    bm = bmesh.new()
    for corners, normal in quads:
        verts = [bm.verts.new(c) for c in corners]
        f = bm.faces.new(verts)
        f.normal_update()
        if f.normal.dot(normal) < 0:
            f.normal_flip()
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    me = bpy.data.meshes.new("view_shell")
    bm.to_mesh(me)
    bm.free()
    mat = bpy.data.materials.get("shell_interior") or bpy.data.materials.new("shell_interior")
    mat.diffuse_color = (0.026, 0.028, 0.031, 1)
    me.materials.append(mat)
    ob = bpy.data.objects.new("view_shell", me)
    coll = bpy.data.collections.get("LOD_View_Shell") or bpy.data.collections.new("LOD_View_Shell")
    if coll.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(coll)
    coll.objects.link(ob)
    coll.hide_render = True
    ob["a3_texture"] = "#(argb,8,8,3)color(0.17,0.18,0.19,1.0,co)"
    return ob


def main():
    bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE, "MSE_v3.blend"))
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = SAMPLES
    sc.render.bake.margin = 8
    if sc.world is None:
        sc.world = bpy.data.worlds.new("World")
    sc.world.light_settings.distance = AO_DISTANCE

    res = res_objects()
    res_set = set(res)
    for o in sc.objects:                     # only the visual model may occlude the bake
        o.hide_render = o not in res_set
    os.makedirs(ADDON_DATA, exist_ok=True)
    os.makedirs(PNG_DIR, exist_ok=True)

    for section, name, size in SECTIONS:
        objs = [o for o in res if section in o.vertex_groups]
        atlas_uvs(objs)
        work = bpy.data.images.new(f"bake_{name}", size, size, alpha=False, float_buffer=True)
        color = bake(objs, work, "COLOR")
        sc.cycles.samples = SAMPLES
        ao = bake(objs, work, "AO")[..., :1]
        bpy.data.images.remove(work)
        final = srgb(np.clip(color * (AO_FLOOR + (1 - AO_FLOOR) * ao), 0, 1))
        rgb = np.clip(np.rint(final * 255), 0, 255).astype(np.uint8)
        top_down = np.ascontiguousarray(rgb[::-1])
        mips = write_paa_dxt1(os.path.join(ADDON_DATA, name + ".paa"), top_down)

        png = bpy.data.images.new(f"MSE_v4_{name}", size, size, alpha=False)
        png.pixels = np.concatenate([rgb / 255.0, np.ones((size, size, 1))], axis=2).astype(np.float32).ravel()
        png.filepath_raw = os.path.join(PNG_DIR, f"MSE_v4_{name}.png")
        png.file_format = 'PNG'
        png.save()
        png.filepath = "//textures/" + f"MSE_v4_{name}.png"

        for o in objs:
            o["a3_texture"] = ARMA_DATA + "\\" + name + ".paa"
            o["mse_section"] = section
        print(f"  {section}: {len(objs)} objects -> {name}.paa {size}x{size}, {mips} mips; "
              f"AO mean {ao.mean():.2f}")

    shell_object()
    for o in sc.objects:
        o.hide_render = False
    sc.collection.children["LOD_View_Shell"].hide_render = True
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "MSE_v4.blend"), compress=True)
    print("saved MSE_v4.blend")


main()
