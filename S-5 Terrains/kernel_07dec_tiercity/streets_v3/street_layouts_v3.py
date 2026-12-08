"""Street layouts v3: v2 re-fitted to the MEASURED 3AS prop sizes (prop_sizes_v1.txt).

Frame for one street piece (AI convention):
  x across the street, y along it, metres. The street is 12 m wide (x -6..+6);
  block faces stand at x = +/-6. A straight piece is 48 m long (y -24..+24).
  Junctions (S10) are 12 x 12 m (x, y -6..+6).
  dir is the Arma heading in degrees (0 = model faces north / +y).

Prop sizes are ASSUMED until measure_props_v1.sqf has been run in Arma and its
output saved as prop_sizes_v1.txt next to this script. With that file present,
runs re-space themselves to the measured lengths and turn each prop so its
long side follows the run.

Outputs (next to this script):
  street_layouts_v3.json        every placed object, with mod and model path
  STREET_LAYOUTS_v3_plans.png   top-down plans of all streets
  place_streets_v3.sqf          Arma script: builds all streets on a test strip in Eden
Sizes come from streets_v1/prop_sizes_v1.txt (measured by measure_props_v1.sqf);
its output prop_sizes_v1.txt is read from here or from streets_v1/.
"""
import json, math, os, re, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
EXPORT = os.path.join(HERE, "..", "tools", "mod_classes_export_v1.txt")
SIZES = next((p for p in (os.path.join(HERE, "prop_sizes_v1.txt"), os.path.join(HERE, "..", "streets_v1", "prop_sizes_v1.txt")) if os.path.exists(p)),
             os.path.join(HERE, "prop_sizes_v1.txt"))

# ---------------------------------------------------------------- sizes
# (along model X, along model Y, height), metres. ALL ASSUMED (guesses from the
# display names) until prop_sizes_v1.txt exists.
ASSUMED = {
    "3as_hbarrierWall_4": (6.0, 1.5, 2.4), "3as_hbarrier_1": (1.5, 1.5, 1.2),
    "3AS_Short_Wall_Long": (4.0, 0.6, 1.1), "3AS_Short_Wall": (2.0, 0.6, 1.1),
    "3AS_Barricade_Prop": (2.0, 0.6, 1.1), "3AS_Barricade_cis_Prop": (2.0, 0.7, 1.2),
    "3AS_Barricade_Cover_2_Prop": (2.5, 0.8, 1.3), "3AS_BoxBarricade1": (1.5, 1.5, 1.2),
    "3AS_BoxBarricade3": (1.5, 1.5, 1.2), "3as_Imp_Barricade": (2.5, 0.6, 1.1),
    "land_3as_Dragonstooth": (1.0, 1.0, 1.2), "land_3as_Hedgehog": (1.8, 1.8, 1.4),
    "land_3as_GuardShack": (3.0, 3.0, 3.0),
    "Land_3AS_Crate_Container_L": (12.0, 2.5, 2.6), "Land_3AS_Crate_Container_L_Czerka": (12.0, 2.5, 2.6),
    "Land_3AS_Crate_Container_S_Blue": (6.0, 2.5, 2.6), "Land_3AS_Crate_Container_S_Red": (6.0, 2.5, 2.6),
    "3as_large_crate_stack_1_prop": (2.0, 2.0, 2.0), "3as_medium_crate_stack_2_prop": (1.5, 1.5, 1.5),
    "3as_small_crate_stack_1_prop": (1.0, 1.0, 1.0), "3AS_Small_Box_6_Civilian_Prop": (0.8, 0.6, 0.5),
    "3AS_barrel_7_o": (0.7, 0.7, 1.0), "Land_3as_Barrel_Rhydonium": (0.8, 0.8, 1.1),
    "3AS_Pipe_Ten": (10.0, 1.0, 1.0), "3AS_Pipe_Ten_double": (10.0, 2.0, 2.0),
    "3AS_Pipe_Pillar": (1.0, 1.0, 3.0), "3AS_Pipe_Ramp": (3.0, 4.0, 2.0),
    "3AS_Hose_20": (20.0, 0.4, 0.4),
    "3AS_Sullust_Railing_10": (10.0, 0.2, 1.1), "3AS_Sullust_Railing_4": (4.0, 0.2, 1.1),
    "3AS_Sullust_4x12_catwalk": (4.0, 12.0, 0.5), "3AS_Sullust_Crane": (4.0, 4.0, 8.0),
    "3AS_Sullust_Cart_L": (4.0, 1.5, 1.2), "3AS_Sullust_Skip_Full": (3.0, 2.0, 1.5),
    "3AS_Sullust_Factory_Grate_floor": (4.0, 4.0, 0.2),
    "3AS_Sullust_Vent_2_Small": (1.5, 1.0, 2.0), "land_3AS_Sullust_Steam_Vent_1_Small": (1.0, 1.0, 0.5),
    "land_3AS_Sullust_Factory_Light_Yellow": (0.5, 0.5, 0.5), "land_3AS_Sullust_Factory_Light_Purple": (0.5, 0.5, 0.5),
    "land_3as_Sullust_Factory_Light_Red_Blinking": (0.5, 0.5, 0.5),
    "land_3AS_street_light": (0.6, 0.6, 7.0), "land_3AS_street_light_double": (0.6, 3.0, 8.0),
    "land_3AS_light_s_small": (0.4, 0.4, 2.0),
    "3as_Shade1_Blue_Tat_Prop": (3.0, 3.0, 3.0), "3as_Shade2_Red_Tat_Prop": (3.0, 3.0, 3.0),
    "3as_Shade5_Brown_Tat_Prop": (3.0, 3.0, 3.0), "3as_Shade6_Yellow_Tat_Prop": (3.0, 3.0, 3.0),
    "3AS_Bar_Top": (2.5, 0.8, 1.1), "3AS_Terminal_2_Prop": (0.8, 0.6, 1.5),
    "3AS_Jukebox": (1.0, 0.7, 1.8),
    "3AS_holosign_food": (2.0, 0.1, 1.0), "3AS_holosign_credits": (2.0, 0.1, 1.0),
    "3AS_holosign_holo": (2.0, 0.1, 1.0), "3AS_holosign_arrow": (2.0, 0.1, 1.0),
    "3AS_holosign_hazard": (2.0, 0.1, 1.0),
    "3AS_Sign_Stand_Octagon": (0.8, 0.3, 2.0), "3AS_Sign_Stand_Triangle": (0.8, 0.3, 1.5),
    "3AS_decal_5x5_arrow_white": (5.0, 5.0, 0.0), "3AS_decal_5x10_hazline_yellow": (5.0, 10.0, 0.0),
    "3AS_decal_5x10_box_yellow": (5.0, 10.0, 0.0),
    "Land_Track_01_10m_F": (2.5, 10.0, 0.3),
}

