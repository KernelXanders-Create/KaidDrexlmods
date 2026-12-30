"""
MSE v6: MSE v5 with a real, open gun barrel. v5's 50 mm barrel was a solid rod: the muzzle
ended in a closed plug and the muzzle brake's 24 "ports" were small disks stuck on its surface.
v6 cuts them as real holes:

  * a 50 mm bore (radius 25 mm) running about 0.75 m back from the muzzle;
  * an expansion chamber hollowed out inside the muzzle brake;
  * 24 round ports (3 rows of 8) through the brake wall into that chamber, where the old disks sat;
  * the plug on the muzzle is removed.

    blender --background --python MSE_v6_build.py

Reads MSE_v5.blend next to this script and writes MSE_v6.blend. The cut surfaces map to a
near-black patch of the existing gun texture (mse_gun_co), so the bore reads as a dark hole and
the texture files do not change. Every vertex of the barrel stays in the "gun" and "camo3"
selections, so the bore elevates with the gun and takes the gun's texture in game.
"""

import math
import os

import bpy
import bmesh
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))

AXIS_X, AXIS_Z = 0.0, 2.24                  # barrel centre line (it runs along +Y)
MUZZLE_Y = 3.07                              # front of the muzzle crown
BORE = dict(r=0.025, y0=2.30, y1=MUZZLE_Y + 0.10)
CHAMBER = dict(r=0.062, y0=2.815, y1=3.025)  # inside the brake (outer radius 0.082, y 2.79..3.05)
PORT_ROWS = (2.85, 2.92, 2.99)               # where v5's port disks sat
PORTS_PER_ROW = 8
PORT_R = 0.013
DARK_UV = (0.3142, 0.8010)                   # a uniform near-black patch of mse_gun_co (gun_mount_frame)


def loose_parts(bm):
    seen, parts = set(), []
    for f in bm.faces:
        if f in seen:
            continue
        stack, comp = [f], []
        while stack:
            x = stack.pop()
            if x in seen:
                continue
            seen.add(x)
            comp.append(x)
            for e in x.edges:
                stack += [y for y in e.link_faces if y not in seen]
        parts.append(comp)
    return parts


def strip_fake_ports_and_plug(ob):
    """Delete the 24 port disks on the brake and the plug disk on the muzzle."""
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    mw = ob.matrix_world
    gone = []
    for comp in loose_parts(bm):
        vs = {v for f in comp for v in f.verts}
        ys = [(mw @ v.co).y for v in vs]
        r = max(math.hypot((mw @ v.co).x - AXIS_X, (mw @ v.co).z - AXIS_Z) for v in vs)
        is_port = 2.82 < min(ys) and max(ys) < 3.02 and len(comp) <= 30
        is_plug = min(ys) > 3.06 and r < 0.045
        if is_port or is_plug:
            gone += comp
    bmesh.ops.delete(bm, geom=gone, context='FACES')
    bm.to_mesh(ob.data)
    bm.free()
    return len(gone)


def cylinder(bm, start, end, radius, segments):
    """A closed cylinder between two world points, added to bm."""
    d = Vector(end) - Vector(start)
    rot = d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
    m = Matrix.Translation((Vector(start) + Vector(end)) / 2) @ rot
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segments, radius1=radius,
                          radius2=radius, depth=d.length, matrix=m)


def build_cutter(barrel):
    bm = bmesh.new()
    c = lambda y: (AXIS_X, y, AXIS_Z)
    cylinder(bm, c(BORE["y0"]), c(BORE["y1"]), BORE["r"], 24)
    cylinder(bm, c(CHAMBER["y0"]), c(CHAMBER["y1"]), CHAMBER["r"], 24)
    for row, y in enumerate(PORT_ROWS):
        for k in range(PORTS_PER_ROW):
            a = 2 * math.pi * (k + 0.5 * (row % 2)) / PORTS_PER_ROW
            d = Vector((math.cos(a), 0.0, math.sin(a)))
            cylinder(bm, Vector(c(y)) + d * 0.045, Vector(c(y)) + d * 0.11, PORT_R, 12)
    me = bpy.data.meshes.new("barrel_cutter")
    bm.to_mesh(me)
    bm.free()
    for name in [l.name for l in barrel.data.uv_layers]:          # same UV layers, so the cut
        layer = me.uv_layers.new(name=name)                       # surfaces inherit the dark patch
        for loop in layer.data:
            loop.uv = DARK_UV
    ob = bpy.data.objects.new("barrel_cutter", me)
    bpy.context.scene.collection.objects.link(ob)
    ob.hide_render = True
    return ob


def cut(barrel, cutter):
    mod = barrel.modifiers.new("cut_bore", 'BOOLEAN')
    mod.operation = 'DIFFERENCE'
    mod.solver = 'EXACT'
    mod.object = cutter
    mod.use_self = True
    mod.use_hole_tolerant = True
    dg = bpy.context.evaluated_depsgraph_get()
    new = bpy.data.meshes.new_from_object(barrel.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
    barrel.modifiers.remove(mod)
    old = barrel.data
    barrel.data = new
    bpy.data.meshes.remove(old)
    bpy.data.objects.remove(cutter)

    bm = bmesh.new()
    bm.from_mesh(barrel.data)
    ngons = [f for f in bm.faces if len(f.verts) > 4]             # P3D faces are triangles or quads
    bmesh.ops.triangulate(bm, faces=ngons)
    bm.to_mesh(barrel.data)
    bm.free()
    every = list(range(len(barrel.data.vertices)))                # new vertices join the gun
    for g in ("gun", "camo3"):
        barrel.vertex_groups[g].add(every, 1.0, 'REPLACE')


def main():
    bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE, "MSE_v5.blend"))
    barrel = bpy.data.objects["gun_barrel_50mm"]
    before = len(barrel.data.polygons)
    removed = strip_fake_ports_and_plug(barrel)
    cut(barrel, build_cutter(barrel))
    tris = sum(len(p.vertices) - 2 for p in barrel.data.polygons)
    print(f"  barrel: removed {removed} faces of port disks and plug; {before} -> {len(barrel.data.polygons)} faces "
          f"({tris} triangles)")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "MSE_v6.blend"), compress=True)
    print("saved MSE_v6.blend")


main()
