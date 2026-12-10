"""a3ob_setup_and_export_v4.py (replaces v3: also exports the split-off ramps and bridge stubs)

Run INSIDE Blender 4.5 LTS with the Arma 3 Object Builder (A3OB) add-on enabled, with one of the
BLK48_..._export_v4.blend files open (a block, a ramp or a stub):
  Scripting tab > Open > this file > Run Script
or for all of them at once, double-click export_all_blk48_v4.bat (Blender in the background).
Each v4 file names its own P3D (scene property kernel_p3d, set by split_outer_parts_v1.py), e.g.
blk48_h.p3d for the block and blk48_h_ramp.p3d for its ramp. Ramps and stubs have no AI paths or
memory points (those stay with the block), so those LODs are skipped when missing.

It sets every LOD's A3OB type, the building's named properties and the grey colours, copies the
Geometry LOD's components to Fire and View Geometry, then exports
kernel_streets/data/<kernel_p3d>.p3d next to the .blend.
Safe to run again: it overwrites the P3D.
"""
import os
import bpy

BLEND = bpy.data.filepath
_parts = os.path.basename(BLEND).split("_")
if len(_parts) < 3 or _parts[0] != "BLK48" or len(_parts[1]) != 1:
    raise SystemExit(f"Open one of the BLK48_..._export_v4.blend files first (got {BLEND!r})")
LETTER = _parts[1].lower()
NAME = bpy.context.scene.get("kernel_p3d") or f"blk48_{LETTER}"
OUT = os.path.join(os.path.dirname(BLEND), "kernel_streets", "data", f"{NAME}.p3d")

# A3OB LOD type numbers (Arma3ObjectBuilder utilities/data.py, class LOD)
LODS = {
    "LOD_Resolution_0": (0, 0),     # Resolution 0
    "LOD_ShadowVolume": (4, 0),     # Shadow Volume 0
    "LOD_Geometry":     (6, 0),
    "LOD_Memory":       (9, 0),
    "LOD_Roadway":      (11, 0),
    "LOD_Paths":        (12, 0),
    "LOD_ViewGeometry": (14, 0),
    "LOD_FireGeometry": (15, 0),
}
# named properties on the Geometry LOD: a static, indestructible building whose origin stays
# where we put it (block centre, ground level)
NAMED = [("class", "house"), ("map", "building"), ("damage", "no"), ("autocenter", "0")]

if not hasattr(bpy.types.Object, "a3ob_properties_object"):
    raise SystemExit("The Arma 3 Object Builder add-on isn't enabled: Edit > Preferences > Add-ons (or Get Extensions)")

for name, (lod, res) in LODS.items():
    ob = bpy.data.objects.get(name)
    if ob is None:
        if name in ("LOD_Geometry", "LOD_FireGeometry", "LOD_ViewGeometry", "LOD_Resolution_0"):
            raise SystemExit(f"{name} is missing: is this an export-ready BLK48 .blend?")
        continue  # ramps and stubs have no Paths or Memory, some no Shadow or Roadway
    p = ob.a3ob_properties_object
    p.is_a3_lod = True
    p.lod = str(lod)
    p.resolution = res
    p.properties.clear()
    if name == "LOD_Geometry":
        for k, v in NAMED:
            item = p.properties.add()
            item.name = k
            item.value = v
    ob.hide_set(False)

# every material becomes a procedural colour texture, #(argb,8,8,3)color(r,g,b,a,CO)
for m in bpy.data.materials:
    mp = m.a3ob_properties_material
    mp.texture_type = 'COLOR'
    mp.color_type = 'CO'
    mp.color_value = tuple(m.diffuse_color)
    mp.material_path = ""

# only the LOD objects get exported
for ob in bpy.context.scene.objects:
    if ob.name not in LODS:
        ob.hide_set(True)

# Fire and View Geometry are exact copies of Geometry (same vertices, same order): give them its
# Component## selections, so the add-on doesn't have to work them out itself (that step switches
# to Edit Mode, which is what failed in v1)
geo = bpy.data.objects["LOD_Geometry"]
comps = [g for g in geo.vertex_groups if g.name.lower().startswith("component")]
members = {g.index: [] for g in comps}
for v in geo.data.vertices:
    for ge in v.groups:
        if ge.group in members:
            members[ge.group].append(v.index)
for name in ("LOD_FireGeometry", "LOD_ViewGeometry"):
    ob = bpy.data.objects[name]
    if len(ob.data.vertices) != len(geo.data.vertices):
        raise SystemExit(f"{name} doesn't match LOD_Geometry's vertices; can't copy its components")
    for g in [g for g in ob.vertex_groups if g.name.lower().startswith("component")]:
        ob.vertex_groups.remove(g)
    for g in comps:
        ob.vertex_groups.new(name=g.name).add(members[g.index], 1.0, "REPLACE")
print(f"copied {len(comps)} components from LOD_Geometry to Fire and View Geometry")

# the add-on may still switch modes: give it an active, selected object in Object Mode
if getattr(bpy.context, "object", None) and bpy.context.object.mode != "OBJECT":
    bpy.ops.object.mode_set(mode="OBJECT")
for ob in bpy.context.scene.objects:
    ob.select_set(False)
geo.select_set(True)
bpy.context.view_layer.objects.active = geo

os.makedirs(os.path.dirname(OUT), exist_ok=True)
result = bpy.ops.a3ob.export_p3d(
    filepath=OUT,
    validate_meshes=True,
    generate_components=False,
    force_lowercase=True,
    relative_paths=True,
    apply_transforms=True,
    apply_modifiers=True,
)
print(f"A3OB export {NAME}:", result, "->", OUT, "exists:", os.path.exists(OUT))
