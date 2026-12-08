/*
  place_cis_checkpoints_v5.sqf  (hand-written; replaces place_cis_checkpoints_v4.sqf)
  v4 rebuilt the 3AS "CIS Checkpoint (Small)" piece by piece from its config, and in game
  the pieces came out broken and misaligned. v5 lets the game place the composition itself
  (create3DENComposition, the same as dragging it in from the asset browser), then turns the
  whole thing to its heading around the road lane. If this one still looks broken, the 3AS
  composition itself is built that way.
  Run in Eden (Debug Console, LOCAL EXEC, or execVM "place_cis_checkpoints_v5.sqf").
  Undo v4's checkpoints first (Ctrl+Z). Ctrl+Z undoes this one too.
  _cps: name, x, y, heading. Positions are placeholders until the approach roads are drawn.
*/
if (!is3DEN) exitWith { hint "Run this in the Eden editor"; };
private _cps = [
    ["CP South", 2560, 710, 90],
    ["CP West", 710, 2560, 0]
];
private _lane = [-1.0, 6.7];   // the road lane's centre, in the composition's own frame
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
        {
            private _p = (_x get3DENAttribute "position") select 0;
            private _r = (_x get3DENAttribute "rotation") select 0;
            // offset from the lane centre, turned clockwise by _d (Arma heading)
            private _ox = (_p#0) - _ax - (_lane#0);
            private _oy = (_p#1) - _ay - (_lane#1);
            _x set3DENAttribute ["position", [_cx + _ox * cos _d + _oy * sin _d, _cy - _ox * sin _d + _oy * cos _d, _p#2]];
            _x set3DENAttribute ["rotation", [_r#0, _r#1, (_r#2) + _d]];
        } forEach _ents;
        private _m = create3DENEntity ["Marker", "mil_flag", [_cx, _cy, 0]];
        _m set3DENAttribute ["text", _name];
        _report pushBack format ["%1: %2 of %3 objects", _name, count _ents, _n];
    } forEach _cps;
};
hint (_report joinString "\n");
