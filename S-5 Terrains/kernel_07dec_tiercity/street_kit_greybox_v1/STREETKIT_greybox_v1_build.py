"""
Street kit greybox v1: the four new street models (D15b, D15c), grey art only.
Same LOD collections and conventions as BLK48 greybox v2 (imports its helpers):
1 unit = 1 m, +Y north, Z up, street level Z = 0, origin at the piece centre.

  STR_DRAIN48   S4 drain: a metal lining that sits in a terrain trough, 48 m long.
                Channel 1 m wide, floor at -1.2 m; walls up to street level; flanges out to
                x = +-1.75 m, flush with the road, cover the trough's sloped sides.
                4 grated covers (4 m) carry vehicles and people over; step-downs at both ends
                rise to street level at the junctions; the channel is a crawl route (Paths LOD).
                Terrain needed under it: a V-trough on the centre line, centre vertex
                at -2.5 m, neighbours (+-1.25 m) at 0 (heightmap cells <= 1.25 m). UNSURE: test T8.
  STR_STAIR48   S8 stair street: 12 m wide, 48 m long, from street level (north end, y = +24)
                down 16 m (ASSUMED Sump depth, one tier) to the Sump floor (south end, y = -24).
                4 flights of 4 m rise at 1:2.5 (16 steps of 0.25 x 0.625 m), 3 landings,
                retaining walls both sides (the canyon) with a parapet at street level,
                plinth under the flights to hide the terrain cut.
  STR_BAYS48    S6 loading-bay frame: stands in the 4 m bay strip against a block face
                (local x -2..+2, block face at x = +2). Posts and a canopy at +5.5 m over
                bays 1, 3 and 4; bay 2 (y -12..0) stays open for the crane. Wheel stops.
  STR_AWNING6   S2 market awning (metal, replaces the 3AS cloth shades): 6 m wide, 3 m deep,
                back edge on the block face at y = 0, hangs over y = 0..-3 at +3.2 m
                (falls to +2.9 m at the front), two front posts.

Run: python3 STREETKIT_greybox_v1_build.py [--render previews]
Writes one .blend per model and street_kit_stats_v1.json next to this script.
"""

import json
import math
import os
import sys

import bpy
import bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "..", "greybox_v2"))
import BLK48_greybox_v2_build as K  # noqa: E402

LODS = ["LOD_Resolution_0", "LOD_Geometry", "LOD_FireGeometry", "LOD_ViewGeometry",
        "LOD_Roadway", "LOD_Paths", "LOD_ShadowVolume", "LOD_Memory", "PREVIEW_ONLY"]
SUMP = -16.0          # ASSUMED Sump floor depth below T0 (CONCEPT_v1: 10-20 m)


