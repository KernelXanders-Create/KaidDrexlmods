# TX-145 Glaive test build v7

The vehicle's working name is now the **TX-145 Glaive**. It was developed as "MSE", and from this build the Arma addon uses "Glaive" in all its internal names too.

## Loading it

The mod folder has a new name, so the launcher sees it as a new mod:

1. Pull `main` (or the `claude/fervent-fermat-368rwg` branch).
2. In the Arma 3 Launcher, **turn off or remove the old `MSE Test (FST)` mod** (`@MSE_Test`). That folder no longer exists in the repo.
3. Add `MSE/mod/@Glaive_Test` (or keep `MSE/mod` as a watched folder) and enable **TX-145 Glaive Test (FST)** together with your FST mod.
4. In Eden, the vehicle is **TX-145 Glaive** under BLUFOR → Vehicles Land APC.

Missions saved with earlier test builds placed the old `FST_Vehicle_Land_MSE` class, so re-place the vehicle in them.

## What was renamed

| | Before | Now |
|---|---|---|
| Vehicle class | `FST_Vehicle_Land_MSE` | `FST_Vehicle_Land_Glaive` |
| Addon, PBO and path prefix | `FST_Vehicles_Land_APC_MSE` | `FST_Vehicles_Land_APC_Glaive` |
| Model | `FST_Vehicles_Land_APC_MSE_Model.p3d` | `FST_Vehicles_Land_APC_Glaive_Model.p3d` |
| Weapons, ammo, magazines | `FST_VW_MSE_*` | `FST_VW_Glaive_*` |
| Functions | `FST_MSE_fnc_initMSE` etc. | `FST_Glaive_fnc_initGlaive` etc. |
| Sound sets and shaders | `FST_MSE_*` | `FST_Glaive_*` |
| Strings | `STR_FST_MSE_*` | `STR_FST_Glaive_*` |
| Textures | `mse_hull_co.paa` etc. | `glaive_hull_co.paa` etc. |
| Sounds | `MSE_*_v2.ogg` | `Glaive_*_v2.ogg` |
| Mod folder | `@MSE_Test` | `@Glaive_Test` |
| Test scripts | `MSE_diagnostics_v2.sqf`, `MSE_showcase_v1.sqf` | `Glaive_diagnostics_v3.sqf`, `Glaive_showcase_v2.sqf` |

**Unchanged:**
- The repo's `MSE/` folder, and the development history in it: the MSE v1 to v6 models, build scripts, handoff notes, renders and the earlier test-build READMEs.
- The helper tools in `MSE/Arma/` (`export_mse_p3d.py` and the others) keep their file names, but now work on the Glaive addon.
- The model's geometry, textures, sounds and handling: `Glaive_v7.blend` is MSE v6 with only its texture paths renamed (`Glaive_v7_build.py`).

## Please check

This build changes names only, so it should behave exactly like build v6. Run `Glaive_diagnostics_v3.sqf` once to confirm:
- the vehicle spawns;
- the turret lists its three weapons;
- W drives it nose-first.
