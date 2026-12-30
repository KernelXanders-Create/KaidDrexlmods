"""
Cross-check the Glaive (MSE) Arma configs against the model.

Parses config.cpp and model.cfg (with the armaclass parser) and checks that every selection,
memory point, Fire Geometry component and hit point they name exists in the right LOD of the
.blend, that model.cfg bones obey Arma's one-bone-per-vertex rule, that every sound file
config.cpp plays is in the addon's Sounds folder, and that every Glaive sound set and sound shader
the weapons use is defined. Run it after changing
either side:

    pip install armaclass
    blender --background Glaive_v7.blend --python Arma/check_mse_rig.py -- Arma/FST_Vehicles_Land_APC_Glaive

Exits non-zero and lists the problems if anything is missing.
"""

import os
import re
import sys

import armaclass
import bpy

ADDON = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "Arma/FST_Vehicles_Land_APC_Glaive"


def strip_comments(text):
    """Drop // and /* */ comments outside double-quoted strings (armaclass wants preprocessed text)."""
    out, i, n, quoted = [], 0, len(text), False
    while i < n:
        c = text[i]
        if quoted:
            out.append(c)
            if c == '"':
                if i + 1 < n and text[i + 1] == '"':   # "" is an escaped quote
                    out.append('"')
                    i += 1
                else:
                    quoted = False
        elif c == '"':
            quoted = True
            out.append(c)
        elif text.startswith("//", i):
            i = text.find("\n", i)
            i = n if i < 0 else i
            continue
        elif text.startswith("/*", i):
            i = text.find("*/", i)
            i = n if i < 0 else i + 2
            continue
        else:
            out.append(c)
        i += 1
    return "".join(out)


def parse(path):
    text = open(path, encoding="utf-8").read()
    text = re.sub(r"^\s*#.*$", "", text, flags=re.M)        # preprocessor lines
    text = strip_comments(text)
    # external declarations ("class X;") are not understood by armaclass; make them empty classes
    text = re.sub(r"\bclass\s+(\w+)\s*;", r"class \1 {};", text)
    return armaclass.parse(text)


def walk(node, path=()):
    """Yield (path, key, value) for every entry in a parsed config tree."""
    for k, v in node.items():
        if isinstance(v, dict):
            yield from walk(v, path + (k,))
        else:
            yield path, k, v


def groups(collection):
    names = set()
    for o in bpy.data.collections[collection].all_objects:
        if o.type == 'MESH':
            names.update(g.name for g in o.vertex_groups)
    return names


visual = groups("LOD_Resolution_0")
memory = groups("LOD_Memory")
fire = groups("LOD_FireGeometry")
hitlod = groups("LOD_HitPoints")
problems = []


def need(name, have, where, what):
    if name and name != "-" and name not in have:
        problems.append(f"{where}: {what} '{name}' not found")


# ---- model.cfg
mcfg = parse(os.path.join(ADDON, "model.cfg"))
skel = next(iter(mcfg["CfgSkeletons"].values()))
bones = skel["SkeletonBones"][0::2]
parents = dict(zip(skel["SkeletonBones"][0::2], skel["SkeletonBones"][1::2]))
for b in bones:
    need(b, visual, "model.cfg skeleton", "bone selection")
model = [v for k, v in mcfg["CfgModels"].items() if k != "Default"][0]
for sec in model["sections"]:
    need(sec, visual, "model.cfg sections", "section")
for name, anim in model["Animations"].items():
    sel = anim.get("selection")
    if sel and sel not in bones:
        problems.append(f"model.cfg {name}: selection '{sel}' is not a skeleton bone")
    if "axis" in anim:
        need(anim["axis"], memory, f"model.cfg {name}", "axis memory point")

# one bone per vertex in the visual LOD
for o in bpy.data.collections["LOD_Resolution_0"].all_objects:
    if o.type == 'MESH':
        b = [g.name for g in o.vertex_groups if g.name in parents]
        if len(b) > 1:
            problems.append(f"visual object {o.name}: in more than one bone {b}")

