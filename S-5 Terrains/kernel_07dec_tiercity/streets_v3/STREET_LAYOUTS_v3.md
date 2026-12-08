# Street layouts v3: re-fitted to the measured prop sizes

v3 keeps the v2 design (`streets_v2/STREET_LAYOUTS_v2.md`). The only change is fitting each prop to the sizes Kernel measured in Arma (`streets_v1/prop_sizes_v1.txt`). Several guesses were far off, so some props are swapped or dropped. The generator now checks every prop's real footprint: nothing at ground level stands in a driving lane or pushes into a block face, and nothing runs past the end of its piece. All 12 pieces pass. Plans: `STREET_LAYOUTS_v3_plans.png`. 163 props, 37 modset classes, plus our 4 models.

| Street | Measured surprise | v3 fix |
|---|---|---|
| all with lamps | street light is 12 m tall with a 3.7 m arm | lamps turned so the arm reaches over the road (which way the arm points from the pole is UNSURE until seen) |
| S1 | crate stacks are 13 x 10 m and 5 x 4.5 m | replaced by 6.3 m barricades along the walks, small boxes and barrels |
| S2 | bar top is 5.5 x 5.5 m; small crate stack 6 x 6 m | counters are two 3 m low walls (0.7 m high) per stall; stock is small boxes and barrels |
| S3 | pipes are 2.1 m (single) and 4.2 m (double) across; crossing ramp 22 m | one run of single pipes, head-high cover; the 1.5 m gaps between pipes are the crossings; ramp and pillars dropped |
| S5 | CIS barricade is 6.3 m long | moved from the road to the walks, so it no longer pinches the chicane |
| S6 | crane 40 x 30 x 19 m; long cart 16 m | both dropped. Bays 1 and 4 hold small containers; bays 2 and 3 are left empty for vehicles to park in |
| S7 | pipe pillar is 5.6 m tall | one pillar a side, turned along the walk, with the gantry pipe on top at 5.65 m; the overhead wire is one 29 m hose |
| S9 | hose is 29.3 m long | two hoses slung diagonally wall to wall at +8 and +11 m |

S4, S8 and the S10 junctions only changed their lamps.

## CIS checkpoint (D10b)

Kernel's composition dump (`cis_comps_v1.txt`) shows how 3AS stores it: category `3AS_CIS_Comps` > `3AS_CIS_Checpoint` > composition **`3AS_CIS_Checkpoint_1` "CIS Checkpoint (Small)"**, 30 objects. It is two walled compounds, about 53 m along the road and 63 m across, with a **25 m open lane between them** for the road. CIS wall doors and a wall bunker on each side face the lane, and ramps inside each compound let defenders climb onto the walls.

`place_cis_checkpoints_v3.sqf` replaces the v2 script, which would have placed nothing. It centres the lane on each approach road and turns it to run along the road:

| Checkpoint | Lane centre (m) | Road | Compounds |
|---|---|---|---|
| CP South | 2560, 710 | north-south | either side of x = 2560 (inner walls at x 2547 and 2573) |
| CP West | 710, 2560 | east-west | either side of y = 2560 |

The objects go into the mission as editable objects, so Zeus can move or wreck them. Positions are ASSUMED until the roads are drawn. It also works on the VR map for a first look (the positions exist there).

The same dump shows two bigger 3AS CIS compositions, a **Repair Depot** (83 objects, hangars and wrecks) and a **FOB Large** (73 objects). Either could suit the west approach's scrap yards later.

## Scripts

- `place_streets_v3.sqf`: the VR test strip, now with the measured layouts (our own models are still skipped).
- `place_cis_checkpoints_v3.sqf`: the two CIS checkpoints as mission objects.
- `dump_cis_comps_v1.sqf` and its output `cis_comps_v1.txt`: the composition dump.
