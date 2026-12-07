"""
BLK48 greybox v2: builds any of the ten block layouts in blk48_variants_v2.py as ONE
Arma object each (D6 (a)), grey art only, with the same LODs as v1:
    LOD_Resolution_0, LOD_Geometry, LOD_FireGeometry, LOD_ViewGeometry,
    LOD_Roadway, LOD_Paths, LOD_ShadowVolume, LOD_Memory   (+ PREVIEW_ONLY, never export)

Fixed by Kernel: 12 m grid (D4), 16 m tiers (D3), solid surfaces (D8), 48 m blocks (D11).
New in v2: layouts from a table; T4 (+64 m); open scaffold stairs (one tier each, 34 deg);
sloped Geometry under every stair flight (v1 had none, so players could walk into the
underside); a checker that fails the build if any deck cell cannot be reached.

Run (bpy module or Blender):
    python3 BLK48_greybox_v2_build.py --variant A_atrium --out blends/BLK48_A_atrium_v2.blend [--render previews]
    python3 BLK48_greybox_v2_build.py --all --render previews     (all ten, plus contact sheet)
"""

import math
import os
import sys

import bpy
import bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blk48_variants_v2 import VARIANTS, cells  # noqa: E402

G = 12.0
DECK_T, PLATE_T = 1.5, 0.4
RAIL_H, RAIL_T = 1.1, 0.25
CORE = (12.0, 24.0, 12.0, 24.0)
WALL_T = 0.5
DOOR_W0, DOOR_W1, DOOR_H = 12.5, 15.0, 2.6
LAND = 2.5
COL = 1.0
STAIR_W = 3.0           # scaffold stair width
STAIR_OFF = 1.0         # strip starts this far in from the cell's west/south line
RAMP_A = (24.0, 0.0, -36.0, -30.0, 0.0, 8.0)
RAMP_B = (0.0, 24.0, -30.0, -24.0, 8.0, 16.0)
MID_LAND = (-6.0, 0.0, -36.0, -24.0, 8.0)
TOP_LAND = (24.0, 30.0, -30.0, -18.0, 16.0)

COLOURS = {
    "deck": (0.62, 0.64, 0.66, 1), "girder": (0.33, 0.35, 0.38, 1), "rail": (0.42, 0.44, 0.47, 1),
    "core": (0.36, 0.42, 0.50, 1), "stair": (0.85, 0.66, 0.26, 1), "ramp": (0.85, 0.66, 0.26, 1),
    "stub": (0.80, 0.42, 0.20, 1), "column": (0.30, 0.31, 0.33, 1), "ground": (0.16, 0.17, 0.19, 1),
    "man": (0.9, 0.9, 0.9, 1), "path": (0.2, 0.9, 0.5, 1),
}
DIRS = {"N": (0, 1), "S": (0, -1), "E": (1, 0), "W": (-1, 0)}


def cxy(col, row):
    return -24.0 + col * G, -24.0 + row * G


# ----------------------------------------------------------------------------- helpers
MATS = {}


def mat(key):
    if key not in MATS or MATS[key].name not in bpy.data.materials:
        m = bpy.data.materials.new(key)
        m.diffuse_color = COLOURS[key]
        MATS[key] = m
    return MATS[key]


def coll(name, parent=None):
    c = bpy.data.collections.new(name)
    (parent.children if parent else bpy.context.scene.collection.children).link(c)
    return c


FACES = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]


