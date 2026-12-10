"""split_outer_parts_v1.py: splits each BLK48 block into the block itself and its outer parts.

Run with plain Blender (no add-on needed):  blender --background --python split_outer_parts_v1.py
Reads every BLK48_<L>_*_export_v3.blend in this folder and writes, all as _export_v4.blend:
  BLK48_<L>_<name>_export_v4.blend       the block, everything inside its 48 m footprint
  BLK48_<L>_ramp_export_v4.blend         the main ground ramp (A, B, E, G, H, J)
  BLK48_<L>_stub_t<n>_<side>_export_v4.blend   each bridge stub (tier n, side n/e/s/w)
Each file stores the P3D it exports to (scene property kernel_p3d), read by
a3ob_setup_and_export_v4.py. Placement offsets go to blk48_parts_v1.json.

Why (10 Dec placement scan): Arma loses collision more than about 34 m from an object's centre,
depending on where the object stands on the map. The main ramp reaches 41 m from the block
centre and the stubs 42 m. As separate objects, each centred on itself, the ramp reaches 20 m and
a stub 4 m. The block itself reaches 34 m at its corners, which held in every test.

What goes where: a collision part entirely outside the footprint (|x| or |y| >= 24 m) belongs to
an outer part; touching outer parts form one object. Visual and Shadow pieces (each a separate
mesh island) and Roadway panels (one by one) follow by position. AI paths and memory points stay with the block. Each outer part's origin sits at ground
level under its own middle, so it is placed at block position + that offset, same heading.
"""
import bpy, bmesh, glob, json, math, os
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
F, E = 24.0, 0.05
SPLIT_LODS = ["LOD_Resolution_0", "LOD_ShadowVolume", "LOD_Geometry", "LOD_FireGeometry",
              "LOD_ViewGeometry", "LOD_Roadway"]
MAIN_ONLY = ["LOD_Paths", "LOD_Memory"]

def outside(lo, hi):
    return hi[0] <= -F + E or lo[0] >= F - E or hi[1] <= -F + E or lo[1] >= F - E

def box(points):
    return ([min(p[i] for p in points) for i in range(3)], [max(p[i] for p in points) for i in range(3)])

def touch(a, b, gap):
    return all(a[0][k] <= b[1][k] + gap and b[0][k] <= a[1][k] + gap for k in range(3))

