# BLK48 H sump_frame: first block into Arma (export v1)

The first of the ten greybox blocks to go into the game, for a real test on a map. Picked as the easiest to get working:
- fewest triangles of the ten (4,956)
- one broad T1 deck over the whole block: the simplest surface to walk and drive on
- a ramp to T1, so it tests vehicles and AI
- no open scaffold stairs, only two bridge stubs
- tallest part is the core at 56.5 m (E and F go to 72.5 m)

Layout: `../greybox_v2/BLK48_greybox_v2_handoff.md` (variant H). Grey art only. Nothing in this folder has been run in Arma or in the A3OB add-on yet: every in-game claim is UNSURE.

## What's here

| File | What it is |
|---|---|
| `BLK48_H_sump_frame_export_v1.blend` | Export-ready model. Made by `prepare_blk48_export_v1.py` from the greybox v2 file: preview objects removed, each LOD one object, Geometry mass 100 t (vertex mass `a3ob_mass`), AI path links rebuilt as thin triangles because P3D stores faces, not bare lines |
| `a3ob_setup_and_export_v2.py` | Run inside your Blender with A3OB: sets LOD types, building properties and grey colours, exports `kernel_streets/data/blk48_h.p3d`. v1 stopped with "Context missing active object"; v2 copies Geometry's components to Fire and View Geometry itself and sets an active object |
| `kernel_streets/config.cpp` | The mod's config: class `Kernel_Streets_BLK48_H` (D18 tag), in Eden under **Kernel Streets** |
| `test_blk48_h_v1.sqf` | Places the block on VR in Eden and reports its size and building-position count |

LODs in the model: Resolution 0 (2,478 faces), Geometry (127 convex parts, 100 t), Fire and View Geometry, Roadway (54 faces), Paths (79 links; entries `in1..in3`, building positions `pos1..pos17`), Shadow Volume 0, Memory (17 lamp points). Geometry named properties: `class=house`, `map=building`, `damage=no`, `autocenter=0`.

## Steps tonight

1. **Blender 4.5 LTS with A3OB** (A3OB 2.5.1 crashed Blender 5.2 on export). Install Arma 3 Object Builder (Edit > Preferences > Get Extensions, search "Arma 3 Object Builder"; or the zip from its GitHub releases, then Install from Disk) and enable it.
2. **Export the P3D.** Open `BLK48_H_sump_frame_export_v1.blend`. Scripting tab > Open `a3ob_setup_and_export_v2.py` > Run Script. It writes `kernel_streets/data/blk48_h.p3d`. Look at the add-on's log (Window > Toggle System Console) for warnings.
3. **Pack the mod.** Arma 3 Tools > Addon Builder:
   - Source directory: this folder's `kernel_streets`
   - Destination: a new folder `@kernel_streets\addons`
   - Options > Addon prefix: `kernel_streets`
   - Binarize: on

   If binarizing fails, turn Binarize off and add `*.p3d` to the files to copy, then pack again. Arma can load an unbinarized model for a test.
4. **Load it.** Launcher > Mods > Local mod > the `@kernel_streets` folder, alongside your usual mods.
5. **Place and check.** Eden, VR map, scenario loaded: paste `test_blk48_h_v1.sqf` into the Debug Console, LOCAL EXEC. It places the block at (2600, 2300) and shows a hint like "Size 48 x 48 x 56 m. Building positions: 17". The same text goes to your clipboard.
6. **Tests (from the concept doc):**
   - **T3 players:** walk, run and go prone on the deck, the ramp, the core stair and the door thresholds; drive a vehicle up the ramp onto T1. Pass: no falling through, no jitter at seams.
   - **T2 AI:** put a squad on the ground and order it to building positions on T1, T2 and T3 (by the ramp and the core stair). Pass: they reach each tier without walking off or stopping below.
   - **T4 shade:** set noon and look at the street under T1.

## What to send back

The test hint, a screenshot or two, the RPT lines for `blk48_h` if anything errors, and how T2 and T3 went. "Building positions: 0" means the path network didn't come through, which is the most likely thing to need a second pass.

