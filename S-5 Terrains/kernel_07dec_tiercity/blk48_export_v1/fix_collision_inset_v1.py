"""fix_collision_inset_v1.py: shrinks every collision part 1 cm on each side, so no two touch.

Run with plain Blender (no add-on needed):  blender --background --python fix_collision_inset_v1.py
Reads every BLK48_<L>_*_export_v2.blend in this folder and writes BLK48_<L>_*_export_v3.blend.

Why: on the binarized pack, Arma was missing 49 of H's 129 collision parts (the lower ramp flight,
the middle landing, rails, columns and core walls) although all of them are in the exported model,
each closed, convex and separate. The likeliest cause is that binarizing welds corners that sit at
exactly the same spot, merges the touching parts into one shape, and drops it when that shape isn't
convex. Shrinking each part by 1 cm per side about its own centre leaves 2 cm gaps, so nothing
touches. Parts that overlapped at a corner (rails) are shrunk again until no corner is shared.
Scaling a convex part along each axis keeps it convex and its faces flat.
Only Geometry changes (Fire and View Geometry are re-copied from it). Roadway, which players walk
on, the visual model, AI paths and mass are unchanged.
"""
import bpy, glob, os

HERE = os.path.dirname(os.path.abspath(__file__))
INSET = 0.01

def fix(path_in, path_out):
    bpy.ops.wm.open_mainfile(filepath=path_in)
    geo = bpy.data.objects["LOD_Geometry"]; me = geo.data
    comps = {}
    for v in me.vertices:
        for g in v.groups:
            comps.setdefault(g.group, []).append(v)
    def shrink(vs):
        lo = [min(v.co[i] for v in vs) for i in range(3)]
        hi = [max(v.co[i] for v in vs) for i in range(3)]
        for i in range(3):
            ext = hi[i] - lo[i]
            if ext <= 4 * INSET:
                continue
            c = (lo[i] + hi[i]) / 2; s = (ext - 2 * INSET) / ext
            for v in vs:
                v.co[i] = c + (v.co[i] - c) * s
    for vs in comps.values():
        shrink(vs)
    # parts that overlapped (rails crossing at a corner) can still share a corner after one
    # shrink: shrink the later part again until no corner is shared
    extra = 0
    for _ in range(10):
        seen = {}; again = set()
        for gi, vs in comps.items():
            for v in vs:
                k = tuple(round(x, 4) for x in v.co)
                if k in seen and seen[k] != gi:
                    again.add(max(gi, seen[k]))
                seen.setdefault(k, gi)
        if not again:
            break
        for gi in again:
            shrink(comps[gi]); extra += 1
    me.update()
    for name in ("LOD_FireGeometry", "LOD_ViewGeometry"):
        ob = bpy.data.objects[name]
        old_me = ob.data
        ob.vertex_groups.clear()
        new_me = me.copy(); new_me.name = old_me.name.split("_v")[0] + "_v3"
        if "a3ob_mass" in new_me.attributes:
            new_me.attributes.remove(new_me.attributes["a3ob_mass"])
        ob.data = new_me  # the mesh carries Geometry's vertex groups with it
        if old_me.users == 0:
            bpy.data.meshes.remove(old_me)
    bpy.ops.wm.save_as_mainfile(filepath=path_out, copy=False)
    return "%d collision parts shrunk %.0f cm per side, %d shrunk again (overlapping corners)" % (len(comps), INSET * 100, extra)

for p in sorted(glob.glob(os.path.join(HERE, "BLK48_*_export_v2.blend"))):
    out = p.replace("_export_v2.blend", "_export_v3.blend")
    print(os.path.basename(out) + ": " + fix(p, out))
