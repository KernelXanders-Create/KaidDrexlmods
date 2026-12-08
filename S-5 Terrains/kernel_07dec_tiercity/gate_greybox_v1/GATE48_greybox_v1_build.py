"""
GATE48 greybox v1: the city gatehouse (D14), one Arma object, grey art only.

The approach road runs south -> north through the gate; the city is to the north.
    * 48 m wide (x) x 24 m deep (y), origin at the centre, ground Z = 0;
    * a 12 m wide, 8 m high road passage in the middle, closed by a two-leaf blast door
      (selections door_l / door_r, each slides 6 m sideways into a pocket in the bastion);
    * two bastions either side (18 x 24 m, 1 m outer walls) with a ground hall each;
    * a stair tower (12 x 12 m) in the city-side corner of each bastion, the v1/v2 core stair,
      doors: to the city and into the hall at ground, onto the roof at +16;
    * a roof walkway at +16 m (= T1) over the whole gate, solid 1.1 m parapets, 8 firing
      positions along the attack (south) face.
Ends at x = +-24 are where the edge walls join (separate objects).

Run: python3 GATE48_greybox_v1_build.py [--render previews]
Same LOD collections and conventions as BLK48 greybox v2 (imports its helpers).
"""

import math
import os
import sys

import bpy
from mathutils import Vector

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "..", "greybox_v2"))
import BLK48_greybox_v2_build as K  # noqa: E402

T1 = 16.0
DECK_T, PLATE_T = K.DECK_T, K.PLATE_T
RAIL_H, RAIL_T = K.RAIL_H, K.RAIL_T
PASS_W, PASS_H = 12.0, 8.0
WALL = 1.0
DOOR_Y = (-1.75, -1.25)     # blast door plane


