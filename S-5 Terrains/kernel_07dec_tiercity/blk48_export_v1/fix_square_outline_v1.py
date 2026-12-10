"""fix_square_outline_v1.py: gives every BLK48 object a square outline centred on its origin.

Run with plain Blender (no add-on needed):  blender --background --python fix_square_outline_v1.py
Reads every BLK48_*_export_v4.blend in this folder and writes the matching _export_v5.blend
(the same 46 files: blocks, ramps, stubs).

Why (10 Dec, placement scan v2): the split-off H ramp (36 x 18 m) kept all its collision at
headings 0 and 180 but lost both ends (12-18 m out along its length) at 90 and 270. Every result
so far fits one rule: Arma files an object under the map squares covered by its outline as if it
were NOT turned, so whatever a turn swings outside that outline has no collision. A square outline
centred on the origin, at least as big as the object's reach in any direction, covers it at every
heading.

How: R = the object's farthest reach from its origin on the flat (any LOD), plus 2 m, rounded up.
Four tiny triangles (1 cm) go at (+-R, +-R), 5 cm below ground, in the visual LOD (Resolution 0),
and four points at the same corners in the Memory LOD (created if the object has none). Nothing
visible or solid changes: no collision, walkable surface or shadow is touched.
"""
import bpy, bmesh, glob, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
LODS = ["LOD_Resolution_0", "LOD_ShadowVolume", "LOD_Geometry", "LOD_FireGeometry", "LOD_ViewGeometry",
        "LOD_Roadway", "LOD_Paths", "LOD_Memory"]
Z = -0.05
TRI = 0.01

def fix(path_in, path_out):
    bpy.ops.wm.open_mainfile(filepath=path_in)
    reach = 0.0
    for n in LODS:
        ob = bpy.data.objects.get(n)
        if ob:
            reach = max([reach] + [math.hypot(v.co.x, v.co.y) for v in ob.data.vertices])
    R = math.ceil(reach + 2.0)
    corners = [(sx * R, sy * R) for sx in (-1, 1) for sy in (-1, 1)]
    vis = bpy.data.objects["LOD_Resolution_0"]
    bm = bmesh.new(); bm.from_mesh(vis.data)
    for x, y in corners:
        a = bm.verts.new((x, y, Z)); b = bm.verts.new((x + TRI, y, Z)); c = bm.verts.new((x, y + TRI, Z))
        f = bm.faces.new((a, b, c)); f.material_index = 0
    bm.to_mesh(vis.data); bm.free()
    mem = bpy.data.objects.get("LOD_Memory")
    if mem is None:
        me = bpy.data.meshes.new("LOD_Memory")
        mem = bpy.data.objects.new("LOD_Memory", me)
        bpy.context.scene.collection.objects.link(mem)
    bm = bmesh.new(); bm.from_mesh(mem.data)
    for x, y in corners:
        bm.verts.new((x, y, Z))
    bm.to_mesh(mem.data); bm.free()
    bpy.ops.wm.save_as_mainfile(filepath=path_out, copy=False)
    return reach, R

for p in sorted(glob.glob(os.path.join(HERE, "BLK48_*_export_v4.blend"))):
    out = p.replace("_export_v4.blend", "_export_v5.blend")
    reach, R = fix(p, out)
    print("%s: reach %.1f m, square outline +-%d m" % (os.path.basename(out), reach, R))
