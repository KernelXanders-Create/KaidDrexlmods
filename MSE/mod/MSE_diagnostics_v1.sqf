// MSE diagnostics v1: measures which way the MSE drives with W, which way your first-person
// camera faces, and whether the turret answers its gunner, then copies a short report to the
// clipboard so you can paste it into the chat.
//
// In Eden press Play, press Esc for the debug console, paste all of this and press Local Exec.
// You are put in the driver seat. Hands off for the first 6 seconds (turret test), then hold W
// when the hint says so, for about 8 seconds.

[] spawn {
	private _v = "FST_Vehicle_Land_MSE" createVehicle (player modelToWorld [0, 20, 0]);
	_v setDir getDir player;
	createVehicleCrew _v;
	sleep 1;
	deleteVehicle driver _v;                 // the AI gunner and commander stay; the driver seat is yours
	sleep 0.5;
	player moveInDriver _v;
	_v engineOn true;
	private _r = ["MSE diagnostics v1"];
	_r pushBack format ["crew: gunner %1, commander %2; damage %3, HitTurret %4, HitGun %5, canFire %6",
		!isNull gunner _v, !isNull commander _v, damage _v, _v getHitPointDamage "HitTurret", _v getHitPointDamage "HitGun", canFire _v];
	_r pushBack format ["memory points (model space, x right, y forward, z up): muzzle %1, driver view %2",
		_v selectionPosition ["usti hlavne", "Memory"], _v selectionPosition ["driverview", "Memory"]];

	// 1. turret: ask the AI gunner to look 90 degrees right of the nose
	private _a0 = _v animationPhase "MainTurret";
	(gunner _v) doWatch (_v modelToWorld [60, 0, 1]);
	hint "MSE diagnostics: turret test, hands off (6 s)";
	sleep 6;
	private _a1 = _v animationPhase "MainTurret";
	private _gun = _v vectorWorldToModel (_v weaponDirection "FST_VW_MSE_50mm_Cannon");
	_r pushBack format ["turret: MainTurret phase %1 -> %2; gun direction [right, forward, up] %3 (asked for [1, 0, 0])",
		_a0 toFixed 2, _a1 toFixed 2, _gun apply {_x toFixed 2}];

	// 2. driving: the player holds W
	hint "MSE diagnostics: hold W now (8 s)";
	private _best = [0, 0, 0];
	private _cam = 0;
	for "_i" from 1 to 40 do {
		sleep 0.2;
		private _vm = velocityModelSpace _v;
		if (vectorMagnitude _vm > vectorMagnitude _best) then {_best = _vm};
		if (_i == 5) then {
			private _look = (positionCameraToWorld [0, 0, 10]) vectorDiff (positionCameraToWorld [0, 0, 0]);
			_cam = (vectorNormalized _look) vectorDotProduct (vectorDir _v);
		};
	};
	_r pushBack format ["drive: fastest velocity [right, forward, up] %1 m/s (W should make forward positive)", _best apply {_x toFixed 1}];
	_r pushBack format ["view: first-person camera vs the nose %1 (1 = looking forward, -1 = looking backward)", _cam toFixed 2];

	copyToClipboard (_r joinString endl);
	hint parseText format ["<t size='0.9'>Report copied to the clipboard: paste it into the chat.<br/><br/>%1</t>", _r joinString "<br/>"];
};
