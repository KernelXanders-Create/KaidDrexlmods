/*
  test_blk48_ground_walk_v1.sqf  (hand-written)   Can AI walk on the ground UNDER a BLK48 block?
  The AI control test showed the test method works on a vanilla Cargo Tower, whose entrances sit
  just outside its walls. Ours sit under the +16 deck (the core doors) or inside the ramp object
  (the ramp foot), and no soldier ever gets to use them. If the game treats the ground under a
  building as blocked, AI can never reach those entrances, and could not use the street under
  the decks either. This sends one rifleman per target, each from 50 m north of the block, to
  spots on the ground at different depths under it (positions in block coordinates):
    OUTSIDE  (0, 30)     open ground 6 m off the north edge (control: should always work)
    EDGE     (6, 21)     3 m under the north edge of the deck
    MIDDLE   (6, 6)      under the middle of the deck, between columns
    DOOR     (10, 13.8)  in front of the core west door (entrance in2 is at 11, 13.8)
    CORE     (13.8, 13.8) just inside that door, at the foot of the core stairs
  Run it WHILE PLAYING (Play Scenario > Esc > Debug Console > LOCAL EXEC) within 300 m of a
  BLK48 block (the nearest one is used; written for H, works on any). Up to 2 minutes; soldiers
  are deleted at the end. Result is on the clipboard: paste it back.
*/
[] spawn {
    private _b = ((nearestObjects [player, ["House_F"], 300]) select { isArray (configOf _x >> "kernel_parts") }) param [0, objNull];
    if (isNull _b) exitWith { hint "Ground walk test: no BLK48 block within 300 m of you"; };
    private _targets = [["OUTSIDE", [0, 30]], ["EDGE", [6, 21]], ["MIDDLE", [6, 6]], ["DOOR", [10, 13.8]], ["CORE", [13.8, 13.8]]];
    private _runs = [];
    {
        _x params ["_label", "_m"];
        private _to = _b modelToWorld [_m select 0, _m select 1, 0]; _to set [2, 0];
        private _from = _b modelToWorld [-8 + 4 * _forEachIndex, 74, 0]; _from set [2, 0];
        private _g = createGroup [west, true];
        private _u = _g createUnit ["B_Soldier_F", _from, [], 0, "CAN_COLLIDE"];
        _u setPosATL _from;
        _u setBehaviour "AWARE"; _u setUnitPos "UP"; _u allowFleeing 0;
        _u doMove _to;
        _runs pushBack [_u, _label, _to, -1, +_from];
    } forEach _targets;
    private _t0 = time;
    waitUntil {
        sleep 5;
        {
            _x params ["_u", "_l", "_to", "_done"];
            if (_done < 0 && {(getPosATL _u) distance2D _to < 2}) then { _x set [3, round (time - _t0)]; };
            if (_done < 0 && {unitReady _u}) then { _u doMove _to; };
        } forEach _runs;
        hintSilent format ["Ground walk test: %1 s, %2 of %3 arrived", round (time - _t0),
            count (_runs select { (_x select 3) >= 0 }), count _runs];
        (time - _t0 > 120) || {(_runs findIf { (_x select 3) < 0 }) < 0}
    };
    private _lines = [format ["Ground walk test on %1 at heading %2", typeOf _b, round getDir _b]];
    {
        _x params ["_u", "_l", "_to", "_done", "_from"];
        private _p = getPosATL _u;
        private _m = _b worldToModel ASLToAGL getPosASL _u;
        _lines pushBack (if (_done >= 0) then { format ["  %1: REACHED in %2 s", _l, _done] } else {
            format ["  %1: NOT reached. Ended %2 m away, at (%3, %4) in block coordinates, moved %5 m", _l,
                round (_p distance2D _to), round (_m select 0), round (_m select 1), round (_p distance2D _from)] });
        deleteVehicle _u;
    } forEach _runs;
    copyToClipboard (_lines joinString endl);
    hint (_lines joinString endl);
};