# ---- config.cpp
cfg = parse(os.path.join(ADDON, "config.cpp"))
veh = cfg["CfgVehicles"]
mse = {k: v for k, v in veh.items() if "Glaive" in k}
MEMORY_KEYS = {"memoryPointsGetInDriver", "memoryPointsGetInDriverDir", "memoryPointsGetInCargo",
               "memoryPointsGetInCargoDir", "memoryPointsGetInGunner", "memoryPointsGetInGunnerDir",
               "gunBeg", "gunEnd", "memoryPointGun", "missileBeg", "missileEnd", "memoryPointGunnerOptics",
               "memoryPointGunnerOutOptics", "driverInfoPanelCameraPos", "center", "boundary",
               "position", "direction", "discreteDistanceCameraPoint"}
SKIP_POSITION = ("UserActions",)       # a UserAction position may be any memory point too
for cname, c in mse.items():
    for path, k, v in walk(c, (cname,)):
        where = "config " + "/".join(path)
        vals = v if isinstance(v, list) else [v]
        if k == "memoryPointDriverOptics" or k in MEMORY_KEYS:
            for x in vals:
                if isinstance(x, str):
                    need(x, memory, where, k)
        elif k == "armorComponent":
            need(v, fire, where, k)
        elif k == "name" and "HitPoints" in path:
            need(v, hitlod, where, "hit point")
        elif k == "hitpoint" and "Reflectors" in path:
            need(v, hitlod, where, "reflector hit point")
        elif k in ("selection", "visual") and ("Reflectors" in path or "HitPoints" in path):
            need(v, visual, where, k)
        elif k == "hiddenSelections":
            for x in vals:
                need(x, visual, where, "hidden selection")

# ---- sounds: every Glaive sound file the config plays (vehicle sounds, sound shaders, missile
# soundFly) is in the addon, and every FST_Glaive_ sound set / shader that is used is defined
# (the scripts too: fn_updateGlaiveOwner plays the VLS lid sounds with playSound3D)
fn_dir = os.path.join(ADDON, "Functions")
sources = ["config.cpp"] + [os.path.join("Functions", f) for f in sorted(os.listdir(fn_dir))]
for src in sources:
    raw = open(os.path.join(ADDON, src), encoding="utf-8").read()
    for rel in sorted(set(re.findall(r'FST_Vehicles_Land_APC_Glaive\\(Sounds\\[^"]+)"', raw))):
        if not os.path.isfile(os.path.join(ADDON, rel.replace("\\", os.sep))):
            problems.append(f"{src}: sound file '{rel}' missing from the addon")
sets = cfg.get("CfgSoundSets", {})
shaders = cfg.get("CfgSoundShaders", {})
for path, k, v in walk(cfg):
    if k == "soundSetShot":
        for name in v:
            if name.startswith("FST_Glaive_") and name not in sets:
                problems.append(f"config {'/'.join(path)}: sound set '{name}' not defined in CfgSoundSets")
for name, ss in sets.items():
    for shader in ss.get("soundShaders", []):
        if shader not in shaders:
            problems.append(f"config CfgSoundSets/{name}: sound shader '{shader}' not defined")

# ---- scripts: memory points read with selectionPosition
fn_dir = os.path.join(ADDON, "Functions")
for f in sorted(os.listdir(fn_dir)):
    text = open(os.path.join(fn_dir, f), encoding="utf-8").read()
    for m in re.finditer(r'selectionPosition \[\s*"([^"]+)"\s*,\s*"Memory"', text):
        need(m.group(1), memory, f"Functions/{f}", "memory point")
    for m in re.finditer(r'forEach \[([^\]]+)\]', text):
        for name in re.findall(r'"([^"]+)"', m.group(1)):
            if name.startswith(("taillight", "Emissive")):
                need(name, memory, f"Functions/{f}", "memory point")

if problems:
    print(f"{len(problems)} problem(s):")
    for p in problems:
        print("  -", p)
    sys.exit(1)
print("Glaive rig check passed: every name config.cpp, model.cfg and the scripts use exists in the model.")