class Piece:
    """Collects one model's parts, then writes them into LOD collections."""

    def __init__(self, name):
        self.name = name
        self.vis, self.solid, self.shadow, self.pv = K.Builder(), K.Builder(), K.Builder(), K.Builder()
        self.road, self.nodes, self.edges, self.named, self.mem = [], [], [], {}, {}
        self.keypos = {}

    def box(self, key, x0, x1, y0, y1, z0, z1, mk, sol=True, sv=True):
        self.vis.box(key, x0, x1, y0, y1, z0, z1, mk)
        if sol:
            self.solid.box("S", x0, x1, y0, y1, z0, z1)
        if sv:
            self.shadow.box("SV", x0, x1, y0, y1, z0, z1)

    def hexa(self, key, c, mk, sol=True, sv=True):
        self.vis.hexa(key, c, mk)
        if sol:
            self.solid.hexa("S", c)
        if sv:
            self.shadow.hexa("SV", c)

    def rq(self, x0, x1, y0, y1, z0, z1=None):
        """roadway quad; with z1, slopes along y from z0 at y0 to z1 at y1."""
        z1 = z0 if z1 is None else z1
        self.road.append([(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)])

    def node(self, p, name=None):
        self.nodes.append(tuple(p))
        i = len(self.nodes) - 1
        if name:
            self.named.setdefault(name, []).append(i)
        return i

    def chain(self, pts, names=None):
        ids = [self.node(p, (names or {}).get(k)) for k, p in enumerate(pts)]
        for a, b in zip(ids, ids[1:]):
            self.edges.append((a, b))
        return ids

    def emit(self):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        K.MATS.clear()
        root = K.coll(self.name + "_greybox_v1")
        C = {n: K.coll(n, root) for n in LODS}
        for key in list(self.vis.parts):
            self.vis.emit(C, "LOD_Resolution_0", key, key)
        for lod in ("LOD_Geometry", "LOD_FireGeometry", "LOD_ViewGeometry"):
            self.solid.emit(C, lod, "S", lod, groups=(lod == "LOD_Geometry"))
        self.shadow.emit(C, "LOD_ShadowVolume", "SV", "LOD_ShadowVolume")
        if self.road:
            me = bpy.data.meshes.new("LOD_Roadway"); bm = bmesh.new()
            for q in self.road:
                bm.faces.new([bm.verts.new(p) for p in q])
            bm.to_mesh(me); bm.free()
            C["LOD_Roadway"].objects.link(bpy.data.objects.new("LOD_Roadway", me))
        if self.nodes:
            me = bpy.data.meshes.new("LOD_Paths"); me.from_pydata(self.nodes, self.edges, [])
            ob = bpy.data.objects.new("LOD_Paths", me); C["LOD_Paths"].objects.link(ob)
            for nm, idx in self.named.items():
                ob.vertex_groups.new(name=nm).add(idx, 1.0, "REPLACE")
            for a, b in self.edges:
                pa, pb = Vector(self.nodes[a]), Vector(self.nodes[b])
                side = (pb - pa).cross(Vector((0, 0, 1)))
                side = side.normalized() * 0.1 if side.length > 1e-6 else Vector((0.1, 0, 0))
                L, n = Vector((0, 0, 0.25)), Vector((0, 0, 0.1))
                self.pv.hexa("path_tubes", [tuple(v) for v in (pa + L - side, pb + L - side, pb + L + side, pa + L + side,
                                                               pa + L - side + n, pb + L - side + n, pb + L + side + n, pa + L + side + n)], "path")
        if self.mem:
            me = bpy.data.meshes.new("LOD_Memory"); me.from_pydata(list(self.mem.values()), [], [])
            ob = bpy.data.objects.new("LOD_Memory", me); C["LOD_Memory"].objects.link(ob)
            for i, nm in enumerate(self.mem):
                ob.vertex_groups.new(name=nm).add([i], 1.0, "REPLACE")
        for key in list(self.pv.parts):
            self.pv.emit(C, "PREVIEW_ONLY", key, key)
        return C

    def checks(self, C):
        fails = []
        bad = 0
        if self.road and self.nodes:
            bvh = BVHTree.FromPolygons([p for q in self.road for p in q],
                                       [[i * 4 + k for k in range(4)] for i in range(len(self.road))])
            for a, b in self.edges:
                pa, pb = Vector(self.nodes[a]), Vector(self.nodes[b])
                for s in range(11):
                    p = pa.lerp(pb, s / 10)
                    if bvh.ray_cast(p + Vector((0, 0, 0.5)), Vector((0, 0, -1)), 1.0)[0] is None:
                        bad += 1; break
            if bad:
                fails.append(f"{bad} path edges leave the roadway")
            adj = {i: set() for i in range(len(self.nodes))}
            for a, b in self.edges:
                adj[a].add(b); adj[b].add(a)
            seen, st = set(), [i for n, ids in self.named.items() if n.startswith("in") for i in ids]
            while st:
                i = st.pop()
                if i not in seen:
                    seen.add(i); st.extend(adj[i])
            unreached = [n for n, ids in self.named.items() if n.startswith("pos") and not set(ids) & seen]
            if unreached:
                fails.append(f"unreached {unreached}")
        slope = 0.0
        for a, b in self.edges:
            pa, pb = self.nodes[a], self.nodes[b]
            h = math.hypot(pb[0] - pa[0], pb[1] - pa[1])
            if h > 0:
                slope = max(slope, math.degrees(math.atan2(abs(pb[2] - pa[2]), h)))
        if slope > 30:
            fails.append(f"path slope {slope:.1f} deg")
        xs, ys, zs = [], [], []
        for o in C["LOD_Resolution_0"].all_objects:
            for v in o.data.vertices:
                xs.append(v.co.x); ys.append(v.co.y); zs.append(v.co.z)
        ctr = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (min(zs) + max(zs)) / 2)
        tris = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in C["LOD_Resolution_0"].all_objects)
        geo = bpy.data.objects.get("LOD_Geometry")
        stats = dict(model=self.name, size=[round(max(xs) - min(xs), 2), round(max(ys) - min(ys), 2), round(max(zs) - min(zs), 2)],
                     z_range=[round(min(zs), 2), round(max(zs), 2)],
                     radius=round(max(math.dist(ctr, p) for p in zip(xs, ys, zs)), 1), tris=tris,
                     geo_components=len(geo.vertex_groups) if geo else 0, roadway_faces=len(self.road),
                     path_nodes=len(self.nodes), pos=sum(1 for n in self.named if n.startswith("pos")),
                     entries=sum(1 for n in self.named if n.startswith("in")), off_roadway=bad, steepest=round(slope, 1))
        return stats, fails


