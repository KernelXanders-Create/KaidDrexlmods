"""
Read back an MLOD P3D and check it against the MSE configs, independently of the exporter.

    python check_mse_p3d.py [model.p3d] [addon folder]      (needs: pip install armaclass)

Defaults: FST_Vehicles_Land_APC_MSE/FST_Vehicles_Land_APC_MSE_Model.p3d and its folder.

Checks that the file parses cleanly to its last byte; that every face is a triangle or quad
with vertex and normal indices in range; that normals are unit length; that the collision,
fire and shadow LODs are closed (each edge shared by exactly two faces); the Geometry LOD's
mass and centre of mass; and that every bone, section, animation axis, memory point, hit
point and armor component that model.cfg and config.cpp name exists in the right LOD.
Exits non-zero with a list of problems if anything fails.
"""

import os
import re
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
P3D = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "FST_Vehicles_Land_APC_MSE", "FST_Vehicles_Land_APC_MSE_Model.p3d")
ADDON = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(P3D)

NAMES = {1.0: "Resolution 1", 1.0e4: "ShadowVolume 0", 1.0e13: "Geometry", 4.0e13: "Geometry PhysX",
         1.0e15: "Memory", 5.0e15: "Hit-points", 6.0e15: "View Geometry", 7.0e15: "Fire Geometry"}


class Reader:
    def __init__(self, data):
        self.d, self.p = data, 0

    def take(self, n):
        b = self.d[self.p:self.p + n]
        if len(b) != n:
            raise ValueError(f"unexpected end of file at byte {self.p}")
        self.p += n
        return b

    def u32(self, n=1):
        v = struct.unpack("<%dI" % n, self.take(4 * n))
        return v if n > 1 else v[0]

    def f32(self, n=1):
        v = struct.unpack("<%df" % n, self.take(4 * n))
        return v if n > 1 else v[0]

    def asciiz(self):
        end = self.d.index(b"\0", self.p)
        s = self.d[self.p:end].decode("ascii")
        self.p = end + 1
        return s


def read_lod(r):
    if r.take(4) != b"P3DM":
        raise ValueError("LOD signature is not P3DM")
    if r.u32(2) != (28, 256):
        raise ValueError("unexpected LOD version")
    nv, nn, nf, _ = r.u32(4)
    verts = [struct.unpack("<fffI", r.take(16))[:3] for _ in range(nv)]
    normals = [struct.unpack("<fff", r.take(12)) for _ in range(nn)]
    faces = []
    for _ in range(nf):
        sides = r.u32()
        rows = [struct.unpack("<IIff", r.take(16)) for _ in range(4)]
        r.u32()                                              # face flags
        tex, mat = r.asciiz(), r.asciiz()
        faces.append((sides, rows[:sides], tex, mat))
    if r.take(4) != b"TAGG":
        raise ValueError("missing TAGG section")
    taggs = {}
    while True:
        active = r.take(1)[0]
        name = r.asciiz()
        length = r.u32()
        data = r.take(length)
        if name == "#EndOfFile#":
            break
        if active:
            taggs.setdefault(name, []).append(data)
    res = r.f32()
    return dict(verts=verts, normals=normals, faces=faces, taggs=taggs, res=res, nv=nv, nf=nf)


