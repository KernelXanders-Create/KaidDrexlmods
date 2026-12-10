/*
  test_blk48_ai_v7.sqf  (hand-written)   Ground AI and BLK48 deck spots, part 2.
  v6 result (10 Dec, block H): sent by doMove from 50 m out, only the deck spot at [6,18] was
  reached; the other 14 deck spots were not, near or far from the centre, so it is not distance.
  [6,18] and [18,6] are both one step from the top of the core stairs in the path network,
  and only [6,18] worked.
  This runs, all at once:
  - WAYPOINT: one soldier from 50 m outside to EVERY lowest-deck spot, ordered with a group
    waypoint attached to the block and given the building position number, so the game is
    told exactly which building and which spot (no guessing from a map position).
  - CORE UP: soldiers at the foot of the core stairs sent by doMove to [18,6] (the other spot
    next to the stair top) and [6,6] (one step past [6,18]), to see whether the deck routes work
    once a soldier is already inside the building.
  Run it WHILE PLAYING (Play Scenario > Esc > Debug Console > LOCAL EXEC) within 300 m of a BLK48
  block (the nearest one is used). Up to 4 minutes; soldiers are deleted at the end. The result
  is on the clipboard: paste it back.
*/
[] spawn {
    private _b = ((nearestObjects [player, ["House_F"], 300]) select { isArray (configOf _x >> "kernel_parts") }) param [0, objNull];
    if (isNull _b) exitWith { hint "AI test v7: no BLK48 block within 300 m of you"; };
    private _all = _b buildingPos -1;
    if (_all isEqualTo []) exitWith { hint format ["AI test v7: %1 has no building positions", typeOf _b]; };
    private _zmin = selectMin (_all apply { _x select 2 });
    private _mc = { private _m = _b worldToModel _this; [round (_m select 0), round (_m select 1)] };
    private _coreFoot = _b modelToWorld [13.8, 13.8, 0]; _coreFoot set [2, 0];
    private _spotAt = { params ["_mx", "_my"]; private _w = _b modelToWorld [_mx, _my, 0];
        ([_all select { (_x select 2) < _zmin + 2 }, [], { _x distance2D _w }, "ASCEND"] call BIS_fnc_sortBy) select 0 };

    private _runs = [];
    private _mk = {
        params ["_from"];
        private _g = createGroup [west, true];
        private _u = _g createUnit ["B_Soldier_F", _from, [], 0, "CAN_COLLIDE"];
        if (!isNull _u) then { _u setPosATL _from; _u setBehaviour "AWARE"; _u setUnitPos "UP"; _u allowFleeing 0; };
        _u
    };
    private _n = 0;
    {
        if ((_x select 2) < _zmin + 2) then {
            private _from = _b modelToWorld [-28 + 4 * _n, 74, 0]; _from set [2, 0]; _n = _n + 1;
            private _u = [_from] call _mk;
            private _l = format ["WAYPOINT to deck spot %1 (building position %2)", _x call _mc, _forEachIndex];
            if (isNull _u) then { _runs pushBack [objNull, _l + " (FAILED TO SPAWN)", _x, -1, false]; } else {
                private _g = group _u;
                private _wp = _g addWaypoint [_x, 0];
                _wp setWaypointType "MOVE";
                _wp waypointAttachObject _b;
                _wp setWaypointHousePosition _forEachIndex;
                _wp setWaypointCompletionRadius 1;
                _g setCurrentWaypoint _wp;
                _runs pushBack [_u, _l, _x, -1, false];
            };
        };
    } forEach _all;
    {
        private _to = _x call _spotAt;
        private _u = [_coreFoot] call _mk;
        private _l = "CORE UP: foot of core stairs to deck spot " + str (_to call _mc) + " by doMove";
        if (isNull _u) then { _runs pushBack [objNull, _l + " (FAILED TO SPAWN)", _to, -1, true]; } else {
            _u doMove _to; _runs pushBack [_u, _l, _to, -1, true]; };
    } forEach [[18, 6], [6, 6]];

    private _t0 = time;
    waitUntil {
        sleep 5;
        {
            _x params ["_u", "_l", "_to", "_done", "_isMove"];
            if (isNull _u) then { continue; };
            if (_done < 0 && {(getPosATL _u) distance _to < 2.5}) then { _x set [3, round (time - _t0)]; };
            if (_done < 0 && _isMove && {unitReady _u}) then { _u doMove _to; };
        } forEach _runs;
        hintSilent format ["AI test v7 on %1: %2 s, %3 of %4 arrived", typeOf _b, round (time - _t0),
            count (_runs select { (_x select 3) >= 0 }), count _runs];
        (time - _t0 > 240) || {(_runs findIf { (_x select 3) < 0 && !isNull (_x select 0) }) < 0}
    };
    private _lines = [format ["AI test v7 on %1 at heading %2: %3 building positions, lowest deck +%4 m",
        typeOf _b, round getDir _b, count _all, round _zmin]];
    {
        _x params ["_u", "_l", "_to", "_done"];
        if (isNull _u) then { _lines pushBack format ["  %1", _l]; continue; };
        private _p = getPosATL _u;
        _lines pushBack (if (_done >= 0) then { format ["  %1: REACHED in %2 s", _l, _done] } else {
            format ["  %1: NOT reached, ended at +%2 m, %3 m away", _l, round (_p select 2), round (_p distance _to)] });
        private _g = group _u; deleteVehicle _u; deleteGroup _g;
    } forEach _runs;
    copyToClipboard (_lines joinString endl);
    hint (_lines joinString endl);
};
