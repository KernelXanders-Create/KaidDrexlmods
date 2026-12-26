# MSE — test it yourself in Arma 3 (guide v1)

This gets the MSE (placeholder name) into your game as a drivable vehicle **without** the partner, Blender or Arma's tools. A ready-made test mod is built from this repo. You load it next to your FST mod and spawn the vehicle in the editor.

## What you need

- Arma 3, and **your FST mod**. The MSE depends on its `FST_Common`, `FST_Core`, `FST_Vehicles_Weapons` and `FST_Vehicles_Land_SabreAPC` addons, and through them on 3AS.
- The `@MSE_Test` folder from `MSE_test_mod_v1.zip`.

## 1. Install the test mod (2 minutes)

1. Unzip `MSE_test_mod_v1.zip`. You get a folder `@MSE_Test` containing `addons\FST_Vehicles_Land_APC_MSE.pbo` and `mod.cpp`.
2. Put `@MSE_Test` anywhere, for example next to your FST mod folder.
3. In the **Arma 3 Launcher**, go to **Mods → ... (More) → Add watched folder** (or **Add local mod**), pick the folder that holds `@MSE_Test`, and enable **MSE Test** *and* your **FST mod**.
4. Start the game.

You don't need to change your FST mod. Remove the test later by unticking or deleting `@MSE_Test`.

## 2. Spawn it

**Editor:**
1. Open **Eden** on any map (Stratis or VR is quickest).
2. Find the vehicle under **BLUFOR → Vehicles Land APC** (the same FST category as the Sabre). It is called **MSE Hover IFV (Placeholder)**.
3. Place it, place a player unit, and press **Play**.

**Or from the debug console** (in the editor's Play mode, press Esc to open it). Paste this and press **Local Exec**:

```sqf
_v = "FST_Vehicle_Land_MSE" createVehicle (player modelToWorld [0, 12, 0]);
player moveInDriver _v;
```

Get in as driver and drive with **W / A / S / D**. **R** reloads, **F** cycles weapons, and the gunner and commander seats are in the action menu.

## 3. What to try (and tell me how it went)

| Area | Try this | Looks right if |
|---|---|---|
| Drive | drive, turn on the spot, climb a slope, cross water | it floats about 0.45 m off the ground, drives like the Sabre, stays upright on water |
| Sounds | engine start/stop, idle, accelerate | turbine and lift-fan hum, airflow rush rising with speed |
| Turret | as gunner, traverse and elevate | turret turns 360°, gun elevates −6° to +45°, servo sound while moving |
| Cannon | fire HE and AP (F to switch) | heavy 50 mm report, blue bolts, reload |
| VLS | select the VLS missiles, lock a vehicle (or have the commander lase it), fire | 8 lids open with a clunk, missiles leave **straight up** and turn onto the target; each cell empties |
| Commander | sit in the commander seat, turn out, lase | the sight turns and elevates; the roof hatch opens when turned out |
| Ramp / hatch | "Lower Ramp" from behind; driver's hatch from the driver seat | doors swing |
| Seats | fill it up | 16 seats: driver, gunner, commander, 13 passengers |
| Armor display | as driver or commander, take some hits | the Sabre's armor panel shows MSE zones |

### If something is wrong

Arma writes its log, the **RPT**, to `%LOCALAPPDATA%\Arma 3\`, with the newest `Arma3_x64_*.rpt` last. Search it for `MSE` and `FST_Vehicle_Land_MSE`, and send me the lines around any error, plus a screenshot or a sentence on what you saw. A few quick checks from the debug console:

```sqf
isClass (configFile >> "CfgVehicles" >> "FST_Vehicle_Land_MSE")   // true = the addon loaded
vehicle player animateSource ["ramp_rotate", 1];                    // lower the ramp
vehicle player animateSource ["vls_hatches", 1];                    // open the VLS lids
```

## 4. Known limits of this test build

- **No crew proxies yet.** Driver, gunner and passengers ride hidden or unposed. A turned-out commander may appear in the wrong place. This doesn't affect driving or fighting. Proxies are the next model job: if you tell me the crew proxy paths the Sabre uses, I can add matching ones.
- **Unbinarized.** The model and config are packed as-is (MLOD model, text config). Arma loads them, just more slowly. **If the turret, doors or lids don't move**, the unbinarized model may not be picking up its `model.cfg` animations: build it the proper way (section 5), which binarizes them into the model.
- **First-pass values.** The following are untested in game and expected to need tuning:
  - **Animation directions:** a door swinging the wrong way is a one-sign fix in `model.cfg`.
  - **Handling and weapon balance**, and the VLS climb.
- **Placeholder look.** Plain grey colours stand in for the texture set. There are no lower LODs or interior views yet.

## 5. The proper (binarized) build, when you want it

Use this to put the MSE into your FST mod for real, or if the test build's animations don't work.

1. Install **Arma 3 Tools** (free on Steam).
2. Mount the **P: drive** (Arma 3 Tools → Project Drive Management → Mount).
3. Copy `MSE/Arma/FST_Vehicles_Land_APC_MSE/` from this repo to `P:\FST\FST_Vehicles\FST_Vehicles_Land\FST_Vehicles_Land_APC\FST_Vehicles_Land_APC_MSE\`. It already contains the model (`FST_Vehicles_Land_APC_MSE_Model.p3d`), `config.cpp`, `model.cfg`, sounds and scripts.
4. Open **Addon Builder** and set it up:
   - Source: that folder.
   - Destination: your FST mod's `addons` folder.
   - Addon prefix: `FST\FST_Vehicles\FST_Vehicles_Land\FST_Vehicles_Land_APC\FST_Vehicles_Land_APC_MSE`.
   - Binarize: on.
   - Files to copy directly: `*.ogg;*.sqf;*.xml`.
5. Pack. **If your server checks signatures,** also sign the PBO with your mod's key.

If your team already builds FST with HEMTT or pboProject, drop the folder into the source tree at the same path and build as usual.

## 6. Changing the model or rebuilding the test mod

Everything is generated from the repo. To rebuild from the Blender scene:

```text
blender --background MSE/MSE_v3.blend --python MSE/Arma/export_mse_p3d.py      writes the .p3d into the addon folder
python MSE/Arma/check_mse_p3d.py                                            checks it against the configs (pip install armaclass)
python MSE/Arma/pack_mse_pbo.py                                             packs FST_Vehicles_Land_APC_MSE.pbo for testing
```

To edit the model by hand, open `MSE/MSE_v3.blend` in Blender with the free **Arma 3 Object Builder** add-on, or just edit and re-run the export above.
