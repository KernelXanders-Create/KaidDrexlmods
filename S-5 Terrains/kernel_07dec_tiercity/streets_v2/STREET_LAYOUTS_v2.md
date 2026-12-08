# Street layouts v2: S1-S10 with our own street models

v2 applies your rulings on v1 (`streets_v1/STREET_LAYOUTS_v1.md`; D15, D15b-d, D10b). Only S2, S4, S6 and S8 changed. The rest are the same as approved in v1. Plans: `STREET_LAYOUTS_v2_plans.png` (our models hatched pink). 163 props, 46 modset classes, plus 4 models of ours.

| # | Change from v1 | Why |
|---|---|---|
| S2 Market | The Tatooine cloth shades are replaced by **TC_STR_AWNING6**, our 6 x 3 m metal awning. It hangs from the block face at +3.2 m, with two front posts. Counters and stock are unchanged | D15c |
| S4 Drain | **TC_STR_DRAIN48** goes down the centre. Its built-in grates replace the 3AS floor grates, and the steam vents now sit on grates | D15b |
| S6 Bays | **TC_STR_BAYS48** goes in the 4 m bay strip. Its canopy at +5.5 m covers bays 1, 3 and 4. The crane moved into open bay 2, a container goes in bays 1 and 4, and the cart and skip in bay 3. The 12 m container is gone: a 12 m bay between posts has 11.6 m clear | D15b |
| S8 Stairs | **TC_STR_STAIR48** fills the street. The 3AS landing railings are gone because the model has its own walls and parapets. Lights hang on the retaining walls, and the "down" sign sits at the top | D15b |

Class names: our models carry a placeholder `TC_` tag until the map has a name (D1). The models are greybox only; see `street_kit_greybox_v1/STREETKIT_greybox_v1_handoff.md`.

## CIS checkpoints as mission objects (D10b)

`place_cis_checkpoints_v2.sqf` is for the real terrain once it exists. It places the 3AS `3AS_CIS_Checpoint` composition object by object at CP South (2560, 710) and CP West (710, 2560), each turned to face the attackers. They go into the mission as editable objects, so Zeus can move, wreck or rebuild them. Save the result as a custom composition to drop it into every op's mission. Positions are ASSUMED until the approach roads are drawn.

## Scripts

- `place_streets_v2.sqf`: the VR test strip as in v1. It skips our models, which aren't in the game yet, so S2, S4, S6 and S8 show only their 3AS dressing for now.
- Measuring still uses `streets_v1/measure_props_v1.sqf`, which covers every 3AS class in v2. Its output `prop_sizes_v1.txt` is read from `streets_v1/` or here.