# Our own models (street_kit_greybox_v1). Class names use a placeholder TC_ tag until the
# map name (D1) gives the mod its tag. Sizes are the greybox sizes (MEASURED in Blender);
# "off" = footprint centre relative to the model origin, in model axes.
CUSTOM = {
    "TC_STR_DRAIN48": dict(size=(3.5, 48.0, 1.6), off=(0, 0), model="tiercity\\streets\\str_drain48.p3d"),
    "TC_STR_STAIR48": dict(size=(13.2, 48.0, 17.6), off=(0, 0), model="tiercity\\streets\\str_stair48.p3d"),
    "TC_STR_BAYS48": dict(size=(4.2, 48.0, 5.75), off=(0, 0), model="tiercity\\streets\\str_bays48.p3d"),
    "TC_STR_AWNING6": dict(size=(6.0, 3.0, 3.3), off=(0, -1.5), model="tiercity\\streets\\str_awning6.p3d"),
}

def load_sizes():
    sizes = {k: (v, "ASSUMED") for k, v in ASSUMED.items()}
    sizes.update({k: (v["size"], "GREYBOX") for k, v in CUSTOM.items()})
    if os.path.exists(SIZES):
        for line in open(SIZES, encoding="utf-8", errors="replace"):
            p = line.strip().split(";")
            if p[0] == "SIZE" and len(p) >= 5:
                try:
                    sizes[p[1]] = ((float(p[2]), float(p[3]), float(p[4])), "MEASURED")
                except ValueError:
                    pass
    return sizes

SZ = load_sizes()

def size(cls):
    if cls not in SZ:
        sys.exit(f"no size for {cls}: add it to ASSUMED")
    return SZ[cls][0]

