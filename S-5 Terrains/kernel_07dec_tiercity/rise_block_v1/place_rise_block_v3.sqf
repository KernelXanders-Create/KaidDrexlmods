/*
  place_rise_block_v3.sqf  (hand-written; replaces v2, whose decks had gaps)
  A full-rise street block for a look in Eden: one 48 x 48 m block that climbs through every
  tier, built from 3AS props, with its T0 streets round it.
    T0  +0   12 m streets on all four sides, street lights (v4 facing rule)
    T1  +16  deck over the whole block, 48 x 48 m
    T2  +32  deck 36 x 36 m
    T3  +48  deck 24 x 24 m
    T4  +64  top deck 12 x 12 m
  Decks are 3AS Sullust 4x12 catwalks laid edge to edge, railed on their open edges, held up by
  stacked 3AS pipe pillars standing on the deck (or street) below, with a small light on each
  corner. One pipe-ladder climb per tier, going round the block: T1 from the north street,
  T2 east, T3 south, T4 west.
  The script measures every prop when it runs and fits the decks, pillars and ladders to those
  sizes. Every height here is the height of the object's bottom above the ground, corrected after
  placing, the same as place_streets_v4.sqf.
  This is a look and a player walk-through, not the real block: AI won't use the ladders, and
  the real block is the one-object BLK48 model (greybox_v2), which still needs exporting.

  Run in Eden on the VR map: Debug Console (Ctrl+D), LOCAL EXEC, or execVM "place_rise_block_v3.sqf"
  from the scenario folder. It builds at _C, clear of the street strip and the checkpoints, and
  moves the camera there. Ctrl+Z undoes the whole block.
  It says "Rise block: starting" at once and counts up as it builds (it can take a minute).
  If you see nothing at all, the script never started: the file isn't in the scenario folder
  (check with: hint str fileExists "place_rise_block_v3.sqf"), or it failed to compile (start
  Arma with "Show script errors" ticked in the launcher's parameters to see why).
*/
if (!is3DEN) exitWith { hint "Run this in the Eden editor"; };
hint "Rise block: starting";
private _C = [2200, 2300];          // block centre
// [deck height, target width (x), target length (y)]
private _tiers = [[16, 48, 48], [32, 36, 36], [48, 24, 24], [64, 12, 12]];
private _deckClass = "3AS_Sullust_4x12_catwalk";
// catwalks are laid on their walkway plate (4 x 12 m, as the name says), not on their measured
// size (4.97 x 12.95 m, which includes trim): laying them at the measured size left ~1 m gaps
private _deckPitch = [4, 12];
private _railClass = "3AS_Sullust_Railing_4";
private _pillarClass = "3AS_Pipe_Pillar";
private _cornerLight = "land_3AS_light_s_small";
private _lampClass = "land_3AS_street_light";
private _ladder = ["land_3as_Pipe_Ladder_10", "land_3as_Pipe_Ladder_5", "land_3as_Pipe_Ladder_3"];
private _climbSide = ["N", "E", "S", "W"];   // where each tier's ladder arrives
private _pillarPitch = 12;          // pillars about every 12 m
private _pillarInset = 2;           // and this far in from the deck edge

private _ok = 0;
private _bad = [];
private _sizes = [];

