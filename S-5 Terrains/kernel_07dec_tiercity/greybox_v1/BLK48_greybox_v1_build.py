"""
BLK48 greybox v1: one 48 x 48 m tier-city block as ONE Arma object (decision D6 (a)),
built for engine tests T1-T4. Grey art only: colours mark what is walkable.

Layout (all AI proposal on Kernel's rulings D3 = 16 m tiers, D4 = 12 m grid, D8 = solid):
    * footprint 48 x 48 m, origin at its centre, ground Z = 0, +Y north;
    * 4 x 4 cells of 12 m; tower core in the NE cell, 56 m tall, switchback stair
      inside with a door onto the decks at each tier;
    * T1 +16 m: 14 cells (all but the core and one light well);
      T2 +32 m: 6 cells (west column + north row); T3 +48 m: 3 cells round the core;
    * decks 1.5 m thick (0.4 plate + 1.1 girders), 14.5 m clear below each;
    * a two-flight ramp off the south side, T0 to T1 at 1:3 (18.4 deg), 6 m wide;
    * two 6 x 6 m bridge stubs (T1 east, T2 north) that meet a neighbour block's stub
      across a 12 m street;
    * 1.1 m solid parapets on every open deck edge.

LODs as collections named for the Arma 3 Object Builder add-on:
    LOD_Resolution_0, LOD_Geometry, LOD_FireGeometry, LOD_ViewGeometry,
    LOD_Roadway, LOD_Paths, LOD_ShadowVolume, LOD_Memory.
PREVIEW_ONLY holds the ground plane, a 1.8 m man and path tubes; never export it.

Run headless:
    blender --background --python BLK48_greybox_v1_build.py -- --out BLK48_greybox_v1.blend [--render previews]
or with the bpy module:  python3 BLK48_greybox_v1_build.py --out ... [--render ...]
"""

import math
import os
import sys

import bpy
import bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree

# ----------------------------------------------------------------------------- numbers
G = 12.0                 # module grid (D4)
TIERS = [16.0, 32.0, 48.0]
DECK_T = 1.5             # deck thickness
PLATE_T = 0.4
RAIL_H, RAIL_T = 1.1, 0.25
CORE = (12.0, 24.0, 12.0, 24.0)   # x0, x1, y0, y1
CORE_TOP = 56.0
WALL_T = 0.5
DOOR_W0, DOOR_W1, DOOR_H = 12.5, 15.0, 2.6
LAND = 2.5               # stair corner landing size
FLIGHT_RISE = 4.0
COL = 1.0                # column size

CELLS = [(-24 + i * G, -24 + j * G) for i in range(4) for j in range(4)]  # SW corners
T1 = [c for c in CELLS if c not in [(12.0, 12.0), (-12.0, -12.0)]]
T2 = [(-24.0, y) for y in (-24.0, -12.0, 0.0, 12.0)] + [(-12.0, 12.0), (0.0, 12.0)]
T3 = [(0.0, 12.0), (12.0, 0.0), (0.0, 0.0)]
DECKS = {16.0: T1, 32.0: T2, 48.0: T3}

# openings in parapets: (tier, edge) -> list of (u0, u1) along the edge
#   edge key: ("E", x, y0) etc. built below per cell
STUBS = [  # tier, x0, x1, y0, y1, open side
    (16.0, 24.0, 30.0, -9.0, -3.0, "E"),
    (32.0, -21.0, -15.0, 24.0, 30.0, "N"),
]
# ramp: flight A east->west at y -36..-30 (0 -> 8), mid landing x -6..0 at 8,
#       flight B west->east at y -30..-24 (8 -> 16), top landing x 24..30, y -30..-18 at 16
RAMP_A = (24.0, 0.0, -36.0, -30.0, 0.0, 8.0)
RAMP_B = (0.0, 24.0, -30.0, -24.0, 8.0, 16.0)
MID_LAND = (-6.0, 0.0, -36.0, -24.0, 8.0)
TOP_LAND = (24.0, 30.0, -30.0, -18.0, 16.0)

COLOURS = {
    "deck": (0.62, 0.64, 0.66, 1), "girder": (0.33, 0.35, 0.38, 1),
    "rail": (0.42, 0.44, 0.47, 1), "core": (0.36, 0.42, 0.50, 1),
    "stair": (0.85, 0.66, 0.26, 1), "ramp": (0.85, 0.66, 0.26, 1),
    "stub": (0.80, 0.42, 0.20, 1), "column": (0.30, 0.31, 0.33, 1),
    "ground": (0.16, 0.17, 0.19, 1), "man": (0.9, 0.9, 0.9, 1),
    "path": (0.2, 0.9, 0.5, 1), "pos": (0.95, 0.3, 0.3, 1),
}


