"""make_entrance_test_v1.py: AI entrance experiment for block H (hand-written).
Copies BLK48_H_sump_frame_export_v5.blend to BLK48_H_sump_frame_export_v6.blend and adds three
extra entrances to its Paths LOD, all fed from one new ground node A west of the core door in2:
  in4 just outside the north deck edge (y 26), in5 further out (y 34), in6 beyond the square
  outline (y 47). Each link is a thin triangle like the rest of the path network.
Run: blender --background BLK48_H_sump_frame_export_v5.blend --python make_entrance_test_v1.py
(or python3 with the bpy module)."""
import bpy, bmesh
from mathutils import Vector
SRC, DST = "BLK48_H_sump_frame_export_v5.blend", "BLK48_H_sump_frame_export_v6.blend"
if not bpy.data.filepath.endswith(SRC):
    bpy.ops.wm.open_mainfile(filepath=SRC)
P = bpy.data.objects["LOD_Paths"]
bm = bmesh.new(); bm.from_mesh(P.data)
bm.verts.ensure_lookup_table()
dl = bm.verts.layers.deform.verify()
gidx = {g.name: g.index for g in P.vertex_groups}
in2 = [v for v in bm.verts if gidx["in2"] in v[dl]][0]
def vert(co, group=None):
    v = bm.verts.new(Vector(co))
    if group:
        if group not in gidx: gidx[group] = P.vertex_groups.new(name=group).index
        v[dl][gidx[group]] = 1.0
    return v
def link(a, b):
    d = (b.co - a.co); n = Vector((-d.y, d.x, 0)).normalized() * 0.1
    m = vert((a.co + b.co) / 2 + n)
    bm.faces.new((a, b, m))
A = vert((9.0, 13.8, 0.0))
link(in2, A)
for name, co in (("in4", (9.0, 26.0, 0.0)), ("in5", (5.0, 34.0, 0.0)), ("in6", (1.0, 47.0, 0.0))):
    link(A, vert(co, name))
bm.to_mesh(P.data); bm.free(); P.data.update()
bpy.context.scene["kernel_p3d"] = "blk48_h"
bpy.ops.wm.save_as_mainfile(filepath=bpy.path.abspath("//") + DST if bpy.data.filepath else DST)
print("wrote", DST, "paths verts", len(P.data.vertices), "groups", [g.name for g in P.vertex_groups if g.name.startswith("in")])