def main():
    problems = []
    r = Reader(open(P3D, "rb").read())
    if r.take(4) != b"MLOD" or r.u32() != 257:
        print("not an MLOD v257 file")
        sys.exit(1)
    lods = [read_lod(r) for _ in range(r.u32())]
    if r.p != len(r.d):
        problems.append(f"{len(r.d) - r.p} trailing bytes after the last LOD")

    by_name = {}
    for lod in lods:
        key = min(NAMES, key=lambda k: abs(k - lod["res"]) / max(k, 1))
        name = NAMES[key]
        by_name[name] = lod
        sel = {k for k in lod["taggs"] if not k.startswith("#")}
        lod["sel"] = sel
        tris = sum(s - 2 for s, *_ in lod["faces"])
        print(f"  {name:15s} res {lod['res']:.3g}  {lod['nv']:6d} verts {lod['nf']:6d} faces ({tris} tris) "
              f"{len(sel):3d} selections")
        for i, (sides, rows, tex, mat) in enumerate(lod["faces"]):
            if sides not in (3, 4):
                problems.append(f"{name}: face {i} has {sides} sides")
            for vi, ni, _, _ in rows:
                if vi >= lod["nv"] or ni >= len(lod["normals"]):
                    problems.append(f"{name}: face {i} index out of range")
                    break
        for k, nrm in enumerate(lod["normals"]):
            if abs(sum(c * c for c in nrm) - 1.0) > 1e-3:
                problems.append(f"{name}: normal {k} is not unit length")
                break
        for tag in lod["taggs"]:
            if not tag.startswith("#") and len(lod["taggs"][tag][0]) != lod["nv"] + lod["nf"]:
                problems.append(f"{name}: selection {tag} has the wrong data length")

    for name in ("Geometry", "Geometry PhysX", "Fire Geometry", "ShadowVolume 0", "View Geometry"):
        lod = by_name.get(name)
        if lod is None:
            problems.append(f"missing LOD: {name}")
            continue
        edges = {}
        for sides, rows, *_ in lod["faces"]:
            idx = [row[0] for row in rows]
            for a, b in zip(idx, idx[1:] + idx[:1]):
                e = (min(a, b), max(a, b))
                edges[e] = edges.get(e, 0) + 1
        open_edges = sum(1 for c in edges.values() if c != 2)
        if open_edges:
            problems.append(f"{name}: {open_edges} edges not shared by exactly two faces (not closed)")
        if name in ("Geometry", "Geometry PhysX", "Fire Geometry"):
            if not any(re.fullmatch(r"component\d+", s) for s in lod["sel"]):
                problems.append(f"{name}: no Component## selections")

    geo = by_name.get("Geometry")
    if geo:
        if "#Mass#" not in geo["taggs"]:
            problems.append("Geometry: no #Mass#")
        else:
            m = struct.unpack("<%df" % geo["nv"], geo["taggs"]["#Mass#"][0])
            tot = sum(m)
            com = [sum(mi * v[a] for mi, v in zip(m, geo["verts"])) / tot for a in range(3)]
            print(f"  mass {tot:.0f} kg, centre of mass (x, up, forward) = ({com[0]:.2f}, {com[1]:.2f}, {com[2]:.2f}) m")
        props = [d[:64].rstrip(b"\0").decode() + "=" + d[64:].rstrip(b"\0").decode() for d in geo["taggs"].get("#Property#", [])]
        print("  Geometry named properties:", ", ".join(props) or "none")
        if "autocenter=0" not in props:
            problems.append("Geometry: autocenter=0 missing")

    # names the configs rely on
    try:
        import armaclass
    except ImportError:
        print("armaclass not installed: skipping the config name checks")
        armaclass = None
    if armaclass:
        def parse(path):
            t = open(path, encoding="utf-8").read()
            t = re.sub(r"^\s*#.*$", "", t, flags=re.M)
            t = re.sub(r'//[^\n"]*$', "", t, flags=re.M)
            t = re.sub(r"\bclass\s+(\w+)\s*;", r"class \1 {};", t)
            return armaclass.parse(t)

        def need(name, lod, why):
            if lod not in by_name or name.lower() not in by_name[lod]["sel"]:
                problems.append(f"{why}: '{name}' not in the {lod} LOD")

        mcfg = parse(os.path.join(ADDON, "model.cfg"))
        skel = next(iter(mcfg["CfgSkeletons"].values()))["SkeletonBones"][0::2]
        model = [v for k, v in mcfg["CfgModels"].items() if k != "Default"][0]
        for b in skel:
            need(b, "Resolution 1", "model.cfg bone")
        for s in model["sections"]:
            need(s, "Resolution 1", "model.cfg section")
        for an, a in model["Animations"].items():
            if "axis" in a:
                need(a["axis"], "Memory", f"model.cfg {an} axis")

        raw = open(os.path.join(ADDON, "config.cpp"), encoding="utf-8").read()
        for key in ("memoryPointsGetIn\\w*", "gunBeg", "gunEnd", "memoryPointGun", "missileBeg", "missileEnd",
                    "memoryPointGunnerOptics", "memoryPointGunnerOutOptics", "center", "boundary", "position",
                    "direction", "driverInfoPanelCameraPos"):
            for m in re.finditer(r'\b%s\s*=\s*"([^"]+)"' % key, raw):
                need(m.group(1), "Memory", f"config {key}")
        for m in re.finditer(r'memoryPointDriverOptics\[\]\s*=\s*\{"([^"]+)"', raw):
            need(m.group(1), "Memory", "config memoryPointDriverOptics")
        for m in re.finditer(r'armorComponent\s*=\s*"([^"]+)"', raw):
            need(m.group(1), "Fire Geometry", "config armorComponent")
        for m in re.finditer(r'\bname\s*=\s*"([^"]+)"', raw):
            need(m.group(1), "Hit-points", "config hit point name")
        refl = re.search(r"class Reflectors(.*?)aggregateReflectors", raw, flags=re.S)
        for m in re.finditer(r'hitpoint\s*=\s*"([^"]+)"', refl.group(1) if refl else ""):
            need(m.group(1), "Hit-points", "config reflector hitpoint")
        sels = re.search(r'hiddenSelections\[\]\s*=\s*\{([^}]*)\}', raw)
        for s in re.findall(r'"([^"]+)"', sels.group(1) if sels else ""):
            need(s, "Resolution 1", "config hiddenSelections")

    if problems:
        print(f"{len(problems)} problem(s):")
        for p in problems[:60]:
            print("  -", p)
        sys.exit(1)
    print("P3D check passed:", os.path.basename(P3D))


main()
