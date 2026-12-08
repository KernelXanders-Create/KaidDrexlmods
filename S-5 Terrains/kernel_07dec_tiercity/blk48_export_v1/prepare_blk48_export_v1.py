"""prepare_blk48_export_v1.py: turn a BLK48 greybox v2 .blend into an export-ready one (plain bpy).

Run: python3 prepare_blk48_export_v1.py [variant]     (default H_sump_frame)
Writes BLK48_<variant>_export_v1.blend next to this script:
  - PREVIEW_ONLY (ground, path tubes) deleted
  - each LOD_* collection joined into ONE mesh object named like the collection
  - Geometry: vertex mass layer 'a3ob_mass' (what the A3OB add-on exports as mass), total MASS kg
  - Paths: each path edge rebuilt as a thin triangle (P3D stores faces, not bare edges),
    named points (in1.., pos1..) kept as vertex groups
The LOD types, named properties and colours are set by a3ob_setup_and_export_v1.py, which
runs inside Kernel's Blender with the A3OB add-on, and exports the P3D.
"""
import sys, os
import bpy, bmesh
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
VARIANT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else "H_sump_frame"
SRC = os.path.join(HERE, "..", "greybox_v2", "blends", f"BLK48_{VARIANT}_v2.blend")
OUT = os.path.join(HERE, f"BLK48_{VARIANT}_export_v1.blend")
MASS = 100000.0
LODS = ["LOD_Resolution_0", "LOD_Geometry", "LOD_FireGeometry", "LOD_ViewGeometry",
        "LOD_Roadway", "LOD_Paths", "LOD_ShadowVolume", "LOD_Memory"]

bpy.ops.wm.open_mainfile(filepath=SRC)

prev = bpy.data.collections.get("PREVIEW_ONLY")
if prev:
    for o in list(prev.all_objects):
        bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(prev)

def join(objs, name):
    """merge mesh objects into the first, keeping materials and vertex groups (plain bmesh)."""
    base = objs[0]
    if len(objs) > 1:
        bm = bmesh.new(); bm.from_mesh(base.data)
        mats = list(base.data.materials)
        for o in objs[1:]:
            ob = bmesh.new(); ob.from_mesh(o.data)
            remap = []
            for m in o.data.materials:
                if m not in mats:
                    mats.append(m)
                remap.append(mats.index(m))
            vmap = {}
            for v in ob.verts:
                vmap[v.index] = bm.verts.new(o.matrix_world @ v.co)
            bm.verts.ensure_lookup_table()
            for f in ob.faces:
                nf = bm.faces.new([vmap[v.index] for v in f.verts])
                nf.material_index = remap[f.material_index] if remap else 0
            ob.free()
            if o.vertex_groups:
                raise SystemExit(f"{o.name}: joining objects with vertex groups is not handled")
        bm.to_mesh(base.data); bm.free()
        base.data.materials.clear()
        for m in mats:
            base.data.materials.append(m)
        for o in objs[1:]:
            bpy.data.objects.remove(o, do_unlink=True)
    base.name = name
    base.data.name = name
    return base

report = []
for name in LODS:
    coll = bpy.data.collections[name]
    objs = [o for o in coll.all_objects if o.type == "MESH"]
    # put objects with vertex groups first so their indices stay valid
    objs.sort(key=lambda o: -len(o.vertex_groups))
    ob = join(objs, name)
    coll.hide_viewport = False; coll.hide_render = False
    ob.hide_set(False); ob.hide_viewport = False
    report.append(f"{name}: {len(objs)} object(s) -> 1, {len(ob.data.vertices)} verts, {len(ob.data.polygons)} faces, {len(ob.vertex_groups)} named selections")

# Geometry mass
geo = bpy.data.objects["LOD_Geometry"]
n = len(geo.data.vertices)
attr = geo.data.attributes.get("a3ob_mass") or geo.data.attributes.new("a3ob_mass", "FLOAT", "POINT")
attr.data.foreach_set("value", [MASS / n] * n)

# Paths: each edge -> thin triangle (a, b, offset midpoint); named points stay the same vertices
paths = bpy.data.objects["LOD_Paths"]
me = paths.data
bm = bmesh.new(); bm.from_mesh(me)
bm.verts.ensure_lookup_table()
edges = [(e.verts[0], e.verts[1]) for e in bm.edges]
for e in list(bm.edges):
    bm.edges.remove(e)
for a, b in edges:
    d = b.co - a.co
    side = d.cross(Vector((0, 0, 1)))
    side = side.normalized() * 0.1 if side.length > 1e-6 else Vector((0.1, 0, 0))
    m = bm.verts.new((a.co + b.co) / 2 + side)
    bm.faces.new([a, b, m])
bm.to_mesh(me); bm.free()
report.append(f"LOD_Paths: {len(edges)} edges rebuilt as triangles, {len(me.polygons)} faces")

bpy.ops.wm.save_as_mainfile(filepath=OUT)
print("\n".join(report))
print("saved", OUT)
