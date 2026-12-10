/*
  test_blk48_ai_v5.sqf  (hand-written; replaces v4: picks the nearest BLK48 block, never one of its
  split-off ramps or stubs, which are separate objects since 10 Dec)   Test T2: can AI climb a BLK48 block?
  v3 on H (binarized): the deck soldier climbed +16 -> +32 by the core stairs, but every ground
  soldier walked to the spot under his target and waited, never using the ramp or core doors.
  v4 asks Arma for the block's exits (the "in" points, via buildingExit) and adds EXIT runs: a
  soldier standing exactly on each exit, sent to the lowest deck. That separates "AI can't find
  the way in" from "AI can't get through the way in". Otherwise as v3:
  - groups the block's building positions by height, one target per deck level
  - GROUND runs: a rifleman per level starts 50 m south of the block, on the ground
    (tests the way in: ramp, ground stairs or the core's ground doors, then the stairs)
  - DECK run: one rifleman starts ON the lowest deck and is sent to the next level up
    (tests the core stairs on their own)
  - reports, per soldier: REACHED in N s, or where he ended (height, metres from the target,
    metres moved from his start, and whether he still had an order)
  Run it WHILE PLAYING (Play Scenario > Esc > Debug Console > LOCAL EXEC), within 300 m of a
  placed block. Up to 4 minutes; the soldiers are deleted at the end. Result is on the clipboard.
*/
[] spawn {
    private _b = ((nearestObjects [player, ["House_F"], 300]) select { isArray (configOf _x >> "kernel_parts") }) param [0, objNull];
    if (isNull _b) exitWith { hint "AI test: no BLK48 block within 300 m of you"; };
    private _all = _b buildingPos -1;
    if (_all isEqualTo []) exitWith { hint format ["AI test: %1 has no building positions", typeOf _b]; };

    // one target per deck level: sort by height, start a new level when the height jumps > 4 m
    private _sorted = [_all, [], { _x select 2 }, "ASCEND"] call BIS_fnc_sortBy;
    private _levels = [];
    { if (_levels isEqualTo [] || {(_x select 2) - ((_levels select (count _levels - 1)) select 2) > 4}) then { _levels pushBack _x; }; } forEach _sorted;

    private _ground = _b modelToWorld [0, -50, 0]; _ground set [2, 0];
    // the exits Arma found in the Paths LOD (in1, in2, ...); [0,0,0] ends the list
    private _exits = [];
    for "_i" from 0 to 19 do {
        private _e = _b buildingExit _i;
        if (_e isEqualTo [0, 0, 0]) exitWith {};
        _exits pushBack _e;
    };
    private _runs = [];
    private _spawn = {
        params ["_label", "_from", "_to"];
        private _g = createGroup [west, true];
        private _u = _g createUnit ["B_Soldier_F", _from, [], 0, "CAN_COLLIDE"];
        if (isNull _u) exitWith { _runs pushBack [objNull, _label + " (FAILED TO SPAWN)", _to, -1, +_from]; };
        _u setPosATL _from;
        _u setBehaviour "AWARE"; _u setUnitPos "UP"; _u allowFleeing 0;
        _u doMove _to;
        _runs pushBack [_u, _label, _to, -1, +_from];
    };
    { [format ["ground -> +%1", round (_x select 2)], _ground vectorAdd [4 * _forEachIndex, 0, 0], _x] call _spawn; } forEach _levels;
    { [format ["exit %1 (%2, %3) -> +%4", _forEachIndex + 1, round ((_x select 0) - ((getPosATL _b) select 0)), round ((_x select 1) - ((getPosATL _b) select 1)), round ((_levels select 0) select 2)], _x, _levels select 0] call _spawn; } forEach _exits;
    if (count _levels > 1) then {
        [format ["deck +%1 -> +%2", round ((_levels select 0) select 2), round ((_levels select 1) select 2)], _levels select 0, _levels select 1] call _spawn;
    };

    private _t0 = time;
    waitUntil {
        sleep 5;
        {
            _x params ["_u", "_l", "_to", "_done"];
            if (isNull _u) then { continue; };
            if (_done < 0 && {(getPosATL _u) distance _to < 2.5}) then { _x set [3, round (time - _t0)]; };
            if (_done < 0 && {unitReady _u}) then { _u doMove _to; };
        } forEach _runs;
        hintSilent format ["AI test v4 on %1: %2 s, %3 of %4 arrived", typeOf _b, round (time - _t0),
            count (_runs select { (_x select 3) >= 0 }), count _runs];
        (time - _t0 > 240) || {(_runs findIf { (_x select 3) < 0 }) < 0}
    };

    private _lines = [format ["AI test v4 on %1: %2 building positions, levels at %3 m, %4 exits found", typeOf _b, count _all, _levels apply { round (_x select 2) }, count _exits]];
    {
        _x params ["_u", "_l", "_to", "_done", "_from"];
        if (isNull _u) then { _lines pushBack format ["  %1", _l]; continue; };
        private _p = getPosATL _u;
        _lines pushBack (if (_done >= 0) then {
            format ["  %1: REACHED in %2 s", _l, _done]
        } else {
            format ["  %1: NOT reached. Ended at +%2 m, %3 m from target, moved %4 m from start, %5",
                _l, round (_p select 2), round (_p distance _to), round (_p distance2D _from),
                ["still trying", "gave up (no route?)"] select (unitReady _u)]
        });
        deleteVehicle _u;
    } forEach _runs;
    copyToClipboard (_lines joinString endl);
    hint (_lines joinString endl);
};
