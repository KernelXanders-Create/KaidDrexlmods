# MSE test build v2: load it from this folder

`@MSE_Test/` is a ready-to-load Arma 3 mod: `addons/FST_Vehicles_Land_APC_MSE.pbo` plus `mod.cpp`. After pulling the repo, add the folder `MSE/mod/` as a watched folder in the Arma 3 Launcher (**Mods → ... → Add watched folder**), then enable **MSE Test (FST)** together with your **FST mod**. Spawn **MSE Hover IFV (Placeholder)** from BLUFOR → Vehicles Land APC in Eden.

## What changed since test build v1

- **Textures:** hull, turret and gun now have baked paint (Republic white and greys, 41st green bands, dark machinery, shading in the panel gaps) instead of one flat grey.
- **Crew:** 16 crew proxies (driver, gunner, commander, 13 passengers), so the crew are visible and posed, and the first-person camera sits at each crew member's head. The gunner and commander turn with the turret.
- **First-person view:** every crew seat now uses an interior view: the vehicle plus a closed, dark crew compartment with a windscreen for the driver. Before, the config pointed at interior views the model didn't contain.

## Watching the moving parts from outside

`MSE_showcase_v1.sqf` spawns an MSE with an AI crew, opens a free camera, and runs the ramp, both hatches, the turret and gun, and the VLS lids in turn. Open it, copy everything, then in Eden press **Play**, press **Esc** for the debug console, paste it and press **Local Exec**. Fly the camera with W A S D (Q/Z up and down), and press Backspace to close it.

## If third person still won't switch on

The MSE doesn't block it, so check what limits third person in your setup:
- Your difficulty settings (Options → Game → Difficulty → Third person view).
- An ACE "view restriction" setting, if your FST pack runs ACE (Addon Options → ACE View Restriction).
- A mission or server setting.

Does the Sabre allow third person in the same mission? If it does and the MSE doesn't, send me the Arma log (RPT) lines that mention MSE.

## Known limits

- **Unbinarized build.** If the turret, doors or lids don't move in the showcase, Arma isn't reading `model.cfg` from the unbinarized model. Build the mod with Arma 3 Tools' Addon Builder instead (section 5 of `MSE/Arma/MSE_test_guide_v1.md`).
- **Where crew sit is a first guess.** If crew sit too high or low or clip their seats, say which seat and roughly how far off.
- **Lights don't glow at night yet.** Lights, glass and glows have plain colours, with no emissive material.
- **No signature.** A server that checks signatures will reject this PBO. Test in the editor or single player.

Rebuild everything from the repo with `MSE_v4_build.py` (textures, cabin shell), `Arma/export_mse_p3d.py` (model), `Arma/check_mse_p3d.py` (checks) and `Arma/pack_mse_pbo.py` (PBO).