def rot(k, off):
    """rotation by k*90 deg (ccw) then offset; returns point transform."""
    def f(p):
        x, y, z = p
        for _ in range(k % 4):
            x, y = -y, x
        return (x + off[0], y + off[1], z)
    return f


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    K.MATS.clear()
    root = K.coll("GATE48_greybox_v1")
    names = ["LOD_Resolution_0", "LOD_Geometry", "LOD_FireGeometry", "LOD_ViewGeometry",
             "LOD_Roadway", "LOD_Paths", "LOD_ShadowVolume", "LOD_Memory", "PREVIEW_ONLY"]
    C = {n: K.coll(n, root) for n in names}
    vis, solid, shadow = K.Builder(), K.Builder(), K.Builder()
    road, nodes, edges, named = [], [], {}, {}
    edges = []
    door_vis, door_geo = K.Builder(), K.Builder()

    def rq(x0, x1, y0, y1, z0, z1=None, axis="x", tf=None):
        z1 = z0 if z1 is None else z1
        if axis == "x":
            q = [(x0, y0, z0), (x1, y0, z1), (x1, y1, z1), (x0, y1, z0)]
        else:
            q = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)]
        road.append([tf(p) for p in q] if tf else q)

    def box(key, x0, x1, y0, y1, z0, z1, mk, sol=True, sv=False, tf=None):
        if tf:
            ps = [tf((x, y, 0)) for x in (x0, x1) for y in (y0, y1)]
            xs, ys = [p[0] for p in ps], [p[1] for p in ps]
            x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        vis.box(key, x0, x1, y0, y1, z0, z1, mk)
        if sol:
            solid.box("S", x0, x1, y0, y1, z0, z1)
        if sv:
            shadow.box("SV", x0, x1, y0, y1, z0, z1)

    def node(p, name=None):
        nodes.append(tuple(p))
        if name:
            named.setdefault(name, []).append(len(nodes) - 1)
        return len(nodes) - 1

    def link(a, b):
        edges.append((a, b))

    n_in = [0]

    def in_name():
        n_in[0] += 1
        return f"in{n_in[0]}"

    # ---- stair tower (local 0..12 x 0..12, spiral from the SW corner, as the BLK48 core) ----
    def tower(tf, doors_w, doors_s, top):
        W = 0.5
        L = K.LAND
        def segs_wall(axis, f0, f1, u0, u1, doors):
            segs = K.subtract(u0, u1, [(0.5, 3.0)]) if doors else [(u0, u1)]
            pieces = [(a, b, [(0.0, top)]) for a, b in segs]
            if doors:
                pieces.append((0.5, 3.0, K.subtract(0.0, top, [(z, z + K.DOOR_H) for z in doors])))
            for a, b, zr in pieces:
                for z0, z1 in zr:
                    bx = (f0, f1, a, b) if axis == "y" else (a, b, f0, f1)
                    box("Towers", *bx, z0, z1, "core", sv=True, tf=tf)
            for z in doors:
                if axis == "y":
                    rq(f0 - 0.6, f1 + 0.6, 0.5, 3.0, z, tf=tf)
                else:
                    rq(0.5, 3.0, f0 - 0.6, f1 + 0.6, z, tf=tf)
        segs_wall("y", 0, W, 0, 12, doors_w)
        segs_wall("x", 0, W, W, 12, doors_s)
        segs_wall("y", 12 - W, 12, W, 12, [])
        segs_wall("x", 12 - W, 12, W, 12 - W, [])
        box("Towers", 0, 12, 0, 12, top, top + 0.5, "core", sv=True, tf=tf)
        i0, i1 = W, 12 - W
        corners = {"SW": (i0, i0 + L, i0, i0 + L), "SE": (i1 - L, i1, i0, i0 + L),
                   "NE": (i1 - L, i1, i1 - L, i1), "NW": (i0, i0 + L, i1 - L, i1)}
        leave = {"SW": (i0 + L, i0 + L / 2), "SE": (i1 - L / 2, i0 + L), "NE": (i1 - L, i1 - L / 2), "NW": (i0 + L / 2, i1 - L)}
        arrive = {"SE": (i1 - L, i0 + L / 2), "NE": (i1 - L / 2, i1 - L), "NW": (i0 + L, i1 - L / 2), "SW": (i0 + L / 2, i0 + L)}
        land = {}
        prev = None
        for k, (cn, z) in enumerate([("SW", 0.0), ("SE", 4.0), ("NE", 8.0), ("NW", 12.0)]):
            x0, x1, y0, y1 = corners[cn]
            box("Towers", x0, x1, y0, y1, z - 0.3, z, "stair", tf=tf); rq(x0, x1, y0, y1, z, tf=tf)
            if k:
                a = node(tf((*arrive[cn], z))); link(prev, a); prev = a
            c = node(tf(((x0 + x1) / 2, (y0 + y1) / 2, z)))
            if prev is not None:
                link(prev, c)
            if k == 0:
                land[0.0] = c
            lv = node(tf((*leave[cn], z))); link(c, lv); prev = lv
        for (x0, x1, y0, y1, ax, d, zs) in [(i0 + L, i1 - L, i0, i0 + L, "x", 1, 0.0), (i1 - L, i1, i0 + L, i1 - L, "y", 1, 4.0),
                                            (i0 + L, i1 - L, i1 - L, i1, "x", -1, 8.0), (i0, i0 + L, i0 + L, i1 - L, "y", -1, 12.0)]:
            run = (x1 - x0) if ax == "x" else (y1 - y0)
            for s in range(16):
                a, b = s / 16 * run, (s + 1) / 16 * run
                zt = zs + (s + 1) * 0.25
                if ax == "x":
                    sx0, sx1 = (x0 + a, x0 + b) if d > 0 else (x1 - b, x1 - a)
                    box("Towers", sx0, sx1, y0, y1, zt - 0.35, zt, "stair", sol=False, tf=tf)
                else:
                    sy0, sy1 = (y0 + a, y0 + b) if d > 0 else (y1 - b, y1 - a)
                    box("Towers", x0, x1, sy0, sy1, zt - 0.35, zt, "stair", sol=False, tf=tf)
            za, zb = (zs, zs + 4) if d > 0 else (zs + 4, zs)
            rq(x0, x1, y0, y1, za, zb, ax, tf=tf)
            solid.hexa("S", [tf(p) for p in K.slope_slab(x0, x1, y0, y1, za - 0.1, zb - 0.1, 0.4, ax)])
        x0, x1, y0, y1 = corners["SW"]
        box("Towers", x0, x1, y0, y1, T1 - 0.3, T1, "stair", tf=tf); rq(x0, x1, y0, y1, T1, tf=tf)
        a = node(tf((*arrive["SW"], T1))); link(prev, a)
        c = node(tf(((x0 + x1) / 2, (y0 + y1) / 2, T1))); link(a, c); land[T1] = c
        # door outside nodes (local -1 m beyond the face)
        outs = {}
        for z in doors_w:
            outs[("w", z)] = node(tf((-1.0, 1.75, z)))
            link(outs[("w", z)], land[z])
        for z in doors_s:
            outs[("s", z)] = node(tf((1.75, -1.0, z)))
            link(outs[("s", z)], land[z])
        return outs

    # west tower: world x -24..-12, y 0..12; local S face -> world north (city), local W face -> world east
    tw = rot(2, (-12.0, 12.0))
    o_w = tower(tw, doors_w=[0.0, T1], doors_s=[0.0], top=T1 + 3.5)
    # east tower: world x 12..24, y 0..12; local W face -> world north, local S face -> world west
    te = rot(3, (12.0, 12.0))
    o_e = tower(te, doors_w=[0.0], doors_s=[0.0, T1], top=T1 + 3.5)

    # ---- bastion shells and passage ------------------------------------------------------
    zt = T1 - DECK_T
    for sgn in (-1, 1):
        xo0, xo1 = sorted((sgn * 24.0, sgn * (24.0 - WALL)))      # outer end wall
        box("Bastions", xo0, xo1, -12, 12, 0, zt, "rail", sv=True)
        xi0, xi1 = sorted((sgn * 6.0, sgn * (6.0 + WALL)))          # passage wall
        # pocket for the door leaf: gap in the passage wall at the door plane up to PASS_H
        for (y0, y1) in ((-12.0, DOOR_Y[0] - 0.1), (DOOR_Y[1] + 0.1, 12.0)):
            box("Bastions", xi0, xi1, y0, y1, 0, zt, "rail", sv=True)
        box("Bastions", xi0, xi1, DOOR_Y[0] - 0.1, DOOR_Y[1] + 0.1, PASS_H, zt, "rail", sv=True)
        # south (attack) face, full
        bx0, bx1 = sorted((sgn * 6.0, sgn * 24.0))
        box("Bastions", bx0, bx1, -12, -12 + WALL, 0, zt, "rail", sv=True)
        # north (city) face: tower already closes x 12..24 / -24..-12; hall part has a door
        hx0, hx1 = sorted((sgn * 6.0, sgn * 12.0))
        d0, d1 = sorted((sgn * 8.0, sgn * 10.0))
        for a, b in K.subtract(hx0 + (WALL if sgn < 0 else 0), hx1 - (0 if sgn < 0 else 0), [(d0, d1)]):
            box("Bastions", a, b, 12 - WALL, 12, 0, zt, "rail", sv=True)
        box("Bastions", d0, d1, 12 - WALL, 12, K.DOOR_H, zt, "rail", sv=True)
        rq(d0, d1, 12 - WALL - 0.05, 12.05, 0.0)
        # hall columns
        for cy in (-6.0, 6.0) if False else (-6.0,):
            box("Bastions", sgn * 15.0 - 0.5, sgn * 15.0 + 0.5, cy - 0.5, cy + 0.5, 0, zt, "column", sv=True)
    # lintel over the passage on both faces
    for (y0, y1) in ((-12.0, -12.0 + WALL), (12.0 - WALL, 12.0), (DOOR_Y[0] - 0.4, DOOR_Y[1] + 0.4)):
        box("Passage", -6.0, 6.0, y0, y1, PASS_H, zt, "rail", sv=True)

    # ---- roof walkway at T1 ------------------------------------------------------------------
    roof_cells = [(-24.0, -12.0), (-12.0, -12.0), (0.0, -12.0), (12.0, -12.0), (-12.0, 0.0), (0.0, 0.0)]
    cell_node = {}
    for k_, (x0, y0) in enumerate(roof_cells):
        x1, y1 = x0 + 12, y0 + 12
        vis.box("Roof", x0, x1, y0, y1, T1 - PLATE_T, T1, "deck")
        vis.box("Roof", x0, x1, y0, y1, T1 - DECK_T, T1 - PLATE_T, "girder")
        solid.box("S", x0, x1, y0, y1, T1 - DECK_T, T1)
        shadow.box("SV", x0, x1, y0, y1, T1 - DECK_T, T1)
        rq(x0, x1, y0, y1, T1)
        cell_node[(16.0, x0, y0)] = node((x0 + 6, y0 + 6, T1), f"pos{k_ + 1}")
    for (x0, y0) in roof_cells:
        for nb in ((x0 + 12, y0), (x0, y0 + 12)):
            if nb in roof_cells:
                link(cell_node[(16.0, x0, y0)], cell_node[(16.0, *nb)])
    # parapets: south face full; north face over hall cells; ends x = +-24 on the south row
    rails = [(-24, 24, -12, -12 + RAIL_T), (-12, 12, 12 - RAIL_T, 12),
             (-24, -24 + RAIL_T, -12, 0), (24 - RAIL_T, 24, -12, 0),
             (-24, -12, -RAIL_T, 0) if False else None]
    for r in rails:
        if r:
            box("Roof", *r, T1, T1 + RAIL_H, "rail")
    # tower bases above the roof are the tower walls (they run to T1 + 3.5)
    # firing positions along the south parapet
    fp = len(roof_cells)
    for x in (-21, -15, -9, -3, 3, 9, 15, 21):
        fp += 1
        n = node((x, -10.5, T1), f"pos{fp}")
        cell = (math.floor((x + 24) / 12) * 12 - 24.0, -12.0)
        link(n, cell_node[(16.0, *cell)])
    # tower roof doors -> roof
    link(o_w[("w", T1)], cell_node[(16.0, -12.0, 0.0)])
    link(o_e[("s", T1)], cell_node[(16.0, 0.0, 0.0)])
    # ground entries: tower city doors, halls
    for o in (o_w[("s", 0.0)], o_e[("w", 0.0)]):
        named.setdefault(in_name(), []).append(o)
    for sgn, o_hall in ((-1, o_w[("w", 0.0)]), (1, o_e[("s", 0.0)])):
        hall = node((sgn * 9.0, 6.0, 0.0))
        door_out = node((sgn * 9.0, 13.5, 0.0), in_name())
        link(door_out, hall); link(hall, o_hall)
        h2 = node((sgn * 9.0, -6.0, 0.0), f"pos{fp + (1 if sgn < 0 else 2)}"); link(hall, h2)
    # hall floors are terrain (Z = 0): no roadway needed

    # ---- blast door leaves (animated: door_l slides -x, door_r slides +x, 6 m each) --------
    for name, x0, x1 in (("door_l", -6.0, 0.0), ("door_r", 0.0, 6.0)):
        door_vis.box(name, x0, x1, DOOR_Y[0], DOOR_Y[1], 0.0, PASS_H, "stub")
        for rib in range(1, 6):
            door_vis.box(name, x0 + 0.2, x1 - 0.2, DOOR_Y[0] - 0.15, DOOR_Y[0], rib * PASS_H / 6 - 0.15, rib * PASS_H / 6 + 0.15, "girder")
        door_geo.box(name, x0, x1, DOOR_Y[0], DOOR_Y[1], 0.0, PASS_H)

    # ---- emit --------------------------------------------------------------------------------
    for key in list(vis.parts):
        vis.emit(C, "LOD_Resolution_0", key, key)
    for key in ("door_l", "door_r"):
        ob = door_vis.emit(C, "LOD_Resolution_0", key, f"Blast_{key}")
        ob.vertex_groups.new(name=key).add(list(range(len(ob.data.vertices))), 1.0, "REPLACE")
    for lod in ("LOD_Geometry", "LOD_FireGeometry", "LOD_ViewGeometry"):
        solid.emit(C, lod, "S", lod, groups=(lod == "LOD_Geometry"))
        for key in ("door_l", "door_r"):
            ob = door_geo.emit(C, lod, key, f"{lod}_{key}")
            ob.vertex_groups.new(name=key).add(list(range(8)), 1.0, "REPLACE")
            if lod == "LOD_Geometry":
                ob.vertex_groups.new(name=f"Component_{key}").add(list(range(8)), 1.0, "REPLACE")
    shadow.emit(C, "LOD_ShadowVolume", "SV", "LOD_ShadowVolume")
    import bmesh
    me = bpy.data.meshes.new("LOD_Roadway"); bm = bmesh.new()
    for q in road:
        bm.faces.new([bm.verts.new(p) for p in q])
    bm.to_mesh(me); bm.free()
    C["LOD_Roadway"].objects.link(bpy.data.objects.new("LOD_Roadway", me))
    me = bpy.data.meshes.new("LOD_Paths"); me.from_pydata(nodes, edges, [])
    ob = bpy.data.objects.new("LOD_Paths", me); C["LOD_Paths"].objects.link(ob)
    for nm, idx in named.items():
        ob.vertex_groups.new(name=nm).add(idx, 1.0, "REPLACE")
    mem = {"door_l_axis_0": (-3.0, -1.5, 4.0), "door_l_axis_1": (-9.0, -1.5, 4.0),
           "door_r_axis_0": (3.0, -1.5, 4.0), "door_r_axis_1": (9.0, -1.5, 4.0),
           "door_trigger": (0.0, 0.0, 1.5)}
    me = bpy.data.meshes.new("LOD_Memory"); me.from_pydata(list(mem.values()), [], [])
    ob = bpy.data.objects.new("LOD_Memory", me); C["LOD_Memory"].objects.link(ob)
    for i, nm in enumerate(mem):
        ob.vertex_groups.new(name=nm).add([i], 1.0, "REPLACE")
    pv = K.Builder()
    pv.box("ground", -90, 90, -90, 90, -0.2, 0.0, "ground")
    pv.box("ground", -6, 6, -90, 90, -0.19, 0.01, "girder")                       # road strip
    pv.box("ground", -2.5, 2.5, -40, -33, 0.0, 2.8, "ramp")                        # MSE-sized box
    for (a, b) in edges:
        pa, pb = Vector(nodes[a]), Vector(nodes[b])
        side = (pb - pa).cross(Vector((0, 0, 1)))
        side = side.normalized() * 0.12 if side.length > 1e-6 else Vector((0.12, 0, 0))
        L_, n_ = Vector((0, 0, 0.3)), Vector((0, 0, 0.12))
        pv.hexa("path_tubes", [tuple(v) for v in (pa + L_ - side, pb + L_ - side, pb + L_ + side, pa + L_ + side,
                                                  pa + L_ - side + n_, pb + L_ - side + n_, pb + L_ + side + n_, pa + L_ + side + n_)], "path")
    pv.emit(C, "PREVIEW_ONLY", "ground", "ground")
    pv.emit(C, "PREVIEW_ONLY", "path_tubes", "path_tubes")
    return dict(C=C, nodes=nodes, edges=edges, named=named, road=road, decks={16.0: set(roof_cells)}, cell_node=cell_node)


