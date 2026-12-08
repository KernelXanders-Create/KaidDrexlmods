# Rise block v1: a full-rise street block in Eden

One 48 x 48 m block that climbs through every tier (D3: T0 +0, T1 +16, T2 +32, T3 +48, T4 +64), built from 3AS props so it can be walked in Eden tonight. The real block is the one-object BLK48 model (`../greybox_v2/`), which still needs exporting to P3D. Plan and side view: `RISE_BLOCK_v1_plan.png`.

| Level | What's there |
|---|---|
| T0 | 12 m streets on all four sides, street lights on both kerbs (v4 facing rule) |
| T1 +16 | deck over the whole block, 49.7 x 51.8 m (10 x 4 catwalks) |
| T2 +32 | 34.8 x 38.8 m (7 x 3) |
| T3 +48 | 24.8 x 25.9 m (5 x 2) |
| T4 +64 | 9.9 x 12.9 m (2 x 1) |

- Decks: `3AS_Sullust_4x12_catwalk` edge to edge; `3AS_Sullust_Railing_4` on the edges; a `land_3AS_light_s_small` on each corner.
- Pillars: `3AS_Pipe_Pillar`, stacked 3 high, about every 12 m, standing on the deck or street below.
- Climb: pipe ladders (10 + 5 + 3 m), one per tier, going round the block: T1 from the north street, T2 east, T3 south, T4 west. The railing has a gap where each ladder arrives.
- The script measures every prop when it runs and fits the block to those sizes. It puts the measured sizes on the clipboard.
- About 390 objects. `rise_block_v1_check.py` mirrors the maths with the props' measured sizes. Pillars and ladders all land on the surface below, and nothing clashes.

UNSURE until seen in game: which way the ladders face (the climbing side may need turning 180 degrees); the ladders' real heights (assumed 10 / 5 / 3 m; the script adapts); and whether the catwalks look solid enough for D8 (solid decks). AI won't use ladders, so this is for players and for the look.

Run it in Eden on the VR map (Debug Console, LOCAL EXEC, or `execVM "place_rise_block_v1.sqf"`). It builds at (2200, 2300) and moves the camera there. Ctrl+Z undoes it.

## v2 script: place_rise_block_v2.sqf

v1 showed nothing at all when Kernel ran it. v2 is the same block. It says "Rise block: starting" the moment it runs and counts up every 25 objects, so a run that never starts can be told apart from one that is still building. It also renames two variables I'd called `_x` and `_y`, which clash with Arma's loop variable `_x`. If v2 shows nothing either, check the file is in the scenario folder (`hint str fileExists "place_rise_block_v2.sqf"`), or turn on "Show script errors" in the launcher.

## v3 script: place_rise_block_v3.sqf

v2 ran, but the decks had gaps of about 1 m between the catwalks. The catwalk measures 4.97 x 12.95 m, but its walkway plate is the 4 x 12 m in its name; the rest is trim. v3 lays the catwalks at 4 x 12 m, so the decks are now exactly 48, 36, 24 and 12 m square, on the 12 m grid. Check and plan: `rise_block_v3_check.py`, `RISE_BLOCK_v3_plan.png`. If the trim now overlaps and flickers where tiles meet, the plate size is the number to tune (`_deckPitch`).

## v4 script: place_rise_block_v4.sqf

v3 (pasted into the Debug Console) built only T1's deck and pillars, with no railings, ladders or higher tiers. It built one tier completely before the next, and something in T1's ladder or railing step stopped the rest. Also, Arma ladders can't be stacked: you step off each one into the air, and no 3AS ladder spans a 16 m tier.

v4 builds in separate passes (all decks, all pillars, railings, corner lights, street lights, test bay), so one failing pass can't stop the others. The final hint lists what each pass built. The block has no climbs yet. Instead, a climb test bay on the north street has one of each 3AS ladder (`Pipe_Ladder_10`, `Pipe_Ladder_20`, `Ladder10`, `Ladder5`) against the T1 deck, plus the stair pieces (`GenericStairsL`, `GenericStairsLongL`, `GenericLandingL`), each labelled. Kernel checks which can be climbed and which way they face, and the measured sizes go on the clipboard. The next version builds real climbs from that.
