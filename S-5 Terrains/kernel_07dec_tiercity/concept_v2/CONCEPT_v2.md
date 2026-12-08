# Tier city: concept v2

v2 carries Kernel's rulings of 7 Dec (see `DECISIONS_v3.md`) into the concept. v1 stays in `../concept_v1/` for the record. Tags: **HUMAN** = your pick; **AI** = my suggestion, not reviewed; **UNSURE** = needs an engine test; **ASSUMED** = a number I chose.

Drawings: `map_plan_v2.png` (whole map), `../concept_v1/section_v1.png` (tier cross-section, still current). First model: `../greybox_v1/` (one test block).

## 1. The map

| Item | Value | Tag |
|---|---|---|
| Whole terrain | 5120 x 5120 m (2560 heightmap, 2 m cells) | HUMAN (at least 5 x 5 km); AI (5120) |
| Stacked core | 2.5 x 2.5 km in the centre: T0 floor + 3 deck tiers | HUMAN |
| Tiers | T0 +0 (terrain, roads), T1 +16, T2 +32, T3 +48 m; T4 +64 m in the Spire quarter if performance test T5 allows | HUMAN (3 minimum, more if possible); AI (16 m step, T4 where) |
| Grid | 12 m: every piece is 6, 12, 24 or 48 m, so pieces line up with no gaps or steps | HUMAN |
| Approaches | two ground-level (T0) approach zones outside the core: **south** (freight highway, depots, toll gates, low-rise industry) and **west** (Sump canal, rail viaduct, scrap yards) | HUMAN (two angles); AI (which two, contents: D9, D10) |
| Rest of the outer ring | non-enterable backdrop: megastructure, spires, edge walls, simple objects only | AI |
| Sky | open, with a **smog roof**: no roof object | HUMAN |

## 2. The smog roof (D7)

The sky stays open, but it should never read as open sky. Layers, cheapest first:
1. **Terrain lighting config** (`CfgWorlds`): a sodium/olive-tinted lighting and haze set for the world, so even clear weather looks smoggy. UNSURE how far this goes without a mission's help.
2. **Mission defaults**: high overcast, heavy fog with a low fog base, and fog decay so it thickens with height. Short view distance (300-600 m).
3. **Spires and edge walls** that rise into the fog, so the eye always meets structure, then haze.
4. Optional: a scripted fog keeper (e.g. a small init or CBA function) that holds the fog if a Zeus changes the weather. Not built yet.

Air units stay free to fly over the city, which a roof would have blocked.

## 3. Districts (D5, still open)

Inside the core: Sump (sunk floor, SW), Freight grid (T0 vehicles, S), Market decks (T1-T2, W and NW), Spire quarter (T2-T4, NE) with the Spaceport cut. The two gates sit where the approaches meet the core: South gate into the Freight grid, West gate into the Market decks. Layout on `map_plan_v2.png` is a first pass.

## 4. How the decks are built (D6 = block-as-building)

Each city block is **one object** with its own Paths LOD, so AI can climb and move about inside it. Proposed block: **48 x 48 m** (4 x 4 cells), with a tower core, decks at each tier, a ramp or stair, and bridge stubs that meet the neighbour block's stub over a 12 m T0 street. Blocks of different deck patterns make the variety.

Known consequence: AI paths do not join between two objects, so AI crossing a bridge between blocks at height will probably go down to T0 and back up instead. Test T2b measures this. If it fails as expected, the options are: bigger blocks that hold their bridges inside (e.g. 2 x 2 blocks as one object), or accept that cross-block movement at height is players and scripted AI only.

## 5. Kit, revised for blocks

| Piece | What | Note |
|---|---|---|
| BLK48 blocks | one-object blocks, several deck patterns | greybox v1 built |
| Street dressing | T0 shopfronts, barriers, pipes, lamps, signs | loose objects, no walk LODs needed except shopfronts |
| Approach pieces | highway viaduct (road object), gatehouses, depot sheds | road-linked for vehicle AI |
| Backdrop | spires, edge walls, cable runs | simple objects, low LOD counts |

## 6. Tests

| # | Test | Status |
|---|---|---|
| T2 | AI in one block, ground to each tier | ready to run with `greybox_v1` |
| T2b | AI between two blocks across a stub bridge | ready |
| T3 | Player movement on deck, ramp, stair, seams | ready |
| T4 | Shade under T1 at noon | ready |
| T5 | Performance: a 500 x 500 m field of blocks (about 80 blocks) at 400-600 m view distance with fog, 10 players | needs a few block variants |
| T6 | Gunship under T1 between blocks | ready |
| T7 | Smog roof: lighting config + mission fog, does the sky read as smog from T0 and T3 | needs a test terrain config |