// size [x, y, z] of a class, measured from a placed copy (removed straight away)
private _measure = {
    params ["_cls"];
    private _e = create3DENEntity ["Object", _cls, [_C#0, (_C#1) - 300, 0]];
    if (isNull _e) exitWith { _bad pushBackUnique _cls; [] };
    (boundingBoxReal _e) params ["_a", "_b"];
    delete3DENEntities [_e];
    private _s = [(_b#0) - (_a#0), (_b#1) - (_a#1), (_b#2) - (_a#2)];
    _sizes pushBack format ["%1 %2 x %3 x %4", _cls, (round ((_s#0) * 100)) / 100, (round ((_s#1) * 100)) / 100, (round ((_s#2) * 100)) / 100];
    _s
};

// place a class at block offset (x, y), heading, with its bottom at _bot m above the ground
private _put = {
    params ["_cls", "_ox", "_oy", "_dir", "_bot"];
    private _wx = (_C#0) + _ox;
    private _wy = (_C#1) + _oy;
    private _e = create3DENEntity ["Object", _cls, [_wx, _wy, 0]];
    if (isNull _e) exitWith { _bad pushBackUnique _cls; };
    _ok = _ok + 1;
    if (_ok % 25 == 0) then { hintSilent format ["Rise block: %1 objects placed so far", _ok]; };
    _e set3DENAttribute ["rotation", [0, 0, _dir]];
    _e set3DENAttribute ["position", [_wx, _wy, _bot]];
    private _b = ASLToATL (_e modelToWorldWorld [0, 0, ((boundingBoxReal _e) select 0) select 2]);
    private _err = _bot - (_b select 2);
    if (abs _err > 0.03) then { _e set3DENAttribute ["position", [_wx, _wy, _bot + _err]]; };
};

// evenly spaced points from a to b, about _pitch apart, ends included
private _spread = {
    params ["_a", "_b", "_pitch"];
    private _n = (ceil ((_b - _a) / _pitch)) max 1;
    private _r = [];
    for "_i" from 0 to _n do { _r pushBack (_a + (_b - _a) * _i / _n); };
    _r
};

collect3DENHistory {
    private _deck = [_deckClass] call _measure;
    private _rail = [_railClass] call _measure;
    private _pil = [_pillarClass] call _measure;
    private _lad = _ladder apply { [_x] call _measure };
    [_cornerLight] call _measure;
    [_lampClass] call _measure;
    if (_deck isEqualTo [] || {_pil isEqualTo []}) exitWith {};

    private _dw = _deckPitch#0; private _dl = _deckPitch#1; private _dh = _deck#2;
    private _below = 0;          // height of the surface under the current tier
    {
        _x params ["_H", "_tw", "_tl"];
        private _tier = _forEachIndex + 1;
        private _side = _climbSide select _forEachIndex;
        private _nx = (round (_tw / _dw)) max 1;
        private _ny = (round (_tl / _dl)) max 1;
        private _hw = _nx * _dw / 2;
        private _hl = _ny * _dl / 2;

        // deck: catwalks edge to edge, long side north-south, top at _H
        for "_i" from 0 to _nx - 1 do {
            for "_j" from 0 to _ny - 1 do {
                [_deckClass, -_hw + _dw * (_i + 0.5), -_hl + _dl * (_j + 0.5), 0, _H - _dh] call _put;
            };
        };

        // pillars: stacked pipe pillars from the surface below to the deck's underside
        private _span = (_H - _dh) - _below;
        private _ph = _pil#2;
        private _m = (ceil (_span / _ph)) max 1;
        private _step = if (_m > 1) then { (_span - _ph) / (_m - 1) } else { 0 };
        {
            private _px = _x;
            {
                private _py = _x;
                for "_k" from 0 to _m - 1 do { [_pillarClass, _px, _py, 0, _below + _k * _step] call _put; };
            } forEach ([-_hl + _pillarInset, _hl - _pillarInset, _pillarPitch] call _spread);
        } forEach ([-_hw + _pillarInset, _hw - _pillarInset, _pillarPitch] call _spread);

        // ladder: up the outside of this deck's edge, standing on the surface below,
        // its top 1 m above the deck so you can step off
        private _lp = switch (_side) do {
            case "N": { [0, _hl + 0.6, 180] };
            case "E": { [_hw + 0.6, 0, 270] };
            case "S": { [0, -_hl - 0.6, 0] };
            default   { [-_hw - 0.6, 0, 90] };
        };
        if !(_lad findIf { _x isEqualTo [] } >= 0) then {
            private _pieces = [0, 1];
            private _tot = ((_lad#0)#2) + ((_lad#1)#2);
            while { _tot < (_H - _below) + 1 } do { _pieces pushBack 2; _tot = _tot + ((_lad#2)#2); };
            private _z = _H + 1 - _tot;
            { [_ladder#_x, _lp#0, _lp#1, _lp#2, _z] call _put; _z = _z + ((_lad#_x)#2); } forEach _pieces;
        };

        // railings round the deck's edges, with a gap where the ladder arrives
        if (_rail isNotEqualTo []) then {
            private _rl = _rail#0;
            {
                _x params ["_edge", "_fixed", "_len", "_dir"];
                private _c = floor (_len / _rl);
                for "_i" from 0 to _c - 1 do {
                    private _t = -(_c * _rl) / 2 + _rl * (_i + 0.5);
                    if !(_edge == _side && {abs _t < 2.5}) then {
                        if (_edge in ["N", "S"]) then { [_railClass, _t, _fixed, 0, _H] call _put; }
                        else { [_railClass, _fixed, _t, 90, _H] call _put; };
                    };
                };
            } forEach [["N", _hl - 0.15, 2 * _hw, 0], ["S", -_hl + 0.15, 2 * _hw, 0],
                       ["E", _hw - 0.15, 2 * _hl, 90], ["W", -_hw + 0.15, 2 * _hl, 90]];
        };

        // a small light on each deck corner
        { [_cornerLight, (_x#0) * (_hw - 0.6), (_x#1) * (_hl - 0.6), 0, _H] call _put; } forEach [[1, 1], [1, -1], [-1, 1], [-1, -1]];

        private _mk = create3DENEntity ["Marker", "mil_dot", [(_C#0) + _hw + 2, (_C#1) + _hl + 2, 0]];
        _mk set3DENAttribute ["text", format ["T%1 +%2 (%3 x %4 m)", _tier, _H, round (2 * _hw), round (2 * _hl)]];
        _below = _H;
    } forEach _tiers;

    // T0 streets: 12 m wide on all four sides; lights on both kerbs, arms over the street
    // (arm points the opposite way to the lamp's heading: v4 rule, checked in game)
    {
        _x params ["_along", "_kerb", "_dir"];
        {
            if (_along) then { [_lampClass, _kerb, _x, _dir, 0] call _put; } else { [_lampClass, _x, _kerb, _dir, 0] call _put; };
        } forEach [-17, 17];
    } forEach [
        [true, 24.6, 180], [true, 35.4, 0],       // east street (runs north-south)
        [true, -24.6, 0], [true, -35.4, 180],     // west street
        [false, 24.6, 90], [false, 35.4, 270],    // north street (runs east-west)
        [false, -24.6, 270], [false, -35.4, 90]   // south street
    ];
    private _mk = create3DENEntity ["Marker", "mil_flag", [_C#0, (_C#1) - 42, 0]];
    _mk set3DENAttribute ["text", "Rise block v3"];
};
move3DENCamera [[_C#0, (_C#1) - 110, 0], true];
copyToClipboard (_sizes joinString endl);
hint format ["Rise block: done, %1 objects placed, %2 classes failed %3. Measured sizes are on the clipboard.", _ok, count _bad, _bad];
