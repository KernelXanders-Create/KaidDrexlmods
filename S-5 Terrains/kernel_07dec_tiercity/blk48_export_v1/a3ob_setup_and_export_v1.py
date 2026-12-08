"""a3ob_setup_and_export_v1.py: run INSIDE Blender (4.2 or later) with the Arma 3 Object Builder
(A3OB) add-on enabled, with BLK48_H_sump_frame_export_v1.blend open.

  Scripting tab > Open > this file > Run Script (or Alt+P).

It sets every LOD's A3OB type, the building's named properties and the grey colours, then exports
kernel_streets/data/blk48_h.p3d next to the .blend. Read the result in the console window
(Window > Toggle System Console) or the info bar. Safe to run again: it overwrites the P3D.
"""
import os
import bpy

OUT = os.path.join(os.path.dirname(bpy.data.filepath), "kernel_streets", "data", "blk48_h.p3d")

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
        raise SystemExit(f"{name} is missing: is BLK48_H_sump_frame_export_v1.blend the open file?")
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

os.makedirs(os.path.dirname(OUT), exist_ok=True)
result = bpy.ops.a3ob.export_p3d(
    filepath=OUT,
    validate_meshes=True,
    generate_components=True,
    force_lowercase=True,
    relative_paths=True,
    apply_transforms=True,
    apply_modifiers=True,
)
print("A3OB export:", result, "->", OUT, "exists:", os.path.exists(OUT))