def render(outdir):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sh = sc.display.shading
    sh.light, sh.color_type, sh.show_shadows, sh.show_cavity, sh.cavity_type = "STUDIO", "MATERIAL", True, True, "WORLD"
    sc.render.resolution_x, sc.render.resolution_y = 1600, 1000
    w = bpy.data.worlds.new("w"); w.color = (0.08, 0.09, 0.11); sc.world = w
    for n in ("LOD_Geometry", "LOD_FireGeometry", "LOD_ViewGeometry", "LOD_Roadway", "LOD_ShadowVolume", "LOD_Memory", "LOD_Paths"):
        bpy.data.collections[n].hide_render = True
    cd = bpy.data.cameras.new("cam"); cd.clip_end = 3000
    cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam); sc.camera = cam
    tubes = bpy.data.objects["path_tubes"]

    def shot(name, loc, tgt, lens, paths=False, hide=()):
        tubes.hide_render = not paths
        for o in hide:
            bpy.data.objects[o].hide_render = True
        cd.lens = lens
        cam.location = loc
        cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(outdir, name)
        bpy.ops.render.render(write_still=True)
        for o in hide:
            bpy.data.objects[o].hide_render = False

    shot("GATE48_v1_attack_view.png", (38, -78, 14), (0, 0, 7), 32)
    shot("GATE48_v1_city_side.png", (-55, 70, 40), (0, 0, 8), 32)
    shot("GATE48_v1_approach_ground.png", (4, -60, 1.7), (0, 0, 6), 28)
    shot("GATE48_v1_paths.png", (-55, 70, 40), (0, 0, 8), 32, paths=True, hide=("Towers", "Bastions"))
    for nm in ("Blast_door_l", "Blast_door_r"):
        ob = bpy.data.objects[nm]
        ob.location.x += -5.8 if nm.endswith("_l") else 5.8
    shot("GATE48_v1_door_open.png", (4, -60, 1.7), (0, 0, 6), 28)
    for nm in ("Blast_door_l", "Blast_door_r"):
        bpy.data.objects[nm].location.x = 0.0


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    r = build()
    stats, fails = K.checks(r, "GATE48")
    print(stats, "FAIL: " + "; ".join(fails) if fails else "ok")
    if "--render" in argv:
        render(os.path.join(here, argv[argv.index("--render") + 1]))
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(here, "GATE48_greybox_v1.blend"))
    if fails:
        sys.exit(1)


if __name__ == "__main__":
    main()
