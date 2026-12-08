# Street layouts v4: tuned after the in-game look

v4 is v3 (`streets_v3/STREET_LAYOUTS_v3.md`) with Kernel's fixes from the first VR test strip. Plans: `STREET_LAYOUTS_v4_plans.png`. 167 props, all checks pass.

| What Kernel saw | v4 change |
|---|---|
| All street lights faced the wrong way | every street light turned 180 degrees, including the junction mast |
| S7 gantries and wire too low | two 5.6 m pillars stacked a side; gantry pipe on top at 11.3 m; overhead wire at 10.6 m |
| S3 pipes a little large | pipe run sunk 0.6 m into the ground: about 1.5 m shows, chest-high cover |
| S9 good | unchanged |

**Heights:** `place_streets_v4.sqf` now treats every height in the layout as the height of the object's **bottom** above the ground. It sets the height, measures where the bottom actually is in game and corrects it. v3 relied on Eden's own height handling, which may have measured from the object's centre and so placed thick objects (like the S7 pipe) lower than intended.

## Scripts

- `place_streets_v4.sqf`: the VR test strip. Paste it into the Debug Console, or run it from the scenario folder with `execVM "place_streets_v4.sqf"`. Ctrl+Z removes the strip, and running v4 next to v3's strip will overlap it, so undo the old one first.
- `place_cis_checkpoints_v4.sqf`: the same as v3's checkpoint script, regenerated.
