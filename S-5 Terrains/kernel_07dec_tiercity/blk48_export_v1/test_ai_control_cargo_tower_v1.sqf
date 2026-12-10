/*
  test_ai_control_cargo_tower_v1.sqf  (hand-written; the AI test v5 runs on a vanilla building)
  Control for the BLK48 AI test. On H, AI test v5 found all 3 entrances and the deck soldier climbed
  the core stairs, but every soldier starting on the ground, even one standing exactly on an
  entrance, walked to the spot under his target and waited. The path network checks out (every
  entrance links to every building position). This runs the very same test, unchanged, on Arma's
  own military Cargo Tower (several floors, stairs, AI positions), spawned 80 m in front of you:
  - if these soldiers ALSO fail, the test's way of ordering them (doMove to a building position)
    is the problem, not our block;
  - if they get in and up, our block is missing something vanilla buildings have.
  Run it WHILE PLAYING (Play Scenario > Esc > Debug Console > LOCAL EXEC), standing on open ground
  with nothing 80 m in front of you. Up to 4 minutes; the tower and soldiers are deleted at the
  end. Result is on the clipboard: paste it back.
*/
[] spawn {
    // a vanilla multi-level building, 80 m in front of you
    private _at = player getPos [80, getDir player]; _at set [2, 0];
    private _b = createVehicle ["Land_Cargo_Tower_V1_F", _at, [], 0, "CAN_COLLIDE"];
    _b setDir (getDir player); _b setPosATL _at;
    sleep 3;
    if (isNull _b) exitWith { hint "AI control: the Cargo Tower didn't spawn"; };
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
        hintSilent format ["AI control test on %1: %2 s, %3 of %4 arrived", typeOf _b, round (time - _t0),
            count (_runs select { (_x select 3) >= 0 }), count _runs];
        (time - _t0 > 240) || {(_runs findIf { (_x select 3) < 0 }) < 0}
    };

    private _lines = [format ["AI control test on %1: %2 building positions, levels at %3 m, %4 exits found", typeOf _b, count _all, _levels apply { round (_x select 2) }, count _exits]];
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
    deleteVehicle _b;
    copyToClipboard (_lines joinString endl);
    hint (_lines joinString endl);
};