class Builder:
    def __init__(self):
        self.parts = {}

    def hexa(self, key, corners, mk="deck"):
        self.parts.setdefault(key, []).append((corners, mk))

    def box(self, key, x0, x1, y0, y1, z0, z1, mk="deck"):
        x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
        self.hexa(key, [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
                        (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], mk)

    def emit(self, colls, cname, key, oname, groups=False):
        items = self.parts.get(key, [])
        if not items:
            return None
        me = bpy.data.meshes.new(oname)
        bm = bmesh.new()
        keys = []
        for c, mk in items:
            if mk not in keys:
                keys.append(mk)
            v = [bm.verts.new(p) for p in c]
            for f in FACES:
                bm.faces.new([v[i] for i in f]).material_index = keys.index(mk)
        bm.to_mesh(me); bm.free()
        for k in keys:
            me.materials.append(mat(k))
        ob = bpy.data.objects.new(oname, me)
        colls[cname].objects.link(ob)
        if groups:
            for i in range(len(items)):
                ob.vertex_groups.new(name=f"Component{i + 1:02d}").add(list(range(i * 8, i * 8 + 8)), 1.0, "REPLACE")
        return ob


def slope_slab(x0, x1, y0, y1, z0, z1, t, axis):
    """top rises from z0 at the low-coordinate end to z1 at the high end."""
    if axis == "x":
        return [(x0, y0, z0 - t), (x1, y0, z1 - t), (x1, y1, z1 - t), (x0, y1, z0 - t),
                (x0, y0, z0), (x1, y0, z1), (x1, y1, z1), (x0, y1, z0)]
    return [(x0, y0, z0 - t), (x1, y0, z0 - t), (x1, y1, z1 - t), (x0, y1, z1 - t),
            (x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)]


def slope_rail(x0, x1, y0, y1, z0, z1, axis):
    b = slope_slab(x0, x1, y0, y1, z0, z1, 0.0, axis)[4:]
    return b + [(x, y, z + RAIL_H) for (x, y, z) in b]


def subtract(u0, u1, holes):
    segs = [(u0, u1)]
    for h0, h1 in holes:
        out = []
        for a, b in segs:
            if h1 <= a or h0 >= b:
                out.append((a, b)); continue
            if h0 > a:
                out.append((a, h0))
            if h1 < b:
                out.append((h1, b))
        segs = out
    return [(a, b) for a, b in segs if b - a > 0.05]


# ----------------------------------------------------------------------------- build
def build(vname):
    V = VARIANTS[vname]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MATS.clear()
    decks = {T: cells(plan) for T, plan in V["T"].items()}
    tiers = sorted(decks)
    top = tiers[-1]
    core_top = top + 8.0
    for T, cs in decks.items():
        assert (3, 3) not in cs, f"{vname}: deck on the core cell at {T}"

    root = coll(f"BLK48_{vname}_v2")
    names = ["LOD_Resolution_0", "LOD_Geometry", "LOD_FireGeometry", "LOD_ViewGeometry",
             "LOD_Roadway", "LOD_Paths", "LOD_ShadowVolume", "LOD_Memory", "PREVIEW_ONLY"]
    C = {n: coll(n, root) for n in names}
    vis, solid, shadow = Builder(), Builder(), Builder()
    road = []
    nodes, edges, named = [], [], {}

    def rq(x0, x1, y0, y1, z0, z1=None, axis="x"):
        z1 = z0 if z1 is None else z1
        if axis == "x":
            road.append([(x0, y0, z0), (x1, y0, z1), (x1, y1, z1), (x0, y1, z0)])
        else:
            road.append([(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)])

    def S(*a, mk="deck"):            # solid (geometry/fire/view)
        solid.box("S", *a)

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

    # ---- scaffold stairs: geometry of strips + parapet holes they need --------------
    holes = {}   # (T, col, row, side) -> [(u0, u1)]
    stair_specs = []
    for (T, col, row, d) in V["stairs"]:
        dx, dy = DIRS[d]
        A, B, Cc = (col, row), (col + dx, row + dy), (col + 2 * dx, row + 2 * dy)
        up = T + 16.0
        assert Cc in decks[up], f"{vname}: stair {d} from {A} lands on no deck"
        assert A not in decks.get(up, set()) and B not in decks.get(up, set()), f"{vname}: stair hole covered"
        if T > 0:
            assert A in decks[T], f"{vname}: stair foot {A} has no deck at {T}"
        ax0, ay0 = cxy(*A)
        if d in "NS":
            s0, s1 = ax0 + STAIR_OFF, ax0 + STAIR_OFF + STAIR_W
            if d == "N":
                u_lo, u_hi = ay0 + 0.5, ay0 + 2 * G           # foot at u_lo
            else:
                u_lo, u_hi = ay0 + G - 2 * G, ay0 + G - 0.5   # foot at u_hi
            side_c = "S" if d == "N" else "N"
        else:
            s0, s1 = ay0 + STAIR_OFF, ay0 + STAIR_OFF + STAIR_W
            if d == "E":
                u_lo, u_hi = ax0 + 0.5, ax0 + 2 * G
            else:
                u_lo, u_hi = ax0 + G - 2 * G, ax0 + G - 0.5
            side_c = "W" if d == "E" else "E"
        holes.setdefault((up, *Cc, side_c), []).append((s0, s1))
        stair_specs.append((T, up, d, s0, s1, u_lo, u_hi, A, Cc))

    # ---- decks ---------------------------------------------------------------------
    for T, cs in decks.items():
        for (col, row) in cs:
            x0, y0 = cxy(col, row); x1, y1 = x0 + G, y0 + G
            vis.box("Decks", x0, x1, y0, y1, T - PLATE_T, T, "deck")
            for gx in (x0 + 0.2, x0 + G / 2, x1 - 0.2):
                vis.box("Girders", gx - 0.2, gx + 0.2, y0, y1, T - DECK_T, T - PLATE_T, "girder")
            for gy in (y0 + 0.2, y0 + G / 2, y1 - 0.2):
                vis.box("Girders", x0, x1, gy - 0.15, gy + 0.15, T - DECK_T + 0.3, T - PLATE_T, "girder")
            S(x0, x1, y0, y1, T - DECK_T, T)
            shadow.box("SV", x0, x1, y0, y1, T - DECK_T, T)
            rq(x0, x1, y0, y1, T)
            sides = {"S": ((col, row - 1), (x0, x1), lambda a, b: (a, b, y0, y0 + RAIL_T)),
                     "N": ((col, row + 1), (x0, x1), lambda a, b: (a, b, y1 - RAIL_T, y1)),
                     "W": ((col - 1, row), (y0, y1), lambda a, b: (x0, x0 + RAIL_T, a, b)),
                     "E": ((col + 1, row), (y0, y1), lambda a, b: (x1 - RAIL_T, x1, a, b))}
            for side, (nb, (u0, u1), place) in sides.items():
                if nb in cs or nb == (3, 3):
                    continue
                h = list(holes.get((T, col, row, side), []))
                for (sT, sside, idx) in V["stubs"]:
                    if sT != T or sside != side:
                        continue
                    edge_cell = {"W": (0, idx), "E": (3, idx), "S": (idx, 0), "N": (idx, 3)}[side]
                    if edge_cell == (col, row):
                        m = (y0 if side in "EW" else x0) + G / 2
                        h.append((m - 3, m + 3))
                if V["ramp"] and T == 16.0 and (col, row) == (3, 0) and side == "E":
                    h.append((TOP_LAND[2], TOP_LAND[3]))
                for a, b in subtract(u0, u1, h):
                    bx = place(a, b)
                    vis.box("Parapets", *bx, T, T + RAIL_H, "rail")
                    S(*bx, T, T + RAIL_H)

    # ---- stubs --------------------------------------------------------------------------
    stub_nodes = []
    for (T, side, idx) in V["stubs"]:
        col, row = {"W": (0, idx), "E": (3, idx), "S": (idx, 0), "N": (idx, 3)}[side]
        assert (col, row) in decks[T], f"{vname}: stub {side}{idx} at {T} has no deck"
        x0, y0 = cxy(col, row)
        if side in "EW":
            m = y0 + G / 2
            sx0, sx1 = (24.0, 30.0) if side == "E" else (-30.0, -24.0)
            sy0, sy1 = m - 3, m + 3
            rails = [(sx0, sx1, sy0, sy0 + RAIL_T), (sx0, sx1, sy1 - RAIL_T, sy1)]
            beams = [(sx0, sx1, sy0 + 0.05, sy0 + 0.55), (sx0, sx1, sy1 - 0.55, sy1 - 0.05)]
            end = ((sx1 - 1.0) if side == "E" else (sx0 + 1.0), m)
        else:
            m = x0 + G / 2
            sy0, sy1 = (24.0, 30.0) if side == "N" else (-30.0, -24.0)
            sx0, sx1 = m - 3, m + 3
            rails = [(sx0, sx0 + RAIL_T, sy0, sy1), (sx1 - RAIL_T, sx1, sy0, sy1)]
            beams = [(sx0 + 0.05, sx0 + 0.55, sy0, sy1), (sx1 - 0.55, sx1 - 0.05, sy0, sy1)]
            end = (m, (sy1 - 1.0) if side == "N" else (sy0 + 1.0))
        vis.box("Bridge_Stubs", sx0, sx1, sy0, sy1, T - PLATE_T, T, "stub")
        for b in beams:
            vis.box("Bridge_Stubs", *b, T - 0.8, T - PLATE_T, "girder")
        S(sx0, sx1, sy0, sy1, T - 0.8, T)
        shadow.box("SV", sx0, sx1, sy0, sy1, T - 0.8, T)
        rq(sx0, sx1, sy0, sy1, T)
        for r in rails:
            vis.box("Bridge_Stubs", *r, T, T + RAIL_H, "rail")
            S(*r, T, T + RAIL_H)
        stub_nodes.append((T, (col, row), end))

    # ---- ground ramp ------------------------------------------------------------------
    if V["ramp"]:
        assert (3, 0) in decks[16.0], f"{vname}: ramp needs deck at col 3 row 0"
        t = 0.5
        ax0, ax1, ay0, ay1, az0, az1 = RAMP_A
        bx0, bx1, by0, by1, bz0, bz1 = RAMP_B
        for c in (slope_slab(0.0, 24.0, ay0, ay1, 8.0, 0.0, t, "x"), slope_slab(bx0, bx1, by0, by1, bz0, bz1, t, "x")):
            vis.hexa("Ramp", c, "ramp"); solid.hexa("S", c)
        rq(0.0, 24.0, ay0, ay1, 8.0, 0.0); rq(bx0, bx1, by0, by1, bz0, bz1)
        for (y0r, y1r) in ((ay0, ay0 + RAIL_T), (ay1 - RAIL_T, ay1)):
            c = slope_rail(0.0, 24.0, y0r, y1r, 8.0, 0.0, "x"); vis.hexa("Ramp", c, "rail"); solid.hexa("S", c)
        for (y0r, y1r) in ((by0, by0 + RAIL_T), (by1 - RAIL_T, by1)):
            c = slope_rail(bx0, bx1, y0r, y1r, bz0, bz1, "x"); vis.hexa("Ramp", c, "rail"); solid.hexa("S", c)
        for (x0, x1, y0, y1, z) in (MID_LAND, TOP_LAND):
            vis.box("Ramp", x0, x1, y0, y1, z - t, z, "ramp"); S(x0, x1, y0, y1, z - t, z); rq(x0, x1, y0, y1, z)
        m0, m1, my0, my1, mz = MID_LAND
        for r in ((m0, m0 + RAIL_T, my0, my1), (m0, m1, my0, my0 + RAIL_T), (m0, m1, my1 - RAIL_T, my1)):
            vis.box("Ramp", *r, mz, mz + RAIL_H, "rail"); S(*r, mz, mz + RAIL_H)
        l0, l1, ly0, ly1, lz = TOP_LAND
        for r in ((l1 - RAIL_T, l1, ly0, ly1), (l0, l1, ly0, ly0 + RAIL_T), (l0, l1, ly1 - RAIL_T, ly1)):
            vis.box("Ramp", *r, lz, lz + RAIL_H, "rail"); S(*r, lz, lz + RAIL_H)
        for (px, py, tz) in ((m0 + 0.5, my0 + 0.5, mz - t), (m0 + 0.5, my1 - 0.5, mz - t), (12.0, -33.0, 4.0 - t),
                             (12.0, -27.0, 12.0 - t), (l1 - 0.5, ly0 + 0.5, lz - t), (l1 - 0.5, ly1 - 0.5, lz - t)):
            vis.box("Columns", px - 0.5, px + 0.5, py - 0.5, py + 0.5, 0, tz, "column"); S(px - 0.5, px + 0.5, py - 0.5, py + 0.5, 0, tz)
        chain = [node((25.5, -33.0, 0.0), in_name()), node((24.0, -33.0, 0.0)), node((22.0, -33.0, 2 / 3)),
                 node((2.0, -33.0, 8 - 2 / 3)), node((-3.0, -30.0, 8.0)), node((2.0, -27.0, 8 + 2 / 3)),
                 node((22.0, -27.0, 16 - 2 / 3)), node((27.0, -27.0, 16.0)), node((27.0, -21.0, 16.0))]
        for a, b in zip(chain, chain[1:]):
            link(a, b)
        ramp_top = chain[-1]
    # ---- columns ----------------------------------------------------------------------
    for i in range(5):
        for j in range(5):
            px, py = -24 + i * G, -24 + j * G
            if px >= CORE[0] and py >= CORE[2]:
                continue
            adj = [(i - 1, j - 1), (i, j - 1), (i - 1, j), (i, j)]
            levels = sorted({0.0} | {T for T, cs in decks.items() if any(a in cs for a in adj)})
            cx, cy = min(max(px, -23.5), 23.5), min(max(py, -23.5), 23.5)
            for lo, hi in zip(levels, levels[1:]):
                b = (cx - COL / 2, cx + COL / 2, cy - COL / 2, cy + COL / 2, lo, hi - DECK_T)
                vis.box("Columns", *b, "column"); S(*b); shadow.box("SV", *b)

    # ---- tower core ----------------------------------------------------------------------
    X0, X1, Y0, Y1 = CORE
    door_z = {"W": [0.0] + [T for T in tiers if (2, 3) in decks[T]],
              "S": [0.0] + [T for T in tiers if (3, 2) in decks[T]]}

    def wall(axis, f0, f1, u0, u1, doors):
        segs = subtract(u0, u1, [(DOOR_W0, DOOR_W1)]) if doors else [(u0, u1)]
        pieces = [(a, b, [(0.0, core_top)]) for a, b in segs]
        if doors:
            pieces.append((DOOR_W0, DOOR_W1, subtract(0.0, core_top, [(z, z + DOOR_H) for z in doors])))
        for a, b, zr in pieces:
            for z0, z1 in zr:
                bx = (f0, f1, a, b) if axis == "y" else (a, b, f0, f1)
                vis.box("Core", *bx, z0, z1, "core"); S(*bx, z0, z1); shadow.box("SV", *bx, z0, z1)
        for z in doors:
            if axis == "y":
                rq(f0 - 0.05, f1 + 0.05, DOOR_W0, DOOR_W1, z)
            else:
                rq(DOOR_W0, DOOR_W1, f0 - 0.05, f1 + 0.05, z)

    wall("y", X0, X0 + WALL_T, Y0, Y1, door_z["W"])
    wall("x", Y0, Y0 + WALL_T, X0 + WALL_T, X1, door_z["S"])
    wall("y", X1 - WALL_T, X1, Y0 + WALL_T, Y1, [])
    wall("x", Y1 - WALL_T, Y1, X0 + WALL_T, X1 - WALL_T, [])
    vis.box("Core", X0, X1, Y0, Y1, core_top, core_top + 0.5, "core")
    S(X0, X1, Y0, Y1, core_top, core_top + 0.5); shadow.box("SV", X0, X1, Y0, Y1, core_top, core_top + 0.5)

    i0, i1, j0, j1 = X0 + WALL_T, X1 - WALL_T, Y0 + WALL_T, Y1 - WALL_T
    corners = {"SW": (i0, i0 + LAND, j0, j0 + LAND), "SE": (i1 - LAND, i1, j0, j0 + LAND),
               "NE": (i1 - LAND, i1, j1 - LAND, j1), "NW": (i0, i0 + LAND, j1 - LAND, j1)}
    leave = {"SW": (i0 + LAND, j0 + LAND / 2), "SE": (i1 - LAND / 2, j0 + LAND),
             "NE": (i1 - LAND, j1 - LAND / 2), "NW": (i0 + LAND / 2, j1 - LAND)}
    arrive = {"SE": (i1 - LAND, j0 + LAND / 2), "NE": (i1 - LAND / 2, j1 - LAND),
              "NW": (i0 + LAND, j1 - LAND / 2), "SW": (i0 + LAND / 2, j0 + LAND)}
    landing_node = {}
    prev = None
    bases = [0.0] + [T for T in tiers if T < top]
    for base in bases:
        seq = [("SW", base), ("SE", base + 4), ("NE", base + 8), ("NW", base + 12)]
        for k, (cn, z) in enumerate(seq):
            x0, x1, y0, y1 = corners[cn]
            vis.box("Stairs", x0, x1, y0, y1, z - 0.3, z, "stair"); S(x0, x1, y0, y1, z - 0.3, z); rq(x0, x1, y0, y1, z)
            if k > 0 or base > 0:
                a = node((*arrive[cn], z)); link(prev, a); prev = a
            c = node(((x0 + x1) / 2, (y0 + y1) / 2, z))
            if prev is not None:
                link(prev, c)
            if k == 0:
                landing_node[base] = c
            lv = node((*leave[cn], z)); link(c, lv); prev = lv
        flights = [(i0 + LAND, i1 - LAND, j0, j0 + LAND, "x", +1, base), (i1 - LAND, i1, j0 + LAND, j1 - LAND, "y", +1, base + 4),
                   (i0 + LAND, i1 - LAND, j1 - LAND, j1, "x", -1, base + 8), (i0, i0 + LAND, j0 + LAND, j1 - LAND, "y", -1, base + 12)]
        for (x0, x1, y0, y1, ax, d, zs) in flights:
            run = (x1 - x0) if ax == "x" else (y1 - y0)
            for s in range(16):
                a, b = s / 16 * run, (s + 1) / 16 * run
                zt = zs + (s + 1) * 0.25
                if ax == "x":
                    sx0, sx1 = (x0 + a, x0 + b) if d > 0 else (x1 - b, x1 - a)
                    vis.box("Stairs", sx0, sx1, y0, y1, zt - 0.35, zt, "stair")
                else:
                    sy0, sy1 = (y0 + a, y0 + b) if d > 0 else (y1 - b, y1 - a)
                    vis.box("Stairs", x0, x1, sy0, sy1, zt - 0.35, zt, "stair")
            za, zb = (zs, zs + 4) if d > 0 else (zs + 4, zs)
            rq(x0, x1, y0, y1, za, zb, ax)
            solid.hexa("S", slope_slab(x0, x1, y0, y1, za - 0.1, zb - 0.1, 0.4, ax))
    x0, x1, y0, y1 = corners["SW"]
    vis.box("Stairs", x0, x1, y0, y1, top - 0.3, top, "stair"); S(x0, x1, y0, y1, top - 0.3, top); rq(x0, x1, y0, y1, top)
    a = node((*arrive["SW"], top)); link(prev, a)
    c = node(((x0 + x1) / 2, (y0 + y1) / 2, top)); link(a, c); landing_node[top] = c

    # ---- scaffold stairs (visual, roadway, sloped geometry, rails, paths) --------------
    for (T, up, d, s0, s1, u_lo, u_hi, A, Cc) in stair_specs:
        axis = "y" if d in "NS" else "x"
        rising = d in "NE"                       # rises toward the high coordinate
        za, zb = (T, up) if rising else (up, T)
        if axis == "y":
            box_xy = (s0, s1, u_lo, u_hi)
        else:
            box_xy = (u_lo, u_hi, s0, s1)
        rq(*box_xy, za, zb, axis)
        solid.hexa("S", slope_slab(*box_xy, za - 0.1, zb - 0.1, 0.4, axis))
        n = 64
        run = u_hi - u_lo
        for s in range(n):
            a, b = s / n * run, (s + 1) / n * run
            zt = T + (s + 1) * 16.0 / n
            lo, hi = (u_lo + a, u_lo + b) if rising else (u_hi - b, u_hi - a)
            bx = (s0, s1, lo, hi) if axis == "y" else (lo, hi, s0, s1)
            vis.box("Stairs", *bx, zt - 0.35, zt, "stair")
        for (r0, r1) in ((s0 - RAIL_T, s0), (s1, s1 + RAIL_T)):
            c = slope_rail(r0, r1, u_lo, u_hi, za, zb, axis) if axis == "y" else slope_rail(u_lo, u_hi, r0, r1, za, zb, axis)
            vis.hexa("Stairs", c, "rail"); solid.hexa("S", c)
        mid = (s0 + s1) / 2
        foot_u = u_lo if rising else u_hi
        top_u = u_hi if rising else u_lo
        sign = 1 if rising else -1

        def P(u, z):
            return (mid, u, z) if axis == "y" else (u, mid, z)
        f = node(P(foot_u, T), in_name() if T == 0 else None)
        t_ = node(P(top_u, up))
        link(f, t_)
        e = node(P(top_u + sign * 1.0, up)); link(t_, e)
        stub_nodes.append(("stairfoot", A, f, T))
        stub_nodes.append(("stairtop", Cc, e, up))

    # ---- paths: deck cells -----------------------------------------------------------
    cell_node = {}
    pos = 0
    for T in tiers:
        for (col, row) in sorted(decks[T]):
            pos += 1
            x0, y0 = cxy(col, row)
            cell_node[(T, col, row)] = node((x0 + G / 2, y0 + G / 2, T), f"pos{pos}")
        for (col, row) in decks[T]:
            for nb in ((col + 1, row), (col, row + 1)):
                if nb in decks[T]:
                    link(cell_node[(T, col, row)], cell_node[(T, *nb)])
    for item in stub_nodes:
        if item[0] == "stairfoot":
            _, A, f, T = item
            if T > 0:
                link(f, cell_node[(T, *A)])
        elif item[0] == "stairtop":
            _, Cc, e, up = item
            link(e, cell_node[(up, *Cc)])
        else:
            T, cell, (ex, ey) = item
            link(node((ex, ey, T)), cell_node[(T, *cell)])
    if V["ramp"]:
        link(ramp_top, cell_node[(16.0, 3, 0)])
    for side, zs in door_z.items():
        for z in zs:
            mid = (DOOR_W0 + DOOR_W1) / 2
            out = (X0 - 1.0, mid, z) if side == "W" else (mid, Y0 - 1.0, z)
            o = node(out, in_name() if z == 0 else None)
            link(o, landing_node[z])
            if z > 0:
                link(o, cell_node[(z, *((2, 3) if side == "W" else (3, 2)))])

    # ---- emit --------------------------------------------------------------------------
    for key in list(vis.parts):
        vis.emit(C, "LOD_Resolution_0", key, key)
    for lod in ("LOD_Geometry", "LOD_FireGeometry", "LOD_ViewGeometry"):
        solid.emit(C, lod, "S", lod, groups=(lod == "LOD_Geometry"))
    shadow.emit(C, "LOD_ShadowVolume", "SV", "LOD_ShadowVolume")
    me = bpy.data.meshes.new("LOD_Roadway"); bm = bmesh.new()
    for q in road:
        bm.faces.new([bm.verts.new(p) for p in q])
    bm.to_mesh(me); bm.free()
    C["LOD_Roadway"].objects.link(bpy.data.objects.new("LOD_Roadway", me))
    me = bpy.data.meshes.new("LOD_Paths"); me.from_pydata(nodes, edges, [])
    ob = bpy.data.objects.new("LOD_Paths", me); C["LOD_Paths"].objects.link(ob)
    for nm, idx in named.items():
        ob.vertex_groups.new(name=nm).add(idx, 1.0, "REPLACE")
    pts, mn = [], []
    for T in tiers:
        for (col, row) in sorted(decks[T]):
            x0, y0 = cxy(col, row)
            pts.append((x0 + G / 2, y0 + G / 2, T - DECK_T - 0.1)); mn.append(f"lamp_{len(pts)}")
    me = bpy.data.meshes.new("LOD_Memory"); me.from_pydata(pts, [], [])
    ob = bpy.data.objects.new("LOD_Memory", me); C["LOD_Memory"].objects.link(ob)
    for i, nm in enumerate(mn):
        ob.vertex_groups.new(name=nm).add([i], 1.0, "REPLACE")
    pv = Builder()
    pv.box("ground", -90, 90, -90, 90, -0.2, 0.0, "ground")
    for (a, b) in edges:
        pa, pb = Vector(nodes[a]), Vector(nodes[b])
        side = (pb - pa).cross(Vector((0, 0, 1)))
        side = side.normalized() * 0.12 if side.length > 1e-6 else Vector((0.12, 0, 0))
        L, n_ = Vector((0, 0, 0.3)), Vector((0, 0, 0.12))
        pv.hexa("path_tubes", [tuple(v) for v in (pa + L - side, pb + L - side, pb + L + side, pa + L + side,
                                                  pa + L - side + n_, pb + L - side + n_, pb + L + side + n_, pa + L + side + n_)], "path")
    pv.emit(C, "PREVIEW_ONLY", "ground", "ground")
    pv.emit(C, "PREVIEW_ONLY", "path_tubes", "path_tubes")
    return dict(C=C, nodes=nodes, edges=edges, named=named, road=road, decks=decks, cell_node=cell_node, V=V)


# ----------------------------------------------------------------------------- checks
def checks(r, vname):
    nodes, edges, named, road = r["nodes"], r["edges"], r["named"], r["road"]
    out, fails = [], []
    bvh = BVHTree.FromPolygons([p for q in road for p in q], [[i * 4 + k for k in range(4)] for i in range(len(road))])
    bad = 0
    for a, b in edges:
        pa, pb = Vector(nodes[a]), Vector(nodes[b])
        for s in range(11):
            p = pa.lerp(pb, s / 10)
            if p.z < 0.01:
                continue
            if bvh.ray_cast(p + Vector((0, 0, 0.5)), Vector((0, 0, -1)), 1.0)[0] is None:
                bad += 1; break
    adj = {i: set() for i in range(len(nodes))}
    for a, b in edges:
        adj[a].add(b); adj[b].add(a)
    seen, st = set(), [i for n, ids in named.items() if n.startswith("in") for i in ids]
    while st:
        i = st.pop()
        if i not in seen:
            seen.add(i); st.extend(adj[i])
    unreached = [k for k, i in r["cell_node"].items() if i not in seen]
    slope = 0.0
    for a, b in edges:
        pa, pb = Vector(nodes[a]), Vector(nodes[b])
        h = math.hypot(pb.x - pa.x, pb.y - pa.y)
        if h > 0:
            slope = max(slope, math.degrees(math.atan2(abs(pb.z - pa.z), h)))
    tris = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in r["C"]["LOD_Resolution_0"].all_objects)
    geo = bpy.data.objects["LOD_Geometry"]
    xs, ys, zs = [], [], []
    for cn in ("LOD_Resolution_0", "LOD_Geometry"):
        for o in r["C"][cn].all_objects:
            for v in o.data.vertices:
                xs.append(v.co.x); ys.append(v.co.y); zs.append(v.co.z)
    ctr = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (min(zs) + max(zs)) / 2)
    rad = max(math.dist(ctr, p) for p in zip(xs, ys, zs))
    stats = dict(variant=vname, tiers=len(r["decks"]), cells=sum(len(c) for c in r["decks"].values()),
                 pos=sum(1 for n in named if n.startswith("pos")), entries=sum(1 for n in named if n.startswith("in")),
                 path_nodes=len(nodes), path_edges=len(edges), off_roadway=bad, unreached=len(unreached),
                 steepest=round(slope, 1), tris=tris, geo_components=len(geo.vertex_groups),
                 roadway_faces=len(road), height=round(max(zs), 1), radius=round(rad, 1))
    if bad:
        fails.append(f"{bad} path edges leave the roadway")
    if unreached:
        fails.append(f"unreached cells {unreached}")
    return stats, fails


