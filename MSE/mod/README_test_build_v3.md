# MSE test build v3

Load it the same way as build v2 (see `README_test_build_v2.md`): `@MSE_Test` in this folder, together with your FST mod.

## What changed since build v2

- **Ramp doorway:** the hull behind the ramp door used to be solid, so lowering the ramp showed a wall. It is now cut open. Through it you see a dark cabin with the benches and crew, and from inside, the first-person view looks out through the doorway.
- **Model version:** the model is now `MSE_v5` (v4 plus the doorway and cabin). The textures are unchanged.

## Please run the diagnostics

The turret not moving and W driving backwards can't be worked out from the files alone, so `MSE_diagnostics_v1.sqf` measures them in game:

1. Open the file, copy everything, then in Eden press **Play**, press **Esc**, paste it into the debug console and press **Local Exec**.
2. You're put in the driver seat. Keep your hands off for 6 seconds while the AI gunner is told to aim right.
3. When the hint says so, hold **W** for about 8 seconds.
4. The report is copied to your clipboard. Paste it into the chat.

It shows whether the vehicle physically moves backwards or your first-person camera faces backwards, which look the same from the driver seat, and whether the turret animation responds at all.
