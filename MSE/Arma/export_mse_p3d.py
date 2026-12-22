"""
Export MSE_v3.blend to an Arma 3 MLOD P3D, without Arma tools or add-ons.

    blender --background MSE_v3.blend --python Arma/export_mse_p3d.py -- [out.p3d]

Default output: Arma/FST_Vehicles_Land_APC_MSE/FST_Vehicles_Land_APC_MSE_Model.p3d, next to
config.cpp and model.cfg, where the config's model path expects it.

This is a small, self-contained MLOD writer for testing and packing the MSE. It follows the
public MLOD format (https://community.bistudio.com/wiki/P3D_File_Format_-_MLOD), with the
same conventions as the Arma 3 Object Builder add-on: Blender (x, y, z) is written as P3D
(x, z, y), normals are negated, UV v is flipped, selection and path names are lowercase.

LODs written (resolution signature in brackets):
    Resolution 1        (1.0)    every visual part merged, with bone and texture selections
    ShadowVolume 0      (1e4)    the convex collision parts, all edges sharp
    Geometry            (1e13)   convex components with mass and autocenter=0
    Geometry PhysX      (4e13)   convex components (TankX needs it)
    Memory              (1e15)   points with their bone selections
    Hit-points          (5e15)   point clouds named for config.cpp's HitPoints
    View Geometry       (6e15)   the collision parts, so the vehicle blocks sight
    Fire Geometry       (7e15)   armor components named for config.cpp's armorComponents

Not written yet: crew proxies (crew ride without a visible seat pose), lower resolution LODs
and interior view LODs. Faces get procedural colour textures per material, so the model has
colour before a real texture set exists; the camo1..3 sections are overridden by the config's
hiddenSelectionsTextures anyway.
"""

import os
import struct
import sys

import bpy
import bmesh
from mathutils import Vector

ADDON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "FST_Vehicles_Land_APC_MSE")
DEFAULT_OUT = os.path.join(ADDON, "FST_Vehicles_Land_APC_MSE_Model.p3d")

TOTAL_MASS = 80000.0            # kg, matches the Sabre TankX tune the config copies
MASS_SHARE = {"turret": 0.11, "gun": 0.025}   # the rest goes to the hull parts

RES = {"resolution": 1.0, "shadow": 1.0e4, "geometry": 1.0e13, "physx": 4.0e13, "memory": 1.0e15,
       "hitpoints": 5.0e15, "view_geometry": 6.0e15, "fire_geometry": 7.0e15}


def srgb(c):
    return c * 12.92 if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def texture_for(mat):
    """A procedural colour texture string for a Blender material (Arma accepts #(argb...))."""
    if mat is None:
        return "#(argb,8,8,3)color(0.5,0.5,0.5,1.0,co)"
    bsdf = mat.node_tree.nodes.get("Principled BSDF") if mat.node_tree else None
    col = list(bsdf.inputs["Base Color"].default_value[:3]) if bsdf else list(mat.diffuse_color[:3])
    if bsdf and bsdf.inputs["Emission Strength"].default_value > 0:
        col = list(bsdf.inputs["Emission Color"].default_value[:3])
    r, g, b = (round(min(1.0, max(0.0, srgb(c))), 3) for c in col)
    return "#(argb,8,8,3)color(%g,%g,%g,1.0,co)" % (r, g, b)


