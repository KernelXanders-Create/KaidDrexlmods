"""
Preview renders for MSE v3: studio ground, three-point light, Cycles.

    blender --background MSE_v3.blend --python MSE_v3_render_previews.py -- --outdir previews [--views front34,rear34] [--samples 48]

Views: front34, rear34, side, top, front, cab_closeup, turret_closeup,
underside, seating_cutaway, plus two rig views for the Arma setup:
rig_fire_geometry (the Fire Geometry LOD, coloured by armor component) and
rig_points (memory points over a see-through Geometry LOD, hidden TankX wheels
drawn as rings). Files are written as MSE_v3_<view>.png.
"""

import math
import os
import sys

import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def arg(name, default):
    return argv[argv.index(name) + 1] if name in argv else default


OUTDIR = bpy.path.abspath(arg("--outdir", "previews"))
SAMPLES = int(arg("--samples", "48"))
RES = [int(v) for v in arg("--res", "1600x900").split("x")]
PREFIX = arg("--prefix", "MSE_v3")

VIEWS = {
    # name: (camera location, look-at target, focal length mm)
    "front34": ((7.8, 9.6, 4.4), (0.0, 0.4, 1.2), 50),
    "rear34": ((-7.6, -9.4, 4.6), (0.0, -0.6, 1.3), 50),
    "side": ((13.0, 0.3, 1.9), (0.0, 0.3, 1.35), 50),
    "top": ((0.0, 0.3, 13.0), None, 50),          # straight down, nose to the right
    "front": ((0.0, 13.0, 1.9), (0.0, 0.0, 1.35), 50),
    "cab_closeup": ((2.6, 6.6, 2.9), (0.2, 2.4, 1.45), 45),
    "turret_closeup": ((-3.6, 2.6, 4.2), (0.0, -0.8, 2.25), 45),
    "underside": ((6.5, 6.5, -2.6), (0.0, 0.0, 0.6), 40),
    "seating_cutaway": ((2.8, 5.0, 10.0), (0.0, -0.6, 0.8), 45),
    "rig_fire_geometry": ((7.8, 9.6, 4.4), (0.0, 0.0, 1.1), 50),
    "rig_points": ((9.0, 6.5, 3.2), (0.0, -0.3, 1.1), 50),
}

# Fire Geometry armor components (config.cpp armorComponent names) and their preview colours.
ARMOR_COLOURS = {
    "hit_hull": (0.55, 0.55, 0.55), "FrontArmor": (0.85, 0.20, 0.15), "LSideArmor": (0.15, 0.45, 0.85),
    "RSideArmor": (0.15, 0.70, 0.85), "RearArmor": (0.55, 0.30, 0.75), "RearDoorArmor": (0.85, 0.45, 0.85),
    "BottomArmor": (0.35, 0.25, 0.15), "hit_engine": (0.95, 0.55, 0.10), "hit_fuel": (0.95, 0.85, 0.15),
    "LeftTrackArmor": (0.20, 0.65, 0.25), "RightTrackArmor": (0.45, 0.85, 0.30),
    "vez": (0.90, 0.90, 0.90), "zbran": (0.10, 0.10, 0.10),
}
RIG_VIEWS = ("rig_fire_geometry", "rig_points")
LOD_COLLECTIONS = ("LOD_Geometry", "LOD_GeometryPhysX", "LOD_FireGeometry", "LOD_HitPoints", "LOD_Memory")


def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()


def setup():
    scn = bpy.context.scene
    scn.render.engine = 'CYCLES'
    scn.cycles.device = 'CPU'
    scn.cycles.samples = SAMPLES
    scn.cycles.use_denoising = True
    scn.render.resolution_x, scn.render.resolution_y = RES
    scn.render.film_transparent = False
    scn.view_settings.view_transform = 'AgX'
    scn.view_settings.look = 'AgX - Medium High Contrast'

    world = bpy.data.worlds.new("preview_world")
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.42, 0.46, 0.52, 1)
    bg.inputs["Strength"].default_value = 0.55
    scn.world = world

    # ground: a big plane with a soft grey material
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, 0))
    ground = bpy.context.active_object
    ground.name = "preview_ground"
    gm = bpy.data.materials.new("preview_ground")
    gm.use_nodes = True
    gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.36, 0.35, 0.33, 1)
    gm.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.9
    ground.data.materials.append(gm)

    def sun(name, rot, strength, angle):
        d = bpy.data.lights.new(name, 'SUN')
        d.energy = strength
        d.angle = math.radians(angle)
        o = bpy.data.objects.new(name, d)
        scn.collection.objects.link(o)
        o.rotation_euler = [math.radians(a) for a in rot]
        return o

    sun("key", (42, 8, 140), 3.6, 6)
    sun("fill", (65, 0, -60), 0.9, 25)
    sun("rim", (60, 0, 20), 1.4, 10)

    cam_data = bpy.data.cameras.new("preview_cam")
    cam = bpy.data.objects.new("preview_cam", cam_data)
    scn.collection.objects.link(cam)
    scn.camera = cam
    return cam, ground


def hide_collection(name, hide):
    lc = None

    def walk(l):
        nonlocal lc
        if l.name == name:
            lc = l
        for c in l.children:
            walk(c)
    walk(bpy.context.view_layer.layer_collection)
    if lc:
        lc.exclude = hide


def flat_material(name, colour, alpha=1.0, emit=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*colour, 1)
    b.inputs["Roughness"].default_value = 0.7
    b.inputs["Alpha"].default_value = alpha
    if emit:
        b.inputs["Emission Color"].default_value = (*colour, 1)
        b.inputs["Emission Strength"].default_value = emit
    return m


