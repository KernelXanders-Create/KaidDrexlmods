# Balsar set pieces: concepts (Stage A, PROPOSAL, unranked)

Every part is marked HUMAN or AI. Numbers are tagged MEASURED, ASSUMED or UNSURE (untagged = ASSUMED).

## S1-A North Headland Foundry

Direction: north headland works (HUMAN). Kind: droid foundry (HUMAN). Outside: stepped roofline (HUMAN).

### 1. Reference board (HUMAN)

**What it is.** A working CIS droid foundry that covers the tip of the north headland, between the lake's two northern arms. Its halls step down the spur in three or four tiers. The top tier is at the landward neck, at about 875-900 m (UNSURE: read from the 5 m contours, to be checked on the heightmap). The bottom tier meets the waterline at 846 m. The stacks are grouped on the top tier, so the building rises toward the land and drops toward the water.

**What it's made of.** Bronze-tan and mid-grey CIS plating on the walls, with darker ribbed roofs edged in lighter metal caps. There's red and ochre hazard banding on doors and gantries, rows of strip lights, and orange glow from the furnace vents. **Nothing is left plain black.** Along the water, a buttressed plated skirt wall holds the lowest tier, and covered quays and slipways run into both arms. They're dressing only; nothing needs a boat.

- **From 300 m (across the lake):** a stepped stack of roofs with a cluster of smoking stacks on top, clearly set into the spur against the spruce.
- **From 150 m:** the buttresses, the quay roofs, the lit window bands and the gantries between tiers.
- **From 60 m:** pipe runs, vents, conveyor housings, blast doors, unit markings and droid racks.

**Walking up.** From the landward neck you reach the top roofs and the stacks first, and the whole works falls away below you toward the lake. The air shimmers with heat. There's a steady machine hum and the clank of conveyors, and lines of new droids are marched between halls. It feels busy, loud and industrial, a place that is clearly still producing.

### 2. Massing plan (HUMAN)

`S1-A_MASSING.png` (2 px = 1 m, north up). Layout: a U of halls around a stepped yard (HUMAN). Garrison spread B, weighted to the bottom (HUMAN).

| Mass | Where | Ground | Height | Tag |
|---|---|---|---|---|
| T1 furnace hall | at the neck, 12115-12235 E, 7155-7205 N | ~870 m | 20 m; 2 stacks to 40 m; E4 roof pad on its west end | heights ASSUMED, ground UNSURE |
| W-hall (2 steps) | west flank, 12030-12075 E, 7040-7180 N | ~852 / 862 m | 16 m | same |
| E-hall (2 steps) | east flank, 12315-12360 E, 7040-7180 N | ~852 / 862 m | 16 m | same |
| Stepped yard | 12115-12275 E, 7040-7155 N | terraces 850 / 857 / 864 m | open; conveyor spine down the middle | same |
| P-hall (prototype hall) | on the tip, 12100-12290 E, 6998-7040 N | ~848 m | 18 m | same |
| Quays and slipways | both arms and the tip | waterline | 8 m roofs, dressing only | ASSUMED |

- Spur: about 850 m at the tip to about 875 m at the outline's V point, about 6 deg (MEASURED from the 5 m contours on the slot picture).
- Ground change: about 4 m cut and 3 m fill for the terraces (ASSUMED).
- Garrison: P-hall and quays 55, W-hall 30, E-hall 30, T1 15, yard 15 = **145** (2S minimum 131). Counts HUMAN; positions AI-drawn, accepted.
- The neck: E1 sits on the outline's V point; the vehicle link to the north road runs along the outline edge (open question).

### 3. Objective (HUMAN)

**Take the prototype out.** A new droid control core sits in the bottom assembly hall by the water. Players fight down through the tiers to reach it, then carry it back up and out at the neck.
- Size: two-squad (2S).
- Time: about 30-45 min for a platoon (ASSUMED).
- Why the droids built it here: the most secluded spot on the lake for testing a new model.

### 4. How players get in (HUMAN)

Water is on three sides of the tip, so the land ways in are the neck and the two flanks. No routes and no order: only the ways in. Every way in on foot is at ground level. Flank slopes look under 40 deg on the 5 m contours (UNSURE: check on the heightmap).

| Id | Side | Kind | Where from |
|---|---|---|---|
| E1 | Neck (north) | foot, vehicle | the road that crosses the outline's north edge; the vehicle way for the carry-out |
| E2 | West flank | foot | along the shore from the head of the north-west arm |
| E3 | East flank | foot | along the shore from the head of the north-east arm |
| E4 | Top-tier roof pad | air | a pad on the T1 roof, beside the stacks |

### 5. What it is built from (HUMAN)

Vanilla industrial bones with a CIS skin (HUMAN). Every class is a suggestion "to check"; vanilla names are the families believed to hold these parts (UNSURE).

