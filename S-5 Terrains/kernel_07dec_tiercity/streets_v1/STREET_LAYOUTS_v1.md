# Street layouts v1: S1-S10 dressed with 3AS props (for review: D15)

The ten street variations approved in D13 (`concept_v2/STREETS_v1.md`), dressed with modset props per D13b. Every class name below is in your editor export (`tools/mod_classes_export_v1.txt`); the generator refuses any that isn't. Layouts are AI, not yet reviewed. **Prop sizes are ASSUMED** (guessed from their names) until they are measured in Arma; see step 1 below.

`STREET_LAYOUTS_v1_plans.png` shows all twelve pieces from above. 168 props, 49 classes, 12 pieces.

## The streets

Frame: x across the 12 m street (block faces at x = +/-6), y along a 48 m block side, heights above street level.

| # | Street | What dresses it | Props | Needs a new model? |
|---|---|---|---|---|
| S1 | Freight lane | 4 street lights, 2 lane-arrow decals, crate stacks and barricades tight to the block bases (lanes left clear) | 10 | no |
| S2 | Market street | 8 stalls (Tatooine market shade + bar-top counter + crates/barrels behind), shop holosigns at +4.5 m on the block faces, vendor terminal, jukebox | 30 | no |
| S3 | Pipe alley | 3AS large pipes at waist height plus a pipe at head height along the west side, 5 support pillars, one pipe crossing ramp; lights and a wall vent on the walk | 18 | no |
| S4 | Drain street | 4 Sullust floor grates over the drain, steam vents, 4 lights | 11 | **yes: STR_DRAIN48**, a 48 m drain-channel object. A 1 m trench is too narrow for the heightmap |
| S5 | Barricade street | 3 H-barrier walls in a chicane (alternate sides, 12 m apart), 2 CIS barricades, 2 hedgehogs, stop sign, blinking red light | 9 | no |
| S6 | Loading bays | Czerka 12 m container and a small container parked in bays, factory crane, cart, skip, bay box decals, yellow bay lights at +5 m | 11 | **yes: a BAYS version of the block base** (the 4 m cut on the east side) |
| S7 | Rail street | 4 x 10 m track down the centre, 2 wire gantries (stacked pipe pillars + a pipe across at +6.5 m), overhead wire along the street | 18 | no, but the track is **base-game Apex** (`Land_Track_01_10m_F`). 3AS has no rail |
| S8 | Stair street | railings on the landings, stair lights, "down" holosign | 11 | **yes: STR_STAIR48**, a 12 m wide stair object down to the Sump. 3AS stairs are single narrow flights |
| S9 | Cable street | S1 lights plus a Sullust 4x12 catwalk slung across at +10 m, 4 cables (hose) at +7 to +11 m, 4 hanging holosigns, purple lamp rigs at +9 m | 16 | no |
| S10x | Junction X | highway light as signal mast, 2 krayt-tooth bollards per corner, stop signs | 12 | no |
| S10t | Junction T | as X, low wall on the closed side | 11 | no |
| S10l | Junction L | as X, low walls on the two closed sides | 11 | no |

Positions for every object are in `street_layouts_v1.json`, with each prop's mod and model path (the model path is what Terrain Builder will need).

## CIS checkpoints on the approaches (D10)

3AS ships a CIS checkpoint composition: **`3AS_CIS_Checpoint`** (their spelling) in category `3AS_CIS_Comps`. There is also `3AS_CIS_FOB`. Placement (AI; the approach roads are ASSUMED straight from the map edge to each gate until the road network is drawn):

| Checkpoint | Position (m) | Facing | Road |
|---|---|---|---|
| CP South | 2560, 710 | south (toward the attackers) | south freight highway, 600 m short of the South gate at (2560, 1310) |
| CP West | 710, 2560 | west | west approach road, 600 m short of the West gate at (1310, 2560) |

Terrain Builder can't place a composition, so on the terrain it goes in as its single objects. The measure script lists what's inside it, so I can write those out with their offsets. One question for you: it can be terrain objects (permanent, cheapest) or mission objects (Zeus can move it, and it can be destroyed and rebuilt between ops). I'd suggest **mission objects**, because it is a fight objective.

## What I need you to run (about two minutes)

1. **Measure the props.** In Eden with the full modset, open the Debug Console (Ctrl+D), paste in `measure_props_v1.sqf` and press LOCAL EXEC. Save the clipboard as **`prop_sizes_v1.txt`** and attach it or commit it into `streets_v1/`. It's about 60 lines. Please don't paste it into chat. It holds the real size of all 49 props and the object list of the CIS checkpoint and FOB. Once I have it, I'll re-run the generator. Pipe, wall and track runs then space themselves to the real lengths, and each prop is turned so its long side follows its run.
2. **Look at it in Arma (optional, best after step 1).** On the Virtual Reality map, run `place_streets_v1.sqf` the same way. It lays all twelve pieces side by side in 40 m lanes from (2000, 2000), each with a name marker, plus a copy of the CIS checkpoint to the east. One Ctrl+Z removes it all. The blocks aren't placed, so the block faces are imaginary lines 12 m apart.

## Known limits (UNSURE until tested)

- Sizes and model facing are ASSUMED. Until step 1, some props may be turned 90 degrees wrong or overlap.
- `place_streets_v1.sqf` sets heights through the Eden "position" attribute, which I believe is above-terrain height. Overhead pieces (S7, S9) may sit at the wrong height if that's wrong.
- S5 chicane on a terrain road: AI drivers may stop at the walls instead of weaving through. This needs a quick drive test.
- The S9 cables are 20 m hoses across a 12 m street, so their ends run 4 m into the block faces. That's fine visually if the hose model sags, but it needs a look.
- S2 market shades are Tatooine cloth, a desert look in a metal city. See D15c.

## Files

- `street_layouts_v1.py` generator: all layouts as data, checks (props inside the piece and out of the driving lanes, class names in the export), outputs.
- `street_layouts_v1.json`: every placed object.
- `STREET_LAYOUTS_v1_plans.png`: plans.
- `measure_props_v1.sqf`, `place_streets_v1.sqf`: generated Arma scripts.
