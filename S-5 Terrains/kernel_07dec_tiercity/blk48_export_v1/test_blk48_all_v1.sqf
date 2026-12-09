/*
  test_blk48_all_v1.sqf  (hand-written)
  Places all ten BLK48 blocks in a row on the VR map in Eden and reports what Arma made of each.
  Needs the kernel_streets mod loaded (packed with all ten P3Ds). Paste into the Debug Console
  (Ctrl+D), LOCAL EXEC, with a VR scenario loaded. Ctrl+Z removes them all.
  Each block gets a marker with its letter. The hint (also copied to the clipboard) lists, per
  block, its height and its building positions against what the model should have; a block that
  says MISSING has no P3D in the pack, and 0 positions means its paths didn't come through.
  Blocks sit 90 m apart on centres, so their stubs and ramps don't touch.
*/
if (!is3DEN) exitWith { hint "Run this in the Eden editor"; };
private _origin = [2600, 2500];   // block A; the rest run east from here
private _blocks = [["Kernel_Streets_BLK48_A", 23], ["Kernel_Streets_BLK48_B", 37], ["Kernel_Streets_BLK48_C", 21], ["Kernel_Streets_BLK48_D", 16], ["Kernel_Streets_BLK48_E", 36], ["Kernel_Streets_BLK48_F", 12], ["Kernel_Streets_BLK48_G", 20], ["Kernel_Streets_BLK48_H", 17], ["Kernel_Streets_BLK48_I", 22], ["Kernel_Streets_BLK48_J", 24]];
private _lines = [];
collect3DENHistory {
    {
        _x params ["_cls", "_expect"];
        private _p = [(_origin select 0) + 90 * _forEachIndex, _origin select 1, 0];
        private _letter = _cls select [count _cls - 1];
        if (!isClass (configFile >> "CfgVehicles" >> _cls)) then {
            _lines pushBack format ["%1: no config (is the new kernel_streets pack loaded?)", _letter];
        } else {
            if (!fileExists getText (configFile >> "CfgVehicles" >> _cls >> "model")) then {
                _lines pushBack format ["%1: MISSING model %2", _letter, getText (configFile >> "CfgVehicles" >> _cls >> "model")];
            } else {
                private _b = create3DENEntity ["Object", _cls, _p];
                if (isNull _b) then {
                    _lines pushBack format ["%1: failed to place", _letter];
                } else {
                    private _bb = boundingBoxReal _b;
                    private _n = count (_b buildingPos -1);
                    _lines pushBack format ["%1: top %2 m, building positions %3 of %4%5", _letter,
                        round ((_bb select 1) select 2), _n, _expect, ["  << CHECK", ""] select (_n == _expect)];
                };
                private _mk = create3DENEntity ["Marker", "mil_flag", [_p select 0, (_p select 1) - 42, 0]];
                _mk set3DENAttribute ["text", "BLK48 " + _letter];
            };
        };
    } forEach _blocks;
};
move3DENCamera [[(_origin select 0) + 405, (_origin select 1) - 250, 0], true];
copyToClipboard (_lines joinString endl);
hint (_lines joinString endl);
