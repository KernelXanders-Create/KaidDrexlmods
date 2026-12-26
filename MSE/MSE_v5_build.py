"""
MSE v5: MSE v4 with a real ramp doorway. Same exterior and baked textures, plus:

  * the hull's rear face is cut open behind the ramp door, so lowering the ramp shows the
    cabin instead of a solid wall;
  * "interior_shell" (in LOD_Resolution_0, the exterior model): a dark, inward-facing cabin
    fitted inside the hull skin by raycasts, with the doorway at the back, so the open ramp
    shows a dark cabin with the benches and crew. The first-person view LOD leaves it out and
    uses its own taller shell (the driver's eye sits above the hull roof, in the driver block);
  * LOD_View_Shell (first-person view only) rebuilt with the same doorway.

    blender --background --python MSE_v5_build.py

Reads MSE_v4.blend next to this script and writes MSE_v5.blend. No re-bake: deleting faces
keeps the atlas UVs of the faces that remain.
"""

import os

import bpy
import bmesh
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))

DOOR = dict(x=0.56, z0=0.53, z1=1.58)            # opening behind the ramp door (x +-0.58, z 0.50-1.60)
WINDSCREEN = dict(x=0.95, z0=1.62, z1=2.02)
VIEW_SHELL = dict(x=1.08, y0=-3.10, y1=1.85, z0=0.53, z1=2.43)
HULL_REAR_Y = -3.0                               # faces of "hull" behind this, facing aft, are the rear wall
DARK = "#(argb,8,8,3)color(0.17,0.18,0.19,1.0,co)"


def cut_rear_doorway():
    ob = bpy.data.objects["hull"]
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    mw = ob.matrix_world
    inv = mw.inverted()

    def rear_faces():
        return [f for f in bm.faces
                if (mw.to_3x3() @ f.normal).y < -0.9 and (mw @ f.calc_center_median()).y < HULL_REAR_Y]

    # split the rear wall along the doorway's edges, then delete what lies inside it
    for co, no in (((-DOOR["x"], 0, 0), (1, 0, 0)), ((DOOR["x"], 0, 0), (1, 0, 0)),
                   ((0, 0, DOOR["z0"]), (0, 0, 1)), ((0, 0, DOOR["z1"]), (0, 0, 1))):
        faces = rear_faces()
        geom = list({v for f in faces for v in f.verts}) + list({e for f in faces for e in f.edges}) + faces
        bmesh.ops.bisect_plane(bm, geom=geom, plane_co=inv @ Vector(co),
                               plane_no=(inv.to_3x3() @ Vector(no)).normalized(), dist=1e-5)
    gone = []
    for f in rear_faces():
        c = mw @ f.calc_center_median()
        if abs(c.x) < DOOR["x"] and DOOR["z0"] < c.z < DOOR["z1"]:
            gone.append(f)
    bmesh.ops.delete(bm, geom=gone, context='FACES')
    ngons = [f for f in bm.faces if len(f.verts) > 4]          # P3D faces are triangles or quads
    bmesh.ops.triangulate(bm, faces=ngons)
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.update()
    return len(gone)


def first_hit(skin, origin, direction, dist=6.0):
    """Where a ray from inside first meets the hull skin object (local-space BVH-free raycast)."""
    inv = skin.matrix_world.inverted()
    o = inv @ Vector(origin)
    d = (inv.to_3x3() @ Vector(direction)).normalized()
    ok, loc, _n, _i = skin.ray_cast(o, d, distance=dist)
    return skin.matrix_world @ loc if ok else None


def fit_interior():
    """The biggest box (within VIEW_SHELL) that stays inside the hull skin (the "hull" object)
    everywhere. Fittings that reach into the cabin (turret plinth, nose keel) don't count."""
    skin = bpy.data.objects["hull"]
    v = VIEW_SHELL
    ys = [v["y0"] + (v["y1"] - v["y0"]) * i / 10 for i in range(11)]
    xs = [-0.9 + 0.3 * i for i in range(7)]
    ceil = min((h.z for x in xs for y in ys if (h := first_hit(skin, (x, y, 1.6), (0, 0, 1)))), default=v["z1"])
    z1 = min(v["z1"], ceil - 0.03)
    zs = [v["z0"] + 0.05 + (z1 - v["z0"] - 0.1) * i / 6 for i in range(7)]
    side = min((abs(h.x) for s in (-1, 1) for y in ys for z in zs
                if (h := first_hit(skin, (0, y, z), (s, 0, 0)))), default=v["x"])
    front = min((h.y for x in xs for z in zs if (h := first_hit(skin, (x, 0, z), (0, 1, 0)))), default=v["y1"])
    return dict(x=min(v["x"], side - 0.03), y0=v["y0"], y1=min(v["y1"], front - 0.03), z0=v["z0"], z1=z1)