## UNSURE until it runs

- That the add-on picks up every setting from the script, especially LOD types and named properties.
- Whether the Paths LOD works as built (links as thin triangles, `in`/`pos` names).
- Whether 100 t, `damage=no` and `autocenter=0` are the right building values.
- Whether `House_F` is the right parent class.
- Roadway faces have no surface material, so they use the default sound and friction.
- No lower LODs and no textures.

## In game, 9 Dec (Kernel)

Loaded and placed in Eden on VR. Arma reports:
- model `kernel_streets\data\blk48_h.p3d`
- bounds x -30..30, y -36..30, z -0.5..56.5 (block plus ramp and stubs)
- LODs Resolution 0, Shadow 0, Geometry (127 components), Memory (17), Roadway, Paths (20 named points), View and Fire Geometry (127 each), plus Shadow 1000, which Arma generates itself
- **17 building positions**, so the Paths LOD works as built (thin-triangle links, `in`/`pos` names)

What it took:
- **Blender:** use Blender 4.5 LTS. A3OB 2.5.1 crashed Blender 5.2 on export. Use `a3ob_setup_and_export_v2.py`.
- **Addon Builder, working settings:**
  - Binarize off
  - Addon prefix exactly `kernel_streets`
  - files to copy directly: the default list plus `;*.p3d;*.cpp`
  - pack into a clean `@kernel_streets\addons`