# --------------------------------------------------------------------------- STR_DRAIN48
def drain():
    p = Piece("STR_DRAIN48")
    H, CW, WT, FL, FZ = 24.0, 0.5, 0.2, 1.75, -1.2      # half length, half channel, wall, flange edge, floor
    grates = [(-20.0, -16.0), (-8.0, -4.0), (4.0, 8.0), (16.0, 20.0)]
    # step-downs at both ends, rising to street level where the street meets its junction
    steps = [(-24.0, -21.0, "down_north"), (21.0, 24.0, "up_north")]
    # floor and walls
    p.box("Lining", -CW, CW, -H, H, FZ - 0.2, FZ, "girder")
    for s in (-1, 1):
        x0, x1 = sorted((s * CW, s * (CW + WT)))
        p.box("Lining", x0, x1, -H, H, FZ - 0.2, 0.0, "rail")
        p.rq(x0, x1, -H, H, 0.0)                       # wall top, walkable
        f0, f1 = sorted((s * (CW + WT), s * FL))
        p.box("Lining", f0, f1, -H, H, -0.3, 0.0, "deck")
        p.rq(f0, f1, -H, H, 0.0)                       # flange top = road level
    # grated covers
    for y0, y1 in grates:
        p.box("Grates", -CW, CW, y0, y1, -0.12, 0.0, "stub")
        p.rq(-CW, CW, y0, y1, 0.0)
    # channel floor between the step-downs
    p.rq(-CW, CW, -21.0, 21.0, FZ)
    # step-downs: 4 steps of 0.3 m over 3 m
    for y0, y1, d in steps:
        for k in range(4):
            if d == "up_north":   # floor at y0, street level at y1
                a_, b_, zt = y0 + k * 0.75, y0 + (k + 1) * 0.75, FZ + (k + 1) * 0.3
            else:                 # street level at y0, floor at y1
                a_, b_, zt = y1 - (k + 1) * 0.75, y1 - k * 0.75, FZ + (k + 1) * 0.3
            p.box("Steps", -CW, CW, a_, b_, FZ, zt, "stair", sol=False, sv=False)
        z0, z1 = (FZ, 0.0) if d == "up_north" else (0.0, FZ)
        p.rq(-CW, CW, y0, y1, z0, z1)
        p.hexa("Steps", K.slope_slab(-CW, CW, y0, y1, z0 - 0.1, z1 - 0.1, 0.3, "y"), "stair", sv=False)
    # paths: in at each end (street level), crawl route along the floor, pos every 6 m
    pts = [(0.0, -23.9, 0.0), (0.0, -21.0, FZ)] + [(0.0, y, FZ) for y in (-18, -12, -6, 0, 6, 12, 18)] \
        + [(0.0, 21.0, FZ), (0.0, 23.9, 0.0)]
    names = {0: "in1", len(pts) - 1: "in2"}
    names.update({k + 2: f"pos{k + 1}" for k in range(7)})
    p.chain(pts, names)
    p.mem = {"trough_centre_s": (0, -H, -2.5), "trough_centre_n": (0, H, -2.5)}
    # preview: road either side, terrain trough cut-away
    p.pv.box("ground", -8, 8, -30, 30, -0.4, -0.3, "ground")
    for s in (-1, 1):
        a, b = sorted((s * FL, s * 6.0))
        p.pv.box("ground", a, b, -30, 30, -0.3, 0.0, "girder")
    return p


