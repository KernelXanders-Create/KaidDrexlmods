/*
  test_ai_control_large_v1.sqf  (hand-written)   Do ground AI enter LARGE vanilla buildings?
  13 Dec, AI test v9 on block H: lifting the entrance points did not help. Soldiers on every
  entrance, and from 60 m out, still walk to the ground under the deck spot and wait; soldiers
  that start at the foot of the core stairs reach every deck spot. The vanilla Cargo Tower
  (about 8 m across) works. This checks whether the difference is building SIZE.
  It spawns these vanilla buildings in a row ahead of you, 150 m apart (any class the game does
  not have is skipped): Altis barracks, military offices, hospital, and two Tanoa high-rises
  (need the Apex terrain data, which every Arma 3 install has). For each, soldiers start 40 m
  out and are sent by doMove to up to 4 upper-floor building positions, spread from near to far
  from the building centre. Each line gives the building size and the target height and
  distance from the centre.
  Run it WHILE PLAYING on open flat ground (VR is ideal) with about 800 m clear in front of you:
  Play Scenario > Esc > Debug Console > LOCAL EXEC. Up to 5 minutes; everything is deleted at the
  end. The result is on the clipboard: paste it back.
*/
[] spawn {
    private _classes = ["Land_i_Barracks_V1_F", "Land_MilOffices_V1_F", "Land_Hospital_main_F",
        "Land_MultistoryBuilding_01_F", "Land_MultistoryBuilding_03_F"];
    private _dir = getDir player;
    private _houses = []; private _runs = []; private _lines = [];
    private _k = 0;
    {
        if (!isClass (configFile >> "CfgVehicles" >> _x)) then { _lines pushBack format ["  %1: not in this game, skipped", _x]; continue; };
        _k = _k + 1;
        private _p = player getPos [150 * _k, _dir]; _p set [2, 0];
        private _h = createVehicle [_x, _p, [], 0, "CAN_COLLIDE"];
        _h setDir _dir; _h setPosATL _p;
        _houses pushBack _h;
        sleep 1;
        private _bb = boundingBoxReal _h;
        private _size = [round (((_bb select 1) select 0) - ((_bb select 0) select 0)), round (((_bb select 1) select 1) - ((_bb select 0) select 1))];
        private _all = (_h buildingPos -1) select { ((_h worldToModel _x) select 2) - ((_bb select 0) select 2) > 3 };
        if (_all isEqualTo []) then { _lines pushBack format ["  %1 (%2 m): no upper-floor building positions", _x, _size]; continue; };
        private _byDist = [_all, [], { (_h worldToModel _x) distance2D [0, 0, 0] }, "ASCEND"] call BIS_fnc_sortBy;
        private _n = count _byDist;
        private _pick = [];
        { private _q = _byDist select (floor (_x * (_n - 1))); _pick pushBackUnique _q; } forEach [0, 0.34, 0.67, 1];
        {
            private _from = _h modelToWorld [-6 + 4 * _forEachIndex, ((_bb select 0) select 1) - 40, 0]; _from set [2, 0];
            private _g = createGroup [west, true];
            private _u = _g createUnit ["B_Soldier_F", _from, [], 0, "CAN_COLLIDE"];
            _u setPosATL _from; _u setBehaviour "AWARE"; _u setUnitPos "UP"; _u allowFleeing 0;
            _u doMove _x;
            private _m = _h worldToModel _x;
            _runs pushBack [_u, format ["%1 (%2 m) to spot +%3 m up, %4 m from centre", typeOf _h, _size,
                round ((_x select 2)), round (_m distance2D [0, 0, 0])], _x, -1];
        } forEach _pick;
    } forEach _classes;

    private _t0 = time;
    waitUntil {
        sleep 5;
        {
            _x params ["_u", "_l", "_to", "_done"];
            if (_done < 0 && {(getPosATL _u) distance _to < 2.5}) then { _x set [3, round (time - _t0)]; };
            if (_done < 0 && {unitReady _u}) then { _u doMove _to; };
        } forEach _runs;
        hintSilent format ["Large building AI test: %1 s, %2 of %3 arrived", round (time - _t0),
            count (_runs select { (_x select 3) >= 0 }), count _runs];
        (time - _t0 > 300) || {(_runs findIf { (_x select 3) < 0 }) < 0}
    };
    private _out = ["Large vanilla building AI test (ground soldiers 40 m out, doMove to upper floors)"];
    {
        _x params ["_u", "_l", "_to", "_done"];
        private _p = getPosATL _u;
        _out pushBack (if (_done >= 0) then { format ["  %1: REACHED in %2 s", _l, _done] } else {
            format ["  %1: NOT reached, ended at +%2 m, %3 m away", _l, round (_p select 2), round (_p distance _to)] });
        private _g = group _u; deleteVehicle _u; deleteGroup _g;
    } forEach _runs;
    _out append _lines;
    { deleteVehicle _x; } forEach _houses;
    copyToClipboard (_out joinString endl);
    hint (_out joinString endl);
};
