/*
  place_blk48_parts_v1.sqf  (hand-written)
  Adds the split-off main ramp and bridge stubs to every BLK48 block in the Eden scenario.
  Since 10 Dec each BLK48 block is the 48 m block plus separate ramp and stub objects (Arma loses
  collision more than ~34 m from an object's centre, and they reached 41-42 m). Place blocks from
  the Objects list (Kernel Streets) as usual, then paste this into the Debug Console (Ctrl+D) and
  LOCAL EXEC. Each block's parts are placed at the offsets in its config (kernel_parts[]), turned
  with the block. A part already standing in its spot (within 1 m) is left alone, so it's safe
  to run again after moving or adding blocks; delete a block's parts first if you moved it.
  Ctrl+Z removes everything one run added.
*/
if (!is3DEN) exitWith { hint "Run this in the Eden editor"; };
private _added = 0; private _blocks = 0;
collect3DENHistory {
    {
        private _cfg = configOf _x;
        if (isArray (_cfg >> "kernel_parts")) then {
            _blocks = _blocks + 1;
            private _b = _x;
            private _rz = ((_b get3DENAttribute "rotation") select 0) select 2;
            {
                _x params ["_pc", "_ox", "_oy", "_oz"];
                private _asl = AGLToASL (_b modelToWorld [_ox, _oy, _oz]);
                private _have = (nearestObjects [ASLToAGL _asl, [_pc], 1]) isNotEqualTo [];
                if (!_have) then {
                    private _p = create3DENEntity ["Object", _pc, ASLToATL _asl];
                    if (!isNull _p) then {
                        _p set3DENAttribute ["rotation", [0, 0, _rz]];
                        _p set3DENAttribute ["position", ASLToATL _asl];
                        _added = _added + 1;
                    };
                };
            } forEach getArray (_cfg >> "kernel_parts");
        };
    } forEach (all3DENEntities select 0);
};
hint format ["BLK48 parts: %1 added for %2 blocks", _added, _blocks];