# ----------------------------------------------------------------------------- render
def render(path, wide=False):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sh = sc.display.shading
    sh.light, sh.color_type, sh.show_shadows, sh.show_cavity, sh.cavity_type = "STUDIO", "MATERIAL", True, True, "WORLD"
    sc.render.resolution_x, sc.render.resolution_y = (1600, 1000) if wide else (900, 700)
    w = bpy.data.worlds.new("w"); w.color = (0.08, 0.09, 0.11); sc.world = w
    for n in ("LOD_Geometry", "LOD_FireGeometry", "LOD_ViewGeometry", "LOD_Roadway", "LOD_ShadowVolume", "LOD_Memory", "LOD_Paths"):
        bpy.data.collections[n].hide_render = True
    bpy.data.objects["path_tubes"].hide_render = False
    for nm in ("Core",):
        if nm in bpy.data.objects:
            bpy.data.objects[nm].hide_render = False
    cd = bpy.data.cameras.new("cam"); cd.clip_end = 3000; cd.lens = 48
    cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam); sc.camera = cam
    cam.location = (100, -115, 85)
    cam.rotation_euler = (Vector((0, -2, 26)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    here = os.path.dirname(os.path.abspath(__file__))
    names = list(VARIANTS) if "--all" in argv else [argv[argv.index("--variant") + 1]]
    rdir = argv[argv.index("--render") + 1] if "--render" in argv else None
    rows, failed = [], []
    for vn in names:
        r = build(vn)
        stats, fails = checks(r, vn)
        rows.append(stats)
        print(stats, "FAIL: " + "; ".join(fails) if fails else "ok")
        if fails:
            failed.append(vn)
        out = argv[argv.index("--out") + 1] if ("--out" in argv and len(names) == 1) else os.path.join(here, "blends", f"BLK48_{vn}_v2.blend")
        if rdir:
            render(os.path.join(rdir if os.path.isabs(rdir) else os.path.join(here, rdir), f"BLK48_{vn}_v2.png"))
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(out))
    import json
    with open(os.path.join(here, "variant_stats_v2.json"), "w") as fh:
        json.dump(rows, fh, indent=1)
    if failed:
        print("FAILED:", failed)
        sys.exit(1)


if __name__ == "__main__":
    main()
