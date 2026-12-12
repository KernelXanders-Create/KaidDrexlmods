/*
  test_blk48_ai_v9.sqf  (hand-written)   Ground AI entry after lifting the entrance points.
  v8 result (12 Dec, block H): soldiers on all 6 entrances, even 47 m out, and one from 60 m
  north all failed: entrance position is not the cause. The BI wiki says entrance points must be
  ABOVE the terrain surface or the game does not see them; ours sat at exactly ground level.
  Needs the v7 export (export_all_blk48_v7.bat): every ground-level path point lifted to +0.3 m.
  This puts one soldier on every entrance the game reports and sends each by doMove to the deck
  spot nearest [-6,-6], plus one from 60 m north of the block.
  Run it WHILE PLAYING (Play Scenario > Esc > Debug Console > LOCAL EXEC) within 300 m of a BLK48 block
  (the nearest one is used). Up to 4 minutes; soldiers are deleted at the end. Result on the clipboard.
*/
[] spawn {
    private _b = ((nearestObjects [player, ["House_F"], 300]) select { isArray (configOf _x >> "kernel_parts") }) param [0, objNull];
    if (isNull _b) exitWith { hint "AI test v9: no BLK48 block within 300 m of you"; };
    private _all = _b buildingPos -1;
    private _zmin = selectMin (_all apply { _x select 2 });
    private _mc = { private _m = _b worldToModel _this; [round (_m select 0), round (_m select 1)] };
    private _w = _b modelToWorld [-6, -6, 0];
    private _to = ([_all select { (_x select 2) < _zmin + 2 }, [], { _x distance2D _w }, "ASCEND"] call BIS_fnc_sortBy) select 0;
    private _exits = [];
    private _i = 0;
    while { _i < 20 } do { private _e = _b buildingExit _i; if (_e isEqualTo [0,0,0]) exitWith {}; _exits pushBack _e; _i = _i + 1; };

    private _runs = [];
    private _go = {
        params ["_label", "_from"];
        private _g = createGroup [west, true];
        private _u = _g createUnit ["B_Soldier_F", _from, [], 0, "CAN_COLLIDE"];
        if (isNull _u) exitWith { _runs pushBack [objNull, _label + " (FAILED TO SPAWN)", -1]; };
        _u setPosATL [_from select 0, _from select 1, 0];
        _u setBehaviour "AWARE"; _u setUnitPos "UP"; _u allowFleeing 0;
        _u doMove _to;
        _runs pushBack [_u, _label, -1];
    };
    { [format ["entrance %1 at %2", _forEachIndex + 1, _x call _mc], _x] call _go; } forEach _exits;
    private _far = _b modelToWorld [0, 60, 0];
    ["from 60 m north of the block", _far] call _go;

    private _t0 = time;
    waitUntil {
        sleep 5;
        {
            _x params ["_u", "_l", "_done"];
            if (isNull _u) then { continue; };
            if (_done < 0 && {(getPosATL _u) distance _to < 2.5}) then { _x set [2, round (time - _t0)]; };
            if (_done < 0 && {unitReady _u}) then { _u doMove _to; };
        } forEach _runs;
        hintSilent format ["AI test v9 on %1: %2 s, %3 of %4 arrived", typeOf _b, round (time - _t0),
            count (_runs select { (_x select 2) >= 0 }), count _runs];
        (time - _t0 > 240) || {(_runs findIf { (_x select 2) < 0 && !isNull (_x select 0) }) < 0}
    };
    private _lines = [format ["AI test v9 on %1 at heading %2: %3 entrances found, target deck spot %4",
        typeOf _b, round getDir _b, count _exits, _to call _mc]];
    {
        _x params ["_u", "_l", "_done"];
        if (isNull _u) then { _lines pushBack format ["  %1", _l]; continue; };
        private _p = getPosATL _u;
        _lines pushBack (if (_done >= 0) then { format ["  %1: REACHED in %2 s", _l, _done] } else {
            format ["  %1: NOT reached, ended at +%2 m, at %3", _l, round (_p select 2), _p call _mc] });
        private _g = group _u; deleteVehicle _u; deleteGroup _g;
    } forEach _runs;
    copyToClipboard (_lines joinString endl);
    hint (_lines joinString endl);
};
