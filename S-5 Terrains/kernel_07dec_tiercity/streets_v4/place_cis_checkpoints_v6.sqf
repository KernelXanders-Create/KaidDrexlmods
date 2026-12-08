/*
  place_cis_checkpoints_v6.sqf  (hand-written; replaces place_cis_checkpoints_v5.sqf)
  v5 (the game places the 3AS "CIS Checkpoint (Small)" itself, then it is turned to its road)
  plus a CIS wall tower in the middle of each compound's far wall, facing into the compound,
  as the 3AS FOB compositions use it. The tower takes the place of the two short wall pieces
  there. The hint reports the tower's measured size, so it can be fine-tuned.
  Run in Eden (Debug Console, LOCAL EXEC, or execVM "place_cis_checkpoints_v6.sqf").
  Undo v5's checkpoints first (Ctrl+Z). Ctrl+Z undoes this one too.
  _cps: name, x, y, heading. Positions are placeholders until the approach roads are drawn.
*/
if (!is3DEN) exitWith { hint "Run this in the Eden editor"; };
private _cps = [
    ["CP South", 2560, 710, 90],
    ["CP West", 710, 2560, 0]
];
private _lane = [-1.0, 6.7];   // the road lane's centre, in the composition's own frame
// far-wall towers, in the composition's own frame: [x, y, heading] (heading faces into the compound)
private _towers = [[-0.97, -24.94, 0], [-0.97, 38.34, 180]];
private _towerClass = "land_3AS_CIS_Wall_Tower_v2";
// the short wall pieces the towers replace (composition frame, x, y)
private _replace = [[-3.38, -24.94], [1.44, -24.94], [-3.37, 38.34], [1.45, 38.34]];
private _cfg = configFile >> "CfgGroups" >> "Empty" >> "3AS_CIS_Comps" >> "3AS_CIS_Checpoint" >> "3AS_CIS_Checkpoint_1";
if (!isClass _cfg) exitWith { hint "3AS_CIS_Checkpoint_1 not found: is 3AS loaded?"; };

// centroid of the composition as its config lists it
private _cfgPos = ("isClass _x" configClasses _cfg) apply { getArray (_x >> "position") };
private _n = count _cfgPos;
private _cfgMid = [0, 0];
{ _cfgMid = [(_cfgMid#0) + (_x#0) / _n, (_cfgMid#1) + (_x#1) / _n]; } forEach _cfgPos;

private _report = [];
collect3DENHistory {
    {
        _x params ["_name", "_cx", "_cy", "_d"];
        private _ents = create3DENComposition [_cfg, [_cx, _cy, 0]];
        _ents = _ents select { !isNull _x };
        // Where the game put the composition's own origin: compare centroids
        private _mid = [0, 0];
        {
            private _p = (_x get3DENAttribute "position") select 0;
            _mid = [(_mid#0) + (_p#0) / count _ents, (_mid#1) + (_p#1) / count _ents];
        } forEach _ents;
        private _ax = (_mid#0) - (_cfgMid#0);
        private _ay = (_mid#1) - (_cfgMid#1);
        // remove the short walls the towers replace
        private _gone = _ents select {
            private _p = (_x get3DENAttribute "position") select 0;
            private _q = [(_p#0) - _ax, (_p#1) - _ay];
            (toLower typeOf _x == "land_3as_cis_wall_short_v2")
            && {_replace findIf { (_q distance2D _x) < 0.5 } >= 0}
        };
        delete3DENEntities _gone;
        _ents = _ents - _gone;
        {
            private _p = (_x get3DENAttribute "position") select 0;
            private _r = (_x get3DENAttribute "rotation") select 0;
            // offset from the lane centre, turned clockwise by _d (Arma heading)
            private _ox = (_p#0) - _ax - (_lane#0);
            private _oy = (_p#1) - _ay - (_lane#1);
            _x set3DENAttribute ["position", [_cx + _ox * cos _d + _oy * sin _d, _cy - _ox * sin _d + _oy * cos _d, _p#2]];
            _x set3DENAttribute ["rotation", [_r#0, _r#1, (_r#2) + _d]];
        } forEach _ents;
        private _towerSize = "";
        {
            _x params ["_tx", "_ty", "_td"];
            private _ox = _tx - (_lane#0);
            private _oy = _ty - (_lane#1);
            private _t = create3DENEntity ["Object", _towerClass, [_cx + _ox * cos _d + _oy * sin _d, _cy - _ox * sin _d + _oy * cos _d, 0]];
            if (!isNull _t) then {
                _t set3DENAttribute ["rotation", [0, 0, _td + _d]];
                (boundingBoxReal _t) params ["_b0", "_b1"];
                _towerSize = format ["tower %1 x %2 x %3 m", round (((_b1#0) - (_b0#0)) * 10) / 10, round (((_b1#1) - (_b0#1)) * 10) / 10, round (((_b1#2) - (_b0#2)) * 10) / 10];
            } else { _towerSize = "TOWER FAILED: " + _towerClass; };
        } forEach _towers;
        private _m = create3DENEntity ["Marker", "mil_flag", [_cx, _cy, 0]];
        _m set3DENAttribute ["text", _name];
        _report pushBack format ["%1: %2 of %3 objects, %4 short walls replaced, %5", _name, count _ents, _n, count _gone, _towerSize];
    } forEach _cps;
};
hint (_report joinString "\n");