def islands(me):
    """Groups of face indices joined by shared vertices."""
    par = list(range(len(me.vertices)))
    def f(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    for p in me.polygons:
        vs = list(p.vertices)
        for v in vs[1:]:
            par[f(v)] = f(vs[0])
    groups = {}
    for p in me.polygons:
        groups.setdefault(f(p.vertices[0]), []).append(p.index)
    return list(groups.values())

def clusters_of(path):
    """Outer clusters from the Geometry components: list of dicts with name, box, components."""
    bpy.ops.wm.open_mainfile(filepath=path)
    geo = bpy.data.objects["LOD_Geometry"]; me = geo.data
    gn = {g.index: g.name for g in geo.vertex_groups}
    comps = {}
    for v in me.vertices:
        comps.setdefault(gn[v.groups[0].group], []).append(v.co.copy())
    bb = {n: box(vs) for n, vs in comps.items()}
    out = [n for n, b in bb.items() if outside(*b)]
    par = {n: n for n in out}
    def fnd(a):
        while par[a] != a: a = par[a]
        return a
    for i, a in enumerate(out):
        for b in out[i + 1:]:
            if touch(bb[a], bb[b], 0.3):
                par[fnd(a)] = fnd(b)
    groups = {}
    for n in out:
        groups.setdefault(fnd(n), []).append(n)
    result = []
    for ns in groups.values():
        lo = [min(bb[n][0][k] for n in ns) for k in range(3)]
        hi = [max(bb[n][1][k] for n in ns) for k in range(3)]
        cx, cy = round((lo[0] + hi[0]) / 2, 3), round((lo[1] + hi[1]) / 2, 3)
        if hi[2] - lo[2] > 8 and lo[2] < 1:
            role = "ramp"
        else:
            tier = int(round((lo[2] + hi[2]) / 2 / 16.0))
            side = ("e" if cx > 0 else "w") if abs(cx) > abs(cy) else ("n" if cy > 0 else "s")
            role = "stub_t%d_%s" % (tier, side)
        result.append({"role": role, "box": (lo, hi), "comps": set(ns), "offset": [cx, cy, 0.0]})
    return result

def owner(lo, hi, clusters):
    """Which cluster a piece (by its box) belongs to, or None for the block."""
    if not outside(lo, hi):
        return None
    for c in clusters:
        if touch((lo, hi), c["box"], 0.3):
            return c["role"]
    raise RuntimeError("outer piece at %s..%s matches no outer part" % (lo, hi))

def assign(clusters):
    """For the open file: per LOD, which faces go to which owner (None = block)."""
    plan = {}
    for name in SPLIT_LODS:
        ob = bpy.data.objects.get(name)
        if ob is None:
            continue
        me = ob.data; own = {}
        if name in ("LOD_Geometry", "LOD_FireGeometry", "LOD_ViewGeometry"):
            gn = {g.index: g.name for g in ob.vertex_groups}
            role_of = {n: c["role"] for c in clusters for n in c["comps"]}
            for p in me.polygons:
                own[p.index] = role_of.get(gn[me.vertices[p.vertices[0]].groups[0].group])
        elif name == "LOD_Roadway":
            # walkable panels share corners with the deck's, so go panel by panel
            for p in me.polygons:
                own[p.index] = owner(*box([me.vertices[v].co for v in p.vertices]), clusters)
        else:
            for faces in islands(me):
                pts = [me.vertices[v].co for fi in faces for v in me.polygons[fi].vertices]
                r = owner(*box(pts), clusters)
                for fi in faces:
                    own[fi] = r
        plan[name] = own
    return plan

def keep_only(ob, faces_to_keep, shift):
    me = ob.data
    bm = bmesh.new(); bm.from_mesh(me)
    bm.faces.ensure_lookup_table()
    drop = [f for f in bm.faces if f.index not in faces_to_keep]
    bmesh.ops.delete(bm, geom=drop, context="FACES")
    loose = [v for v in bm.verts if not v.link_faces]
    bmesh.ops.delete(bm, geom=loose, context="VERTS")
    for v in bm.verts:
        v.co -= shift
    bm.to_mesh(me); bm.free()
    return len(me.polygons)

def write(path_in, path_out, role, clusters, p3d, offset):
    bpy.ops.wm.open_mainfile(filepath=path_in)
    plan = assign(clusters)
    shift = Vector(offset)
    counts = {}
    for name, own in plan.items():
        ob = bpy.data.objects[name]
        n = keep_only(ob, {fi for fi, r in own.items() if r == role}, shift)
        counts[name] = n
        if n == 0:
            bpy.data.objects.remove(ob)
    if role is not None:
        for name in MAIN_ONLY:
            ob = bpy.data.objects.get(name)
            if ob:
                bpy.data.objects.remove(ob)
    bpy.context.scene["kernel_p3d"] = p3d
    bpy.ops.wm.save_as_mainfile(filepath=path_out, copy=False)
    return counts

index = {}
for src in sorted(glob.glob(os.path.join(HERE, "BLK48_*_export_v3.blend"))):
    base = os.path.basename(src)
    letter = base.split("_")[1]
    clusters = clusters_of(src)
    main_out = src.replace("_export_v3.blend", "_export_v4.blend")
    c = write(src, main_out, None, clusters, "blk48_%s" % letter.lower(), [0, 0, 0])
    print("%s: block (%d collision faces)" % (os.path.basename(main_out), c["LOD_Geometry"]))
    parts = []
    for cl in sorted(clusters, key=lambda c: c["role"]):
        out = os.path.join(HERE, "BLK48_%s_%s_export_v4.blend" % (letter, cl["role"]))
        p3d = "blk48_%s_%s" % (letter.lower(), cl["role"])
        c = write(src, out, cl["role"], clusters, p3d, cl["offset"])
        print("%s: %s at offset %s, %d collision parts, LODs %s" % (os.path.basename(out), cl["role"], cl["offset"],
              len(cl["comps"]), {k.replace("LOD_", ""): v for k, v in c.items()}))
        parts.append({"p3d": p3d, "role": cl["role"], "offset": cl["offset"]})
    index[letter] = parts
with open(os.path.join(HERE, "blk48_parts_v1.json"), "w") as fh:
    json.dump(index, fh, indent=1)
print("wrote blk48_parts_v1.json")
