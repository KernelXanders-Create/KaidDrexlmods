/*
  test_blk48_h_v1.sqf  (hand-written)
  Places the BLK48 H block on the VR map in Eden and reports what Arma made of it.
  Needs the kernel_streets mod loaded. Paste into the Debug Console (Ctrl+D), LOCAL EXEC,
  with a VR scenario loaded. Ctrl+Z removes it.
  The hint reports:
    - size: should be about 48 x 48 x 56 m (the core is the tallest part)
    - building positions: 17 if Arma read the Paths LOD (one per deck cell); 0 means the
      paths didn't come through (the AI test T2 can't run yet; tell Claude)
*/
if (!is3DEN) exitWith { hint "Run this in the Eden editor"; };
private _pos = [2600, 2300];   // clear of the street strip, checkpoints and rise block
private _cls = "Kernel_Streets_BLK48_H";
if (!isClass (configFile >> "CfgVehicles" >> _cls)) exitWith { hint "Kernel_Streets_BLK48_H not found: is the kernel_streets mod loaded?"; };
private _b = objNull;
collect3DENHistory {
    _b = create3DENEntity ["Object", _cls, [_pos select 0, _pos select 1, 0]];
    private _mk = create3DENEntity ["Marker", "mil_flag", [_pos select 0, (_pos select 1) - 34, 0]];
    _mk set3DENAttribute ["text", "BLK48 H test"];
};
if (isNull _b) exitWith { hint "The block didn't place: check the RPT for a model error"; };
(boundingBoxReal _b) params ["_lo", "_hi"];
private _bp = _b buildingPos -1;
move3DENCamera [[_pos select 0, (_pos select 1) - 90, 0], true];
private _msg = format ["BLK48 H placed. Size %1 x %2 x %3 m. Building positions: %4 (expect 17).",
    round ((_hi select 0) - (_lo select 0)), round ((_hi select 1) - (_lo select 1)), round ((_hi select 2) - (_lo select 2)), count _bp];
copyToClipboard _msg;
hint _msg;
