"""fix_entrance_height_v1.py: lift ground-level AI path points above the terrain (hand-written).
The Paths LOD entrance points (inN) must be above the terrain surface or the game does not see
them (BI wiki, LOD page). All BLK48 entrances and ground path points sat at exactly z 0.
For each block BLK48_<L>_*_export_v5.blend (not ramps or stubs) this raises every Paths vertex
with z below 0.05 to z 0.3 and saves it as ..._export_v7.blend. Nothing else changes.
Run with python3 (bpy module) or: blender --background --python fix_entrance_height_v1.py"""
import bpy, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for src in sorted(glob.glob("BLK48_?_*_export_v5.blend")):
    if "_ramp_" in src or "_stub_" in src:
        continue
    bpy.ops.wm.open_mainfile(filepath=os.path.abspath(src))
    P = bpy.data.objects["LOD_Paths"]
    n = 0
    for v in P.data.vertices:
        if v.co.z < 0.05:
            v.co.z = 0.3; n += 1
    P.data.update()
    dst = src.replace("_export_v5.blend", "_export_v7.blend")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(dst))
    print(dst, ": raised", n, "ground path points to +0.3 m")