# ----------------------------------------------------------------------------- helpers
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def coll(name, parent=None):
    c = bpy.data.collections.new(name)
    (parent.children if parent else bpy.context.scene.collection.children).link(c)
    return c


MATS = {}


def mat(key):
    if key not in MATS:
        m = bpy.data.materials.new(key)
        m.diffuse_color = COLOURS[key]
        m.use_nodes = False
        MATS[key] = m
    return MATS[key]


class Builder:
    """Accumulates hexahedra (8 corners) per material into one mesh per (collection, name)."""

    def __init__(self):
        self.parts = {}  # (coll_name, obj_name) -> [(corners, matkey)]

    def hexa(self, cname, oname, corners, mk="deck"):
        self.parts.setdefault((cname, oname), []).append((corners, mk))

    def box(self, cname, oname, x0, x1, y0, y1, z0, z1, mk="deck"):
        x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
        c = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
             (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
        self.hexa(cname, oname, c, mk)

    def build(self, colls, per_component_groups=()):
        objs = {}
        for (cname, oname), items in self.parts.items():
            me = bpy.data.meshes.new(oname)
            bm = bmesh.new()
            keys = []
            groups = []
            for idx, (c, mk) in enumerate(items):
                if mk not in keys:
                    keys.append(mk)
                v = [bm.verts.new(p) for p in c]
                faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
                for f in faces:
                    face = bm.faces.new([v[i] for i in f])
                    face.material_index = keys.index(mk)
                groups.append([vv.index for vv in v] if False else None)
            bm.verts.index_update()
            bm.to_mesh(me)
            bm.free()
            for k in keys:
                me.materials.append(mat(k))
            ob = bpy.data.objects.new(oname, me)
            colls[cname].objects.link(ob)
            if cname in per_component_groups:
                for idx in range(len(items)):
                    vg = ob.vertex_groups.new(name=f"Component{idx + 1:02d}")
                    vg.add(list(range(idx * 8, idx * 8 + 8)), 1.0, "REPLACE")
            objs[(cname, oname)] = ob
        return objs


def slope_slab(x0, x1, y0, y1, z0, z1, t, axis="x"):
    """Inclined slab: top surface rises from z0 at x0 (or y0) to z1 at x1; thickness t."""
    if axis == "x":
        c = [(x0, y0, z0 - t), (x1, y0, z1 - t), (x1, y1, z1 - t), (x0, y1, z0 - t),
             (x0, y0, z0), (x1, y0, z1), (x1, y1, z1), (x0, y1, z0)]
    else:
        c = [(x0, y0, z0 - t), (x1, y0, z0 - t), (x1, y1, z1 - t), (x0, y1, z1 - t),
             (x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)]
    return c


def slope_rail(x0, x1, y0, y1, z0, z1, axis="x"):
    """Parapet riding on a slope: bottom follows z0->z1, height RAIL_H."""
    if axis == "x":
        return [(x0, y0, z0), (x1, y0, z1), (x1, y1, z1), (x0, y1, z0),
                (x0, y0, z0 + RAIL_H), (x1, y0, z1 + RAIL_H), (x1, y1, z1 + RAIL_H), (x0, y1, z0 + RAIL_H)]
    return [(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1),
            (x0, y0, z0 + RAIL_H), (x1, y0, z0 + RAIL_H), (x1, y1, z1 + RAIL_H), (x0, y1, z1 + RAIL_H)]


def subtract(u0, u1, holes):
    segs = [(u0, u1)]
    for h0, h1 in holes:
        out = []
        for a, b in segs:
            if h1 <= a or h0 >= b:
                out.append((a, b))
                continue
            if h0 > a:
                out.append((a, h0))
            if h1 < b:
                out.append((h1, b))
        segs = out
    return [(a, b) for a, b in segs if b - a > 0.05]


# ----------------------------------------------------------------------------- build
def build():
    reset()
    root = coll("BLK48_greybox_v1")
    names = ["LOD_Resolution_0", "LOD_Geometry", "LOD_FireGeometry", "LOD_ViewGeometry",
             "LOD_Roadway", "LOD_Paths", "LOD_ShadowVolume", "LOD_Memory", "PREVIEW_ONLY"]
    C = {n: coll(n, root) for n in names}
    vis, solid, shadow = Builder(), Builder(), Builder()   # solid -> Geometry/Fire/View
    road = []   # roadway quads: list of 4 corners

    def road_quad(x0, x1, y0, y1, z0, z1=None, axis="x"):
        z1 = z0 if z1 is None else z1
        if axis == "x":
            road.append([(x0, y0, z0), (x1, y0, z1), (x1, y1, z1), (x0, y1, z0)])
        else:
            road.append([(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)])

    def is_core(cx, cy):
        return (cx, cy) == (CORE[0], CORE[2])

    # ---- decks ------------------------------------------------------------------
    for T, cells in DECKS.items():
        cellset = set(cells)
        for (cx, cy) in cells:
            x0, x1, y0, y1 = cx, cx + G, cy, cy + G
            vis.box("LOD_Resolution_0", "Decks", x0, x1, y0, y1, T - PLATE_T, T, "deck")
            # girders: perimeter + one cross beam each way
            gz0, gz1 = T - DECK_T, T - PLATE_T
            for gx in (x0 + 0.2, cx + G / 2, x1 - 0.2):
                vis.box("LOD_Resolution_0", "Girders", gx - 0.2, gx + 0.2, y0, y1, gz0, gz1, "girder")
            for gy in (y0 + 0.2, cy + G / 2, y1 - 0.2):
                vis.box("LOD_Resolution_0", "Girders", x0, x1, gy - 0.15, gy + 0.15, gz0 + 0.3, gz1, "girder")
            solid.box("S", "solid", x0, x1, y0, y1, T - DECK_T, T)
            shadow.box("LOD_ShadowVolume", "LOD_ShadowVolume", x0, x1, y0, y1, T - DECK_T, T)
            road_quad(x0, x1, y0, y1, T)
            # parapets on open edges
            edges = {
                "S": ((cx, cy - G), (x0, x1), lambda a, b: (a, b, y0, y0 + RAIL_T)),
                "N": ((cx, cy + G), (x0, x1), lambda a, b: (a, b, y1 - RAIL_T, y1)),
                "W": ((cx - G, cy), (y0, y1), lambda a, b: (x0, x0 + RAIL_T, a, b)),
                "E": ((cx + G, cy), (y0, y1), lambda a, b: (x1 - RAIL_T, x1, a, b)),
            }
            for side, (nb, (u0, u1), place) in edges.items():
                if nb in cellset or (is_core(*nb) and T in DOOR_TIERS.get("W" if side == "E" else "S" if side == "N" else "", [])):
                    continue
                if is_core(*nb):
                    continue  # the core wall closes this edge
                holes = []
                for (sT, sx0, sx1, sy0, sy1, sd) in STUBS:
                    if sT == T and sd == side:
                        if side in "EW" and (sx0 == x1 or sx1 == x0):
                            holes.append((sy0, sy1))
                        if side in "NS" and (sy0 == y1 or sy1 == y0):
                            holes.append((sx0, sx1))
                if T == 16.0 and side == "E" and x1 == TOP_LAND[0]:
                    holes.append((TOP_LAND[2], TOP_LAND[3]))
                for a, b in subtract(u0, u1, holes):
                    bx0, bx1, by0, by1 = place(a, b)
                    vis.box("LOD_Resolution_0", "Parapets", bx0, bx1, by0, by1, T, T + RAIL_H, "rail")
                    solid.box("S", "solid", bx0, bx1, by0, by1, T, T + RAIL_H)

    # ---- bridge stubs -------------------------------------------------------------
    for (T, x0, x1, y0, y1, side) in STUBS:
        vis.box("LOD_Resolution_0", "Bridge_Stubs", x0, x1, y0, y1, T - PLATE_T, T, "stub")
        vis.box("LOD_Resolution_0", "Bridge_Stubs", x0, x1, y0, y1, T - DECK_T, T - PLATE_T, "girder") if False else None
        solid.box("S", "solid", x0, x1, y0, y1, T - 0.8, T)
        shadow.box("LOD_ShadowVolume", "LOD_ShadowVolume", x0, x1, y0, y1, T - 0.8, T)
        road_quad(x0, x1, y0, y1, T)
        # beams under the stub
        if side in "EW":
            for gy in (y0 + 0.3, y1 - 0.3):
                vis.box("LOD_Resolution_0", "Bridge_Stubs", x0, x1, gy - 0.25, gy + 0.25, T - 0.8, T - PLATE_T, "girder")
            rails = [(x0, x1, y0, y0 + RAIL_T), (x0, x1, y1 - RAIL_T, y1)]
        else:
            for gx in (x0 + 0.3, x1 - 0.3):
                vis.box("LOD_Resolution_0", "Bridge_Stubs", gx - 0.25, gx + 0.25, y0, y1, T - 0.8, T - PLATE_T, "girder")
            rails = [(x0, x0 + RAIL_T, y0, y1), (x1 - RAIL_T, x1, y0, y1)]
        for r in rails:
            vis.box("LOD_Resolution_0", "Bridge_Stubs", *r, T, T + RAIL_H, "rail")
            solid.box("S", "solid", *r, T, T + RAIL_H)

    # ---- ramp ---------------------------------------------------------------------
    t = 0.5
    ax0, ax1, ay0, ay1, az0, az1 = RAMP_A          # runs x 24 -> 0
    vis.hexa("LOD_Resolution_0", "Ramp", slope_slab(ax1, ax0, ay0, ay1, az1, az0, t), "ramp")
    solid.hexa("S", "solid", slope_slab(ax1, ax0, ay0, ay1, az1, az0, t))
    road_quad(ax1, ax0, ay0, ay1, az1, az0)
    bx0, bx1, by0, by1, bz0, bz1 = RAMP_B          # runs x 0 -> 24
    vis.hexa("LOD_Resolution_0", "Ramp", slope_slab(bx0, bx1, by0, by1, bz0, bz1, t), "ramp")
    solid.hexa("S", "solid", slope_slab(bx0, bx1, by0, by1, bz0, bz1, t))
    road_quad(bx0, bx1, by0, by1, bz0, bz1)
    for (y0r, y1r) in ((ay0, ay0 + RAIL_T), (ay1 - RAIL_T, ay1)):
        c = slope_rail(ax1, ax0, y0r, y1r, az1, az0)
        vis.hexa("LOD_Resolution_0", "Ramp", c, "rail"); solid.hexa("S", "solid", c)
    for (y0r, y1r) in ((by0, by0 + RAIL_T), (by1 - RAIL_T, by1)):
        c = slope_rail(bx0, bx1, y0r, y1r, bz0, bz1)
        vis.hexa("LOD_Resolution_0", "Ramp", c, "rail"); solid.hexa("S", "solid", c)
    for (x0, x1, y0, y1, z) in (MID_LAND, TOP_LAND):
        vis.box("LOD_Resolution_0", "Ramp", x0, x1, y0, y1, z - t, z, "ramp")
        solid.box("S", "solid", x0, x1, y0, y1, z - t, z)
        road_quad(x0, x1, y0, y1, z)
    m0, m1, my0, my1, mz = MID_LAND
    for r in ((m0, m0 + RAIL_T, my0, my1), (m0, m1, my0, my0 + RAIL_T), (m0, m1, my1 - RAIL_T, my1)):
        vis.box("LOD_Resolution_0", "Ramp", *r, mz, mz + RAIL_H, "rail"); solid.box("S", "solid", *r, mz, mz + RAIL_H)
    l0, l1, ly0, ly1, lz = TOP_LAND
    for r in ((l1 - RAIL_T, l1, ly0, ly1), (l0, l1, ly0, ly0 + RAIL_T), (l0, l1, ly1 - RAIL_T, ly1)):
        vis.box("LOD_Resolution_0", "Ramp", *r, lz, lz + RAIL_H, "rail"); solid.box("S", "solid", *r, lz, lz + RAIL_H)
    # ramp supports
    for (px, py, top) in ((m0 + 0.5, my0 + 0.5, mz - t), (m0 + 0.5, my1 - 0.5, mz - t),
                          (12.0, -33.0, 4.0 - t), (12.0, -27.0, 12.0 - t),
                          (l1 - 0.5, ly0 + 0.5, lz - t), (l1 - 0.5, ly1 - 0.5, lz - t)):
        vis.box("LOD_Resolution_0", "Columns", px - 0.5, px + 0.5, py - 0.5, py + 0.5, 0, top, "column")
        solid.box("S", "solid", px - 0.5, px + 0.5, py - 0.5, py + 0.5, 0, top)

    # ---- columns under decks -------------------------------------------------------
    pts = [(-24 + i * G, -24 + j * G) for i in range(5) for j in range(5)]
    for (px, py) in pts:
        if px >= CORE[0] and py >= CORE[2]:
            continue
        adj = [(px - G, py - G), (px, py - G), (px - G, py), (px, py)]
        levels = [0.0] + [T for T, cells in DECKS.items() if any(a in cells for a in adj)]
        levels = sorted(set(levels))
        cx = min(max(px, -23.5), 23.5)
        cy = min(max(py, -23.5), 23.5)
        for lo, hi in zip(levels, levels[1:]):
            vis.box("LOD_Resolution_0", "Columns", cx - COL / 2, cx + COL / 2, cy - COL / 2, cy + COL / 2, lo, hi - DECK_T, "column")
            solid.box("S", "solid", cx - COL / 2, cx + COL / 2, cy - COL / 2, cy + COL / 2, lo, hi - DECK_T)
            shadow.box("LOD_ShadowVolume", "LOD_ShadowVolume", cx - COL / 2, cx + COL / 2, cy - COL / 2, cy + COL / 2, lo, hi - DECK_T)

    # ---- tower core ------------------------------------------------------------------
    X0, X1, Y0, Y1 = CORE
    door_z = {"W": [0.0] + [T for T in TIERS if (0.0, 12.0) in DECKS[T] or (-12.0, 12.0) in DECKS[T] and False],
              "S": [0.0] + [T for T in TIERS if (12.0, 0.0) in DECKS[T]]}
    door_z["W"] = [0.0] + [T for T in TIERS if (0.0, 12.0) in DECKS[T]]

    def wall(axis, fixed0, fixed1, u0, u1, doors):
        """axis 'y': wall runs along y at x fixed0..fixed1; door strip DOOR_W0..W1."""
        segs = subtract(u0, u1, [(DOOR_W0, DOOR_W1)]) if doors else [(u0, u1)]
        pieces = [(a, b, [(0.0, CORE_TOP)]) for a, b in segs]
        if doors:
            zs = subtract(0.0, CORE_TOP, [(z, z + DOOR_H) for z in doors])
            pieces.append((DOOR_W0, DOOR_W1, zs))
        for a, b, zr in pieces:
            for z0, z1 in zr:
                if axis == "y":
                    bx = (fixed0, fixed1, a, b)
                else:
                    bx = (a, b, fixed0, fixed1)
                vis.box("LOD_Resolution_0", "Core", *bx, z0, z1, "core")
                solid.box("S", "solid", *bx, z0, z1)
                shadow.box("LOD_ShadowVolume", "LOD_ShadowVolume", *bx, z0, z1)
        if doors:
            for z in doors:   # thresholds across the wall
                if axis == "y":
                    road_quad(fixed0 - 0.05, fixed1 + 0.05, DOOR_W0, DOOR_W1, z)
                else:
                    road_quad(DOOR_W0, DOOR_W1, fixed0 - 0.05, fixed1 + 0.05, z)

    wall("y", X0, X0 + WALL_T, Y0, Y1, door_z["W"])           # west, owns the SW/NW corners
    wall("x", Y0, Y0 + WALL_T, X0 + WALL_T, X1, door_z["S"])  # south
    wall("y", X1 - WALL_T, X1, Y0 + WALL_T, Y1, [])           # east
    wall("x", Y1 - WALL_T, Y1, X0 + WALL_T, X1 - WALL_T, [])  # north
    vis.box("LOD_Resolution_0", "Core", X0, X1, Y0, Y1, CORE_TOP, CORE_TOP + 0.5, "core")
    solid.box("S", "solid", X0, X1, Y0, Y1, CORE_TOP, CORE_TOP + 0.5)
    shadow.box("LOD_ShadowVolume", "LOD_ShadowVolume", X0, X1, Y0, Y1, CORE_TOP, CORE_TOP + 0.5)

    # stairs: square spiral round the inside walls, 4 flights of 4 m per tier
    i0, i1 = X0 + WALL_T, X1 - WALL_T          # 12.5 .. 23.5 (11 m inside)
    j0, j1 = Y0 + WALL_T, Y1 - WALL_T
    corners = {"SW": (i0, i0 + LAND, j0, j0 + LAND), "SE": (i1 - LAND, i1, j0, j0 + LAND),
               "NE": (i1 - LAND, i1, j1 - LAND, j1), "NW": (i0, i0 + LAND, j1 - LAND, j1)}
    STEPS = 16
    stair_nodes = []
    for base in [0.0] + TIERS[:-1]:
        seq = [("SW", base), ("SE", base + 4), ("NE", base + 8), ("NW", base + 12)]
        ends = {  # where each flight leaves / reaches a landing (centre line of the flight)
            "SW": [(i0 + LAND, j0 + LAND / 2)], "SE": [(i1 - LAND / 2, j0 + LAND)],
            "NE": [(i1 - LAND, j1 - LAND / 2)], "NW": [(i0 + LAND / 2, j1 - LAND)]}
        arrive = {"SE": (i1 - LAND, j0 + LAND / 2), "NE": (i1 - LAND / 2, j1 - LAND),
                  "NW": (i0 + LAND, j1 - LAND / 2), "SW": (i0 + LAND / 2, j0 + LAND)}
        for k, (cn, z) in enumerate(seq):
            x0, x1, y0, y1 = corners[cn]
            if k > 0 or base > 0:
                stair_nodes.append((*arrive[cn], z))
            vis.box("LOD_Resolution_0", "Stairs", x0, x1, y0, y1, z - 0.3, z, "stair")
            solid.box("S", "solid", x0, x1, y0, y1, z - 0.3, z)
            road_quad(x0, x1, y0, y1, z)
            stair_nodes.append(((x0 + x1) / 2, (y0 + y1) / 2, z))
            stair_nodes.append((*ends[cn][0], z))
        flights = [  # (x0,x1,y0,y1, axis, direction +1/-1, z_start)
            (i0 + LAND, i1 - LAND, j0, j0 + LAND, "x", +1, base),
            (i1 - LAND, i1, j0 + LAND, j1 - LAND, "y", +1, base + 4),
            (i0 + LAND, i1 - LAND, j1 - LAND, j1, "x", -1, base + 8),
            (i0, i0 + LAND, j0 + LAND, j1 - LAND, "y", -1, base + 12),
        ]
        for (x0, x1, y0, y1, ax, d, zs) in flights:
            run = (x1 - x0) if ax == "x" else (y1 - y0)
            for s in range(STEPS):
                a = s / STEPS * run
                b = (s + 1) / STEPS * run
                ztop = zs + (s + 1) * FLIGHT_RISE / STEPS
                if ax == "x":
                    sx0, sx1 = (x0 + a, x0 + b) if d > 0 else (x1 - b, x1 - a)
                    vis.box("LOD_Resolution_0", "Stairs", sx0, sx1, y0, y1, ztop - 0.35, ztop, "stair")
                else:
                    sy0, sy1 = (y0 + a, y0 + b) if d > 0 else (y1 - b, y1 - a)
                    vis.box("LOD_Resolution_0", "Stairs", x0, x1, sy0, sy1, ztop - 0.35, ztop, "stair")
            # roadway: one inclined plane per flight; no Geometry (stairs walk on Roadway only)
            if ax == "x":
                za, zb = (zs, zs + FLIGHT_RISE) if d > 0 else (zs + FLIGHT_RISE, zs)
                road_quad(x0, x1, y0, y1, za, zb, "x")
            else:
                za, zb = (zs, zs + FLIGHT_RISE) if d > 0 else (zs + FLIGHT_RISE, zs)
                road_quad(x0, x1, y0, y1, za, zb, "y")
    # top landing at T3
    stair_nodes.append((i0 + LAND / 2, j0 + LAND, TIERS[-1]))
    x0, x1, y0, y1 = corners["SW"]
    vis.box("LOD_Resolution_0", "Stairs", x0, x1, y0, y1, TIERS[-1] - 0.3, TIERS[-1], "stair")
    solid.box("S", "solid", x0, x1, y0, y1, TIERS[-1] - 0.3, TIERS[-1])
    road_quad(x0, x1, y0, y1, TIERS[-1])
    stair_nodes.append(((x0 + x1) / 2, (y0 + y1) / 2, TIERS[-1]))

    # ---- emit meshes ---------------------------------------------------------------
    vis.build(C)
    # Geometry / Fire / View: same convex components (D8: everything solid)
    for lod in ("LOD_Geometry", "LOD_FireGeometry", "LOD_ViewGeometry"):
        b = Builder()
        b.parts[(lod, lod)] = solid.parts[("S", "solid")]
        b.build(C, per_component_groups=("LOD_Geometry",))
    shadow.build(C)

    me = bpy.data.meshes.new("LOD_Roadway")
    bm = bmesh.new()
    for q in road:
        bm.faces.new([bm.verts.new(p) for p in q])
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new("LOD_Roadway", me)
    C["LOD_Roadway"].objects.link(ob)

    # ---- paths LOD --------------------------------------------------------------------
    nodes, edges, named = [], [], {}

    def node(p, name=None):
        nodes.append(tuple(p))
        i = len(nodes) - 1
        if name:
            named.setdefault(name, []).append(i)
        return i

    def link(a, b):
        edges.append((a, b))

    cell_node = {}
    pos_n = 0
    for T, cells in DECKS.items():
        for (cx, cy) in cells:
            pos_n += 1
            cell_node[(T, cx, cy)] = node((cx + G / 2, cy + G / 2, T), f"pos{pos_n}")
        for (cx, cy) in cells:
            for nb in ((cx + G, cy), (cx, cy + G)):
                if nb in cells:
                    link(cell_node[(T, cx, cy)], cell_node[(T, *nb)])
    # ramp chain
    chain = [node((25.5, -33.0, 0.0), "in1"), node((24.0, -33.0, 0.0)), node((22.0, -33.0, 0.0 + 8 * 2 / 24)), node((2.0, -33.0, 8 - 8 * 2 / 24)),
             node((-3.0, -30.0, 8.0)), node((2.0, -27.0, 8 + 8 * 2 / 24)), node((22.0, -27.0, 16 - 8 * 2 / 24)),
             node((27.0, -27.0, 16.0)), node((27.0, -21.0, 16.0)), cell_node[(16.0, 12.0, -24.0)]]
    for a, b in zip(chain, chain[1:]):
        link(a, b)
    # stubs
    s1 = node((29.0, -6.0, 16.0)); link(s1, cell_node[(16.0, 12.0, -12.0)])
    s2 = node((-18.0, 29.0, 32.0)); link(s2, cell_node[(32.0, -24.0, 12.0)])
    # stairs: spiral chain, with flight mid-points
    sn = [node(p) for p in stair_nodes]
    for a, b in zip(sn, sn[1:]):
        link(a, b)
    # doors: outside node -> landing node at each tier
    swl = {round(nodes[i][2], 3): i for i in sn if abs(nodes[i][0] - (i0 + LAND / 2)) < 0.01 and abs(nodes[i][1] - (j0 + LAND / 2)) < 0.01}
    in_n = 1
    for side, zs in door_z.items():
        for z in zs:
            mid = (DOOR_W0 + DOOR_W1) / 2
            if side == "W":
                out = (X0 - 1.0, mid, z)
                cell = (0.0, 12.0)
            else:
                out = (mid, Y0 - 1.0, z)
                cell = (12.0, 0.0)
            name = None
            if z == 0.0:
                in_n += 1
                name = f"in{in_n}"
            o = node(out, name)
            link(o, swl[round(z, 3)])
            if z > 0:
                link(o, cell_node[(z, *cell)])
    me = bpy.data.meshes.new("LOD_Paths")
    me.from_pydata(nodes, edges, [])
    ob = bpy.data.objects.new("LOD_Paths", me)
    C["LOD_Paths"].objects.link(ob)
    for name, idx in named.items():
        vg = ob.vertex_groups.new(name=name)
        vg.add(idx, 1.0, "REPLACE")

    # ---- memory LOD: lamp points under each deck cell ---------------------------------
    pts, mem_names = [], []
    k = 0
    for T, cells in DECKS.items():
        for (cx, cy) in cells:
            k += 1
            pts.append((cx + G / 2, cy + G / 2, T - DECK_T - 0.1))
            mem_names.append(f"lamp_{k}")
    me = bpy.data.meshes.new("LOD_Memory")
    me.from_pydata(pts, [], [])
    ob = bpy.data.objects.new("LOD_Memory", me)
    C["LOD_Memory"].objects.link(ob)
    for i, n in enumerate(mem_names):
        ob.vertex_groups.new(name=n).add([i], 1.0, "REPLACE")

    # ---- preview-only props -------------------------------------------------------------
    pv = Builder()
    pv.box("PREVIEW_ONLY", "ground", -80, 80, -80, 80, -0.2, 0.0, "ground")
    for (mx, my, mz) in ((-6.0, 6.0, 16.0), (26.0, -33.0, 0.0), (6.0, 18.0, 32.0), (18.0, 6.0, 48.0), (-30, -10, 0)):
        pv.box("PREVIEW_ONLY", "man_1p8m", mx - 0.25, mx + 0.25, my - 0.15, my + 0.15, mz, mz + 1.8, "man")
    for a, b in edges:
        pa, pb = Vector(nodes[a]), Vector(nodes[b])
        d = (pb - pa)
        n = Vector((0, 0, 0.12))
        side = d.cross(Vector((0, 0, 1)))
        side = side.normalized() * 0.12 if side.length > 1e-6 else Vector((0.12, 0, 0))
        lift = Vector((0, 0, 0.3))
        c = [pa + lift - side, pb + lift - side, pb + lift + side, pa + lift + side,
             pa + lift - side + n, pb + lift - side + n, pb + lift + side + n, pa + lift + side + n]
        pv.hexa("PREVIEW_ONLY", "path_tubes", [tuple(v) for v in c], "path")
    pv.build(C)
    return C, nodes, edges, named, road


# ----------------------------------------------------------------------------- checks
def checks(C, nodes, edges, named, road):
    rep = []
    # roadway under every path edge (sampled), and every path node
    rv = [p for q in road for p in q]
    rf = [[i * 4 + k for k in range(4)] for i in range(len(road))]
    bvh = BVHTree.FromPolygons(rv, rf)
    bad = []
    for a, b in edges:
        pa, pb = Vector(nodes[a]), Vector(nodes[b])
        for s in range(11):
            p = pa.lerp(pb, s / 10)
            if p.z < 0.01:   # on terrain
                continue
            hit = bvh.ray_cast(p + Vector((0, 0, 0.5)), Vector((0, 0, -1)), 1.0)
            if hit[0] is None:
                bad.append((a, b, tuple(round(c, 2) for c in p)))
                break
    rep.append(f"path edges: {len(edges)}, nodes: {len(nodes)}, named: {sorted(named)[:3]}... "
               f"({sum(1 for n in named if n.startswith('pos'))} pos, {sum(1 for n in named if n.startswith('in'))} in)")
    rep.append(f"path edges with a sample point not over Roadway: {len(bad)}" + (f" e.g. {bad[:3]}" if bad else ""))
    # connectivity
    adj = {i: set() for i in range(len(nodes))}
    for a, b in edges:
        adj[a].add(b); adj[b].add(a)
    seen, stack = set(), [named["in1"][0]]
    while stack:
        i = stack.pop()
        if i in seen:
            continue
        seen.add(i); stack.extend(adj[i])
    rep.append(f"path nodes reachable from in1: {len(seen)} / {len(nodes)}")
    # max slope on path edges
    ms = 0.0
    for a, b in edges:
        pa, pb = Vector(nodes[a]), Vector(nodes[b])
        h = math.hypot(pb.x - pa.x, pb.y - pa.y)
        if h > 0:
            ms = max(ms, math.degrees(math.atan2(abs(pb.z - pa.z), h)))
    rep.append(f"steepest path edge: {ms:.1f} deg")
    # sizes
    def tris(o):
        return sum(len(p.vertices) - 2 for p in o.data.polygons)
    vis = sum(tris(o) for o in C["LOD_Resolution_0"].all_objects)
    geo = bpy.data.objects["LOD_Geometry"]
    rep.append(f"LOD_Resolution_0 triangles: {vis}")
    rep.append(f"LOD_Geometry convex components: {len(geo.vertex_groups)} (boxes / prisms, convex by construction)")
    rep.append(f"LOD_Roadway faces: {len(road)}")
    rep.append(f"LOD_ShadowVolume triangles: {tris(bpy.data.objects['LOD_ShadowVolume'])}")
    # bounds and radius of the exported object (no preview)
    xs, ys, zs = [], [], []
    for c in ("LOD_Resolution_0", "LOD_Geometry"):
        for o in C[c].all_objects:
            for v in o.data.vertices:
                xs.append(v.co.x); ys.append(v.co.y); zs.append(v.co.z)
    rep.append(f"bounds x {min(xs):.1f}..{max(xs):.1f}, y {min(ys):.1f}..{max(ys):.1f}, z {min(zs):.1f}..{max(zs):.1f}")
    cx, cy, cz = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (min(zs) + max(zs)) / 2
    r = max(math.dist((cx, cy, cz), (x, y, z)) for x, y, z in zip(xs, ys, zs))
    rep.append(f"bounding sphere radius about {r:.1f} m")
    return rep


# ----------------------------------------------------------------------------- render
def render(outdir):
    os.makedirs(outdir, exist_ok=True)
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light = "STUDIO"
    sc.display.shading.color_type = "MATERIAL"
    sc.display.shading.show_shadows = True
    sc.display.shading.show_cavity = True
    sc.display.shading.cavity_type = "WORLD"
    sc.render.resolution_x, sc.render.resolution_y = 1600, 1000
    sc.render.film_transparent = False
    world = bpy.data.worlds.new("w"); sc.world = world
    world.color = (0.08, 0.09, 0.11)
    # hide non-visual LODs
    for n in ("LOD_Geometry", "LOD_FireGeometry", "LOD_ViewGeometry", "LOD_Roadway", "LOD_ShadowVolume", "LOD_Memory", "LOD_Paths"):
        bpy.data.collections[n].hide_render = True
    tubes = bpy.data.objects["path_tubes"]
    cam_d = bpy.data.cameras.new("cam")
    cam_d.clip_end = 3000.0
    cam = bpy.data.objects.new("cam", cam_d)
    sc.collection.objects.link(cam); sc.camera = cam

    def shot(name, loc, target, lens=35, ortho=None, show_paths=False, hide=()):
        tubes.hide_render = not show_paths
        for o in hide:
            o.hide_render = True
        cam.location = loc
        d = Vector(target) - Vector(loc)
        cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        if ortho:
            cam_d.type = "ORTHO"; cam_d.ortho_scale = ortho
        else:
            cam_d.type = "PERSP"; cam_d.lens = lens
        sc.render.filepath = os.path.join(outdir, name)
        bpy.ops.render.render(write_still=True)
        for o in hide:
            o.hide_render = False

    shot("BLK48_v1_se34.png", (95, -110, 75), (0, -4, 20), lens=32)
    shot("BLK48_v1_nw34.png", (-95, 100, 80), (0, 0, 22), lens=32)
    shot("BLK48_v1_street_under_T1.png", (-20, -20, 1.7), (20, 4, 7), lens=16)
    shot("BLK48_v1_top.png", (0, -3, 200), (0, -3, 0), ortho=78)
    # paths: hide decks/girders/parapets/stairs so the route network shows
    hide = [o for o in bpy.data.collections["LOD_Resolution_0"].all_objects if o.name in ("Parapets", "Core")]
    shot("BLK48_v1_paths_se34.png", (95, -110, 75), (0, -4, 20), lens=32, show_paths=True, hide=hide)


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    out = argv[argv.index("--out") + 1] if "--out" in argv else "BLK48_greybox_v1.blend"
    C, nodes, edges, named, road = build()
    for line in checks(C, nodes, edges, named, road):
        print(line)
    if "--render" in argv:
        render(argv[argv.index("--render") + 1])
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(out))
    print("saved", out)


DOOR_TIERS = {}

if __name__ == "__main__":
    main()