# ---------------------------------------------------------------- layout helpers
class Street:
    def __init__(self, code, name, section, w=12.0, l=48.0, bands=(), note="", custom=None):
        self.code, self.name, self.section, self.w, self.l = code, name, section, w, l
        self.bands = bands      # (x0, x1, kind) across the street: walk / road / stalls / pipes / drain / bays / rail / stairs
        self.note, self.custom = note, custom
        self.objs = []

    def at(self, cls, x, y, d=0.0, z=0.0, role=""):
        size(cls)
        self.objs.append(dict(cls=cls, x=round(x, 2), y=round(y, 2), z=round(z, 2), dir=round(d % 360, 1), role=role))

    def run(self, cls, p0, p1, z=0.0, gap=0.0, flip=False, role="", count=None):
        """Repeat cls along the segment p0-p1, long side along the run, centred."""
        sx, sy, _ = size(cls)
        (x0, y0), (x1, y1) = p0, p1
        L = math.hypot(x1 - x0, y1 - y0)
        h = math.degrees(math.atan2(x1 - x0, y1 - y0))  # compass heading of the run
        long_ = max(sx, sy)
        d = h - 90 if sx >= sy else h                     # turn the long axis onto the run
        if flip:
            d += 180
        n = count or max(1, int((L + gap) // (long_ + gap)))
        used = n * long_ + (n - 1) * gap
        for i in range(n):
            t = ((L - used) / 2 + long_ / 2 + i * (long_ + gap)) / L
            self.at(cls, x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, d, z, role)

STREETS = []
def street(*a, **k):
    s = Street(*a, **k)
    STREETS.append(s)
    return s

H = 24.0  # half length of a straight piece

# Street lights: the 12 m pole has its 3.7 m arm along model X (MEASURED). West-side lamps
# use dir 0 and east-side dir 180, so the arm reaches out over the road (which end of
# the arm the pole is on is UNSURE until seen in Arma).
def lamps(s, ys_w, ys_e):
    for y in ys_w:
        s.at("land_3AS_street_light", -5.4, y, 0, role="lamp")
    for y in ys_e:
        s.at("land_3AS_street_light", 5.4, y, 180, role="lamp")

# S1 Freight lane: 2 walk | 8 road | 2 walk
s = street("S1", "Freight lane", "2 walk / 8 road / 2 walk",
           bands=((-6, -4, "walk"), (-4, 4, "road"), (4, 6, "walk")))
lamps(s, (-12, 12), (-12, 12))
s.at("3AS_decal_5x5_arrow_white", -2, -10, 180, role="lane arrow")
s.at("3AS_decal_5x5_arrow_white", 2, 10, 0, role="lane arrow")
s.at("3AS_Barricade_Prop", 5.2, -18, 0, role="cover at block base")       # 6.3 m long, along the walk
s.at("3AS_Barricade_Prop", -5.2, 5, 0, role="cover at block base")
s.at("3AS_Small_Box_6_Civilian_Prop", 5.4, 3, 0, role="cover at block base")
s.at("Land_3as_Barrel_Rhydonium", -5.4, -20, 0, role="cover at block base")
s.at("3AS_barrel_7_o", -5.5, 19, 0, role="clutter")

# S2 Market street: 3 stalls | 6 road | 3 stalls
s = street("S2", "Market street", "3 stalls / 6 road / 3 stalls",
           bands=((-6, -3, "stalls"), (-3, 3, "road"), (3, 6, "stalls")))
for i, y in enumerate((-18, -6, 6, 18)):
    for side in (-1, 1):
        # metal awning (ours, D15c): back edge on the block face, hangs 3 m over the stall band
        s.at("TC_STR_AWNING6", 6.0 * side, y, 90 if side > 0 else 270, role="stall roof (metal awning)")
        # counter: two 3 m low walls (0.7 m high) behind the awning posts
        s.run("3AS_Short_Wall_Long", (3.45 * side, y - 3), (3.45 * side, y + 3), role="stall counter")
        s.at("3AS_Small_Box_6_Civilian_Prop", 5.4 * side, y + 1.5, 0, role="stall stock")
        s.at("3AS_barrel_7_o", 5.5 * side, y - 1.5, 0, role="stall stock")
    s.at(["3AS_holosign_food", "3AS_holosign_credits", "3AS_holosign_holo", "3AS_holosign_food"][i],
         -5.9 if i % 2 else 5.9, y, 90 if i % 2 else 270, z=4.5, role="shop sign on block face")
s.at("3AS_Terminal_2_Prop", -5.4, 0, 90, role="vendor terminal")
s.at("3AS_Jukebox", 5.4, 0, 270, role="cantina front")

# S3 Pipe alley: 3 pipes | 7 road | 2 walk
s = street("S3", "Pipe alley", "3 pipe bundle / 7 road / 2 walk",
           bands=((-6, -3, "pipes"), (-3, 4, "road"), (4, 6, "walk")))
# 3AS_Pipe_Ten is 2.1 m across (MEASURED): one run is head-high hard cover on its own;
# the 1.5 m gaps between pipes are the crossing points
s.run("3AS_Pipe_Ten", (-4.9, -H), (-4.9, H), gap=1.5, role="pipe run, head-high cover")
lamps(s, (), (-16, 8))
s.at("3AS_Sullust_Vent_2_Small", 5.5, -4, 270, role="wall vent")
s.at("land_3AS_Sullust_Steam_Vent_1_Small", 5.5, 14, 0, role="steam vent")

# S4 Drain street: 2 walk | 3.5 road | 1 drain | 3.5 road | 2 walk
s = street("S4", "Drain street", "2 walk / 3.5 road / 1 drain / 3.5 road / 2 walk",
           bands=((-6, -4, "walk"), (-4, -0.5, "road"), (-0.5, 0.5, "drain"), (0.5, 4, "road"), (4, 6, "walk")),
           custom="TC_STR_DRAIN48 (ours): drain lining in a terrain trough, grates and end step-downs built in.")
s.at("TC_STR_DRAIN48", 0, 0, 0, role="drain lining (ours)")
for y in (-18, 6):
    s.at("land_3AS_Sullust_Steam_Vent_1_Small", 0, y, 0, role="steam through a grate")
lamps(s, (-12, 12), (-12, 12))
s.at("Land_3as_Barrel_Rhydonium", 5.3, 20, 0, role="clutter")

# S5 Barricade street: 2 walk | 8 road chicane | 2 walk
s = street("S5", "Barricade street", "2 walk / 8 road with chicane / 2 walk",
           bands=((-6, -4, "walk"), (-4, 4, "road"), (4, 6, "walk")))
s.run("3as_hbarrierWall_4", (-6, -12), (0, -12), role="chicane wall, west")
s.run("3as_hbarrierWall_4", (0, 0), (6, 0), role="chicane wall, east")
s.run("3as_hbarrierWall_4", (-6, 12), (0, 12), role="chicane wall, west")
s.at("3AS_Barricade_cis_Prop", 5.2, -20, 0, role="CIS barricade on the walk")   # 6.3 m long
s.at("3AS_Barricade_cis_Prop", -5.2, 5, 0, role="CIS barricade on the walk")
s.at("land_3as_Hedgehog", 2.5, 17, 30, role="hedgehog")
s.at("land_3as_Hedgehog", -2.0, -20, 10, role="hedgehog")
s.at("3AS_Sign_Stand_Octagon", 5.2, -23.5, 180, role="stop sign")
s.at("land_3as_Sullust_Factory_Light_Red_Blinking", 5.9, 0, 270, z=3, role="warning light")

# S6 Loading bays: 4 bays | 6 road | 2 walk
s = street("S6", "Loading bays", "4 bays / 6 road / 2 walk",
           bands=((-6, -4, "walk"), (-4, 2, "road"), (2, 6, "bays")),
           custom="TC_STR_BAYS48 (ours): bay frame with canopy over bays 1, 3 and 4.")
s.at("TC_STR_BAYS48", 4.0, 0, 0, role="bay frame (ours)")
# 3AS crane (40 m) and long cart (16 m) are far too big (MEASURED): bays 2 and 3 are left
# empty for vehicles to park in
s.at("Land_3AS_Crate_Container_S_Blue", 4.0, -18, 90, role="container in bay 1")
s.at("Land_3AS_Crate_Container_S_Blue", 4.0, 18, 90, role="container in bay 4")
for y in (-6, 6):
    s.at("3AS_decal_5x10_box_yellow", 4.0, y, 90, role="bay marking")
for y in (-18, 6, 18):
    s.at("land_3AS_Sullust_Factory_Light_Yellow", 5.9, y, 270, z=4.5, role="bay light under the canopy")
lamps(s, (0,), ())

# S7 Rail street: 2 walk | 8 road with 3 m track | 2 walk
s = street("S7", "Rail street", "2 walk / 8 road with tram track / 2 walk",
           bands=((-6, -4, "walk"), (-4, 4, "road"), (-1.5, 1.5, "rail"), (4, 6, "walk")),
           note="3AS has no track: Land_Track_01_10m_F is base-game (Apex data).")
s.run("Land_Track_01_10m_F", (0, -H), (0, H), role="tram track")
for y in (-12, 12):
    # 5.6 m pipe pillars (MEASURED) turned along the walk, a 10 m pipe across on top
    s.at("3AS_Pipe_Pillar", -5.5, y, 90, role="overhead-wire mast")
    s.at("3AS_Pipe_Pillar", 5.5, y, 90, role="overhead-wire mast")
    s.run("3AS_Pipe_Ten", (-5.5, y), (5.5, y), z=5.65, role="wire gantry")
s.run("3AS_Hose_20", (0, -H), (0, H), z=5.2, role="overhead wire (one 29 m hose)")
s.at("land_3AS_light_s_small", -5.4, 0, 90, role="platform light")
s.at("land_3AS_light_s_small", 5.4, 0, 270, role="platform light")

# S8 Stair street: 12 m of steps and landings, foot only
s = street("S8", "Stair street", "12 m of steps and landings, 1:2.5",
           bands=((-6, 6, "stairs"),),
           custom="TC_STR_STAIR48 (ours): 4 flights down 16 m to the Sump, retaining walls and parapets built in.")
s.at("TC_STR_STAIR48", 0, 0, 0, role="stair street (ours)")
# lights on the retaining walls, 2.5 m above the landing below them (heights relative to T0)
for y, z in ((12.7, -1.5), (0.0, -5.5), (-12.7, -9.5)):
    s.at("land_3AS_Sullust_Factory_Light_Yellow", -5.9, y, 90, z=z, role="stair light")
    s.at("land_3AS_Sullust_Factory_Light_Yellow", 5.9, y, 270, z=z, role="stair light")
s.at("3AS_holosign_arrow", -5.9, 22, 90, z=2.2, role="sign at the top: down to the Sump")

# S9 Cable street: S1 section plus overhead rigs at +6 to +12
s = street("S9", "Cable street", "S1 section + cables, signs and lamps at +6 to +12 m",
           bands=((-6, -4, "walk"), (-4, 4, "road"), (4, 6, "walk")))
lamps(s, (-12, 12), (-12, 12))
s.at("3AS_Sullust_4x12_catwalk", 0, -9, 90, z=10, role="hanging catwalk across the street")
# the hose is 29.3 m long (MEASURED): slung diagonally, wall to wall, it fits the street
s.run("3AS_Hose_20", (-6, -23.5), (6, 3.1), z=8.0, count=1, role="slung cable")
s.run("3AS_Hose_20", (6, -2.6), (-6, 24.0), z=11.0, count=1, role="slung cable")
for x, y, z, c in ((-5.9, -3, 7, "3AS_holosign_holo"), (5.9, 5, 9, "3AS_holosign_credits"),
                   (-5.9, 15, 11, "3AS_holosign_food"), (5.9, -19, 8, "3AS_holosign_hazard")):
    s.at(c, x, y, 90 if x < 0 else 270, z=z, role="hanging sign")
for y in (-21, 0, 21):
    s.at("land_3AS_Sullust_Factory_Light_Purple", 5.9 if y else -5.9, y, 270 if y else 90, z=9, role="lamp rig")

# S10 Junctions, 12 x 12
def junction(code, name, open_sides):
    s = street(code, name, "12 x 12 junction", w=12, l=12, bands=((-6, 6, "road"),),
               note="open sides: " + "".join(open_sides))
    s.at("land_3AS_street_light_double", -5.4, -5.4, 45, role="signal mast")
    for cx in (-1, 1):
        for cy in (-1, 1):
            if ("E" if cx > 0 else "W") in open_sides:  # no bollard against a closed side's wall
                s.at("land_3as_Dragonstooth", 5.5 * cx, 4.0 * cy, 0, role="corner bollard")
            if ("N" if cy > 0 else "S") in open_sides:
                s.at("land_3as_Dragonstooth", 4.0 * cx, 5.5 * cy, 0, role="corner bollard")
    # stop signs on the corner to the right of incoming traffic (right-hand drive);
    # the W approach uses the signal mast's corner instead of a sign
    corner = {"N": (-5.6, 5.6), "S": (5.6, -5.6), "E": (5.6, 5.6)}
    side_dir = {"N": 0, "S": 180, "E": 90, "W": 270}
    for k in "NESW":
        if k in open_sides:
            if k in corner:
                s.at("3AS_Sign_Stand_Octagon", *corner[k], side_dir[k], role="stop sign")
        elif k in "NS":  # closed side: low wall so the junction reads as a T or L
            s.run("3AS_Short_Wall_Long", (-4.5, 5.6 if k == "N" else -5.6), (4.5, 5.6 if k == "N" else -5.6), role="closed side")
        else:
            s.run("3AS_Short_Wall_Long", (5.6 if k == "E" else -5.6, -4.5), (5.6 if k == "E" else -5.6, 4.5), role="closed side")
    return s

junction("S10x", "Junction X", "NESW")
junction("S10t", "Junction T", "ESW")
junction("S10l", "Junction L", "ES")

# ---------------------------------------------------------------- CIS checkpoints (D10)
# Gate positions are from map_plan_v2.py; the approach roads are ASSUMED straight
# from the map edge to each gate. 600 m out sits inside the 400-800 m band of D10.
CHECKPOINTS = [
    dict(name="CP South", comp="3AS_CIS_Checpoint", cat="3AS_CIS_Comps", x=2560, y=1310 - 600, dir=180,
         road="south freight highway, x = 2560, running north to the South gate (2560, 1310)"),
    dict(name="CP West", comp="3AS_CIS_Checpoint", cat="3AS_CIS_Comps", x=1310 - 600, y=2560, dir=270,
         road="west approach road, y = 2560, running east to the West gate (1310, 2560)"),
]

# ---------------------------------------------------------------- lookups
def load_export():
    info = {}
    if os.path.exists(EXPORT):
        for line in open(EXPORT, encoding="utf-8", errors="replace"):
            p = line.rstrip("\n").split(";")
            if p[0] == "OBJ" and len(p) >= 7:
                info[p[1]] = dict(mod=p[2], name=p[3], model=p[6])
    for k, v in CUSTOM.items():
        info[k] = dict(mod="tier city (ours, greybox)", name=k, model=v["model"])
    return info

INFO = load_export()

def used_classes():
    out = OrderedDict()
    for s in STREETS:
        for o in s.objs:
            out[o["cls"]] = 1
    return list(out)

def check_classes():
    missing = [c for c in used_classes() if c not in INFO]
    if missing:
        sys.exit("classes not in the export: " + ", ".join(missing))

# ---------------------------------------------------------------- outputs
def write_json():
    data = dict(
        frame="x across (street -6..+6, block faces at +/-6), y along (-24..+24, junctions -6..+6), "
              "z above street level, dir = Arma heading",
        sizes_source="MEASURED" if os.path.exists(SIZES) else "ASSUMED",
        streets=[dict(code=s.code, name=s.name, section=s.section, length=s.l, custom_piece=s.custom, note=s.note,
                      objects=[dict(o, mod=INFO[o["cls"]]["mod"], model=INFO[o["cls"]]["model"],
                                    size=size(o["cls"]), size_src=SZ[o["cls"]][1]) for o in s.objs])
                 for s in STREETS],
        checkpoints=CHECKPOINTS)
    with open(os.path.join(HERE, "street_layouts_v3.json"), "w") as f:
        json.dump(data, f, indent=1)

BAND_COL = dict(walk="#8d939b", road="#4b5058", stalls="#8a7a5c", pipes="#5f6b5a", drain="#2c3e50",
                bays="#6d6250", rail="#5a4b40", stairs="#7d7468")

def role_col(r):
    for k, c in (("grate", "#95a5a6"), ("lamp", "#f4d03f"), ("light", "#f4d03f"), ("sign", "#5dade2"), ("decal", "#bbbbbb"),
                 ("marking", "#bbbbbb"), ("arrow", "#bbbbbb"), ("pipe", "#7dcea0"), ("wire", "#7dcea0"),
                 ("cable", "#7dcea0"), ("mast", "#7dcea0"), ("gantry", "#7dcea0"), ("track", "#a04000"),
                 ("chicane", "#e74c3c"), ("barricade", "#e74c3c"), ("hedgehog", "#e74c3c"), ("bollard", "#e74c3c"),
                 ("closed", "#e74c3c"), ("cover", "#e67e22"), ("container", "#af7ac5"), ("stall", "#d4ac0d"),
                 ("catwalk", "#48c9b0"), ("railing", "#48c9b0"), ("grate", "#95a5a6")):
        if k in r:
            return c
    return "#dddddd"

def render():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle, Polygon
    fig, axes = plt.subplots(1, len(STREETS), figsize=(2.0 * len(STREETS), 7.2), dpi=120,
                             gridspec_kw=dict(width_ratios=[1] * len(STREETS)))
    for ax, s in zip(axes, STREETS):
        hl = s.l / 2
        ax.add_patch(Rectangle((-9, -hl), 3, s.l, color="#2b2f36"))
        ax.add_patch(Rectangle((6, -hl), 3, s.l, color="#2b2f36"))
        for x0, x1, k in s.bands:
            ax.add_patch(Rectangle((x0, -hl), x1 - x0, s.l, color=BAND_COL[k], alpha=0.9 if k != "rail" else 1))
        for o in sorted(s.objs, key=lambda o: (o["cls"] not in CUSTOM, o["z"])):
            sx, sy, _ = size(o["cls"])
            a = math.radians(-o["dir"])
            ox, oy = CUSTOM.get(o["cls"], {}).get("off", (0, 0))
            pts = []
            for dx, dy in ((ox - sx / 2, oy - sy / 2), (ox + sx / 2, oy - sy / 2), (ox + sx / 2, oy + sy / 2), (ox - sx / 2, oy + sy / 2)):
                pts.append((o["x"] + dx * math.cos(a) - dy * math.sin(a), o["y"] + dx * math.sin(a) + dy * math.cos(a)))
            over = o["z"] >= 5
            if "decal" in o["cls"]:  # flat floor marking: outline only
                ax.add_patch(Polygon(pts, closed=True, fill=False, ec="#dddddd", lw=0.6, ls=":"))
                continue
            if o["cls"] in CUSTOM:  # our own model: hatched outline under the props
                ax.add_patch(Polygon(pts, closed=True, fc="#00000000", ec="#e6b0aa", lw=1.0, hatch="///"))
                continue
            ax.add_patch(Polygon(pts, closed=True, fc=role_col(o["role"]), ec="k", lw=0.4,
                                 alpha=0.35 if over else 0.9, ls="--" if over else "-"))
        ax.set_xlim(-9, 9); ax.set_ylim(-26, 26); ax.set_aspect("equal")
        ax.set_xticks([-6, 0, 6]); ax.set_yticks([] if s.code != "S1" else [-24, -12, 0, 12, 24])
        ax.tick_params(labelsize=6)
        import textwrap
        ax.set_title(f"{s.code}\n" + "\n".join(textwrap.wrap(s.name, 12)) + f"\n{len(s.objs)} props"
                     + ("\n+ custom piece" if s.custom else ""), fontsize=7.5)
        ax.set_facecolor("#1d2025")
    fig.suptitle("Street layouts v3 (top-down, north up, metres). Prop footprints use "
                 + ("MEASURED" if os.path.exists(SIZES) else "ASSUMED") + " sizes. "
                 "Hatched pink = our own models. Faint = overhead. Dotted = floor decal. Dark strips = block faces.", fontsize=9)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(os.path.join(HERE, "STREET_LAYOUTS_v3_plans.png"))

def sqf_str(s):
    return '"' + s.replace('"', '""') + '"'

def write_measure_sqf():
    classes = ",\n    ".join(sqf_str(c) for c in used_classes())
    comps = ",\n    ".join(f'["{c["cat"]}", "{c["comp"]}"]' for c in CHECKPOINTS[:1]) + ',\n    ["3AS_CIS_Comps", "3AS_CIS_FOB"]'
    src = f"""/*
  measure_props_v1.sqf  (generated by street_layouts_v1.py - do not edit by hand)
  Run in the Eden editor Debug Console (Ctrl+D), LOCAL EXEC, with the full modset.
  1. Measures every prop the street layouts use (boundingBoxReal).
  2. Lists the objects inside the 3AS CIS checkpoint and FOB compositions.
  The result goes to the clipboard: save it as a text file named prop_sizes_v1.txt
  and attach or commit it (S-5 Terrains/kernel_07dec_tiercity/streets_v1/).
  Do not paste it into chat.
*/
private _classes = [
    {classes}
];
private _rows = ["SIZE;class;alongX;alongY;height;minX;minY;minZ"];
{{
    private _o = createSimpleObject [_x, [0, 0, 5000], true];
    if (isNull _o) then {{ _o = _x createVehicleLocal [0, 0, 5000]; }};
    if (isNull _o) then {{
        _rows pushBack format ["MISSING;%1", _x];
    }} else {{
        private _bb = boundingBoxReal _o;
        private _a = _bb select 0; private _b = _bb select 1;
        _rows pushBack format ["SIZE;%1;%2;%3;%4;%5;%6;%7", _x,
            (_b#0) - (_a#0), (_b#1) - (_a#1), (_b#2) - (_a#2), _a#0, _a#1, _a#2];
        deleteVehicle _o;
    }};
}} forEach _classes;

private _comps = [
    {comps}
];
_rows pushBack "COMPOBJ;composition;vehicle;x;y;z;dir";
{{
    _x params ["_cat", "_comp"];
    private _cfg = configFile >> "CfgGroups" >> "Empty" >> _cat >> _comp;
    if (!isClass _cfg) then {{ _rows pushBack format ["COMPMISSING;%1", _comp]; }};
    {{
        private _p = getArray (_x >> "position");
        _rows pushBack format ["COMPOBJ;%1;%2;%3;%4;%5;%6", _comp, getText (_x >> "vehicle"),
            _p param [0, 0], _p param [1, 0], _p param [2, 0], getNumber (_x >> "dir")];
    }} forEach ("isClass _x" configClasses _cfg);
}} forEach _comps;

copyToClipboard (_rows joinString endl);
hint format ["%1 lines copied. Save them as prop_sizes_v1.txt", count _rows];
"""
    open(os.path.join(HERE, "measure_props_v1.sqf"), "w").write(src)

def write_place_sqf():
    blocks = []
    for i, s in enumerate(STREETS):
        objs = ",\n        ".join(f'[{sqf_str(o["cls"])}, {o["x"]}, {o["y"]}, {o["z"]}, {o["dir"]}]' for o in s.objs
                                    if o["cls"] not in CUSTOM)  # our models are not in the game yet
        blocks.append(f'    [{sqf_str(s.code + " " + s.name)}, {s.l}, [\n        {objs}\n    ]]')
    data = ",\n".join(blocks)
    src = f"""/*
  place_streets_v3.sqf  (generated by street_layouts_v3.py - do not edit by hand)
  Builds every street layout side by side as a test strip for a visual check.
  Use the Virtual Reality map (flat). Open Eden, Debug Console (Ctrl+D), LOCAL EXEC.
  Streets run north; each sits in its own 40 m wide lane starting at _origin.
  Our own models (TC_STR_*) are not in the game yet and are skipped, so S2, S4,
  S6 and S8 show only their 3AS dressing. The S8 lights sit below street level
  (they hang on the stair's walls). The blocks themselves are not placed, only the street props, plus a marker
  with the street's name at its south end. Ctrl+Z undoes the whole strip.
  (The CIS checkpoint copy is left out until its composition's structure is known.)
*/
private _origin = [2000, 2000];
private _streets = [
{data}
];
collect3DENHistory {{
    {{
        _x params ["_label", "_len", "_objs"];
        private _cx = (_origin#0) + _forEachIndex * 40;
        private _cy = (_origin#1);
        private _m = create3DENEntity ["Marker", "mil_dot", [_cx, _cy - (_len / 2) - 6, 0]];
        _m set3DENAttribute ["text", _label];
        {{
            _x params ["_cls", "_ox", "_oy", "_oz", "_dir"];
            private _e = create3DENEntity ["Object", _cls, [_cx + _ox, _cy + _oy, 0]];
            if (!isNull _e) then {{
                _e set3DENAttribute ["rotation", [0, 0, _dir]];
                if (_oz != 0) then {{ _e set3DENAttribute ["position", [_cx + _ox, _cy + _oy, _oz]]; }};
            }};
        }} forEach _objs;
    }} forEach _streets;

}};
hint "Street test strip placed";
"""
    open(os.path.join(HERE, "place_streets_v3.sqf"), "w").write(src)

def write_cp_sqf():
    """Eden script for the real map: the two CIS checkpoints as mission objects (D10b)."""
    cps = ",\n    ".join(f'[{sqf_str(c["name"])}, {c["x"]}, {c["y"]}, {c["dir"]}]' for c in CHECKPOINTS)
    src = f"""/*
  place_cis_checkpoints_v2.sqf  (generated by street_layouts_v2.py - do not edit by hand)
  D10b: the CIS checkpoints are MISSION objects, so Zeus can move, destroy or rebuild them.
  Run once in Eden on the tier city terrain (Debug Console, LOCAL EXEC), then save the
  mission (or save the result as a custom composition to reuse it in every op's mission).
  It expands the 3AS composition 3AS_CIS_Checpoint object by object at each position,
  turned to face the attackers. Positions are ASSUMED until the approach roads are drawn.
  The composition's own facing is ASSUMED north; check one and adjust _cps if it's off.
  Ctrl+Z undoes it.
*/
private _cps = [
    {cps}
];
private _cfg = configFile >> "CfgGroups" >> "Empty" >> "3AS_CIS_Comps" >> "3AS_CIS_Checpoint";
if (!isClass _cfg) exitWith {{ hint "3AS_CIS_Checpoint not found: is 3AS loaded?"; }};
collect3DENHistory {{
    {{
        _x params ["_name", "_cx", "_cy", "_d"];
        {{
            private _p = getArray (_x >> "position");
            private _ox = _p param [0, 0]; private _oy = _p param [1, 0];
            // turn the offset clockwise by _d (Arma heading)
            private _wx = _cx + _ox * cos _d + _oy * sin _d;
            private _wy = _cy - _ox * sin _d + _oy * cos _d;
            private _e = create3DENEntity ["Object", getText (_x >> "vehicle"), [_wx, _wy, 0]];
            if (!isNull _e) then {{ _e set3DENAttribute ["rotation", [0, 0, (getNumber (_x >> "dir")) + _d]]; }};
        }} forEach ("isClass _x" configClasses _cfg);
        private _m = create3DENEntity ["Marker", "mil_flag", [_cx, _cy, 0]];
        _m set3DENAttribute ["text", _name];
    }} forEach _cps;
}};
hint "CIS checkpoints placed";
"""
    open(os.path.join(HERE, "place_cis_checkpoints_v2.sqf"), "w").write(src)

# What stands on the ground of a tall prop (the rest is overhead): lamp poles.
GROUND_FOOT = {"land_3AS_street_light": (0.75, 0.75), "land_3AS_street_light_double": (0.75, 0.75)}
ROAD_OK = ("arrow", "chicane", "hedgehog", "track", "steam", "bollard", "closed side", "marking", "stop sign")

def footprint(o):
    sx, sy, _ = GROUND_FOOT.get(o["cls"], size(o["cls"])[:2]) + (0,)
    a = math.radians(o["dir"])
    hx = abs(sx / 2 * math.cos(a)) + abs(sy / 2 * math.sin(a))
    hy = abs(sx / 2 * math.sin(a)) + abs(sy / 2 * math.cos(a))
    return o["x"] - hx, o["x"] + hx, o["y"] - hy, o["y"] + hy

def checks():
    """With real footprints: ground props stay out of the driving lanes and the block faces,
    every prop stays within its piece's length."""
    problems = []
    for s in STREETS:
        hl = s.l / 2
        road = [(x0, x1) for x0, x1, k in s.bands if k == "road"]
        for o in s.objs:
            if o["cls"] in CUSTOM:
                continue
            x0, x1, y0, y1 = footprint(o)
            if y0 < -hl - 0.6 or y1 > hl + 0.6:
                problems.append(f'{s.code}: {o["cls"]} runs past the piece end (y {y0:.1f}..{y1:.1f})')
            if o["z"] >= 3 or "decal" in o["cls"]:
                continue  # overhead, or flat on the floor
            if x0 < -6.3 or x1 > 6.3:
                problems.append(f'{s.code}: {o["cls"]} pushes into a block face (x {x0:.1f}..{x1:.1f})')
            if s.l == 12 and min(abs(x0), abs(x1)) > 4 and min(abs(y0), abs(y1)) > 4:
                continue  # junction corner = where the walkways meet
            if any(k in o["role"] for k in ROAD_OK):
                continue
            for r0, r1 in road:
                if min(x1, r1) - max(x0, r0) > 0.3:
                    problems.append(f'{s.code}: {o["role"]} ({o["cls"]}) stands {min(x1, r1) - max(x0, r0):.1f} m into a driving lane')
    return problems

if __name__ == "__main__":
    check_classes()
    p = checks()
    for line in p:
        print("CHECK:", line)
    write_json(); write_place_sqf(); render()
    total = sum(len(s.objs) for s in STREETS)
    print(f"{len(STREETS)} layouts, {total} props, {len(used_classes())} classes, sizes "
          + ("MEASURED" if os.path.exists(SIZES) else "ASSUMED") + f", {len(p)} check problems")