class Lod:
    def __init__(self, resolution):
        self.resolution = resolution
        self.verts = []               # (x, y, z) in Blender space
        self.normals = []
        self.normal_index = {}
        self.faces = []               # ([vi...], [ni...], [(u, v)...], texture, material)
        self.selections = {}          # name -> set of vertex indices
        self.properties = []          # (key, value)
        self.mass = None              # per-vertex list
        self.sharp_all = False

    def normal(self, n):
        key = (round(n.x, 5), round(n.y, 5), round(n.z, 5))
        if key not in self.normal_index:
            self.normal_index[key] = len(self.normals)
            self.normals.append(key)
        return self.normal_index[key]

    def add_object(self, ob, textured=True, points_only=False):
        deps = bpy.context.evaluated_depsgraph_get()
        me = ob.evaluated_get(deps).to_mesh()
        mw = ob.matrix_world
        nm = mw.to_3x3().inverted().transposed()
        base = len(self.verts)
        names = {g.index: g.name.lower() for g in ob.vertex_groups}
        for v in me.vertices:
            self.verts.append(tuple(mw @ v.co))
            for g in v.groups:
                if g.weight > 0 and g.group in names:
                    self.selections.setdefault(names[g.group], set()).add(base + v.index)
        if not points_only:
            uv = me.uv_layers.active.data if (textured and me.uv_layers.active) else None
            cn = me.corner_normals
            textures = [texture_for(s.material) if textured else "" for s in ob.material_slots] or [""]
            for p in me.polygons:
                if len(p.vertices) > 4:
                    raise ValueError(f"{ob.name}: n-gon with {len(p.vertices)} sides")
                vi, ni, uvs = [], [], []
                for li in p.loop_indices:
                    lp = me.loops[li]
                    vi.append(base + lp.vertex_index)
                    ni.append(self.normal((nm @ cn[li].vector).normalized()))
                    uvs.append(tuple(uv[li].uv) if uv else (0.0, 0.0))
                tex = textures[p.material_index] if p.material_index < len(textures) else textures[0]
                self.faces.append((vi, ni, uvs, tex, ""))
        ob.evaluated_get(deps).to_mesh_clear()

    # ---------------------------------------------------------------- writing

    def write(self, f):
        nv, nn, nf = len(self.verts), len(self.normals), len(self.faces)
        f.write(b"P3DM")
        f.write(struct.pack("<II", 28, 256))
        f.write(struct.pack("<IIII", nv, nn, nf, 0))
        for x, y, z in self.verts:
            f.write(struct.pack("<fffI", x, z, y, 0))
        for x, y, z in self.normals:
            f.write(struct.pack("<fff", -x, -z, -y))
        for vi, ni, uvs, tex, mat in self.faces:
            f.write(struct.pack("<I", len(vi)))
            for k in range(len(vi)):
                f.write(struct.pack("<IIff", vi[k], ni[k], uvs[k][0], 1.0 - uvs[k][1]))
            if len(vi) < 4:
                f.write(bytes(16))
            f.write(struct.pack("<I", 0))
            f.write(tex.lower().encode("ascii") + b"\0")
            f.write(mat.lower().encode("ascii") + b"\0")
        f.write(b"TAGG")
        if self.sharp_all and nf:
            edges = set()
            for vi, *_ in self.faces:
                for a, b in zip(vi, vi[1:] + vi[:1]):
                    edges.add((min(a, b), max(a, b)))
            self.tagg(f, "#SharpEdges#", b"".join(struct.pack("<II", a, b) for a, b in sorted(edges)))
        for key, value in self.properties:
            self.tagg(f, "#Property#", key.encode("ascii").ljust(64, b"\0") + value.encode("ascii").ljust(64, b"\0"))
        if self.mass is not None:
            self.tagg(f, "#Mass#", struct.pack("<%df" % nv, *self.mass))
        if nf and any(any(uv != (0.0, 0.0) for uv in fc[2]) for fc in self.faces):
            data = [struct.pack("<I", 0)]
            for _, _, uvs, _, _ in self.faces:
                for u, v in uvs:
                    data.append(struct.pack("<ff", u, 1.0 - v))
            self.tagg(f, "#UVSet#", b"".join(data))
        face_sets = self.face_selections()
        for name in sorted(self.selections):
            vb = bytearray(nv)
            for i in self.selections[name]:
                vb[i] = 1
            fb = bytearray(nf)
            for i in face_sets.get(name, ()):
                fb[i] = 1
            self.tagg(f, name, bytes(vb) + bytes(fb))
        self.tagg(f, "#EndOfFile#", b"")
        f.write(struct.pack("<f", self.resolution))

    def face_selections(self):
        out = {}
        for name, vs in self.selections.items():
            out[name] = [i for i, fc in enumerate(self.faces) if all(v in vs for v in fc[0])]
        return out

    @staticmethod
    def tagg(f, name, data):
        f.write(b"\x01" + name.encode("ascii") + b"\0" + struct.pack("<I", len(data)) + data)


def objects(collection):
    return [o for o in bpy.data.collections[collection].all_objects if o.type == 'MESH']


def build_lods():
    lods = []

    res = Lod(RES["resolution"])
    for ob in sorted(objects("LOD_Resolution_0"), key=lambda o: o.name):
        res.add_object(ob)
    lods.append(res)

    geo_ob = bpy.data.objects["LOD_Geometry"]

    shadow = Lod(RES["shadow"])
    shadow.add_object(geo_ob, textured=False)
    shadow.selections = {}               # a shadow volume needs no selections
    shadow.sharp_all = True
    lods.append(shadow)

    geo = Lod(RES["geometry"])
    geo.add_object(geo_ob, textured=False)
    geo.properties = [("autocenter", "0")]
    geo.mass = distribute_mass(geo)
    lods.append(geo)

    physx = Lod(RES["physx"])
    physx.add_object(bpy.data.objects["LOD_GeometryPhysX"], textured=False)
    lods.append(physx)

    mem = Lod(RES["memory"])
    mem.add_object(bpy.data.objects["LOD_Memory"], points_only=True)
    lods.append(mem)

    hit = Lod(RES["hitpoints"])
    hit.add_object(bpy.data.objects["LOD_HitPoints"], points_only=True)
    lods.append(hit)

    view = Lod(RES["view_geometry"])
    view.add_object(geo_ob, textured=False)
    lods.append(view)

    fire = Lod(RES["fire_geometry"])
    fire.add_object(bpy.data.objects["LOD_FireGeometry"], textured=False)
    lods.append(fire)
    return lods


def distribute_mass(lod):
    """Spread TOTAL_MASS over the Geometry LOD: fixed shares for turret and gun, the rest over
    the hull parts, weighted toward low vertices so the centre of mass sits low."""
    n = len(lod.verts)
    zs = [v[2] for v in lod.verts]
    z0, z1 = min(zs), max(zs)
    part = ["hull"] * n
    for name in ("turret", "gun"):
        for i in lod.selections.get(name, ()):
            part[i] = name
    weight = [1.0 + 1.5 * (1 - (z - z0) / max(z1 - z0, 1e-6)) for z in zs]
    masses = [0.0] * n
    shares = {"hull": 1.0 - sum(MASS_SHARE.values()), **MASS_SHARE}
    for name, share in shares.items():
        idx = [i for i in range(n) if part[i] == name]
        tot = sum(weight[i] for i in idx)
        for i in idx:
            masses[i] = TOTAL_MASS * share * weight[i] / tot
    return masses


def write_p3d(path, lods):
    with open(path, "wb") as f:
        f.write(b"MLOD" + struct.pack("<II", 257, len(lods)))
        for lod in lods:
            lod.write(f)


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    out = argv[0] if argv else DEFAULT_OUT
    lods = build_lods()
    write_p3d(out, lods)
    names = {RES[k]: k for k in RES}
    for lod in lods:
        print(f"  {names[lod.resolution]:14s} {len(lod.verts):6d} verts {len(lod.faces):6d} faces "
              f"{len(lod.selections):3d} selections")
    print("wrote", out, os.path.getsize(out), "bytes")