def colour_fire_geometry():
    """Give each Fire Geometry face the colour of the armor component its vertices belong to."""
    ob = bpy.data.objects["LOD_FireGeometry"]
    me = ob.data
    me.materials.clear()
    slots = {}
    for name, colour in ARMOR_COLOURS.items():
        slots[name] = len(me.materials)
        me.materials.append(flat_material(f"rig_{name}", colour))
    names = {g.index: g.name for g in ob.vertex_groups}
    for poly in me.polygons:
        armor = None
        for gi in (g.group for g in me.vertices[poly.vertices[0]].groups):
            if names[gi] in slots:
                armor = names[gi]
                break
        poly.material_index = slots.get(armor, 0)


def build_rig_points():
    """Spheres at every memory point and a ring for each hidden TankX wheel."""
    mem = bpy.data.objects["LOD_Memory"]
    names = {g.index: g.name for g in mem.vertex_groups}
    turret_bones = {"turret", "gun", "com_turret", "com_gun"}
    mats = {k: flat_material(f"rig_pt_{k}", c, emit=e) for k, c, e in
            (("wheel", (0.15, 0.45, 1.0), 2.0), ("turret", (1.0, 0.5, 0.1), 2.0),
             ("getin", (1.0, 0.9, 0.1), 2.0), ("other", (0.2, 0.9, 0.3), 2.0))}
    coll = bpy.data.collections.new("rig_points")
    bpy.context.scene.collection.children.link(coll)
    for v in mem.data.vertices:
        groups = [names[g.group] for g in v.groups]
        point = next((g for g in groups if g not in turret_bones), groups[0])
        kind = ("wheel" if point.startswith("wheel_") else "getin" if point.startswith("pos ")
                else "turret" if any(g in turret_bones for g in groups) else "other")
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06 if kind == "wheel" else 0.045,
                                             segments=12, ring_count=6, location=mem.matrix_world @ v.co)
        s = bpy.context.active_object
        s.data.materials.append(mats[kind])
        for c in s.users_collection:
            c.objects.unlink(s)
        coll.objects.link(s)
        if point.endswith("_axis") and point.startswith("wheel_"):
            bound = next(w for w in mem.data.vertices
                         if names[w.groups[0].group] == point.replace("_axis", "_bound"))
            r = (bound.co - v.co).length
            bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.015, major_segments=32,
                                             minor_segments=6, location=mem.matrix_world @ v.co,
                                             rotation=(0, math.radians(90), 0))
            t = bpy.context.active_object
            t.data.materials.append(mats["wheel"])
            for c in t.users_collection:
                c.objects.unlink(t)
            coll.objects.link(t)
    geo = bpy.data.objects["LOD_Geometry"]
    geo.data.materials.clear()
    geo.data.materials.append(flat_material("rig_geometry_glass", (0.7, 0.75, 0.8), alpha=0.18))
    return coll


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    cam, ground = setup()
    for name in LOD_COLLECTIONS:
        hide_collection(name, True)
    hide_collection("Crew_Positions", True)
    visual = [o for o in bpy.data.collections["LOD_Resolution_0"].all_objects]
    rig_coll = None
    wanted = arg("--views", ",".join(VIEWS)).split(",")
    cut_objs = []
    for name in wanted:
        loc, target, lens = VIEWS[name]
        cam.location = loc
        cam.data.lens = lens
        cam.data.clip_end = 200
        if target is None:
            cam.rotation_euler = (0, 0, math.radians(90))
        else:
            look_at(cam, target)
        ground.hide_render = name == "underside"
        cutaway = name == "seating_cutaway"
        if cutaway and not cut_objs:
            # hide everything above the floor except seats, so the seating plan reads from above
            keep = ("seat_", "interior_floor", "repulsor", "wall_upper", "wall_lower", "wall_ram", "wall_top", "hull")
            for o in bpy.data.collections["LOD_Resolution_0"].all_objects:
                if o.type == 'MESH' and not o.name.startswith(keep):
                    cut_objs.append(o)
            hull = bpy.data.objects["hull"]
            cut_objs.append(hull)
            for o in bpy.data.objects:
                if o.name.startswith("hull_rivets"):
                    cut_objs.append(o)
        for o in cut_objs:
            o.hide_render = cutaway
        if cutaway:
            # a low hull tub stand-in so the seats sit in something
            if "cutaway_tub" not in bpy.data.objects:
                bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -0.3, 0.47))
                tub = bpy.context.active_object
                tub.name = "cutaway_tub"
                tub.scale = (2.36, 5.9, 0.10)
                tub.data.materials.append(bpy.data.materials["machinery_gray"])
            bpy.data.objects["cutaway_tub"].hide_render = False
        elif "cutaway_tub" in bpy.data.objects:
            bpy.data.objects["cutaway_tub"].hide_render = True
        # rig views swap the visual model for one Arma LOD
        rig = name in RIG_VIEWS
        for o in visual:
            if o not in cut_objs:
                o.hide_render = rig
        hide_collection("LOD_FireGeometry", name != "rig_fire_geometry")
        hide_collection("LOD_Geometry", name != "rig_points")
        if name == "rig_fire_geometry":
            colour_fire_geometry()
        if name == "rig_points" and rig_coll is None:
            rig_coll = build_rig_points()
        if rig_coll is not None:
            rig_coll.hide_render = name != "rig_points"
        bpy.context.scene.render.filepath = os.path.join(OUTDIR, f"{PREFIX}_{name}.png")
        bpy.ops.render.render(write_still=True)
        print("Rendered", name)


main()