# --------------------------------------------------------------------------- STR_STAIR48
def stair():
    p = Piece("STR_STAIR48")
    W, H, RISE, RUN, NST = 6.0, 24.0, 4.0, 10.0, 16
    LAND = (48.0 - 4 * RUN) / 3
    secs, y, z = [], H, 0.0
    for k in range(4):
        secs.append(("flight", y, y - RUN, z, z - RISE)); y -= RUN; z -= RISE
        if k < 3:
            secs.append(("landing", y, y - LAND, z, z)); y -= LAND
    lands = []
    for kind, y0, y1, z0, z1 in secs:           # y0 > y1, z0 >= z1 (going down to the south)
        if kind == "landing":
            p.box("Stairs", -W, W, y1, y0, z0 - 0.4, z0, "deck")
            p.rq(-W, W, y1, y0, z0)
            lands.append((y0, y1, z0))
        else:
            for s in range(NST):
                a = y0 - (s + 1) * RUN / NST
                b = y0 - s * RUN / NST
                zt = z0 - s * RISE / NST
                p.box("Stairs", -W, W, a, b, zt - 0.4, zt, "stair", sol=False, sv=False)
            p.rq(-W, W, y1, y0, z1, z0)
            p.hexa("Stairs", K.slope_slab(-W, W, y1, y0, z1 - 0.1, z0 - 0.1, 0.4, "y"), "stair", sv=False)
            # plinth under the flight (hides the terrain cut), visual + shadow only
            p.box("Plinth", -W, W, y1, y0, SUMP - 0.5, z1 - 0.5, "girder", sol=False)
        if kind == "landing":
            p.box("Plinth", -W, W, y1, y0, SUMP - 0.5, z0 - 0.5, "girder", sol=False)
    # retaining walls (the canyon sides) and parapets at street level
    for s in (-1, 1):
        x0, x1 = sorted((s * W, s * (W + 0.6)))
        p.box("Walls", x0, x1, -H, H, SUMP - 0.5, 0.0, "core")
        p.box("Walls", x0, x1, -H, H, 0.0, K.RAIL_H, "rail")
    # centre handrail along each flight
    for kind, y0, y1, z0, z1 in secs:
        if kind == "flight":
            p.hexa("Rails", K.slope_rail(-0.05, 0.05, y1, y0, z1, z0, "y"), "rail", sv=False)
    # paths: two lanes (x = -3, +3) from the top (in) to the bottom (in), landings as pos
    for lane, xl in ((0, -3.0), (1, 3.0)):
        pts, names = [(xl, H - 0.2, 0.0)], {0: f"in{lane * 2 + 1}"}
        for kind, y0, y1, z0, z1 in secs:
            if kind == "landing":
                names[len(pts)] = f"pos{lane * 3 + len([q for q in names.values() if q.startswith('pos')]) + 1}"
                pts.append((xl, (y0 + y1) / 2, z0))
        pts.append((xl, -H + 0.2, SUMP))
        names[len(pts) - 1] = f"in{lane * 2 + 2}"
        p.chain(pts, names)
    # cross links on each landing
    for k in range(3):
        a = p.named[f"pos{k + 1}"][0]; b = p.named[f"pos{k + 4}"][0]
        p.edges.append((a, b))
    p.pv.box("ground", -20, 20, H, H + 20, -0.2, 0.0, "ground")
    p.pv.box("ground", -20, 20, -H - 20, -H, SUMP - 0.2, SUMP, "ground")
    p.pv.box("ground", -20, -W - 0.6, -H, H, SUMP - 0.2, 0.0, "ground")
    p.pv.box("ground", W + 0.6, 20, -H, H, SUMP - 0.2, 0.0, "ground")
    return p


# --------------------------------------------------------------------------- STR_BAYS48
def bays():
    p = Piece("STR_BAYS48")
    H, CZ = 24.0, 5.5
    covered = [(-24.0, -12.0), (0.0, 12.0), (12.0, 24.0)]
    for y in (-24.0, -12.0, 0.0, 12.0, 24.0):
        y0, y1 = max(-H, y - 0.2), min(H, y + 0.2)
        if any(a <= y <= b for a, b in covered):
            p.box("Frame", -2.0, -1.6, y0, y1, 0.0, CZ, "column")          # road-side post
            p.box("Frame", -2.0, 2.0, y0, y1, CZ - 0.4, CZ, "girder")       # beam to the block face
        p.box("Frame", -1.9, -1.7, y0, y1, 0.0, 0.9, "stub")               # bay divider bollard base
    for a, b in covered:
        p.box("Canopy", -2.2, 2.0, a, b, CZ, CZ + 0.25, "deck")
    for a in (-24.0, -12.0, 0.0, 12.0):
        p.box("Stops", 1.0, 1.6, a + 2.0, a + 10.0, 0.0, 0.2, "stub")          # wheel stop
    p.mem = {"light_1": (0, -18, CZ - 0.5), "light_2": (0, 6, CZ - 0.5), "light_3": (0, 18, CZ - 0.5)}
    p.pv.box("ground", -10, 2, -30, 30, -0.2, 0.0, "ground")
    p.pv.box("ground", 2, 6, -30, 30, 0.0, 16.0, "core")                       # block face
    p.pv.box("ground", -0.9, 0.9, -21, -9, 0.0, 2.6, "ramp")                  # 12 m container
    return p


