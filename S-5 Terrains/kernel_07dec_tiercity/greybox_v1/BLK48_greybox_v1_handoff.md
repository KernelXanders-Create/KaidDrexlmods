# BLK48 greybox v1: handoff

One 48 x 48 m city block built as **one Arma object** (D6 (a), block-as-building), grey art only, for engine tests T2-T4 in `concept_v2/CONCEPT_v2.md`. Everything here is a first guess for testing, not final art. Nothing has been loaded in Arma yet: every in-engine claim is UNSURE.

Build: `python3 BLK48_greybox_v1_build.py --out BLK48_greybox_v1.blend --render previews` (bpy module) or `blender --background --python BLK48_greybox_v1_build.py -- --out ...`.

![SE](previews/BLK48_v1_se34.png)
![paths](previews/BLK48_v1_paths_se34.png)
![NW](previews/BLK48_v1_nw34.png)
![under T1](previews/BLK48_v1_street_under_T1.png)
![top](previews/BLK48_v1_top.png)

## What is in the block

| Part | Value | Tag |
|---|---|---|
| Footprint | 48 x 48 m (4 x 4 cells of 12 m), origin at the centre, ground Z = 0, +Y north | HUMAN grid (D4) |
| Tiers | T1 +16 m: 14 cells (all but the core and a 12 x 12 light well); T2 +32 m: 6 cells (west column + north row); T3 +48 m: 3 cells round the core | HUMAN tiers (D3); cell picks AI |
| Decks | 1.5 m (0.4 m plate + 1.1 m girders), 14.5 m clear below; solid (D8) | HUMAN (solid); thickness ASSUMED |
| Parapets | 1.1 m, 0.25 m, solid, on every open deck edge | AI |
| Tower core | NE cell, 12 x 12 x 56 m, 0.5 m walls; square switchback stair inside (4 flights of 4 m per tier, 33.7 deg, 16 steps of 0.25 m); a door 2.5 x 2.6 m onto the decks at each tier (west side T0-T3, south side T0, T1, T3) | AI |
| Ramp | off the south side, T0 to T1 in two 24 m flights at 1:3 (18.4 deg), 6 m wide, mid landing at +8 m | AI |
| Bridge stubs | 6 x 6 m: T1 east, T2 north. A neighbour block's stub closes the 12 m street between them. **In a single-block test their ends are open drops** | AI |

## LODs (collections named for the Arma 3 Object Builder add-on)

| Collection | Contents | State |
|---|---|---|
| `LOD_Resolution_0` | Decks, Girders, Parapets, Columns, Core, Stairs, Ramp, Bridge_Stubs; ~5,800 tris; flat colours (yellow/orange = ramp, stairs, stubs) | greybox |
| `LOD_Geometry` | 152 convex components (boxes and sloped prisms), groups `Component01..152`. Stair flights have **no** geometry (walked on Roadway only, the usual practice); landings do | **mass not set** |
| `LOD_FireGeometry`, `LOD_ViewGeometry` | copies of Geometry (all solid, D8) | ready |
| `LOD_Roadway` | 61 faces: deck tops, stubs, ramp flights and landings, stair landings, one inclined plane per stair flight, door thresholds | **surface/texture not set** |
| `LOD_Paths` | 78 nodes, 84 edges. `in1` ramp foot, `in2`/`in3` the core's ground doors; `pos1..pos23` one per deck cell | see checks |
| `LOD_ShadowVolume` | closed boxes: decks, columns, core walls and roof | ready |
| `LOD_Memory` | `lamp_1..23`, one under each deck cell | ready |
| `PREVIEW_ONLY` | ground, 1.8 m men, path tubes. **Do not export** | - |

## Checks the script ran (MEASURED on the model)

- Every path edge, sampled at 11 points, lies over a Roadway face (or on terrain at Z = 0): 0 failures.
- All 78 path nodes are reachable from `in1`: one connected network, ramp to T3.
- Steepest path edge 33.7 deg (the stairs); ramps 18.4 deg.
- Bounds x -24..30, y -36..30, z -0.5..56.5; bounding sphere about 48 m (whether that size behaves in Arma: UNSURE, test T2).

## To get it into Arma (your side; I cannot run these here)

1. Open the .blend with the A3OB add-on; on each `LOD_*` collection's mesh set the LOD type to match the name. Delete `PREVIEW_ONLY`.
2. Geometry LOD: set the total mass (a large building value; to choose) and the named properties a building needs (the usual `class = house` type set; to confirm against a vanilla building's p3d).
3. Roadway: give the faces a metal surface (the texture/rvmat that maps to a metal `.bisurf`; to confirm).
4. Paths LOD: confirm that Arma takes `in*` as entries and `pos*` as building positions from vertex names (UNSURE; check against a vanilla building).
5. Export `.p3d`, pack with a minimal `CfgVehicles` entry derived from a vanilla house class, place on a flat VR/test terrain.

## Tests this block is for

| # | Test | Pass |
|---|---|---|
| T2 | AI squad ordered from the ground to `pos` points on T1, T2, T3, by the ramp and by the core stair; 5 runs each | reaches each tier, no falling, no walking to ground below instead |
| T3 | Players walk, run, prone on deck, ramp, stair, thresholds; drop a vehicle on T1 | no falling through, no jitter at seams |
| T4 | Noon sun: how dark is the street under T1 (the shadow volume)? | visibly shaded |
| T2b | Two blocks 60 m apart on centres so the T1 stubs meet: does AI cross between two objects at +16 m? | expected to FAIL (paths do not join between objects); tells us whether bridges must live inside a block |

Known gaps: no textures, no lower LODs, stub ends unguarded, no lift, no interiors in the core beyond the stair.
