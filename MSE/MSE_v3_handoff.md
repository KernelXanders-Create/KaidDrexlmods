# MSE v3 — handoff (Arma rig and FST configs)

**v3 is MSE v2 rigged for Arma 3 in the FST mod.** The exterior is exactly v2's (same 64.7k triangles, same look; the v2 renders still apply). What v3 adds is everything the Arma configs read from the model, plus the configs themselves, laid out after the FST **Sabre APC** so MSE behaves like the mod's other Star Wars vehicles.

![front 3/4](previews/MSE_v3_front34.png)

## Placeholders

"MSE" is a working name. Every class and string below is a placeholder until the vehicle is named; renaming is a find-and-replace on `MSE`:

| What | Placeholder |
|---|---|
| Vehicle class (Eden) | `FST_Vehicle_Land_MSE` (bases `FST_Vehicle_Land_MSE_Base`, `FST_Vehicle_Land_MSE_base_F`) |
| Display name | `MSE Hover IFV (Placeholder)` (`STR_FST_MSE_NAME` in `stringtable.xml`) |
| Addon / CfgPatches | `FST_Vehicles_Land_APC_MSE` |
| Model / model.cfg class | `FST_Vehicles_Land_APC_MSE_Model.p3d` / `FST_Vehicles_Land_APC_MSE_Model` |
| Functions | `FST_MSE_fnc_initMSE`, `startMSEOwner`, `updateMSEOwner`, `waterHover` |
| Weapons | `FST_VW_MSE_50mm_Cannon`, `FST_VW_MSE_50mm_AP_Cannon`, `FST_VW_MSE_VLS_Launcher` (+ ammo, magazines) |
| Editor picture / icon | vanilla Slammer picture and `iconTank` |
| Paint | plain procedural grays on `camo1..3` (no MSE texture set yet) |

## The Arma addon

`MSE/Arma/FST_Vehicles_Land_APC_MSE/` is the addon folder. It belongs at `FST\FST_Vehicles\FST_Vehicles_Land\FST_Vehicles_Land_APC\FST_Vehicles_Land_APC_MSE\` in the FST source tree, next to the Sabre's folder; the model, picture and function paths in `config.cpp` already point there.

```
FST_Vehicles_Land_APC_MSE/
  config.cpp                         vehicle, crew, turrets, hit points, weapons, actions, functions
  model.cfg                          skeleton, texture sections, animations
  stringtable.xml                    every $STR_FST_MSE_* string
  Functions/fn_initMSE.sqf           init: owner controller, tail-light glow, armor display
  Functions/fn_startMSEOwner.sqf     one controller on the vehicle's owner (Sabre epoch scheme)
  Functions/fn_updateMSEOwner.sqf    10 Hz: VLS lids, VLS rocket hiding, Sabre hull rule
  Functions/fn_waterHover.sqf        keeps it upright and on the surface over water
  Sounds/MSE_*_v2.ogg                engine, lift-fan, weapon, servo and VLS lid sounds, set v2 (see Sounds)
  FST_Vehicles_Land_APC_MSE_Model.p3d   (to export from MSE_v3.blend with A3OB, see below)
