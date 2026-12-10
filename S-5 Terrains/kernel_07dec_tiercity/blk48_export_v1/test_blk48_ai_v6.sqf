/*
  test_blk48_ai_v6.sqf  (hand-written)   Why does ground AI not use the paths of a BLK48 block?
  What we know (10 Dec, block H):
  - AI walks anywhere on the ground under the block, into the core to the foot of the stairs
    (ground walk test), so the entrances can be reached.
  - A soldier standing on the +16 deck, sent to +32, climbs the core stairs (works every time).
  - Every soldier starting on the ground, even on an entrance, sent to a deck spot, walks to the
    point under it and waits. The same test works on a vanilla Cargo Tower.
  Suspect: from the ground the game must work out WHICH building a target spot belongs to, and
  only looks near the building centre; the Cargo Tower is small; our deck spots are 8-25 m out.
  This runs, all at once:
  - FAN: one soldier from 50 m outside to EVERY building position on the lowest deck, each
    labelled with its distance from the block centre. If only the near ones work, that is the cause.
  - CORE UP: a soldier at the foot of the core stairs (on the path network, on the ground) to the
    nearest lowest-deck spot.
  - DECK DOWN: a soldier on the deck to the foot of the core stairs, and one to open ground
    outside the block: does the building path work downwards?
  Run it WHILE PLAYING (Play Scenario > Esc > Debug Console > LOCAL EXEC) within 300 m of a BLK48
  block (the nearest one is used). Up to 4 minutes; soldiers are deleted at the end. The result
  is on the clipboard: paste it back.
*/
[] spawn {
    private _b = ((nearestObjects [player, ["House_F"], 300]) select { isArray (configOf _x >> "kernel_parts") }) param [0, objNull];
    if (isNull _b) exitWith { hint "AI test v6: no BLK48 block within 300 m of you"; };
    private _all = _b buildingPos -1;
    if (_all isEqualTo []) exitWith { hint format ["AI test v6: %1 has no building positions", typeOf _b]; };
    private _zmin = selectMin (_all apply { _x select 2 });
    private _low = _all select { (_x select 2) < _zmin + 2 };
    private _mc = { private _m = _b worldToModel _this; [round (_m select 0), round (_m select 1)] };
    private _dist = { round ((_b worldToModel _this) distance2D [0, 0, 0]) };
    // nearest lowest-deck spot to the core corner (13.8, 13.8)
    private _coreFoot = _b modelToWorld [13.8, 13.8, 0]; _coreFoot set [2, 0];
    private _near = ([_low, [], { _x distance2D _coreFoot }, "ASCEND"] call BIS_fnc_sortBy) select 0;
    private _outside = _b modelToWorld [0, 30, 0]; _outside set [2, 0];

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
    {
        private _from = _b modelToWorld [-28 + 4 * _forEachIndex, 74, 0]; _from set [2, 0];
        [format ["FAN to deck spot %1, %2 m from centre", _x call _mc, _x call _dist], _from, _x] call _spawn;
    } forEach _low;
    ["CORE UP: foot of core stairs to nearest deck spot " + str (_near call _mc), _coreFoot, _near] call _spawn;
    ["DECK DOWN: deck spot " + str (_near call _mc) + " to foot of core stairs", _near, _coreFoot] call _spawn;
    ["DECK DOWN: deck spot " + str (_near call _mc) + " to open ground outside", _near, _outside] call _spawn;

    private _t0 = time;
    waitUntil {
        sleep 5;
        {
            _x params ["_u", "_l", "_to", "_done"];
            if (isNull _u) then { continue; };
            if (_done < 0 && {(getPosATL _u) distance _to < 2.5}) then { _x set [3, round (time - _t0)]; };
            if (_done < 0 && {unitReady _u}) then { _u doMove _to; };
        } forEach _runs;
        hintSilent format ["AI test v6 on %1: %2 s, %3 of %4 arrived", typeOf _b, round (time - _t0),
            count (_runs select { (_x select 3) >= 0 }), count _runs];
        (time - _t0 > 240) || {(_runs findIf { (_x select 3) < 0 && !isNull (_x select 0) }) < 0}
    };
    private _lines = [format ["AI test v6 on %1 at heading %2: %3 building positions, %4 on the lowest deck (+%5 m)",
        typeOf _b, round getDir _b, count _all, count _low, round _zmin]];
    {
        _x params ["_u", "_l", "_to", "_done", "_from"];
        if (isNull _u) then { _lines pushBack format ["  %1", _l]; continue; };
        private _p = getPosATL _u;
        _lines pushBack (if (_done >= 0) then { format ["  %1: REACHED in %2 s", _l, _done] } else {
            format ["  %1: NOT reached, ended at +%2 m, %3 m away", _l, round (_p select 2), round (_p distance _to)] });
        deleteVehicle _u;
    } forEach _runs;
    copyToClipboard (_lines joinString endl);
    hint (_lines joinString endl);
};
