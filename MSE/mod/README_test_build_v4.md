# MSE test build v4

Load it the same way as before (see `README_test_build_v2.md`): `@MSE_Test` in this folder, together with your FST mod.

## What changed since build v3

- **The nose is at the front now.** Diagnostics v1 showed the model was exported turned 180°: Arma drove correctly but treated the MSE's tail as its front, so W drove it tail-first, and the driver's view sat at the back of the model. The exporter now turns the model to face Arma's front. The model checker also checks this, so it can't come back unnoticed.
- **Nothing else** in the model changed: same geometry, textures, ramp doorway and cabin.

## Please run diagnostics v2

The turret still needs a closer look, so `MSE_diagnostics_v2.sqf` tests it three ways and rechecks the driving:

1. Open the file, copy everything, then in Eden press **Play**, press **Esc**, paste it into the debug console and press **Local Exec**.
2. **Hands off for about 10 seconds** while the AI gunner, and then a forced aim, try to turn the turret.
3. You're moved to the **gunner seat**: swing the mouse left and right for 8 seconds.
4. You're moved to the **driver seat**: hold **W** for 8 seconds and watch which end of the MSE leads.
5. Paste the report from your clipboard into the chat, plus one line saying whether the nose led.

The turret test watches the gun's muzzle point. If it moves, the turret animation works; if it never moves in any of the three tests, the fault is in the model's animation, not in the gunner or the AI.