# --------------------------------------------------------------------------- STR_AWNING6
def awning():
    p = Piece("STR_AWNING6")
    Z0, Z1, D = 3.2, 2.9, 3.0
    p.hexa("Awning", [(-3, -D, Z1 - 0.08), (3, -D, Z1 - 0.08), (3, 0, Z0 - 0.08), (-3, 0, Z0 - 0.08),
                      (-3, -D, Z1), (3, -D, Z1), (3, 0, Z0), (-3, 0, Z0)], "deck")
    for x in (-2.75, 0.0, 2.75):                                                # ribs under the plate
        p.hexa("Awning", [(x - 0.05, -D, Z1 - 0.25), (x + 0.05, -D, Z1 - 0.25), (x + 0.05, 0, Z0 - 0.25), (x - 0.05, 0, Z0 - 0.25),
                          (x - 0.05, -D, Z1 - 0.08), (x + 0.05, -D, Z1 - 0.08), (x + 0.05, 0, Z0 - 0.08), (x - 0.05, 0, Z0 - 0.08)],
               "girder", sol=False)
    p.box("Awning", -3, 3, -0.15, 0, Z0 - 0.4, Z0 + 0.1, "girder")             # wall rail
    p.box("Awning", -3, 3, -D, -D + 0.12, Z1 - 0.35, Z1, "rail")               # front fascia
    for x in (-2.8, 2.8):
        p.box("Posts", x - 0.08, x + 0.08, -D + 0.05, -D + 0.21, 0.0, Z1 - 0.08, "column")
    p.mem = {"light_front": (0, -D + 0.3, Z1 - 0.4)}
    p.pv.box("ground", -5, 5, -6, 1, -0.2, 0.0, "ground")
    p.pv.box("ground", -5, 5, 0, 1, 0.0, 6.0, "core")                          # block face
    p.pv.box("ground", -1.25, 1.25, -1.8, -1.0, 0.0, 1.1, "stair")             # 3AS bar top (assumed size)
    return p


def render(outdir, name, shots):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sh = sc.display.shading
    sh.light, sh.color_type, sh.show_shadows, sh.show_cavity, sh.cavity_type = "STUDIO", "MATERIAL", True, True, "WORLD"
    sc.render.resolution_x, sc.render.resolution_y = 1200, 800
    w = bpy.data.worlds.new("w"); w.color = (0.08, 0.09, 0.11); sc.world = w
    for n in LODS[1:-1]:
        bpy.data.collections[n].hide_render = True
    cd = bpy.data.cameras.new("cam"); cd.clip_end = 3000
    cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam); sc.camera = cam
    for suffix, loc, tgt, lens in shots:
        if "path_tubes" in bpy.data.objects:
            bpy.data.objects["path_tubes"].hide_render = suffix == "end"
        cd.lens = lens
        cam.location = loc
        cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(outdir, f"{name}_v1_{suffix}.png")
        bpy.ops.render.render(write_still=True)


SHOTS = {
    "STR_DRAIN48": [("view", (9, -34, 7), (0, -8, -0.5), 30), ("end", (2.2, -30.0, 1.2), (0, -21, -0.8), 35)],
    "STR_STAIR48": [("from_top", (14, 40, 12), (0, -2, -8), 30), ("from_sump", (-10, -50, -10), (0, 0, -8), 30)],
    "STR_BAYS48": [("view", (-24, -40, 14), (0, 0, 2), 30)],
    "STR_AWNING6": [("view", (-6, -10, 3.5), (0, -1, 2), 30)],
}


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    rdir = os.path.join(here, argv[argv.index("--render") + 1]) if "--render" in argv else None
    all_stats, failed = [], False
    for make in (drain, stair, bays, awning):
        p = make()
        C = p.emit()
        stats, fails = p.checks(C)
        stats["checks"] = "ok" if not fails else "; ".join(fails)
        failed |= bool(fails)
        print(json.dumps(stats))
        if rdir:
            os.makedirs(rdir, exist_ok=True)
            render(rdir, p.name, SHOTS[p.name])
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(here, f"{p.name}_greybox_v1.blend"))
        all_stats.append(stats)
    with open(os.path.join(here, "street_kit_stats_v1.json"), "w") as f:
        json.dump(all_stats, f, indent=1)
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