- **Wrong prefix:** the first pack had prefix `Kernelstreets\`, so the model path didn't resolve and Arma showed a stand-in model (3.3 x 8.8 m, 0 building positions).
- **Missing config:** with Binarize off, Addon Builder leaves `config.cpp` out unless `*.cpp` is in the copy list.
- **Not yet tried:** binarized packing with the right prefix.

Tests T2 (AI), T3 (players and vehicles) and T4 (shade): to run.

## Kernel's tests on H, 9 Dec

- T3 players: deck and ramp walk fine.
- Vehicles: every vehicle Kernel tried was too big to get up the ramp (6 m wide, two 24 m flights at 1:3, a landing halfway at +8 m). They drive fine on the deck when placed there. OPEN: should the ramps take vehicles? If yes: wider, a straight run, gentler, or a vehicle lift; to decide.
- T2 AI and T4 shade: not reported yet.

## All ten blocks (9 Dec)

The other nine blocks are prepared the same way as H. They're exported by one generic script.

| File | What it is |
|---|---|
| `BLK48_<letter>_<name>_export_v1.blend` (x10) | export-ready models, from `prepare_blk48_export_v1.py <variant>` |
| `a3ob_setup_and_export_v3.py` | replaces v2: works on any of the ten (names the P3D from the file name) and from the command line |
| `export_all_blk48_v1.bat` | exports all ten in one go: Blender 4.5 in the background, log in `export_log_v1.txt` |
| `kernel_streets/config.cpp` | now ten classes, `Kernel_Streets_BLK48_A` to `_J`, sharing a hidden base class |
| `test_blk48_all_v1.sqf` | places all ten in a row on VR (from 2600, 2500, 90 m apart) and reports each block's height and building positions against the expected count |

Expected building positions:

| Block | A | B | C | D | E | F | G | H | I | J |
|---|---|---|---|---|---|---|---|---|---|---|
| Positions | 23 | 37 | 21 | 16 | 36 | 12 | 20 | 17 | 22 | 24 |

Steps:
1. **Export.** Double-click `export_all_blk48_v1.bat`. It looks for Blender at `C:\Program Files\Blender Foundation\Blender 4.5\blender.exe`; edit the file if yours is elsewhere. Check that it prints ten "A3OB export" lines and that `kernel_streets\data` holds `blk48_a.p3d` to `blk48_j.p3d`. If the batch has trouble, open each `.blend` in Blender 4.5 and run `a3ob_setup_and_export_v3.py` from the Scripting tab instead.
2. **Pack.** Same Addon Builder settings as before:
   - prefix `kernel_streets`
   - Binarize off
   - copy list plus `;*.p3d;*.cpp`
   - pack into the cleared `@kernel_streets\addons`
3. **Check.** Restart Arma and paste `test_blk48_all_v1.sqf` into the Debug Console on VR.

## AI test results on H, 9 Dec

- **Unbinarized pack (v2 test, one soldier):** the ground soldier walked to the spot under his +16 target and waited.
- **Binarized pack (v3 test):** the deck soldier went +16 -> +32 by the core stairs, REACHED in 131 s. Every ground soldier (+16, +32, +48) walked to the spot under his target and waited ("still trying").
- So the block's internal paths work, and entering from the ground doesn't.
- With the binarized pack, players can no longer walk up the main ramp; they could with the unbinarized one. Cause unknown.
- Next: `test_blk48_ai_v4.sqf` lists the exits Arma found (`buildingExit`) and starts a soldier on each exit.

## Main ramp foot rebuilt (export v2 blends)

**Problem:** with the binarized pack, players walked straight through the lowest flight of the main
ramp. Every other stair, deck and ramp worked. The lowest flight is the only walkable surface entered
straight from the ground: its roadway foot sat at exactly z 0 (terrain level) and its collision slab
dipped to z -0.5. Checks on the model found nothing else wrong (faces all point the right way, every
collision part is closed and convex, no warped faces).

**Fix (`fix_ground_ramp_v1.py`, plain Blender, already run):** for the six blocks with the main ramp
(A, B, E, G, H, J):
- Roadway: the flight now starts at +0.15 m, with a 1 m flat toe step at +0.15 (x 24..25).
- Geometry: the old slab is split into three convex parts with nothing below ground: toe box
  (x 24..25, z 0..0.15), a foot solid to the ground (x 18..24, under 2 m of head room there anyway),
  and the 0.5 m slab (x 0..18).
- Fire and View Geometry are re-copied from Geometry. Mass stays 100 t.
- The visual model is unchanged, so the ramp foot can look 0.15 m low; fine for greybox.

C, D, F and I have no main ramp and are copied unchanged, so all ten have a `_export_v2.blend`.
Export with `export_all_blk48_v2.bat` (same as v1, but uses the v2 blends and logs to
`export_log_v2.txt`). This is a best guess at the cause: untested in game.

### Ramp foot fix result (10 Dec)

The v2 export (raised foot, collision split into three parts) did **not** fix it: on the binarized
pack players still fall through the lower flight, walking up from the ground or down from the
middle landing. So the ground entry wasn't the cause; it's the lower flight itself. The upper
flight and the landing work. In the model the two flights match apart from their direction.
Next: `test_blk48_ramp_probe_v1.sqf` asks Arma what collision, view, fire and walkable surfaces it
actually has at points along both flights.

### Ramp probe result (10 Dec, binarized v2 pack)

Lower flight: no GEOM, VIEW or FIRE surface at any of the four points, and a dropped soldier fell
to the ground at each. Middle landing: no GEOM, VIEW or FIRE either, but the soldier stood on it at
+8 (its Roadway survived). Upper flight: all three present at the expected heights, soldier stood.
So binarizing drops whole collision parts (the same ones in all three collision LODs), not just
the Roadway. The model itself checks clean: parts closed, convex, outward-facing, no vertex in
two parts. Next: `test_blk48_collision_scan_v1.sqf` lists every one of H's 129 collision parts
Arma is missing, to find what the dropped ones have in common.

### Collision scan v1 result and the v3 fix (10 Dec)

Scan v1 on the binarized v2 pack: 80 of H's 129 collision parts found. Missing: 46, 48-50, 52,
54-55, 57-58, 60-92 (columns, ramp pillars), 96-97, 99-101 (core walls), 128-129 (new ramp foot).
v1 had blind spots (Arma's line test reports only the first surface per object by default, and its
vertical lines started inside the deck above each column), so some columns may be false alarms.
The ramp and landing are missing for certain (two separate tests).

All parts have identical data (8 corners, 6 faces, weight 1, one material), so the cause is where
they sit. Best explanation: binarizing welds corners that sit at exactly the same spot, merges the
touching parts and drops the merged shape when it isn't convex. The other possibility is a cap of
about 80 parts.

v3 (`fix_collision_inset_v1.py`, already run on all ten): every collision part shrunk 1 cm per side
about its own centre, and parts that overlapped at a corner (rails) shrunk again, so no corner is
shared anywhere (checked: 0 shared, 0 non-convex, mass 100 t, Fire/View re-copied). Roadway,
visual, paths unchanged. Export with `export_all_blk48_v3.bat`.
`test_blk48_collision_scan_v2.sqf` checks every part of H or B with sideways lines and all hits.
If B (225 parts) also shows about 80 found, it's a cap, not welding.

### Scan v2 result and the placement question (10 Dec, binarized v3 pack)

Ramp still not walkable with v3 (1 cm inset), so touching corners weren't the cause.
Scan v2 on H (the one in the row, about 3230, 2500): 113 of 129 found. Missing: 46, 48, 49, 50,
52, 54, 55, 57, 58, 60, 62, 64, 65, 103, 128, 129. Every missing part lies past about y -29 or
x 28 in the block's coordinates (103 is a thin plate below ground, likely a scan false alarm: the
line runs under the terrain). Parts that cross those lines are found. Not a part count limit.
Arma's boxes for the block are complete: boundingBoxReal [-30,-36,-0.5]..[30,30,56.5],
Geometry [-29.99,-35.99,-0.49]..[29.99,29.99,56.49].
New lead: the ramp worked earlier on an H placed alone at (2600, 2300); the failing tests used the
row. Arma files objects in map grid squares, and a big object filed in too few squares loses
collision where it reaches into the others, along straight lines. `test_blk48_placement_scan_v1.sqf`
places five copies at different spots and headings and scans each.

### Placement scan result (10 Dec): it's where the block stands

Five copies of the same binarized H: (5000,5000) h0 missing 48,55,60; (5150,5000) h90,
(5300,5000) h180 and (5450,5000) h270 missing 48,55,60,62,128,129; (5612,5012) h0 missing none
(103, the plate under the ground, shows in all five: a scan false alarm, the line runs under the
terrain). So the collision is in the packed model; Arma's map filing loses the parts far from the
block's centre. Collision within about 34-35 m of the centre (on the flat) was always there;
further out it depends on the spot (up to 41 m at the last one). H's lower ramp, landing and
stub rails are 35-41 m out. Binarizing was never the cause: the first walk test was on a lucky spot.

Test 1 (config only, no export): `mapSize` 48 -> 96 in kernel_streets/config.cpp, in case Arma
uses it for how far the block reaches. Repack and rerun the placement scan.
If that doesn't help: keep every object's collision within ~34 m of its own centre, by splitting
the main ramp (and the bridge stubs) into separate small objects placed with each block.

### mapSize test result and the split (10 Dec)

mapSize 96 made no difference (identical placement scan), so it's set back to 48. Kernel decided:
split the main ramp and the bridge stubs off as separate objects.

`split_outer_parts_v1.py` (already run) turns each v3 blend into v4 blends: the block (everything
inside the 48 m footprint, reach 33.9 m at the corners, which held in every test) plus one object
per outer group: the main ramp (A, B, E, G, H, J; reach 20.1 m from its own centre) and each bridge
stub (6 m, reach 4.2 m). 46 files in all; every face and the full 100 t mass accounted for. AI paths
and memory points stay with the block (the ramp's path nodes now run over the ramp object).
Each part's origin is at ground level under its own middle; offsets are in blk48_parts_v1.json and
in the config: block classes list `kernel_parts[] = {{class, x, y, z}, ...}`, part classes
`Kernel_Streets_BLK48_<L>_Ramp` / `_Stub_T<n>_<N|E|S|W>` carry `kernel_block` and `kernel_offset[]`.

New: `a3ob_setup_and_export_v4.py` (P3D name from the file), `export_all_blk48_v4.bat`,
`place_blk48_parts_v1.sqf` (Eden: adds missing parts to every block in the scenario),
`test_blk48_h_v2.sqf`, `test_blk48_all_v2.sqf` (place parts too), `test_blk48_placement_scan_v2.sqf`
(H plus parts at the five spots), `test_blk48_ai_v5.sqf` (ignores parts when picking the block).
Untested in game.

### Placement scan v2 result and square outlines (10 Dec)

With the split: the block H kept all 100 collision parts at all five spots. The ramp kept all 22
at headings 0 and 180 but lost 13 at 90 and 270 (both landings with their rails and columns, and
the toe: everything 12-18 m from its centre along its 36 m length). That isn't a distance limit.
Every result so far fits one rule: Arma files an object under the map squares its outline covers
as if it weren't turned, so what a turn swings outside that outline has no collision.

`fix_square_outline_v1.py` (already run, v4 -> v5, all 46 files): four 1 cm triangles at
(+-R, +-R), 5 cm below ground, in the visual LOD, and four Memory points at the same corners,
R = farthest reach + 2 m (block 44: its AI paths still reach 41.7 m over the ramp; ramp 23;
stub 7). Collision, walkable surfaces and shadows unchanged. Export with
`export_all_blk48_v5.bat`; `test_blk48_placement_scan_v3.sqf` checks ten spots and headings.

### Placement scan v3 result (10 Dec): collision solved for grid-aligned blocks

Ten spots: the ramp and both stubs kept all their collision at every spot and heading (0, 45, 90,
135, 180, 270, 315). The block kept all 100 parts at nine; at (6350, 5020) heading 315 it lost the
core's north-east corner (parts 100, 101, 105, 113, 121, 30-31.5 m out, pointing due north).
So on top of the unturned-outline rule there is a limit of roughly 30 m along a map axis,
depending on where the grid lines fall. A block at 0/90/180/270 reaches 24 m along each axis
(held at every spot in every scan); at a diagonal its corners reach 34 m.
Rule: BLK48 blocks face 0, 90, 180 or 270 degrees (the city sits on the 48 m street grid anyway).
Ramps and stubs (reach <= 20 m) may face any way. Blocks at an angle would need splitting into
quarters. `place_blk48_parts_v2.sqf` warns about blocks at other headings.

Confirmed by hand (10 Dec): H turned to 90 degrees with its parts re-placed by
`place_blk48_parts_v2.sqf`; Kernel walked the main ramp from the ground to the deck. The collision
problem is closed for grid-aligned blocks. Next: AI test v5 (ground AI entering the block).

### AI test v5 result (10 Dec, H turned 90 degrees, v5 export)

3 exits found (ramp foot, both core ground doors). Every soldier starting on the ground, including
one standing exactly on each exit, walked 37-64 m to the spot under his target and waited ("still
trying"). Deck +16 -> +32 by the core stairs: reached in 131 s again. The Paths LOD checks out:
each of in1-in3 connects to all 17 pos points, no duplicate vertices. So either Arma ignores the
entrances for this block, or doMove to a building position from outside doesn't work as the test
assumes. Control: `test_ai_control_cargo_tower_v1.sqf` runs the identical test on a vanilla
Cargo Tower. (v5's result line said "v4": label fixed.)

### AI control result (10 Dec): our block is the problem, not the test

The identical test on a vanilla Cargo Tower: ground soldiers reached +5 and +9 (the +13/+18 levels
are ladders, which AI don't climb), soldiers on 7 of its 8 entrances reached +5. So doMove to a
building position works. Our door-to-deck route is built exactly like the deck-to-deck climb that
works (same 34 deg flights). The difference: the Cargo Tower's entrances sit just outside its
walls; ours sit 11 m inside the footprint under the deck (core doors) or inside the ramp object.
Suspect: the game treats the ground under a building as blocked, so ground AI can't reach them
(and couldn't use the street under the decks either). `test_blk48_ground_walk_v1.sqf` sends
soldiers to ground spots at increasing depth under the block.

### Ground walk result (10 Dec): the ground under the block is open to AI

All five reached (outside, 3 m under the edge, under the middle, the core door, inside the core
at the foot of the stairs). So the entrances can be reached; what fails is a ground soldier being
routed onto the building's paths for a deck target, while a soldier already on the deck is
routed fine. Suspect: from the ground the game must find which building a target spot belongs to
and only looks near the building centre (Cargo Tower: small; our deck spots: 8-25 m out).
`test_blk48_ai_v6.sqf` sends ground soldiers to every lowest-deck spot (labelled by distance from
the centre), plus core-foot-up and deck-down runs.

### AI test v6 result (10 Dec): not a distance limit

doMove from 50 m out: only deck spot [6,18] reached (50 s); the other 14 failed, including the
four 8 m from the centre. Core foot -> [6,18] and both deck-down runs worked. In the Paths LOD,
[6,18] and [18,6] have identical routes (15 hops from the core door, one step past the stair
top), yet only [6,18] works. `test_blk48_ai_v7.sqf` orders the ground soldiers with a group
waypoint attached to the block plus the building position number (no position lookup), and sends
core-foot soldiers by doMove to [18,6] and [6,6].

### AI test v7 result (10 Dec) and entrance experiment

House-position waypoints from 50 m out: all 15 failed (even [6,18]). Core foot -> [18,6] and
[6,6] by doMove: both reached. So the deck and stair paths work once a soldier is on them; what
fails is getting from outside onto them. In v4 soldiers standing on in2/in3 (core doors, under
the deck) failed while the core foot node works. Suspect: entrances under the deck or inside the
block outline are ignored. Experiment: `make_entrance_test_v1.py` -> BLK48_H_sump_frame_export_v6.blend
with in4 (9,26), in5 (5,34), in6 (1,47) fed from the core door; export with
`export_blk48_h_entrance_test_v1.bat`; test with `test_blk48_ai_v8.sqf` (a soldier on every
entrance, doMove to [-6,-6]).

### AI test v8 result (12 Dec) and entrance height fix

Soldiers on all 6 entrances of the experiment H (core doors, 26, 34 and 47 m out) and one from
60 m north: all failed, ending under the target. So entrance position is not the cause. The BI
wiki LOD page says entrance points (inN) must be above the terrain surface for AI to see them;
all ours were at exactly z 0. `fix_entrance_height_v1.py` lifts every Paths vertex below z 0.05
to +0.3 m in all ten blocks (v5 -> v7 blends). Export with `export_all_blk48_v7.bat` (blocks v7,
ramps and stubs v5), test with `test_blk48_ai_v9.sqf`. The H v6 entrance experiment is now obsolete.

### Folder cleanup (12 Dec)

Deleted (all recoverable from git history): blends v1-v4 and the H v6 entrance experiment,
`a3ob_setup_and_export_v1-v3.py`, `make_entrance_test_v1.py`, `export_all_blk48_v1-v5.bat`,
`export_blk48_h_entrance_test_v1.bat`, `test_blk48_ai_v1-v8`, `test_blk48_all_v1`,
`test_blk48_h_v1`, `test_blk48_collision_scan_v1`, `test_blk48_placement_scan_v1-v2`,
`place_blk48_parts_v1`. The fix scripts that read v1-v4 blends need those restored from history
to be rerun. Current: blocks v7, ramps and stubs v5, `a3ob_setup_and_export_v4.py`,
`export_all_blk48_v7.bat`. The v5 block blends can go once AI test v9 confirms v7.

### AI test v9 result (13 Dec): lifting the entrances did not help

v7 export, block H: soldiers on all 3 entrances and one from 60 m north all failed, ending on the
ground under [-6,-6]. Every ground run so far ends under the target, as if the game never
connects the target to the building, unless the soldier starts on the building paths (core foot).
`test_ai_control_large_v1.sqf` runs the same ground test on large vanilla buildings (barracks,
offices, hospital, two Tanoa high-rises) to see whether building size is the difference.
