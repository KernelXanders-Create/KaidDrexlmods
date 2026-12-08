# FIRSTCO_KERNEL_RETURN_K2: cities, towns and villages on landform A

Return for `JOB_K2_CITIES.md`, worked from pack `KERNEL_HANDOFF_FIRSTCO_20261206_v2` (7 Dec). Status of this README: HUMAN (Kernel read and accepted it).

Every design choice in this return was made by Kernel one item at a time from two or three options. Where the assistant drafted the detail (names, landmarks, building positions, heights, street angles, ways in), Kernel read and accepted each piece, so everything is HUMAN unless marked AI. Every number carries MEASURED, ASSUMED or UNSURE. City layouts are offered as A / B with no recommendation. The full trail is in `K2_DECISION_LOG_v1.md` (K2-1 to K2-46).

## What is in it

| File | What |
|---|---|
| `K2_PART1_CHERNARUS_v1.md` | Part 1: what a public Chernarus map shows of how road and rail pass through cities, where blocks, industry and old houses sit, and village patterns (ESTIMATE, from one whole-map image) |
| `K2_PART2_SETTLEMENTS_v1.md` | Part 2: the 2 cities, 7 towns and 16 villages on landform A, sized by intel threads, plus the plan for 44 farm and hamlet groups |
| `K2_PART3_PORT_v1.md` | Part 3: the Port's six districts and two layouts, A (one long quay) and B (two basins) |
| `K2_PORT_LAYOUT1_PLAN_v1.png` | Port layout A plan |
| `K2_PORT_LAYOUT2_PLAN_v1.png` | Port layout B plan |
| `K2_PART3_CAPITAL_v1.md` | Part 3: the Capital's six districts and two layouts, A (two terraces across the ice) and B (twin city) |
| `K2_CAPITAL_LAYOUT1_PLAN_v1.png` | Capital layout A plan |
| `K2_CAPITAL_LAYOUT2_PLAN_v1.png` | Capital layout B plan |
| `K2_PART4_ARCHETYPES_v1.md` | Part 4: eight archetypes (the job's seven plus the cannery town), one table each |
| `K2_ARCHETYPES_SHEET1_v1.png` | Fishing, cannery, rail-yard and mine company towns |
| `K2_ARCHETYPES_SHEET2_v1.png` | Farm village, sawmill, garrison and resort towns |
| `K2_DECISION_LOG_v1.md` | Every choice in order, with the options not picked |

## How the numbers were made

- **Sizes** come from the team's Chernarus measurement in the job file. Real buildings sized by K2-7: settlements in districts with more intel threads are bigger. "With sheds" = real x 1.85, from Chernarus's 3,094 real of 5,774 buildings (MEASURED in the job file).
- **City and town plans** are concept drawings in metres. District areas, quay, pier, bridge and avenue lengths and distances are MEASURED on the drawings. City plans use map coordinates on landform A; archetypes use local metres and are not placed.
- **Building counts** in the archetypes are counted on the drawings, one rectangle per real building. Sheds and yards are not drawn one by one.
- **Abutting share** = buildings drawn in joined rows / all real buildings (MEASURED on the drawing).
- **Sci-fi share of volume** is a stand-in. In the archetypes it is footprint x an ASSUMED height for every building (ordinary houses 6 m). In the city district tables it is each district's share weighted by its area. Both are UNSURE until buildings are picked and their sizes read from `LIBRARY_MEASURED_SIZES.csv`.
- **Footprint** of an archetype is the convex hull of its drawn buildings, less ice and water (MEASURED on the drawing).
- **Hamlet count** (44) is Chernarus's 53 groups of 8-14 buildings scaled from 225 km² to landform A's 186 km² of land, checked against 62 km of drawn road (ASSUMED).

## Not done

- Nothing is placed on the map below district level, apart from the two city plans. K3 places the towns, villages, hamlets and village finds.
- No heightmap, so every ramp of 8 % or less and every terrace fit is unproven.
- No building is picked from the modset. Every sci-fi share and every height is ASSUMED.
- Part 1 is from one whole-map image (the version is UNSURE: the labels look like DayZ). It does not show what sits where inside the cities, the landmarks, or what stands at village edges. Zoomed screenshots would settle it.
- Only landform A was worked. B and C have no settlement tables.
- Nothing is tested in the engine.

## Swaps the owner must be told about (changes to K1 or the design summary)

- **The two K1 rail lines are joined in the Port's rail yard** in both Port layouts. On the K1 plan they ended separately near the Port (ASSUMED).
- **Capital terraces change size.** They are 28 / 29 ha (north / south) in layout A and 24 / 33 ha in layout B, against K1's 32 / 25 ha.
- **"Terminus Yard" (CD) stands on a through line.** The K1 coast line runs through the Capital to the junction, so the name is only a name (UNSURE whether the owner wants a true end-of-line station).
- **Capital layout B's avenue crosses the rail** on an ASSUMED underpass.
- **Eight archetypes, not seven.** The cannery town is added, and the farm village round a collective is the pattern for the farm-belt villages, not a town.
- **Hamlet kinds differ from the job's examples.** Ours are farmstead, barn and store group, woodcutters' yard, roadside stop and utility post. The job named sawmill yard, rail halt, pump house and forester's lodge.
- **The farm village's landmark** is a sci-fi grain silo tower (AI default, not picked by Kernel).

## Flags for the next jobs

**K3 (sites and routes)**
- The 16 village finds are things inside villages, not sites. K3 may move or drop any of them.
- Village V11's hunter knows a way north past the Keep, which ties to K1's open flag that the Keep hills need their second way north.
- Hard approaches drawn in the archetypes (MEASURED on the drawings):
  - the cannery works is reached only by its 265 m pier or across open ice;
  - the rail-yard town is entered over track from every side but one;
  - the company town and the resort town each have an open centre about 170-260 m across;
  - the garrison town has about 100 m of open plateau inside its windbreaks.
- The rail-yard archetype shows one line splitting in two. On landform A more lines meet at the junction.

**K4 (centrepiece)**
- The resort town's lift pylon line climbs toward the Seat, and its road leaves toward the Seat past the lower station (SA).

## Open questions

1. **Does the 60 % sci-fi rule cover villages and hamlets?** The house rule names towns. As drafted, villages meet it (the farm village is 66 %) and hamlets do not (only the utility posts are sci-fi). UNSURE; the owner decides.
2. **The sci-fi shares are tight in places.** The fishing town is at 61 % and the company town at 61 %, on ASSUMED heights. Real model sizes may push them under 60 %.
3. **Do streams freeze?** The sawmill town's stream is drawn frozen and walkable, so its one bridge is not the only infantry crossing. UNSURE; it is settled with the ice question below.
4. **The ice (from K1).** There is no ice ground texture. Whether snow-covered flat ground reads as ice and carries AI and vehicles is settled by an engine test.
5. **No snow-roofed houses in the modset (from K1).** This affects every settlement in this return.