**Bones (vanilla, real floors and AI paths):**
- **T1 furnaces:** a large vanilla factory or power-plant hall (Altis/Malden factory family, e.g. `Land_Factory_Main_F`, to check), plus two vanilla smokestacks (Malden diesel power plant family, to check). The E4 pad is a flat helipad piece on the roof or on a platform beside it (to check: the factory roof may not be flat).
- **W-hall and E-hall:** two vanilla industrial sheds or warehouses per side, one per step (`Land_Shed_Big_F`, `Land_i_Shed_Ind_F`, Tanoa `Land_SM_01_shed_F` family, to check).
- **P-hall:** one large vanilla hangar or warehouse that the core sits inside (Tanoa/Altis hangar family, to check).
- **Quays and slipways:** vanilla concrete pier sections (`Land_PierConcrete_01_*`, the family used for Suddra's K2 and K4, to check) and a vanilla crane over each quay.
- **Yard terraces:** retaining walls and concrete ramps between the terraces (vanilla concrete walls and `Land_RampConcrete_F`, to check), with the conveyor spine made of pipe racks.

**Skin (modset CIS):**
- Plating panels on the walls and roof edges, in bronze-tan and grey.
- Hazard banding, strip lights, CIS banners and markings, pipe runs and vents (3AS, Legion Studios, JM's Structures, Sci-fi Support Plus, Gliese and Miranda; exact classes to check).
- Droid racks and assembly props in the halls.
- Turrets from current library comps only, with nothing from the banned list.

**Size:** about 900-1,200 objects (ASSUMED: roughly 8-10 vanilla bones, 500-700 skin pieces, 200-300 yard and quay pieces, plus the turret comps). Under the 1,500 cap.

### 6. Risks (HUMAN)

1. **AI may not get into the halls.** The garrison counts on vanilla building paths. BLK48's large-vanilla-building control test (`test_ai_control_large_v1.sqf`) hasn't reported yet. If big vanilla halls fail it the way the BLK48 blocks did, AI won't move between floors or come in from outside. *First test:* that result, then one hall from the shortlist with soldiers sent in from the ground.
2. **The neck sits on the outline's edge.** E1 is at the outline's V point, and the vehicle link to the north road runs along the edge. We'll probably need to ask for about 30-50 m more at the neck (UNSURE until the outline is checked against the road).
3. **The carry-out may feel easy.** With the garrison weighted to the bottom, the way back up is lighter (only 15 in T1 and 15 in the yard). Miran's Refinery note was "make sure we have AI spawning there", so a reinforcement wave when the core is lifted is worth asking about. This is a mission-side question, not a build one.
4. **It may read as an Earth factory.** Vanilla shapes plus a thin skin is the Citadel risk. It needs a look in game from 60, 150 and 300 m, with the skin finished on the lake-facing sides first.
5. **The E4 roof pad.** The factory roof may not be flat or able to take a landing, and the pad is within reach of any anti-air turret comp placed on the headland. The fallback is a platform beside T1.
6. **The quays and the water.** 10 garrison points stand on the concrete pier quays. Whether AI walk those decks wasn't confirmed by Suddra's tests (UNSURE: the W3 result isn't in the repo), and AI by the water is untested on Balsar. The quays are dressing; nothing needs a boat.
7. **Ground.** The levels come from 5 m contours on the slot picture (UNSURE until checked on the heightmap). The terraces need about 4 m of cut and 3 m of fill (ASSUMED), small enough to make the freeze.
8. **Choke points.** The terrace ramps in the yard could turn into choke points. There should be at least two ramps per step, and the yard can also be reached from both flank halls.
9. **Frame rate.** Low risk: about 900-1,200 objects plus smoke from the stacks, with G05's platoon base about 570 m away. Keep the stack smoke light.

## S1-B East Shore Pump Station

Direction: east shore terraces (HUMAN). Kind: pump and coolant station (HUMAN). Outside: open pipe terraces (HUMAN).

### 1. Reference board (HUMAN)

**What it is.** A working CIS pump and coolant station climbing the steep east shore of the lake. At the waterline, at 846 m, a long intake house draws lake water through large gratings. From it, three or four big pipelines run straight up the slope between buttressed terrace walls. There are four or five terraces, each with a valve house and a pump bay. The pipes end at the crown, at about 915-925 m, where a pump house and a ring of tall coolant tanks stand against the skyline. The whole station rises about 80 m in about 250-300 m (MEASURED from the 5 m contours on the slot picture, between about 6340 N and 6530 N). *Correction (16 Dec, item 22, crown choice A HUMAN): the first draft said a crown at about 950 m and a rise of about 105 m; inside the outline the crown band is about 925 m.*

**What it's made of.** Grey and bronze CIS plating on the walls, ribbed pipes with banded joints and red valve wheels, and dark grated catwalks along each terrace. The terrace walls are pale concrete with buttresses, strip lights along their tops, and blue-white coolant lights at the pumps. Frost and steam vent where the pipes meet the tanks. **Nothing is left plain black.**

- **From 300 m (across the lake):** pale terrace bands stepping up the dark spruce slope, crossed by bright parallel pipes, with the tank ring at the top.
- **From 150 m:** the buttresses, the valve houses, the catwalks along each terrace and the steam at the crown.
- **From 60 m:** pipe joints, valve wheels, grilles, pump bays, warning markings and the sound of rushing water.

**Walking up.** From the water's edge you look up at the whole station stacked above you. You climb from terrace to terrace beside pipes taller than a man, with a deep drone of pumps and the hiss of steam getting louder as you go. It's cold up close, with frost on the pipes and the lake falling away behind you. It feels exposed, steep and relentless, like climbing a working machine.

### 2. Massing plan (HUMAN)

`S1-B_MASSING.png` (2 px = 1 m, north up). Layout: straight stack (HUMAN). Garrison spread A, even (HUMAN). Crown at about 925 m inside the outline (HUMAN, item 22).

| Mass | Where | Level | Height | Tag |
|---|---|---|---|---|
| I intake house | along the waterline, about 6380-6490 N | ~847 m | 12 m | height ASSUMED |
| T1-T4 terraces | following the contours, about 6340-6530 N | 855 / 870 / 888 / 903 m | 5 m terrace walls | levels from MEASURED contours; walls ASSUMED |
| V1-V4 valve houses | one per terrace, over the pipe group (about 6392-6465 N) | on each terrace | 10 m | ASSUMED |
| Pipelines (4) | straight up the slope, east-west, about 6405-6450 N | intake to crown | 3 m across | ASSUMED |
| C crown | from the ~912 m line to the outline edge | ~915-925 m | pump house 16 m; 4 tanks 22 m (tallest); E4 pad at its north end | ASSUMED |

- Ground: water 846 m; the 925 m contour runs along the outline's east edge; rise about 80 m over 250-300 m, about 18-25 deg (MEASURED from the 5 m contours).
- Ground change: about 6 m cut and 4 m fill for the terraces (ASSUMED).
- Garrison: I 25, T1 40, T2 40, T3 40, T4 35, C 35 = **215** (P minimum 205). Counts HUMAN; positions AI-drawn, accepted.
- The crown is only about 20-40 m deep before the outline edge, so the tanks and the pad are tight.

### 3. Objective (HUMAN)

**Close the valves, then blow the crown.** Players close the valve house on each terrace, in any order and from any side, to stop the flow, and then destroy the pump house at the crown.
- Size: platoon (P), so at least 205 garrison points.
- Time: about 45-60 min for a platoon (ASSUMED).
- Why the droids built it here: the deepest, coldest water in the lake is by the dam (up to about 39 m, MEASURED from the pack), the best coolant intake.

### 4. How players get in (HUMAN)

The station's back is to the hill and its front is to the water. No routes and no order: only the ways in. Slopes are about 18-25 deg (MEASURED from the contours), under the 40 deg foot limit. There is no road on this shore today, so there's no vehicle way in.

| Id | Side | Kind | Where from |
|---|---|---|---|
| E1 | South | foot | along the shore from the dam's east end |
| E2 | North | foot | along the shore from the north-east |
| E3 | Crown (east) | foot | down over the hilltop from the east uplands |
| E4 | Crown pad | air | a pad on the crown apron beside the tanks (crown ground is tight; may need a little room past the outline) |

### 5. What it is built from (HUMAN)

CIS buildings, vanilla pipes (HUMAN). Every class is a suggestion "to check".

**CIS buildings (modset, the parts players fight for):**
- **Valve houses V1-V4:** small CIS bunkers or prefab huts (3AS, JM's Structures, Gliese and Miranda families, to check), each wrapped round the pipe group with a red valve-wheel station inside. If the library has a small CIS bunker comp with garrison points at about this size, use that instead (name to check).
- **Pump house:** the largest CIS prefab or hangar-type shell in the modset that fits a 15 x 55 m footprint (to check), with the E4 pad as a CIS landing-pad piece beside it at the north end of the crown.
- **Intake house:** CIS wall and plating runs along the waterline with gratings and lights, not a full building. The garrison stands on its walkway.

**Vanilla bones (the outline):**
- **Pipelines:** four runs of large vanilla industrial pipe on supports (Altis power-plant and pipeline families, to check), about 300 m each.
- **Tanks:** four large vanilla fuel or coolant tanks (Altis tank-farm family, to check).
- **Terraces:** vanilla concrete retaining walls and `Land_RampConcrete_F` (to check), with at least two ramps per terrace so no single stair carries everyone.

**Skin (modset CIS):**
- Plating bands on the terrace walls and tanks.
- Strip lights along the wall tops, and blue-white coolant lights at the pumps.
- Banded pipe joints, CIS markings and hazard stripes.
- Steam or frost effects at the crown, kept light.

**Size:** about 900-1,300 objects (ASSUMED: about 120-160 pipe and support pieces, 100-150 wall and ramp pieces, 6-10 CIS buildings or comps, 4 tanks, and about 500-700 skin pieces). Under the 1,500 cap.

### 6. Risks (HUMAN)

1. **AI in the CIS buildings.** The garrison depends on how AI behave in modset bunkers and prefabs, which nobody has tested. BLK48 already showed that non-vanilla buildings can fail AI pathing. *First test:* one candidate valve-house bunker, with soldiers sent in from the ground.
2. **The crown is tight.** It's only about 20-40 m deep before the outline's edge, and it has to hold the pump house (about 15 x 55 m), four tanks and the E4 pad. We may need to ask for about 20-30 m more to the east (UNSURE until it's laid out on the heightmap).
3. **Heron Knob's anti-air.** Heron Knob (C18) is a flak crown (anti-air ring) on the east hilltop, 1.3-1.5 km away and about 275 m higher (from the pack). Air coming to E4 may be under its guns. Whether its range reaches the crown is UNSURE and needs checking in game.
4. **AI on the slope.** Droids standing on a 18-25 deg slope or along terrace walls may slide or get stuck. Garrison points go on the terrace flats and the building floors only.
5. **Choke points.** Climbing terrace to terrace could funnel everyone onto the ramps. There should be at least two ramps per terrace, and the slope between terraces stays walkable (under 40 deg).
6. **Long sight lines over the water.** The whole face looks west over the lake to the west shore road, about 600-900 m away (ASSUMED). Attackers and droids can trade fire across the water. That's a feature for supporting fire, but it can stall an attack. The west shore road runs within about 25 m of the water.
7. **The waterline.** 25 garrison points stand at the intake by the water, and AI by the water is untested on Balsar. Nothing needs a boat.
8. **It may read as an Earth plant.** Vanilla pipes and tanks are the Citadel risk. The CIS skin goes on the lake-facing side first, and it needs a look in game from 60, 150 and 300 m.
9. **Ground.** About 6 m of cut and 4 m of fill (ASSUMED), more than S1-A because the slope is steeper. The levels come from 5 m contours (UNSURE until checked on the heightmap).
10. **The dam's east end.** E1 comes along the shore from the dam's east end. If a Slot 2 concept builds there, flag the overlap.
11. **Frame rate.** About 900-1,300 objects plus steam effects; keep the steam light. The Slot 2 piece below the dam is about 0.7 km away (MEASURED, from S1-B's centre to the dam centre in the pack). If both go into the same mission they are in view together, which is a reason to keep them in separate missions (house rule 12 allows that). *Reworded 16 Dec (item 39, HUMAN): Miran picks one concept per slot, so S1-A and S1-B are never built together.*

## S1-C River-Mouth Sluice

Direction: river-mouth span (HUMAN). Kind: sluice and flood gate (HUMAN). Outside: gate towers and a spillway apron (HUMAN).

Ground (MEASURED from the slot picture): the dry river comes straight down from the north at about x 13173 and meets the lake at about 13160, 7357. Its bed is about 13-20 m wide and crosses the 850 m contour at about 7427 N, rising gently to about 860 m at the outline's north edge (about 7610 N). Both banks are gentle; there is no gorge.

### 1. Reference board (HUMAN)

**What it is.** A working CIS flood gate across the mouth of the dry river, where it meets the lake's north-east corner at about 13160, 7360. A short, tall gate block closes the 13-20 m bed. It stands between two gatehouse towers, one on each bank, with its gearing, chains and great wheels showing on the outside. On the lake side, a stepped concrete spillway apron runs from the foot of the gate down into the water, falling only about 4-6 m because the ground is gentle (MEASURED: the bed is about 850 m at the mouth). The levees are short stubs that tie the towers into the banks. Upstream, the dry stony bed runs north behind the closed gates. The droids keep the gates shut against the river's seasonal floods to protect the lake works.

**What it's made of.** Heavy grey and bronze CIS plating on the gate block and towers, set on a pale concrete base. The gear housings and wheels are dark metal with red and ochre hazard banding, and the chains are thick and polished at the wear points. Strip lights run on each tower crown, the gate leaves have a band of lights, and floodlights face down the apron. The apron is pale concrete with dark wet lines on its steps. **Nothing is left plain black.**

- **From 300 m (across the lake):** two tall towers framing a lit gate at the end of the lake's north-east arm, with the pale apron stepping down into the water.
- **From 150 m:** the gearing, the chains and wheels, the tower windows and the light bands.
- **From 60 m:** rivets, plating seams, gauge panels, ladders, warning markings and the drip and groan of the gates under load.

**Walking up.** You come along a gentle shore or down the dry bed toward a gate far taller than anything around it. The towers loom over you, and the machinery creaks and ticks as it holds the gates. The apron is open and exposed underfoot. It feels heavy and watchful, like something built to hold back a flood.

### 2. Massing plan (HUMAN)

`S1-C_MASSING.png` (2 px = 1 m, north up). Layout: symmetric (HUMAN). Garrison spread A, even (HUMAN).

| Mass | Where | Size | Height | Tag |
|---|---|---|---|---|
| Gate block | across the bed, 13150-13196 E, 7385-7397 N | 46 x 12 m | 18 m | ASSUMED |
| W-tower / E-tower | either side of the gate, 13120-13150 E and 13196-13226 E, 7378-7406 N | 30 x 28 m each | 35 m (tallest) | ASSUMED |
| W-yard / E-yard | upstream of each tower, 13088-13150 E and 13196-13258 E, 7406-7470 N | about 62 x 64 m each | 6 m walls | ASSUMED |
| Levee stubs | out from each tower along the banks | about 27 m each | 8 m | ASSUMED |
| Spillway apron | from the gate's foot south-west into the inlet, 7345-7385 N | 4 steps | about 1.5 m per step | ASSUMED |
| E4 LZ | flat east bank, about 13310, 7440 | 50 m clear | - | ASSUMED |

- Ground: bed about 850 m at the mouth, 13-20 m wide, rising to about 860 m at 7610 N; banks gentle, no gorge (MEASURED from the slot picture).
- Ground change: towers and levees on fill plinths, up to about 6 m of fill; about 3 m of cut for the apron (ASSUMED).
- Garrison: W-tower 30, E-tower 30, W-yard 30, E-yard 30, gate deck 20 = **140** (2S minimum 131). Counts HUMAN; positions AI-drawn, accepted.
- About 250 x 125 m overall, the most compact of the three Slot 1 pieces.

### 3. Objective (HUMAN)

**Open the gates.** Players take both gatehouses and work the controls in each tower to open the gates.
- Size: two-squad (2S), so at least 131 garrison points.
- Time: about 25-40 min for a platoon (ASSUMED).
- Why the droids built it here: whoever holds this gate controls the lake's level, and with it the dam and every works on the shore.
- Note: the river is dry, so opening the gates releases no real water; the payoff is sound, alarms and the gates moving (a mission-side effect to check).

### 4. How players get in (HUMAN)

The lake side and the apron face the water, so they aren't a way in. No routes and no order: only the ways in. The north road passes about 250 m north-west of the gate (MEASURED from the slot picture); the dry bed is a gentle, open way in from the north.

| Id | Side | Kind | Where from |
|---|---|---|---|
| E1 | West bank | foot, vehicle | from the north road |
| E2 | Dry bed (north) | foot, vehicle | down the bed from the north |
| E3 | East bank | foot | from the east shore and uplands |
| E4 | East bank LZ | air | the flat east bank, just inside the outline |

### 5. What it is built from (HUMAN)

Library tower comps with a built gate (HUMAN). Every class and comp name is a suggestion "to check".

**Towers (library comps, the objective):**
- **W-tower and E-tower:** the tallest current CIS tower comp in the library that carries its own garrison points. "CIS Turbolaser Tower with GPs" from the Suddra kit is the starting candidate (current name and height to check), placed as built. Following the "used as built" rule, nothing is added inside it and no entrances are added.
- **The control room:** the "open the gates" controls go at an existing floor or platform of each comp. If no comp reaches about 35 m, the towers stand on built fill plinths to gain height, and the massing heights are adjusted.
- **Garrison:** the comp's own points count toward each tower's 30. If a comp brings more or fewer, the yards are rebalanced to keep 140 in total.

**Built gate (vanilla concrete with a CIS skin):**
- **Gate block:** vanilla concrete canal or retaining walls (Altis canal-wall family, to check) as the body, and the two gate leaves as large CIS blast-door panels from the modset (3AS or Legion Studios, to check). The gate deck walkway on top is built from vanilla concrete platform pieces.
- **Machinery:** gear housings, wheels and chains from the modset's sci-fi machinery props (Sci-fi Support Plus, Gliese and Miranda, to check), placed outside the tower comps, on the gate block and plinths only.
- **Levee stubs and yard walls:** vanilla concrete walls with CIS plating, with gates on the outer sides only.
- **Apron:** vanilla concrete slabs and `Land_RampConcrete_F` (to check), in four steps.

**Skin (modset CIS):** plating on the gate block, levees and plinths, light bands on the gate leaves, floodlights down the apron, hazard banding and CIS markings. It goes on the built parts only, never on the comps.

**Size:** about 600-900 objects (ASSUMED: the two tower comps as built (counts to check), about 100 gate and apron pieces, about 70 wall pieces, and about 300-500 skin and machinery pieces). Well under the 1,500 cap.

### 6. Risks (HUMAN)

1. **The tower comps may not fit.** The library tower may be much shorter than 35 m, a different footprint from 30 x 28 m, or not read as a gatehouse. The fallback is fill plinths for height and adjusted massing. *First check:* the candidate comp's real size and garrison count.
2. **"Used as built".** Nothing can be added inside the comps, so the gate controls must sit at a floor or platform the comp already has. If none suits, the controls move to the gate deck, which is outside the comps.
3. **A dry payoff.** Opening the gates releases no real water, because the river is dry. The payoff depends on mission effects (the gates moving, alarms, sound), so it could feel flat. That's a mission-side question.
4. **Holding both towers at once.** If the droids retake one tower, the "open" step may stall. How that's handled, and whether reinforcements come, is mission-side (Miran's Refinery note about AI spawning applies).
5. **AI on the gate deck.** 20 garrison points stand on a built concrete-platform walkway. Whether AI walk placed platform decks wasn't confirmed by Suddra's tests (UNSURE: W3's result isn't in the repo).
6. **Vehicles in the dry bed.** E2 runs vehicles down a 13-20 m stony bed. AI driving there is untested. The bed between the yards is also a killing ground in front of the gate. It isn't the only way in, but it could become the obvious one.
7. **Heron Knob's anti-air.** The E4 LZ is about 1.4 km from Heron Knob's flak crown (MEASURED from the two positions in the pack). Whether its range reaches the LZ is UNSURE and needs checking in game.
8. **Apron and water.** The bottom apron step meets the untested water at the inlet's edge. The apron is dressing; nothing needs a boat.
9. **It may read as an Earth canal.** Vanilla canal walls are the Citadel risk. The skin and machinery go on the lake-facing face first, and it needs a look in game from 60, 150 and 300 m.
10. **Ground.** Up to about 6 m of fill for the plinths and levees, and about 3 m of cut for the apron (ASSUMED). The levels come from 5 m contours (UNSURE until checked on the heightmap). Fill is simpler than a deep cut, but it still has to beat the freeze.
11. **Frame rate.** Low risk: about 600-900 objects, the lightest of the three.

## S2-A Dam Keep

Direction: dam-face works (HUMAN). Kind: command bunker (HUMAN). Outside: central keep (HUMAN).

### 1. Reference board (HUMAN)

**What it is.** A working CIS command bunker built into the middle of Balsam Dam's downstream face, at about 12186, 6100. Its keep is a tall stepped bastion about 100-150 m wide. It rises from an armoured entrance hall at the dam's toe, at 802 m, up the face to the crest at 849 m, a climb of about 46 m (MEASURED, from `SLOTS.md`). Each step back is a gallery with a band of armoured observation slits looking down the valley. Above it, a short cluster of antenna and sensor masts stands on the crest's downstream edge. Either side of the keep, the earth face stays clean, dressed with drain channels, lights and markers. It is where the droids command the whole valley and the lake works from.

**What it's made of.** Dark-grey and bronze CIS armour plating, set over pale concrete footings that step with the face. The observation slits are lit amber from inside, there's red and ochre hazard banding at the blast doors, and strip lights run along each gallery lip. Small turret blisters sit at the corners of each step. The masts are pale metal with red beacons and dish arrays. **Nothing is left plain black**, and the plating is broken by lit bands, banding and concrete.

- **From 300 m (down the valley):** a stepped bastion locked into the middle of the long dam, with lit bands at each step and masts on top against the sky.
- **From 150 m:** the gallery slits, the turret blisters, the drain channels down the face and the size of the entrance hall's doors.
- **From 60 m:** plating seams, rivets, vents, hatches, ladders, unit markings and the hum of comms gear.

**Walking up.** You come up the valley floor toward a wall of earth with a fortress set in its heart. The keep looks down on you from every step and you feel watched the whole way. The entrance hall's blast doors are huge and shut. It feels cold, ordered and military, the brain of the place.

### 2. Massing plan (HUMAN)

`S2-A_MASSING.png` (2 px = 1 m, north up). Layout: bastion prow (HUMAN). Garrison spread C, weighted to the ends (HUMAN).

| Mass | Where | Level | Height | Tag |
|---|---|---|---|---|
| H entrance hall | the prow on the valley floor, about 12163-12213 E, 5998-6030 N | ~802 m | 14 m | ASSUMED |
| WF / EF flanks | the two halves of the arrowhead, two gallery steps each, 6030-6115 N | ~815 / ~828 m | 10 m per gallery | ASSUMED |
| TS top step / war room | across the keep's top, 6115-6151 N | ~840 m | flush with the crest | ASSUMED |
| CR crest block | on the dam crest, about 12140-12226 E, 6151-6185 N | 849 m | 3 masts, 30 m above the crest | ASSUMED |
| Terminals | T1 on WF, T2 on EF, T3 on TS | - | - | AI-placed, accepted |
| E4 LZ | valley floor south-east of the prow, about 12275, 5915, off the dry bed | ~802 m | 50 m clear | ASSUMED |

- The keep is about 130 m wide at the crest and about 60 m at the prow (ASSUMED).
- Dam: crest 849 m, 40 m wide; face 1 in 2.5, drops about 46 m to the toe at about 802 m (MEASURED, `SLOTS.md`).
- Ground change: the keep is cut into the dam face, up to about 10 m of cut, no fill (ASSUMED).
- Garrison: H 50, CR 50, WF 40, EF 40, TS 35 = **215** (P minimum 205). Counts HUMAN; positions AI-drawn, accepted.
- The prow sits on the head of the dry river bed (the bed starts at its doors). The crest block and masts are on the shared dam crest.
- Slot 2's working outline lies wholly outside the drawing's frame; the keep is well inside it.

### 3. Objective (HUMAN)

**Pull the battle plans.** Players hack the data terminals on three gallery levels of the keep and hold each one while it downloads.
- Size: platoon (P), so at least 205 garrison points.
- Time: about 45-60 min for a platoon (ASSUMED).
- Why the droids built it here: the dam is the one place that overlooks both the lake works and the valley roads.
- Note: the holds rely on mission scripting (timers and terminals), which needs checking.

### 4. How players get in (HUMAN)

The keep's foot opens onto the valley floor at 802 m; its head is on the 40 m wide dam crest at 849 m, reachable from both dam ends (the G05-G12 road passes the west end). The dam face slopes 1 in 2.5, about 22 deg (MEASURED from `SLOTS.md`). No routes and no order: only the ways in.

| Id | Side | Kind | Where from |
|---|---|---|---|
| E1 | Valley floor (south) | foot, vehicle | from the south and G12's roads |
| E2 | Crest, west end | foot, vehicle | off the G05-G12 road at the dam's west end |
| E3 | Crest, east end | foot | from the dam's east end |
| E4 | Valley floor LZ | air | open floor in front of the keep (in view of the galleries) |

### 5. What it is built from (HUMAN)

Vanilla bunkers with a CIS skin (HUMAN). Every class is a suggestion "to check"; vanilla names are the families believed to hold these parts (UNSURE).

**Bones (vanilla concrete bunkers, real floors and AI paths):**
- **H entrance hall:** the largest vanilla concrete HQ or command bunker (Tanoa/Malden family, e.g. `Land_Bunker_01_HQ_F`, to check), set into the toe with its doors facing south down the valley.
- **WF and EF galleries:** rows of large vanilla concrete bunkers (`Land_Bunker_01_big_F` and `Land_Bunker_01_blocks_*` family, to check), two rows per flank, one per gallery step, butted end to end along the angled flanks. The terminals T1 and T2 sit inside one bunker on each flank.
- **TS war room:** a second large HQ bunker under the crest with T3 inside, and tall bunkers (`Land_Bunker_01_tall_F`, to check) at its ends for height.
- **Step walls and stairs:** vanilla concrete retaining walls between the gallery steps, and concrete ramps and stairs inside the keep's outline, at least two per step.
- **CR crest block:** concrete wall runs and a bunker on the crest, with three tall masts (modset comms or antenna pieces, to check).

**Skin (modset CIS):**
- Armour plating panels over the bunker fronts, so the joins between bunkers are hidden behind one continuous face.
- Amber-lit slit bands along each gallery, small turret blisters at the step corners (current library turret comps only, nothing banned), and red and ochre hazard banding on the blast doors.
- Strip lights on each gallery lip, red beacons and dish arrays on the masts, and drain channels and markers on the clean dam face either side.

**Size:** about 900-1,300 objects (ASSUMED: about 20-30 vanilla bunkers, about 150-250 wall, stair and ramp pieces, about 500-800 skin pieces, plus the masts and turret comps). Under the 1,500 cap.

### 6. Risks (HUMAN)

1. **AI in the bunkers.** The garrison counts on vanilla bunker paths. BLK48's large-vanilla-building test hasn't reported yet, which is the same open question as S1-A. Plating panels over the bunker fronts could also block the doors and slits the AI path through. *First test:* one skinned bunker row, with soldiers sent in from the ground and from the next step.
2. **Lake water at the cut.** The lake water is made of tiles at 846.1 m, 3 m below the crest (from the pack). The war room is cut to about 840 m just downstream of the crest. If the water tiles reach under the dam, lowering the ground there below 846 m could show water inside the keep (UNSURE: check how far the tiles reach before any cut).
3. **The shared crest.** The crest block, the masts, E2 and E3 are on the dam crest, which belongs to both slots. If the picked Slot 1 concept is S1-B, its E1 also comes along the shore from the dam's east end, near S2-A's E3. Flag it so both pieces don't claim the same ground.
4. **The long crest approach.** E2 and E3 run along an open crest about 40 m wide for several hundred metres to the keep. That's exposed, and it could become a shooting gallery. It isn't the only way in (E1 and E4 are on the floor).
5. **The floor LZ.** E4 is in full view of every gallery slit and turret blister, so landing there under fire may be costly.
6. **The prow on the dry bed.** The entrance hall sits on the head of the dry river bed. The cut at the toe changes where the bed starts, and E1 vehicles share that ground.
7. **G12 is 570 m down the valley.** South Shore (G12), a two-squad base, is in view of the keep. The two may fight across the floor, which is good for drama but makes the mission's spacing harder. Whether they're in the same op is the team's call.
8. **The terminal holds.** Three hold-while-downloading steps need mission scripting (timers and terminals). With garrison spread C, the holds inside are lighter than the ends, which may feel easy, or wrong if reinforcements don't come. Miran's note about AI spawning applies.
9. **It may read as bare or Earth-like.** Vanilla concrete bunkers and a long, clean dam face either side are close to the Citadel's lesson. The keep needs dense skin, and the dam face needs drains, lights and markers. It needs a look in game from 60, 150 and 300 m.
10. **Ground.** Up to about 10 m of cut into the dam face, and no fill (ASSUMED). It's the deepest cut of the concepts so far, so it should be checked early, before the freeze.
11. **Frame rate.** About 900-1,300 objects. The Slot 1 piece is within about 0.7-1 km. If both go into the same mission they're in view together, which is a reason to keep them in separate missions (house rule 12).

Note for `concepts.json`: `tallest_m` is 30 (the masts above the crest); the keep itself rises about 47 m from the toe to the crest.

## S2-B Toe Line

Direction: valley barrage (HUMAN). Kind: fortified line (HUMAN). Outside: double line (HUMAN). Position: a short line just below the dam toe, about 5950 N (HUMAN).

Ground (MEASURED from the slot 2 picture): G12's pad starts at about 5670 N; the dam toe is at about 6011 N; the G05-G12 road runs down the west side at about x 11775-11820; the dry bed is at about x 12175-12230. Just below the toe the floor between the bold 825 m contours is about 600-650 m wide (about 11840 to 12470).

### 1. Reference board (HUMAN)

**What it is.** A working CIS defence line across the valley just below Balsam Dam, at about 5925-5975 N, guarding the dam from the south. It runs about 600-650 m from valley side to valley side, between the 825 m contours at about x 11840 and 12470. It is two lines deep:
- **The forward wall:** low, at about 5925 N, with gun pits and firing steps.
- **The main wall:** about 50 m behind it, at about 5975 N, taller and carrying towers.

A gatehouse spans both lines where the G05-G12 road crosses at the west end, at about x 11800. A culvert gate takes the dry river bed under both walls near the middle, at about x 12171. At each end, blockhouses are dug into the valley sides so the line can't simply be walked round. Behind it, the dam rises like a wall at its back.

**What it's made of.** Grey and bronze CIS plated walls on pale concrete footings, with buttresses every few metres so the wall face is never flat. The main-wall towers have lit firing slits and red beacons, there's red and ochre hazard banding on the gates, and strip lights run along the wall tops. The forward wall's gun pits are sandbagged, with CIS plating and light markers. Floodlights face south across the floor. **Nothing is left plain black.**

- **From 300 m (from G12 or down the valley):** two lit bands across the valley floor, with towers above the rear one and the dam face behind.
- **From 150 m:** the buttress rhythm, the gatehouse, the culvert gate, the gun pits and the gap between the two walls.
- **From 60 m:** plating seams, firing slits, hatches, ladders, markings and the floodlights' glare.

**Walking up.** You come up the open valley floor from the south. The forward wall's guns watch the whole width, and beyond it the taller main wall and its towers stand against the dam. Taking the first wall only puts you in the killing ground between the two. It feels hard, military and deliberate, a line built to be held.

### 2. Massing plan (HUMAN)

`S2-B_MASSING.png` (2 px = 1 m, north up). Shape: bowed line (HUMAN). Garrison spread A, even (HUMAN).

| Mass | Where | Height | Tag |
|---|---|---|---|
| FW forward wall | x 11805-12470, about 5915 N at the ends to 5940 N in the middle; gun pits every 60 m on its south side | 3 m | ASSUMED |
| MW main wall | about 50 m behind, 5965 N at the ends to 5990 N in the middle | 8 m | ASSUMED |
| TW1-TW4 gun towers | on the main wall's shoulders, about x 11960, 12075, 12200, 12315 | 22 m (tallest) | ASSUMED |
| GH gatehouse | spanning both walls on the road, x 11765-11810, 5905-5985 N | 14 m | ASSUMED |
| Culvert gate | where the dry bed crosses both walls, about x 12171 | - | ASSUMED |
| BL-W / BL-E blockhouses | dug into the valley sides, about x 11730 and 12495 | 6 m | ASSUMED |

- Line length about 665 m (MEASURED from the drawing); both walls bow about 25 m north in the middle. The main wall's middle is about 20 m below the dam toe (about 6011 N).
- Ground: floor about 802-810 m; the ends tie into the 825 m contours on both sides (MEASURED from the slot picture).
- Ground change: about 4 m of cut where the ends and blockhouses dig into the sides, about 2 m of fill (ASSUMED).
- Garrison: FW 50, MW 50, TW 15 x 4 = 60, GH 25, BL 15 x 2 = 30 = **215** (P minimum 205). Counts HUMAN; positions AI-drawn, accepted.
- Slot 2's working outline lies wholly outside the drawing's frame; the line is well inside it.

### 3. Objective (HUMAN)

**Silence the towers.** Players destroy the gun towers on the main wall, four of them in any order (count ASSUMED).
- Size: platoon (P), so at least 205 garrison points.
- Time: about 40-55 min for a platoon (ASSUMED).
- Why the droids built it here: the narrowest stretch of floor below the dam, so every metre is in the line's arc of fire.

### 4. How players get in (HUMAN)

The line faces south. No routes and no order: only the ways in. The dam face slopes 1 in 2.5, about 22 deg (MEASURED, `SLOTS.md`), walkable on foot.

| Id | Side | Kind | Where from |
|---|---|---|---|
| E1 | Floor (south) | foot | the open floor from the south and G12's roads |
| E2 | Road at the gatehouse (south-west) | foot, vehicle | the G05-G12 road where it crosses the line at the west end |
| E3 | East valley side | foot | past the east-end blockhouses |
| E4 | Rear (north) | foot | down the dam face from the crest ends, behind the main wall (shared dam: flag) |

### 5. What it is built from (HUMAN)

Library comps on built walls (HUMAN). Every class and comp name is a suggestion "to check".

**Comps (library, as built, the objective and the road):**
- **TW1-TW4:** one current library CIS gun comp with garrison points each, raised on a built plinth in the main wall so its guns clear the forward wall. The starting candidate is "CIS Heavy Gun Position + AA (UD)", the current version. "CIS Turbolaser Tower with GPs" is the fallback if a taller tower is wanted. None of the retired or "(D)" versions are used.
- **GH gatehouse:** "CIS Double Pcannon Checkpoint with GPs (Apr 2025)" on the road, placed as built. Both walls end against it.
- **Garrison:** the comps' own points count toward TW 15 each and GH 25. If they bring more or fewer, the walls' share is rebalanced to keep 215 in total.

**Built walls (modset CIS walls on vanilla footings):**
- **Forward and main walls:** modset CIS wall sections (3AS, Legion Studios, JM's Structures, to check) on pale vanilla concrete footings, with buttress pieces every few metres. The main wall is 8 m with a fire step, and the forward wall is 3 m.
- **Gun pits:** sandbag rings with CIS plating, about 11 of them along the forward wall.
- **Culvert gate:** a CIS blast-door panel over a vanilla concrete culvert where the dry bed passes both walls.
- **Blockhouses BL-W and BL-E:** small CIS bunker prefabs dug into the valley sides (to check), or a small library bunker comp if one exists at this size.

**Skin (modset CIS):** plating bands, strip lights on the wall tops, floodlights facing south, hazard banding on the gates, and CIS markings. It goes on the built walls and plinths only, never on the comps.

**Size:** about 1,100-1,500 objects (ASSUMED: about 1,330 m of wall in total, so about 300-400 wall, buttress and footing pieces, plus the five comps as built (counts to check) and about 300-500 skin pieces). **It's at the cap.** If the comps are heavy, thin out the skin or space the buttresses wider first.

### 6. Risks (HUMAN)

1. **The object cap.** About 1,100-1,500 objects puts it at the 1,500 limit, the tightest of the six. The five comps' real counts decide it. *First check:* count the comps, then size the skin to fit.
2. **Comps on plinths.** The gun comps are built for flat ground. Raising them onto plinths in the main wall could break their garrison points, ladders or AI access, and "used as built" means they can't be changed. *First check:* one gun comp on a test plinth with its garrison points. The fallback is the comp at ground level just behind the wall.
3. **Ways through the walls.** House rule 8 needs ground-level ways in, with no single gate everyone must use. The main wall is 8 m, so besides the gatehouse and the culvert it needs at least two more breaches or gaps, and the forward wall needs several gaps or ramps. These aren't drawn yet.
4. **The killing ground.** The 50 m between the walls is meant to be dangerous. It could stall an attack if the gaps in the main wall are few or far apart.
5. **AI on the wall tops.** Garrison points on built fire steps depend on AI standing and moving on placed wall pieces, which is unconfirmed (the same open question as Suddra's W3).
6. **Walking round the ends.** The line ties into the 825 m contours, but the slot is wider (about 11450-12900 at this northing, MEASURED from the outline). Players can go round through the forest past the blockhouses. That's E3's way in, but it may let attackers skip both walls.
7. **The rear way and the shared dam.** E4 comes down the dam face from the crest, the same shared-dam flag as S2-A, and near S1-B's E1 if S1-B is the Slot 1 pick.
8. **G12 is close.** The forward wall is only about 245 m north of G12's pad (MEASURED: 5915 vs about 5670 N). G12's two-squad garrison is in range of the fight, and the team needs to decide whether they're in the same op.
9. **The Citadel lesson at full length.** About 1,330 m of wall face, the most of any concept. Buttresses, lights and markings have to break it up. It needs a look in game from 60, 150 and 300 m, and the south faces get skinned first.
10. **The dry bed culvert.** Vehicles in the dry bed meet the culvert gate. Whether it's passable, and whether AI drive it, is untested.
11. **Ground.** About 4 m of cut where the ends and blockhouses dig into the sides, and about 2 m of fill (ASSUMED). The levels come from 5 m contours (UNSURE until checked on the heightmap).
12. **Frame rate.** A long line seen end to end along the valley, near the object cap. The Slot 1 piece is about 0.7-1 km away, which is a reason to keep them in separate missions (house rule 12).

## S2-C North-West Hive

Direction: north-west corner works (HUMAN). Kind: droid barracks hive (HUMAN). Outside: twin spur stacks (HUMAN).

Ground (MEASURED from the slot 2 picture): between the outline's west edge (about x 11390-11530) and the G05-G12 road (about x 11780-11800), about 300-400 m wide. It falls from the 1,018 m high point at 11387, 6222 to about 835-845 m at the road, about 150 m in about 350 m (about 23 deg). Two spur noses step down toward the south-east with a gully between; the road runs along the foot past the dam's west end (about x 11810).

### 1. Reference board (HUMAN)

**What it is.** A working CIS barracks hive where the valley's droid army lives, cut into the steep north-west corner beside the dam's west end. Two stacks of barracks terraces climb the two spur noses that run down from the 1,018 m high point:
- **The north stack:** on the upper spur, four terraces from about 860 m by the road up to about 912 m (about 11590-11740 E, 6005-6125 N).
- **The south stack:** on the lower spur, two terraces at about 845 and 855 m above an apron at about 835 m by the road (about 11670-11780 E, 5835-5925 N).

(Levels re-read from the bold contours, MEASURED; UNSURE until checked on the heightmap. *Correction 17 Dec (item 71, HUMAN): the first draft put the north stack at about 900-950 m and the south at about 850-925 m; the stacks sit close to the road, so they are lower.*)

Between them, the wooded gully is left as forest. Each stack has rows of identical droid bays, rack halls and a deployment ramp running down to the G05-G12 road at the foot, where the droids march out onto the valley floor. The ground falls about 150 m in about 350 m (MEASURED from the contours), so each stack is steep and dug in.

**What it's made of.** Grey and bronze CIS plated bay fronts in long, regular rows, with each bay door outlined in amber light. Pale concrete terrace walls have buttresses, and red and ochre hazard banding marks the deployment ramps. Droid racks show through open bays, with lift frames and cable runs between terraces. Small sentry blisters stand on each terrace corner. **Nothing is left plain black.** The repeating doors are broken by lit bands, ramps and the forest of the gully.

- **From 300 m (from the valley or the dam crest):** two lit, terraced hillsides framing a dark forest gully, with rows of amber doors stepping up each spur.
- **From 150 m:** the buttress rhythm, the deployment ramps, the sentry blisters and droids moving on the terraces.
- **From 60 m:** bay numbers, rack frames, plating seams, lift cages and the clank of marching feet.

**Walking up.** From the road at the foot you look up at two hillsides of identical doors, any of which might open. Droids file down the ramps toward you. Climbing into the gully between the stacks, you are watched from both sides. It feels massed and mechanical, like walking into the army's own barracks.

### 2. Massing plan (HUMAN)

`S2-C_MASSING.png` (2 px = 1 m, north up). Layout: tall stack and low stack, bridged (HUMAN). Garrison spread A, even (HUMAN).

| Mass | Where | Level | Height | Tag |
|---|---|---|---|---|
| NS north stack, terraces N1-N4 | about 11579-11742 E, 6005-6125 N, stepping west | ~860 / 875 / 895 / 912 m | terrace walls 6 m, bay blocks 10 m | levels MEASURED (bold contours), UNSURE; heights ASSUMED |
| CN control room | on N2, about 11683, 6065 | ~875 m | 12 m | ASSUMED |
| SS south stack, terraces S1-S2 | about 11669-11742 E, 5835-5925 N | ~845 / 855 m | as NS | same |
| SG apron and gate, with CS | by the road, about 11748-11782 E, 5835-5925 N | ~835 m | CS 12 m | ASSUMED |
| GL covered gallery | across the gully from N2 to S2, about x 11684, 5925-6005 N | mid-height | 6 m clear | ASSUMED; gully floor stays open |
| Deployment ramps | N stack's north end down to the road; SG straight onto the road | - | - | ASSUMED |
| E4 ridge-top pad | about 11440, 6185, just inside the outline's west edge | high ground near 1,018 m | 30 m across | ASSUMED |

- Ground: road about 835-845 m at about x 11800; the 900 m line at about x 11616-11640 (6060-6150 N); rises about 25 m per 50-70 m (about 20-27 deg) to 1,018 m on the outline edge (MEASURED from the bold contours).
- Ground change: terraces cut about 8 m, fill about 4 m (ASSUMED).
- Garrison: NS 90 (N1 20, N2/CN 25, N3 25, N4 20), SS 45 (S1 25, S2 20), SG 30 (incl. CS), GL 20, RG 30 = **215** (P minimum 205), plus the spawned stream (mission-side). Counts HUMAN; positions AI-drawn, accepted.

### 3. Objective (HUMAN)

**Stop the stream.** Droids keep marching out of the bays until players take the deployment control room in each stack, in either order.
- Size: platoon (P), so at least 205 garrison points.
- Time: about 45-60 min for a platoon (ASSUMED).
- Why the droids built it here: the road at the foot sends the army straight to the dam and the valley floor.
- Note: it turns Miran's "AI spawning" note into the objective itself, and it is entirely mission-side (spawning that stops per stack).

### 4. How players get in (HUMAN)

The slope is about 23 deg (MEASURED from the contours), walkable on foot. No routes and no order: only the ways in.

| Id | Side | Kind | Where from |
|---|---|---|---|
| E1 | Road at the foot (east) | foot, vehicle | the G05-G12 road along the foot of both stacks |
| E2 | North | foot | off the dam's west end, about 150-200 m from the north stack |
| E3 | Ridge (west, above) | foot | over the ridge from the 1,018 m high point |
| E4 | Ridge-top pad | air | a pad on the ridge near the high point, behind and above the hive (the high point is on the outline edge: probably needs room past it) |

### 5. What it is built from (HUMAN)

Kit: CIS prefab bays (HUMAN). Every class is a suggestion "to check" by the team.

**Bays and control rooms (modset CIS prefabs):**
- **Bay blocks, all six terraces:** rows of modset CIS hangar bays and barracks prefabs (3AS, Legion Studios, JM's Structures, to check), butted end to end along each terrace, doors facing the road. North stack about 4-6 bays per terrace, south stack about 3-4 (ASSUMED).
- **CN and CS control rooms:** a larger CIS command prefab or bunker on N2 and in the apron, each with an enclosed floor, so the objective has a real room.
- **Gallery (GL):** a modset CIS covered walkway or bridge section if one is long enough (to check); otherwise vanilla concrete platform sections with CIS wall plating along both sides.
- **Sentry blisters:** small current library CIS turret comps on the terrace corners. Nothing from the banned list.

**The ground under them (vanilla concrete):** terrace walls, buttresses and flats; two or more ramps per terrace; the deployment ramps to the road and the apron slab at the foot.

**Skin and dressing (modset CIS):** amber lights round each bay door, red and ochre banding on the ramps, droid racks and lift cages in open bays, cable runs between terraces, red beacons on the CN and CS roofs. The gully stays forest, with no objects.

**Size:** about 1,000-1,400 objects (ASSUMED): about 25-35 bay prefabs, 2 control prefabs, 150-250 concrete pieces, 500-800 skin and dressing pieces, plus the turret comps. Under the 1,500 cap.

### 6. Risks (HUMAN)

1. **AI in the CIS prefabs.** The whole garrison and both control rooms sit in modset prefabs, and AI inside those is untested. BLK48 already showed that non-vanilla buildings can fail AI pathing. *First test:* one bay prefab and one command prefab, with AI soldiers sent in from the ground.
2. **The stream is all scripting.** "Stop the stream" needs the bays to spawn droids, the spawning to stop for each stack when its control room is taken, and a cap on numbers. If that scripting isn't built, the objective doesn't work. This is Miran's note about AI spawning, now carrying the whole objective.
3. **The ridge pad is outside the outline.** The 1,018 m high point sits on the outline's west edge, so the E4 pad probably needs room past it (UNSURE until laid out). Fallback: drop E4; E1-E3 still give three land sides.
4. **The slope.** About 20-27 deg between terraces (MEASURED from the contours). Garrison points on terrace flats and building floors only. Ground between terraces stays walkable (under 40 deg), with at least two ramps per terrace.
5. **The gallery isn't the only link.** The covered gallery over the gully is extra; the gully floor stays open, so it is never the one route between the stacks (house rule 8). AI on its placed deck is the same open question as S1-C.
6. **The road through the piece.** The G05-G12 road runs along the foot of both stacks; the deployment ramps and the apron open straight onto it, so G05-G12 traffic drives through the fight. Whether the road stays open during the mission is a team question.
7. **G12 is close.** The south apron is about 470 m from G12's position (MEASURED: about 11765, 5880 against 12148, 5608). Droids streaming onto the road head toward G12. Whether both are in the same op is the team's call.
8. **Rows of identical doors may look like copies.** Repeated prefab rows can read as copy-paste or bare. Lights, ramps, buttresses and the gully forest must break them up. Needs a look in game from 60, 150 and 300 m, road-facing side skinned first.
9. **Ground.** About 8 m of cut and 4 m of fill (ASSUMED), second deepest after S2-A. Levels from the bold contours (UNSURE until checked on the heightmap).
10. **Frame rate.** About 1,000-1,400 objects, plus the spawned stream on top of 215 garrison points; spawn numbers need a hard cap. The Slot 1 piece is about 0.5-1 km away, a reason to keep them in separate missions (house rule 12).
