# GATE48 greybox v1: the city gate (handoff)

The gatehouse from D14, grey art only, one Arma object, for you to check by eye before any art. The approach road runs south to north through it, with the city to the north. Nothing has been loaded in Arma yet: every in-engine claim is UNSURE.

Build: `python3 GATE48_greybox_v1_build.py --render previews` (uses the helpers in `../greybox_v2/`).

![attack view](previews/GATE48_v1_attack_view.png)
![city side](previews/GATE48_v1_city_side.png)
![approach, door shut is the attack view; door open](previews/GATE48_v1_door_open.png)
![AI paths](previews/GATE48_v1_paths.png)

| Part | Value | Tag |
|---|---|---|
| Size | 48 m wide x 24 m deep x 20 m to the tower roofs | AI |
| Road passage | 12 m wide, 8 m clear (an MSE is 2.8 m) | AI |
| Blast door | two 6 m leaves, selections `door_l` / `door_r`, each slides 6 m sideways into a pocket in the passage wall; memory points `door_l_axis_0/1`, `door_r_axis_0/1`, `door_trigger` | AI; animation config to write |
| Bastions | 18 x 24 m each side, 1 m walls, a ground hall with a door to the city side | AI |
| Stair towers | one in each bastion's city-side corner, the BLK48 core stair; doors to the city and into the hall at ground, onto the roof at +16 | AI |
| Roof walkway | +16 m (level with T1), solid 1.1 m parapets, 6 deck positions + 8 firing positions along the attack face | HUMAN level (D3); AI layout |
| Edge walls | join at the gate's east and west ends (separate objects, not built) | AI |

**Checks (MEASURED on the model):** all 16 AI positions reachable from the 4 ground entries; 0 path edges off the walkable surface; steepest 33.7 deg (stairs); 2,460 tris; 67 collision parts.

**Things to look at when you review it (D14 edits):** the attack face is a plain 14.5 m wall: do you want firing slits or a lower parapet line on it? Should the roof walkway reach out over the approach (a machicolation-style overhang)? Is one road lane enough, or two passages? Where should the CIS checkpoint sit relative to it (AI suggestion: 400-800 m out on the approach road)?