def wall_with_hole(bm, plane, fixed, a0, a1, b0, b1, hole, normal):
    """A rectangle on one axis-aligned plane, minus an optional rectangular hole.
    plane 'y': a = x, b = z.  hole = (ha0, ha1, hb0, hb1) or None."""
    def p(a, b):
        return (a, fixed, b) if plane == "y" else (fixed, a, b) if plane == "x" else (a, b, fixed)
    rects = [(a0, a1, b0, b1)]
    if hole:
        ha0, ha1, hb0, hb1 = max(hole[0], a0), min(hole[1], a1), max(hole[2], b0), min(hole[3], b1)
        rects = [(a0, a1, b0, hb0), (a0, a1, hb1, b1), (a0, ha0, hb0, hb1), (ha1, a1, hb0, hb1)]
    for r0, r1, s0, s1 in rects:
        if r1 - r0 < 1e-4 or s1 - s0 < 1e-4:
            continue
        f = bm.faces.new([bm.verts.new(p(r0, s0)), bm.verts.new(p(r1, s0)), bm.verts.new(p(r1, s1)), bm.verts.new(p(r0, s1))])
        f.normal_update()
        if f.normal.dot(Vector(normal)) < 0:
            f.normal_flip()


def cabin(name, box, collection, floor, tunnel_to=None):
    x, y0, y1, z0, z1 = box["x"], box["y0"], box["y1"], box["z0"], box["z1"]
    w, d = WINDSCREEN, DOOR
    bm = bmesh.new()
    if floor:
        wall_with_hole(bm, "z", z0, -x, x, y0, y1, None, (0, 0, 1))
    wall_with_hole(bm, "z", z1, -x, x, y0, y1, None, (0, 0, -1))
    wall_with_hole(bm, "x", -x, y0, y1, z0, z1, None, (1, 0, 0))
    wall_with_hole(bm, "x", x, y0, y1, z0, z1, None, (-1, 0, 0))
    wall_with_hole(bm, "y", y1, -x, x, z0, z1, (-w["x"], w["x"], w["z0"], min(w["z1"], z1 - 0.01)), (0, -1, 0))
    wall_with_hole(bm, "y", y0, -x, x, z0, z1, (-d["x"], d["x"], d["z0"], d["z1"]), (0, 1, 0))
    if tunnel_to is not None:                   # doorway lining from the cabin back to the hull skin
        ya, yb = tunnel_to, y0
        wall_with_hole(bm, "x", -d["x"], ya, yb, d["z0"], d["z1"], None, (1, 0, 0))
        wall_with_hole(bm, "x", d["x"], ya, yb, d["z0"], d["z1"], None, (-1, 0, 0))
        wall_with_hole(bm, "z", d["z1"], -d["x"], d["x"], ya, yb, None, (0, 0, -1))
        wall_with_hole(bm, "z", d["z0"], -d["x"], d["x"], ya, yb, None, (0, 0, 1))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    old = bpy.data.objects.get(name)
    if old:
        bpy.data.objects.remove(old)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    mat = bpy.data.materials.get("shell_interior") or bpy.data.materials.new("shell_interior")
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    collection.objects.link(ob)
    ob["a3_texture"] = DARK
    return ob


def main():
    bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE, "MSE_v4.blend"))
    n = cut_rear_doorway()
    box = fit_interior()
    res_coll = bpy.data.collections["LOD_Resolution_0"]
    cabin("interior_shell", box, res_coll, floor=False, tunnel_to=-3.17)
    cabin("view_shell", VIEW_SHELL, bpy.data.collections["LOD_View_Shell"], floor=True)
    for o in bpy.context.scene.objects:
        o.hide_viewport = False
    print(f"  doorway: removed {n} rear hull faces; interior shell "
          f"x +-{box['x']:.2f}, y {box['y0']:.2f}..{box['y1']:.2f}, z {box['z0']:.2f}..{box['z1']:.2f}")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "MSE_v5.blend"), compress=True)
    print("saved MSE_v5.blend")


main()
