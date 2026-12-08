# Street kit greybox v1: handoff

Four new street models (D15b, D15c), built by `STREETKIT_greybox_v1_build.py` with bpy, in the same conventions and LOD collections as BLK48 v2 and GATE48 v1. Each is one `.blend`. Previews are in `previews/`, and stats in `street_kit_stats_v1.json`. All four pass the automated checks: every AI path stays on a walkable surface, every position can be reached from an entry, and no path is steeper than 30 degrees. None has been loaded into Arma yet.

| Model | Size (m) | What it is | Walk / AI |
|---|---|---|---|
| STR_DRAIN48 | 3.5 x 48 x 1.6 | S4 drain lining: 1 m channel, floor at -1.2, flanges flush with the road, 4 grates, step-downs at both ends rising to the junctions | Roadway on flanges, wall tops, grates, floor and steps. Paths: a crawl route with 7 positions, entries at both ends |
| STR_STAIR48 | 13.2 x 48 x 17.6 | S8 stair street: 4 flights of 4 m at 1:2.5 with 3 landings, down 16 m from street level (north end) to the Sump (south end), retaining walls with parapets, plinth under the flights | Roadway on the flights and landings. Paths: two lanes, 6 positions on the landings, entries at the top and bottom |
| STR_BAYS48 | 4.2 x 48 x 5.75 | S6 bay frame: posts and a canopy at +5.5 over bays 1, 3 and 4, wheel stops, memory points `light_1..3` for lamps | prop only |
| STR_AWNING6 | 6 x 3 x 3.3 | S2 metal awning: plate at +3.2 falling to +2.9, ribs, wall rail, front fascia, two posts. Origin at the back edge, on the block face | prop only |

## Terrain the drain needs (test T8, UNSURE)

Arma terrain can't have holes, so the drain lining sits in a V-trough in the heightmap. The trough's centre vertex is at -2.5 m and its neighbours 1.25 m either side are at 0, so the flanges hide its sides. D17 sets the heightmap to **1.25 m cells** (5120 m at 4096 px), which this needs. Drain streets' centre lines must also run along a vertex line. Test T8: drive over the flanges and grates, crawl the channel, and look for terrain poking through the lining.

## Assumptions to confirm

- STR_STAIR48 sits in a cut in the terrain, and the heightmap ramp under it must stay below the plinth.
- Open stretches of the drain are a 1 m gap in the road. Vehicles drive along it, not across it, except over the grates.

## Names (D16, D18)

The Sump depth of 16 m is confirmed (D16). Config class names (D18): `Kernel_Streets_Drain48`, `Kernel_Streets_Stair48`, `Kernel_Streets_Bays48` and `Kernel_Streets_Awning6`, in a mod folder `kernel_streets`, with models at `kernel_streets\data\str_*.p3d`. The model files keep their STR_ names.

## Next steps (after review)

Export the four to P3D with A3OB, then test them in-engine alongside T2-T4: T8 for the drain, and AI walking the stair Paths for STR_STAIR48. After that, art passes, configs (CfgVehicles with the Kernel_Streets tag) and a lamp config for the bay-frame light points.