MSE/Arma/check_mse_rig.py            checks configs vs model (see Verified)
MSE/Arma/make_mse_sounds_v2.py       regenerates all 20 sounds, set v2 (numpy + ffmpeg)
MSE/Arma/make_mse_*sounds_v1.py      the v1 generators, kept for comparison (v2 reuses their helpers)
```

**Dependencies** (`requiredAddons`): `FST_Common`, `FST_Core`, `FST_Vehicles_Weapons` (weapon bases), `FST_Vehicles_Land_SabreAPC` (the shared armor status display and its `fn_showVehicleArmorStatus.sqf`), `A3_Armor_F_Gamma`. Through those it also uses 3AS (cannon and weapon bases and bolt impacts) and FST_Sounds (the Sabre missile's explosion sound set). `A3_Sounds_F` supplies the vanilla curves and 3D processing the MSE weapon sound sets use.

## How it works

- **Hover drive.** Like the Sabre, MSE is a `tankX` (tracked tank) riding **12 hidden wheels** with 4 cm of travel. The Sabre's whole drivetrain (80 t, engine, torque curve, gearbox, steering) is copied unchanged, so it drives like the Sabre until it is retuned. The wheels are memory points only, named exactly like the Sabre's (`wheel_1_2..7` left, `wheel_2_2..7` right, `_axis` / `_bound`), 0.30 m radius, bottoms on the ground under the wall feet. The "tracks" hit points are the left and right repulsor strips.
- **Crew: 3 + 13 = 16 seats.** Driver (under the brow), gunner (turret, forced inside like the Sabre's), commander (turret, can turn out through the roof hatch, which opens automatically), and **13 passengers inside**, no firing seats. The original 13-passenger count is kept and the commander is added on top; if the commander should replace a passenger instead, drop `transportSoldier` to 12 and remove the last cargo proxy.
- **Gunner weapons.**
  - `FST_VW_MSE_50mm_Cannon` / `_AP_Cannon`: built on the Sabre's 30 mm cannon (same fire modes and sound set), firing new 50 mm bolts: HE `hit 130, indirect 38 / 5 m`, AP `hit 420, caliber 9`, 0.75 s between shots, 5 × 60 HE and 3 × 40 AP magazines. **First-pass numbers, scaled from the Sabre; balance in game.**
  - `FST_VW_MSE_VLS_Launcher`: 8 missiles built on the Sabre's TOW missile (a Titan-style launcher, so it has the Titan's direct and top-down attack modes). They launch **straight up** from the pod's centre (`vls_launch` → `vls_launch_dir`) and turn onto the target. They need a lock: IR, or **laser** (the missile accepts both).
  - The 8 VLS lids open together whenever the VLS is the gunner's selected weapon (the Sabre opens its missile pods the same way), and the rockets disappear from their cells one by one as the magazine runs down (`fn_updateMSEOwner`, from the loaded magazine's ammo count), refilling on reload or rearm.
- **Commander.** An independent sight on the turret roof (the head yaws, the lens elevates) with a **laser designator**, so the commander can lase targets for the VLS.
- **Armor.** Hit points follow the Sabre's set and values: front, left, right, rear and bottom armor, hull, engine (the drum), fuel ("power cells"), rear ramp, left/right repulsors, turret, gun. The Sabre's rule is kept: once a side or the rear is breached, hull damage is held at 0.5.
- **Armor status display.** The Sabre's shared display (`FST_SabreArmorStatus`) with an MSE profile; mobility reads the repulsor strips, power the engine drum and power cells, weapons the turret and gun.
- **Over water.** `fn_waterHover` (after the Sabre's `fn_forceSabreWaterHover`) runs on the owner only, and stops when ownership moves.
- **Kept from the Sabre:** TFAR intercom channels, ACE cargo (90) and refuel point, airlift (`tas_canBlift`), lock and incoming-missile warnings, AMV exhaust effect.
- **Actions:** lower/raise ramp (from behind the vehicle), open/close the driver's hatch (driver only).
- **Horns are left off**, as asked.

## Sounds (set v2)

All 20 MSE sounds come from `Arma/make_mse_sounds_v2.py`, which synthesizes them from scratch. Rerun it to regenerate; it is deterministic. All are Ogg Vorbis at 44.1 kHz. Exterior and weapon sounds are mono so Arma places them in 3D; interior sounds are stereo and muffled.

**v2 replaces set v1, which read too sci-fi and too light.** v1 had synth drones, a blaster "zap" and energy whines. v2 treats the MSE as a real heavy hover vehicle:
- a gas turbine driving big lift fans (think hovercraft or an LCAC)
- a real 50 mm autocannon and real missiles
- hydraulic turret drives
- thick armored VLS lids

Every sound has more weight below 250 Hz, but stays full-range. Each is balanced to a target split of energy across sub (<60 Hz), low (60–250 Hz), mid (250 Hz–2 kHz) and high (>2 kHz), because the mids are where the ear judges loudness, and small speakers and headsets cannot play sub-bass at all. Each sound is also loudness-limited for density. The v1 files are gone from the addon (they are in git history), and the v1 demos stay in `previews/` for comparison.

| File | What it is | Length |
|---|---|---|
| `MSE_EngineStart_v2.ogg` | starter motor winding up, a heavy ignition whump, then turbine and fans spooling up | 4.4 s |
| `MSE_EngineStop_v2.ogg` | turbine and fans spooling down, then the hull settling onto its skids with a thud | 4.0 s |
| `MSE_EngineLoop_Ext_v2.ogg` / `_Int_v2` | gas turbine and drivetrain: combustion/exhaust roar, a rough gearbox drone, a subtle compressor whine | 4 s loop |
| `MSE_RepulsorHum_Ext_v2.ogg` / `_Int_v2` | the "repulsors" as lift fans: 58 Hz blade-pass thrum, air chopped at the blade rate, deep unsteady rumble | 4 s loop |
| `MSE_RepulsorThrust_Ext_v2.ogg` / `_Int_v2` | a heavy rush of displaced air with gusts and a little grit | 4 s loop |
| `MSE_Cannon50_Shot_01..03_v2.ogg` | a real 50 mm round: supersonic crack, a big low muzzle boom, the blast's mid "slap", then the breech cycling with a heavy clank ~45 ms later; 3 variations played at random | 1.0 s |
| `MSE_Cannon50_Tail_01..02_v2.ogg` | the report over distance: low, rolling, thunder-like, with terrain echoes | 4.2 s |
| `MSE_VLS_Launch_01..02_v2.ogg` | cold-launch ejection thump, motor ignition bang, then the harsh crackling roar climbing away and dulling | 4.0 s |
| `MSE_VLS_MissileFly_v2.ogg` | solid rocket motor in flight: broadband roar with low rumble and crackle | 2 s loop |
| `MSE_TurretServo_v2.ogg` | turret traverse drive: a noisy motor, gearbox rumble chopped at the ring-gear tooth rate, irregular backlash rattle, a little hydraulic hiss | 2 s loop |
| `MSE_GunServo_v2.ogg` | gun elevation drive: lighter, with more hydraulic hiss | 2 s loop |
| `MSE_VLS_LidsOpen_v2.ogg` | pressure release, hydraulic actuator, then eight thick steel lids clunking open in a ripple | 2.0 s |
| `MSE_VLS_LidsClose_v2.ogg` | actuator, eight heavier slams as the lids seat, then the locking bolts | 2.0 s |

How the config plays them (unchanged from v1 apart from the file names and two volumes):
- **Engine and fans (`class Sounds`):**
  - engine pitch and level follow rpm
  - the fan thrum plays whenever the engine runs and lifts a little with speed
  - the airflow rises with throttle and speed, and is silent when parked
  - start/stop are gated like the Sabre's
- **Weapons (`CfgSoundShaders` / `CfgSoundSets`):**
  - every 50 mm fire mode plays a shot set (heard out to 1.8 km) plus a tail set (3.5 km)
  - both VLS modes play the launch set, and the missile's `soundFly` is the motor loop
  - the sets use vanilla curves, 3D processing and distance filters, with a little random pitch per shot
  - explosions and impacts stay the Sabre's and 3AS's
- **Volumes:** the cannon shot shader is raised to `volume=2.6` (from 1.8) and the tail to 1.6 (from 1.4). The v2 shot files hold their peaks under -2 dB, so the extra punch is added in the config, where Arma mixes without clipping. Every other v2 file is already 2–4 dB louder than its v1.
- **Turret drives:** the turret uses the turret servo for traverse and the gun servo for elevation; the commander's sight uses the gun servo pitched up and quieter.
- **VLS lids:** `fn_updateMSEOwner` plays the lid sounds with `playSound3D`, which every machine hears. It plays once per open or close, from the owner only, so the sound is never doubled, and a machine that takes over ownership starts from the lids' current state, so nothing plays on handover.

`previews/MSE_sounds_v2_demo.ogg` plays a short 41 s sortie: start, idle, turret slew and gun lay, two 3-round bursts, lids open, a launch, lids close, a drive out and back, and stop.

**Checked here:**

- **v1 → v2 tonal balance** (% energy sub / low / mid / high):

  | Sound | v1 | v2 |
  |---|---|---|
  | Cannon shot | 30/28/38/4 | about 42/33/20/5 |
  | Engine loop | 1/66/33/0 | 30/45/22/3 |
  | Lift fans | 4/80/16/0 | 30/50/17/3 |
  | Missile in flight | 2/30/54/15 | 18/39/32/11 |

- **Less synthetic:** the share of energy above 200 Hz sitting in a few pure tones, which is what made v1 sound synthetic, dropped:

  | Sound | v1 | v2 |
  |---|---|---|
  | Engine loop | 100% | 41% |
  | Lift fans | 97% | 37% |
  | Missile in flight | 52% | 11% |
  | Turret servo | 96% | 40% |

- **Clean files:** loops are seamless (every seam step is within about one ordinary sample step). No file reaches full scale after Vorbis encoding.
- **Not judged in game.** How it all sits against other vehicles and gunfire can only be judged in game. Tune the volume numbers in `class Sounds` (the second value of each `sound[]`), the `volume` of each sound shader and the lid `playSound3D` volume, or change a recipe in the generator and rerun it.

## What v3 changed in the model

- **Bones.** Selections follow Arma's one-bone-per-vertex rule and match `model.cfg`'s skeleton: `turret` → `gun`, `com_turret` → `com_gun`, `hatch_commander`, `vls_hatch_1..8`, `rocket_1..8`; and on the hull `ramp`, `hatch_driver`.
- **Commander's sight** split into a fixed base, a yawing head (`com_turret`) and an elevating lens (`com_gun`). The v2 gunner roof hatch is now the commander's hatch (`hatch_commander`).
- **Texture sections** for `hiddenSelections`: `camo1` hull, `camo2` turret, `camo3` gun, `emissive` lamps and glows.
- **Seats and proxies:** a commander seat in the turret; the crew placeholder empties carry `a3_proxy_role` and `a3_proxy_index` (driver 1, gunner 1, commander 1, cargo 1..13, matching the config).
- **Memory points** added: hidden wheels, `pos driver/gunner/commander/cargo` with their `dir` points, `osaveze_com` / `osahlavne_com` (commander's sight axes), `commanderview_dir`, `vls_launch` / `vls_launch_dir`, `taillight_l/r`, `ACE_Refuel_Point`. Memory points on moving parts are also in their bone, so they follow it.
- **New LODs:**
  - `LOD_FireGeometry`: convex components named for the config's `armorComponent`s (`hit_hull`, `FrontArmor`, `LSideArmor`, `RSideArmor`, `RearArmor`, `RearDoorArmor`, `BottomArmor`, `hit_engine`, `hit_fuel`, `LeftTrackArmor`, `RightTrackArmor`, `vez`, `zbran`).
  - `LOD_HitPoints`: point clouds named for the config's hit point `name`s.
  - `LOD_GeometryPhysX`: the PhysX collision `tankX` needs.

![Fire Geometry by armor component](previews/MSE_v3_rig_fire_geometry.png)
![memory points and hidden wheels](previews/MSE_v3_rig_points.png)

Fire Geometry colours: hull gray, front armor red, left wall blue, right wall cyan, rear armor purple, ramp pink, belly brown, engine drum orange, power cells yellow, repulsor strips green, turret white, gun black.

## Verified here, and what is not

- **Configs vs model:** `check_mse_rig.py` parses `config.cpp` and `model.cfg` and checks every bone, section, animation axis, memory point, Fire Geometry component, hit point, hidden selection and reflector they name, plus the scripts' memory points, against `MSE_v3.blend`. It also checks that every MSE sound file `config.cpp` plays is in the addon's `Sounds` folder, and that every MSE sound set the weapons use, and every shader those sets use, is defined. **It passes.** It was also run against deliberately broken copies and caught every planted error: 7 rig errors, a missing engine sound file, then a missing shot file, an undefined sound set and an undefined sound shader, then a missing servo file and a missing lid file referenced from the script (the checker scans `Functions/` for sound paths too).
  `blender --background MSE_v3.blend --python Arma/check_mse_rig.py -- Arma/FST_Vehicles_Land_APC_MSE` (needs `pip install armaclass`).
- **Syntax:** both config files parse cleanly as Arma config. The four SQF files pass sqflint, except one false positive on `findIf` (sqflint predates the command; the Sabre's own `fn_updateSabreOwner.sqf` gets the identical warning).
- **Not tested in game.** Nothing here has been loaded into Arma, packed or binarized. Expect to tune:
  1. **Rotation directions.** If the ramp, a hatch or the VLS lids swing the wrong way, flip the sign of that animation's `angle1` in `model.cfg`.
  2. **Ride height and drive feel.** The hidden wheel radius (`WHEEL_R` in `MSE_v3_build.py`) and the Sabre's 80 t tune.
  3. **VLS launch.** That the missiles leave upward and turn onto a locked or lased target.
  4. **Weapon balance and magazine counts.**
  5. **Turret traverse.** It is a full 360°. Level, the barrel clips through the engine drum within ~46° of straight aft (visual only; the muzzle clears it). If that should be forbidden, use the commented `minTurn=-134; maxTurn=134;` in `config.cpp`.

## Making the P3D (team)

**Done for testing:** `Arma/export_mse_p3d.py` now writes `FST_Vehicles_Land_APC_MSE_Model.p3d` straight from `MSE_v3.blend`, with no Arma tools or add-ons needed. It writes Resolution 1, Shadow Volume, Geometry (80 t, `autocenter=0`), Geometry PhysX, Memory, Hit-points, View Geometry and Fire Geometry. `Arma/check_mse_p3d.py` reads it back and checks it against the configs, and `Arma/pack_mse_pbo.py` packs an unbinarized test PBO. `Arma/MSE_test_guide_v1.md` walks through loading and testing it in game. What that P3D still lacks is crew proxies, lower LODs and interior view LODs.

For the full workflow, export `MSE_v3.blend` with the Arma 3 Object Builder add-on (A3OB) as `FST_Vehicles_Land_APC_MSE_Model.p3d`:

1. **Set each collection's LOD type.**

   | Collection | A3OB LOD type |
   |---|---|
   | `LOD_Resolution_0` (joined into one mesh) | Resolution 0 |
   | `LOD_Geometry` | Geometry (assign mass; add `autocenter = 0`) |
   | `LOD_GeometryPhysX` | Geometry PhysX |
   | `LOD_FireGeometry` | Fire Geometry |
   | `LOD_HitPoints` | Hit-points |
   | `LOD_Memory` | Memory |

2. **Proxies.** Turn the empties in `Crew_Positions` into A3OB proxies with crew proxy models, using the index on each empty.
3. **Missing LODs.** Add View Geometry, Shadow Volume, view-pilot / view-gunner / view-cargo, and lower resolution LODs (drop the `*_rivets` objects, springs and greebles first).

## Still to do (team)

- **Textures and materials.** The MSE texture set and `.rvmat`s, then the `Damage` class (normal, damaged, destroyed per material, Sabre style), `hiddenSelectionsTextures`, the editor picture and the map icon.
- **Sounds.** Engine, lift-fan, weapon, turret servo and VLS lid sounds are done (set v2, above); judge and tune them in game. Still open: the horns (add them as `CfgSounds` in a `Sounds\` `.hpp` when wanted), and MSE-specific explosions if the Sabre's and 3AS's do not fit.
- **Interior.** An interior and its view LODs; the hull is still a closed shell.
- **Mass and handling.** Mass, then handling tuned in game.
- **The name.** Then rename every `MSE` placeholder.

## Files

- `MSE_v3.blend` is the model (Blender 5.2); `MSE_v3_build.py` rebuilds it from scratch (also Blender 4.2+).
- `MSE_v3_render_previews.py` re-renders the previews, including the two rig views (`rig_fire_geometry`, `rig_points`).
- `Arma/` holds the addon and the checker.
- v1 and v2 keep their own files in this folder.
