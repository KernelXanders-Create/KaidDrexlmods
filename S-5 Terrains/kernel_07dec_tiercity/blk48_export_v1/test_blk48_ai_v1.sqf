/*
  test_blk48_ai_v1.sqf  (hand-written)   Test T2: can AI climb a BLK48 block?
  Run it WHILE PLAYING (Play Scenario, then Esc > Debug Console > LOCAL EXEC), standing within
  300 m of a placed block. It picks the nearest BLK48 block, spawns one rifleman per tier 50 m
  south of the block, and orders each to a building position on its tier (+16, +32, +48, +64).
  It reports progress every 10 s and a result for each soldier after up to 4 minutes:
    REACHED (in N s)  - got there
    STUCK at +Z m     - didn't arrive; Z is the height it got to (0 = never left the ground)
  The soldiers are deleted at the end. Watch them from Zeus or the camera if you like.
*/
[] spawn {
    // match by class name, so it works with the first pack (H only, no base class) and the ten-block one
    private _b = ((nearestObjects [player, ["House_F"], 300]) select { (toLower typeOf _x) find "kernel_streets_blk48" == 0 }) param [0, objNull];
    if (isNull _b) exitWith { hint "AI test: no BLK48 block within 300 m of you"; };
    private _all = _b buildingPos -1;
    if (_all isEqualTo []) exitWith { hint format ["AI test: %1 has no building positions", typeOf _b]; };
    // one target per tier: the first building position at each deck height
    private _targets = [];
    {
        private _h = _x;
        private _t = _all select { abs (((_x select 2) - ((getPosATL _b) select 2)) - _h) < 3 };
        if (_t isNotEqualTo []) then { _targets pushBack [_h, _t select 0]; };
    } forEach [16, 32, 48, 64];
    private _grp = createGroup [west, true];
    private _start = _b modelToWorld [0, -50, 0];
    _start set [2, 0];
    private _runs = [];
    {
        _x params ["_h", "_p"];
        private _u = _grp createUnit ["B_Soldier_F", _start, [], 3, "NONE"];
        [_u] joinSilent grpNull;   // each soldier on his own, so nobody waits for a leader
        _u setBehaviour "AWARE"; _u setUnitPos "UP"; _u allowFleeing 0;
        _u doMove _p;
        _runs pushBack [_u, _h, _p, -1];
    } forEach _targets;
    private _t0 = time;
    waitUntil {
        sleep 10;
        {
            _x params ["_u", "_h", "_p", "_done"];
            if (_done < 0 && {(getPosATL _u) distance _p < 2.5}) then { _x set [3, round (time - _t0)]; };
            if (_done < 0 && {unitReady _u} && {(getPosATL _u) distance _p >= 2.5}) then { _u doMove _p; };
        } forEach _runs;
        hintSilent format ["AI test on %1: %2 s, %3 of %4 arrived", typeOf _b, round (time - _t0),
            count (_runs select { (_x select 3) >= 0 }), count _runs];
        (time - _t0 > 240) || {(_runs findIf { (_x select 3) < 0 }) < 0}
    };
    private _lines = [format ["AI test on %1 (%2 building positions):", typeOf _b, count _all]];
    {
        _x params ["_u", "_h", "_p", "_done"];
        _lines pushBack (if (_done >= 0) then {
            format ["  +%1: REACHED in %2 s", _h, _done]
        } else {
            format ["  +%1: STUCK at +%2 m, %3 m from target", _h, round ((getPosATL _u) select 2), round ((getPosATL _u) distance _p)]
        });
        deleteVehicle _u;
    } forEach _runs;
    copyToClipboard (_lines joinString endl);
    hint (_lines joinString endl);
};
