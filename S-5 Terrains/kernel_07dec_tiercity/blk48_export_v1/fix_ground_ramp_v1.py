"""fix_ground_ramp_v1.py: rebuilds the foot of the main ground ramp in the BLK48 export blends.

Run with plain Blender (no add-on needed):  blender --background --python fix_ground_ramp_v1.py
Reads every BLK48_<L>_*_export_v1.blend in this folder and writes BLK48_<L>_*_export_v2.blend.
Blocks without the main ramp are copied unchanged, so every block has a v2.

Why: in the binarized pack players walked straight through the lowest flight of the main ramp,
the only walkable surface entered from the ground. Its foot met the ground at exactly z 0 and its
collision slab dipped 0.5 m below ground. v2 makes the entry unambiguous:
  - Roadway: the flight now starts at +0.15 m, with a 1 m flat toe step at +0.15 in front of it.
  - Geometry: the old slab (x 0..24, z -0.5..8) is replaced by three convex parts, none below ground:
      toe box   x 24..25, z 0..0.15
      foot      x 18..24, solid to the ground (head room under it is under 2 m anyway)
      slab      x 0..18, 0.5 m thick, as before
  Fire and View Geometry are re-copied from Geometry, as the export script expects.
"""
import bpy, bmesh, glob, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
Z0, X_FOOT, X_TOE = 0.15, 18.0, 25.0
def ztop(x):  # top of the lowest flight: +0.15 at x 24 up to +8 at x 0
    return Z0 + (24.0 - x) * (8.0 - Z0) / 24.0

def box_verts(xa, xb, y0, y1, za_bot, za_top, zb_bot, zb_top):
    """Prism along x: at x=xa the section runs za_bot..za_top, at x=xb zb_bot..zb_top."""
    return [(xa, y0, za_bot), (xb, y0, zb_bot), (xb, y1, zb_bot), (xa, y1, za_bot),
            (xa, y0, za_top), (xb, y0, zb_top), (xb, y1, zb_top), (xa, y1, za_top)]
FACES = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]

def fix(path_in, path_out):
    bpy.ops.wm.open_mainfile(filepath=path_in)
    geo = bpy.data.objects["LOD_Geometry"]; rw = bpy.data.objects["LOD_Roadway"]
    me = geo.data
    names = {g.index: g.name for g in geo.vertex_groups}
    comps = {}
    for v in me.vertices:
        for g in v.groups: comps.setdefault(g.group, []).append(v)
    target = None
    for gi, vs in comps.items():
        xs = [v.co.x for v in vs]; ys = [v.co.y for v in vs]; zs = [v.co.z for v in vs]
        if (abs(min(xs)) < .01 and abs(max(xs) - 24) < .01 and abs(min(ys) + 36) < .01
                and abs(max(ys) + 30) < .01 and abs(min(zs) + .5) < .01 and abs(max(zs) - 8) < .01):
            target = gi
    if target is None:
        bpy.ops.wm.save_as_mainfile(filepath=path_out, copy=False)
        return "no main ramp, copied unchanged"
    # ---- geometry ----
    mass_attr = me.attributes["a3ob_mass"]
    old_mass = sum(mass_attr.data[v.index].value for v in comps[target])
    gname = names[target]
    nums = [int(m.group(1)) for n in names.values() for m in [re.match(r"Component(\d+)$", n)] if m]
    bm = bmesh.new(); bm.from_mesh(me)
    deform = bm.verts.layers.deform.verify()
    mass = bm.verts.layers.float.get("a3ob_mass")
    bm.verts.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.verts[v.index] for v in comps[target]], context="VERTS")
    y0, y1 = -36.0, -30.0
    parts = [(gname, box_verts(X_FOOT, 0.0, y0, y1, ztop(X_FOOT) - .5, ztop(X_FOOT), 7.5, 8.0))]
    gn1 = geo.vertex_groups.new(name="Component%02d" % (max(nums) + 1)).name
    gn2 = geo.vertex_groups.new(name="Component%02d" % (max(nums) + 2)).name
    parts.append((gn1, box_verts(24.0, X_FOOT, y0, y1, 0.0, Z0, 0.0, ztop(X_FOOT))))
    parts.append((gn2, box_verts(X_TOE, 24.0, y0, y1, 0.0, Z0, 0.0, Z0)))
    each = old_mass / (8 * len(parts))
    for name, vs in parts:
        gi = geo.vertex_groups[name].index
        nv = [bm.verts.new(c) for c in vs]
        for v in nv:
            v[deform][gi] = 1.0; v[mass] = each
        for f in FACES:
            bm.faces.new([nv[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    # ---- roadway ----
    rme = rw.data
    bm = bmesh.new(); bm.from_mesh(rme)
    moved = 0
    for f in bm.faces:
        vs = f.verts
        if (all(-36.01 < v.co.y < -29.99 for v in vs) and min(v.co.x for v in vs) > -.01
                and max(v.co.x for v in vs) < 24.01 and min(v.co.z for v in vs) < .01 and max(v.co.z for v in vs) > 7.99):
            for v in vs:
                if abs(v.co.x - 24) < .01 and abs(v.co.z) < .01:
                    v.co.z = Z0; moved += 1
    a = [bm.verts.new(c) for c in ((24, y0, Z0), (X_TOE, y0, Z0), (X_TOE, y1, Z0), (24, y1, Z0))]
    f = bm.faces.new(a)
    f.normal_update()
    if f.normal.z < 0: f.normal_flip()
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.001)
    bm.to_mesh(rme); bm.free()
    # ---- Fire and View Geometry must stay exact copies of Geometry (the export script checks) ----
    for name in ("LOD_FireGeometry", "LOD_ViewGeometry"):
        ob = bpy.data.objects[name]
        old_me = ob.data
        ob.vertex_groups.clear()
        new_me = me.copy(); new_me.name = old_me.name + "_v2"
        if "a3ob_mass" in new_me.attributes:
            new_me.attributes.remove(new_me.attributes["a3ob_mass"])
        ob.data = new_me  # the mesh carries Geometry's vertex groups with it
        if old_me.users == 0:
            bpy.data.meshes.remove(old_me)
    bpy.ops.wm.save_as_mainfile(filepath=path_out, copy=False)
    return "ramp foot rebuilt (%s split into 3 parts, %d roadway verts raised, toe step added)" % (gname, moved)

for p in sorted(glob.glob(os.path.join(HERE, "BLK48_*_export_v1.blend"))):
    out = p.replace("_export_v1.blend", "_export_v2.blend")
    print(os.path.basename(out) + ": " + fix(p, out))
