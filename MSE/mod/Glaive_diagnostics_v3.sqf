// Glaive diagnostics v3: checks the nose now leads when you press W, then tests the turret three
// ways, and copies a short report to the clipboard so you can paste it into the chat.
//
// In Eden press Play, press Esc for the debug console, paste all of this and press Local Exec.
// Follow the hints:
//   1. hands off for about 10 seconds (the AI gunner and a forced aim try to turn the turret);
//   2. you are moved to the gunner seat: swing the mouse left and right for 8 seconds;
//   3. you are moved to the driver seat: hold W for 8 seconds and watch which end leads.
// The turret test watches the gun's muzzle point: if it moves, the turret animation works.

[] spawn {
	private _v = "FST_Vehicle_Land_Glaive" createVehicle (player modelToWorld [0, 20, 0]);
	_v setDir getDir player;
	createVehicleCrew _v;
	sleep 1;
	_v engineOn true;
	private _r = ["Glaive diagnostics v3"];
	private _muzzle = {_v selectionPosition ["usti hlavne", "Memory"]};
	private _fmt = {(_this apply {_x toFixed 2}) joinString ", "};
	private _start = call _muzzle;
	_r pushBack format ["model: %1", getText (configFile >> "CfgVehicles" >> typeOf _v >> "model")];
	_r pushBack format ["orientation: muzzle at [%1] (forward should be about +3.07), driver view at [%2] (right should be about -0.30)",
		_start call _fmt, (_v selectionPosition ["driverview", "Memory"]) call _fmt];
	_r pushBack format ["turret weapons: %1; selected: %2; gunner %3 (%4)",
		_v weaponsTurret [0], _v currentWeaponTurret [0], !isNull gunner _v, typeOf gunner _v];

	// 1a. AI gunner told to watch a point 60 m right of the nose
	hint "Glaive diagnostics v3 (1/3): hands off, testing the turret (10 s)";
	private _g = gunner _v;
	_g doWatch (_v modelToWorld [60, 0, 1]);
	sleep 5;
	private _p1 = call _muzzle;
	_r pushBack format ["AI aim right: muzzle moved %1 m, mainTurret source %2, now at [%3]",
		(_p1 distance _start) toFixed 2, (_v animationSourcePhase "mainTurret") toFixed 2, _p1 call _fmt];

	// 1b. forced aim (no AI decision involved): lock the gunner's turret onto a point 60 m left
	_v lockCameraTo [_v modelToWorld [-60, 0, 1], [0], false];
	sleep 5;
	private _p2 = call _muzzle;
	_r pushBack format ["forced aim left: muzzle moved %1 m, mainTurret source %2",
		(_p2 distance _start) toFixed 2, (_v animationSourcePhase "mainTurret") toFixed 2];
	_v lockCameraTo [objNull, [0], false];

	// 2. the player as gunner
	moveOut _g;
	deleteVehicle _g;
	sleep 0.5;
	player moveInGunner _v;
	sleep 1;
	hint "Glaive diagnostics v3 (2/3): you are the gunner, swing the mouse left and right (8 s)";
	private _far = 0;
	private _src = [];
	for "_i" from 1 to 40 do {
		sleep 0.2;
		_far = _far max ((call _muzzle) distance _start);
		_src pushBack (_v animationSourcePhase "mainTurret");
	};
	_r pushBack format ["player gunner: muzzle moved up to %1 m, mainTurret source ranged %2 to %3",
		_far toFixed 2, (selectMin _src) toFixed 2, (selectMax _src) toFixed 2];

	// 3. driving
	moveOut player;
	deleteVehicle driver _v;
	sleep 0.5;
	player moveInDriver _v;
	sleep 1;
	hint "Glaive diagnostics v3 (3/3): hold W (8 s) and watch which end of the Glaive leads";
	private _best = [0, 0, 0];
	for "_i" from 1 to 40 do {
		sleep 0.2;
		private _vm = velocityModelSpace _v;
		if (vectorMagnitude _vm > vectorMagnitude _best) then {_best = _vm};
	};
	_r pushBack format ["drive: fastest velocity [right, forward, up] [%1] m/s", _best call _fmt];
	_r pushBack "(add one line: did the nose lead when you held W, yes or no?)";

	copyToClipboard (_r joinString endl);
	hint parseText format ["<t size='0.85'>Report copied to the clipboard: paste it into the chat.<br/><br/>%1</t>", _r joinString "<br/>"];
};
