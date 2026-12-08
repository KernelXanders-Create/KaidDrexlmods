/*
  place_cis_checkpoints_v7.sqf  (hand-written; replaces place_cis_checkpoints_v6.sqf)
  The game places the 3AS "CIS Checkpoint (Small)" itself (create3DENComposition), but turns it
  away from how its config lists it (90 degrees in Kernel's test), so v6's towers landed at the
  ends of the road gap. v7 measures that turn from a placed wall piece, works out each piece's
  position in the composition's own frame, and sets the whole checkpoint to its heading.
  Each compound gets a CIS wall tower in the middle of its far wall (the long wall away from
  the road), facing in, in place of the two short wall pieces there.
  Run in Eden (Debug Console, LOCAL EXEC, or execVM "place_cis_checkpoints_v7.sqf").
  Undo v6's checkpoints first (Ctrl+Z). Ctrl+Z undoes this one too.
  _cps: name, x, y, heading. At heading 90 the road through the checkpoint runs north-south.
  Positions are placeholders until the approach roads are drawn.
*/
if (!is3DEN) exitWith { hint "Run this in the Eden editor"; };
private _cps = [
    ["CP South", 2560, 710, 90],
    ["CP West", 710, 2560, 0]
];
private _lane = [-1.0, 6.7];   // the road lane's centre, in the composition's own frame
// far-wall towers, composition frame: [x, y, heading] (heading faces into the compound)
private _towers = [[-0.97, -24.94, 0], [-0.97, 38.34, 180]];
private _towerClass = "land_3AS_CIS_Wall_Tower_v2";
// the short wall pieces the towers replace (composition frame)
private _replace = [[-3.38, -24.94], [1.44, -24.94], [-3.37, 38.34], [1.45, 38.34]];
private _cfg = configFile >> "CfgGroups" >> "Empty" >> "3AS_CIS_Comps" >> "3AS_CIS_Checpoint" >> "3AS_CIS_Checkpoint_1";
if (!isClass _cfg) exitWith { hint "3AS_CIS_Checkpoint_1 not found: is 3AS loaded?"; };

// turn a 2D offset clockwise by an Arma heading
private _turn = { params ["_v", "_a"]; [(_v#0) * cos _a + (_v#1) * sin _a, -(_v#0) * sin _a + (_v#1) * cos _a] };

private _cfgPos = ("isClass _x" configClasses _cfg) apply { getArray (_x >> "position") };
private _n = count _cfgPos;
private _cfgMid = [0, 0];
{ _cfgMid = [(_cfgMid#0) + (_x#0) / _n, (_cfgMid#1) + (_x#1) / _n]; } forEach _cfgPos;

private _report = [];
collect3DENHistory {
    {
        _x params ["_name", "_cx", "_cy", "_d"];
        private _ents = (create3DENComposition [_cfg, [_cx, _cy, 0]]) select { !isNull _x };
        // the game's turn: medium walls are listed at 0 or 180, and the checkpoint is the
        // same turned 180, so the turn only matters modulo 180
        private _med = _ents select { toLower typeOf _x == "land_3as_cis_wall_med_v2" };
        if (_med isEqualTo []) exitWith { _report pushBack format ["%1: no medium wall found, nothing turned", _name]; };
        private _r = ((((_med#0) get3DENAttribute "rotation") select 0) select 2) % 180;
        if (_r < 0) then { _r = _r + 180; };
        // where the composition's own origin landed
        private _mid = [0, 0];
        {
            private _p = (_x get3DENAttribute "position") select 0;
            _mid = [(_mid#0) + (_p#0) / count _ents, (_mid#1) + (_p#1) / count _ents];
        } forEach _ents;
        private _m0 = [_cfgMid, _r] call _turn;
        private _origin = [(_mid#0) - (_m0#0), (_mid#1) - (_m0#1)];
        private _gone = [];
        {
            private _p = (_x get3DENAttribute "position") select 0;
            private _rot = (_x get3DENAttribute "rotation") select 0;
            // this piece's position in the composition's own frame
            private _c = [[(_p#0) - (_origin#0), (_p#1) - (_origin#1)], -_r] call _turn;
            if (toLower typeOf _x == "land_3as_cis_wall_short_v2" && {_replace findIf { (_c distance2D _x) < 0.75 } >= 0}) then {
                _gone pushBack _x;
            } else {
                private _w = [[(_c#0) - (_lane#0), (_c#1) - (_lane#1)], _d] call _turn;
                _x set3DENAttribute ["position", [_cx + (_w#0), _cy + (_w#1), _p#2]];
                _x set3DENAttribute ["rotation", [_rot#0, _rot#1, (_rot#2) - _r + _d]];
            };
        } forEach _ents;
        delete3DENEntities _gone;
        private _towerSize = "";
        {
            _x params ["_tx", "_ty", "_td"];
            private _w = [[_tx - (_lane#0), _ty - (_lane#1)], _d] call _turn;
            private _t = create3DENEntity ["Object", _towerClass, [_cx + (_w#0), _cy + (_w#1), 0]];
            if (!isNull _t) then {
                _t set3DENAttribute ["rotation", [0, 0, _td + _d]];
                (boundingBoxReal _t) params ["_b0", "_b1"];
                _towerSize = format ["tower %1 x %2 x %3 m", round (((_b1#0) - (_b0#0)) * 10) / 10, round (((_b1#1) - (_b0#1)) * 10) / 10, round (((_b1#2) - (_b0#2)) * 10) / 10];
            } else { _towerSize = "TOWER FAILED: " + _towerClass; };
        } forEach _towers;
        private _mk = create3DENEntity ["Marker", "mil_flag", [_cx, _cy, 0]];
        _mk set3DENAttribute ["text", _name];
        _report pushBack format ["%1: game turn %2, %3 objects, %4 short walls replaced, %5", _name, round _r, count _ents - count _gone, count _gone, _towerSize];
    } forEach _cps;
};
hint (_report joinString "\n");
