/*
  test_blk48_ramp_probe_v1.sqf  (hand-written)   Why do players fall through the lower ramp flight?
  On the binarized pack the lower flight of the main ramp (ground to the +8 m landing) doesn't hold
  players, walking up or down, while the upper flight and the landing do. The two flights are the
  same shape in the model, so this asks Arma what it actually has at each spot:
  - RAY test: a short vertical line through the ramp's surface at each sample point, against the
    block's collision (GEOM), view (VIEW) and fire (FIRE) shapes. "none" = Arma has nothing there.
  - DROP test: a soldier is put 0.5 m above the surface and left to land for 3 s. Where he ends up
    shows whether the walkable surface (Roadway) is there: on it, or down on the ground.
  Samples: lower flight x 3/9/15/21, upper flight x 3/12/21 (both along the ramp's centre line),
  and the middle landing, all in the block's own coordinates.
  Run it WHILE PLAYING (Play Scenario > Esc > Debug Console > LOCAL EXEC), near a block with the
  main ramp (A, B, E, G, H or J). About 30 s. Result is on the clipboard: paste it back.
*/
[] spawn {
    private _b = ((nearestObjects [player, ["House_F"], 300]) select { (toLower typeOf _x) find "kernel_streets_blk48" == 0 }) param [0, objNull];
    if (isNull _b) exitWith { hint "Ramp probe: no BLK48 block within 300 m of you"; };

    // [label, x, y, expected top of the walkable surface]
    private _pts = [];
    { _pts pushBack [format ["lower x%1", _x], _x, -33, 0.15 + (24 - _x) * 7.85 / 24]; } forEach [21, 15, 9, 3];
    _pts pushBack ["landing", -3, -30, 8];
    { _pts pushBack [format ["upper x%1", _x], _x, -27, 8 + _x / 3]; } forEach [3, 12, 21];

    private _hit = {
        params ["_x0", "_y0", "_top", "_lod"];
        private _a = AGLToASL (_b modelToWorld [_x0, _y0, _top + 3]);
        private _e = AGLToASL (_b modelToWorld [_x0, _y0, _top - 3]);
        private _h = (lineIntersectsSurfaces [_a, _e, player, objNull, true, 10, _lod, "NONE"]) select { (_x select 2) isEqualTo _b || {(_x select 3) isEqualTo _b} };
        if (_h isEqualTo []) then { "none" } else { ((_b worldToModel ASLToAGL ((_h select 0) select 0)) select 2) toFixed 2 }
    };

    private _lines = [format ["Ramp probe on %1  model %2", typeOf _b, (getModelInfo _b) select 1],
        format ["  LODs: %1", (allLODs _b) apply { format ["%1(%2)", _x select 1, _x select 3] }],
        "  point      expect  GEOM   VIEW   FIRE   soldier landed at"];
    {
        _x params ["_lab", "_x0", "_y0", "_top"];
        hint format ["Ramp probe: %1 (%2 of %3)", _lab, _forEachIndex + 1, count _pts];
        private _g = [_x0, _y0, _top, "GEOM"] call _hit;
        private _v = [_x0, _y0, _top, "VIEW"] call _hit;
        private _f = [_x0, _y0, _top, "FIRE"] call _hit;
        private _ag = createAgent ["B_Soldier_F", _b modelToWorld [_x0 + 60, _y0, 0], [], 0, "CAN_COLLIDE"];
        _ag disableAI "ALL";
        _ag setPosASL (AGLToASL (_b modelToWorld [_x0, _y0, _top + 0.5]));
        _ag setVelocity [0, 0, 0];
        sleep 3;
        private _z = (_b worldToModel ASLToAGL getPosASL _ag) select 2;
        deleteVehicle _ag;
        _lines pushBack format ["  %1  %2  %3  %4  %5  %6%7", _lab, _top toFixed 2, _g, _v, _f, _z toFixed 2,
            ["", "   << fell"] select (_z < _top - 1)];
    } forEach _pts;

    private _out = _lines joinString endl;
    copyToClipboard _out;
    hint (_out + endl + endl + "(copied to clipboard)");
};
