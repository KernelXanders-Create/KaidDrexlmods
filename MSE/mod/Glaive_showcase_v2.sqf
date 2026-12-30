// Glaive showcase: watch every moving part from outside, without getting in.
// In the editor press Play, open the debug console (Esc), paste all of this, press Local Exec.
// It spawns a Glaive 15 m ahead with an AI crew and opens a free camera:
// fly with W A S D, Q / Z for up and down, mouse to look; Backspace closes the camera.

private _v = "FST_Vehicle_Land_Glaive" createVehicle (player modelToWorld [0, 15, 0]);
_v setDir (getDir player + 90);
createVehicleCrew _v;
_v engineOn true;
[] spawn BIS_fnc_camera;

[_v] spawn {
	params ["_v"];
	private _g = gunner _v;
	sleep 4;
	hint "Ramp down";             _v animateSource ["ramp_rotate", 1];             sleep 4;
	hint "Ramp up";               _v animateSource ["ramp_rotate", 0];             sleep 4;
	hint "Driver hatch";          _v animateSource ["hatch_driver_rotate", 1];     sleep 2.5;
	                              _v animateSource ["hatch_driver_rotate", 0];     sleep 2;
	hint "Commander hatch";       _v animateSource ["hatch_commander_rotate", 1];  sleep 2.5;
	                              _v animateSource ["hatch_commander_rotate", 0];  sleep 2;
	hint "Turret right";          _g doWatch (_v modelToWorld [40, 0, 1]);         sleep 6;
	hint "Turret rear, gun up";   _g doWatch (_v modelToWorld [0, -30, 20]);       sleep 7;
	hint "Turret front, gun down";_g doWatch (_v modelToWorld [0, 25, -1]);        sleep 6;
	hint "VLS selected: lids open"; _v selectWeaponTurret ["FST_VW_Glaive_VLS_Launcher", [0]]; sleep 4;
	hint "Cannon selected: lids close"; _v selectWeaponTurret ["FST_VW_Glaive_50mm_Cannon", [0]]; sleep 3;
	hint "Showcase done. Fire with: vehicle fireAtTarget [objNull, weapon] from the console.";
};
