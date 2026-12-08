# FIRSTCO_KERNEL_RETURN_K1: the three landforms as plan views

Return for `JOB_K1_LANDFORMS.md`, worked from pack `KERNEL_HANDOFF_FIRSTCO_20261206_v2` (7 Dec). Status of this README: **DRAFT, AI until Kernel accepts it.**

Every design choice in this return was made by Kernel one item at a time from two or three options. The assistant drew and wrote to those choices, and Kernel read and accepted each piece, so everything below is HUMAN unless marked AI. Every number carries MEASURED, ASSUMED or UNSURE. A, B and C are presented without ranking.

## What is in it

| File | What |
|---|---|
| `K1_A_SOUND_SHEET_v1.md` | Landform A: story, numbers, districts, three weak points |
| `K1_A_SOUND_PLAN_v2.png` | Landform A plan view (v1 also included: v2 only enlarges the peak and moves one label) |
| `K1_B_CAPE_SHEET_v1.md` | Landform B: the same five items |
| `K1_B_CAPE_PLAN_v2.png` | Landform B plan view (v1 also included: v2 only removes "draft" from the title) |
| `K1_C_LAKES_SHEET_v1.md` | Landform C: the same five items |
| `K1_C_LAKES_PLAN_v2.png` | Landform C plan view (v1 also included: v2 only removes "draft" from the title) |
| `K1_DECISION_LOG_v1.md` | Every choice in order: what Kernel picked, the options not picked, and weak-point candidates not chosen |

## How the numbers were made

- Each plan is a concept drawing on a 15 m grid (1,000 x 1,000 cells). Land, ice, sea and forest areas are cell counts on that grid; coast and river lengths are lengths of the drawn lines; distances are straight lines. These are MEASURED on the drawing, not on real ground.
- Heights are illustrative shapes built to match each story, **not a heightmap**. Every slope figure ("land under 10°") is therefore ASSUMED and means little until the team cuts the heightmap.
- Forest is a noise pattern steered toward each landform's chosen layout and tuned to the share Kernel picked.
- Town footprints are drawn at about 10 ha each and city footprints at the K2 targets (Port 45 ha, Capital 57 ha). Both are ASSUMED.

## Not done

- No heightmap (the team cuts it after the pick), and nothing placed below district level (K3).
- No route count. The two-ways-to-the-final rule is not checked on any landform (K3).
- No landform D. Kernel considered it and decided against.
- Nothing is tested in the engine (see Open questions).
- Drawing flaws Kernel accepted as they are: B's forest reads as blotches more than ridges, B's pack ice ends in a point in the north-west, B's and C's upper ranges are drawn bare, and C's forest along the range foot forms one long east-west band.

## Swaps the owner must be told about (changes to the design summary)

**All three**
- The rail spur to the Seat is drawn grey and labelled "only if centrepiece B" (AI default, not picked by Kernel).
- The town count is 7 (A), 8 (B) and 8 (C), against the summary's 6. The extra towns are the resort town at the Seat and, in B and C, a bay town or lake village.

**A, the Sound**
- The forest share is 39.4 %, below Chernarus's 44 %, by choice. The Keep hills keep their own forest block as an exception to the dark frame.

**B, the Cape**
- The Capital is inland among the lakes. B gives up its "two coastal cities" character, and the north coast has fishing towns only.
- The airfield plateau is renamed "Airfield flats" for B: a long flat hollow, since B has no plateau.
- The blockade runner sits frozen in the north-coast pack ice.
- The west-bay town stands outside any district.
- The south-coast start moved from 4,500 / 2,600, which was inside the Port, to 3,500 / 2,450.

**C, the Lakes**
- **The Rail junction district is gone.** The two rail lines meet on the Capital's dam, so its re-coding works and sealed trains move into the Capital's rail yard.
- **A new district takes its slot: the Ice-Road Lakes** (DOOR, VOICE): convoys on the ice road, the ice-road log, a mast of his net.
- **The threads are rebalanced.** The Capital drops DOOR and takes GUARD; the North shore drops VOICE. By count (MEASURED), every thread is in 3-4 districts and every district holds 2-4.
- The Keep hills moved from the draft's middle-east to the north-east.
- **There is no beach start.** To meet house rule 10 (starts on different shores or edges), the starts are the Port landing and the west and east edges.

## Flags for the next jobs

**K2 (cities and towns)**
- A's Capital climbs fjord-wall terraces, so 57 ha has to fit under the 8 % ramp rule with no terrace-wall grids. Unproven, and the hardest city build of the three.
- C's Capital sits on top of a rockfall dam, a bounded space for 57 ha.
- B's Capital stands on a flat between two lakes.
- The towns per landform are listed in each sheet's story and on each plan.

**K3 (sites and routes)**
- Squares that need a site or a written reason: A's north-west and west-coast squares (one site each, from the design summary); B's south-east square (rail only); C's south-west square (no district).
- Crowded corners, from weak-point candidates Kernel did not choose: A's north-east (the airfield plateau is 4.7 km from the Seat, and the mine, reservoir and resort town are all near the peak) and B's north-east (the junction and mine are each 4.1 km from the Seat).
- Approaches to the final: B's Seat has the map edge behind it; C's river is crossed only at seven bridges or fords; A's Keep hills still need their second way north (from the design summary).

**K4 (centrepiece)**
- Where the Seat stands: A on a lone peak about 900 m high, B on a spur of the eastern range, C on a shoulder of the southern range.
- With the 5 km ground view, only the peak or range shows from the starts. A's starts are 11.3-14.2 km away, B's 11.2-11.8 km and C's 10.6-11.1 km (all MEASURED).

## Open questions

1. **The ice (UNSURE, all three).** There is no ice ground texture, so every walkable ice surface is built as snow-covered flat land. Does it read as ice next to open water, and do AI and vehicles treat it as ground? This is settled by an engine test on the first prototype cell, ice-road objects included. The owner's pick on walkable ice is still open; each landform shows one version.
2. **B's frozen lakes.** Whether they are walkable was not decided. They are drawn as frozen lakes, apart from the pack ice.
3. **No snow-roofed houses in the modset.** This affects every town on every landform.
4. **Thread changes in C.** The swaps above change the design summary's written reasons for three districts. The owner confirms or rejects them.
