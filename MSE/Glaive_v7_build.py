"""
Glaive v7: the MSE, renamed. The vehicle's working name is now the TX-145 Glaive, and from test
build v7 the Arma addon uses "Glaive" in its class, folder, file and path names
(FST_Vehicles_Land_APC_Glaive). The geometry, rig and textures are MSE v6's, unchanged. The only
change is the texture path each baked object carries for the P3D exporter ("a3_texture"):

    ...\\fst_vehicles_land_apc_mse\\data\\mse_hull_co.paa  ->  ...\\fst_vehicles_land_apc_glaive\\data\\glaive_hull_co.paa

    blender --background --python Glaive_v7_build.py

Reads MSE_v6.blend next to this script and writes Glaive_v7.blend; export that one.
"""

import os

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
OLD, NEW = "fst_vehicles_land_apc_mse\\data\\mse_", "fst_vehicles_land_apc_glaive\\data\\glaive_"


def main():
    bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE, "MSE_v6.blend"))
    changed = 0
    for ob in bpy.data.objects:
        path = ob.get("a3_texture")
        if isinstance(path, str) and OLD in path.lower():
            i = path.lower().index(OLD)
            ob["a3_texture"] = path[:i] + NEW + path[i + len(OLD):]
            changed += 1
    left = [ob.name for ob in bpy.data.objects
            if any(isinstance(v, str) and "mse" in v.lower() for v in (ob.get(k) for k in ob.keys()))]
    if left:
        raise SystemExit(f"objects still carrying an MSE path: {left[:10]}")
    print(f"  renamed the texture path on {changed} objects")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "Glaive_v7.blend"), compress=True)
    print("saved Glaive_v7.blend")


main()
