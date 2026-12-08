/*
  place_rise_block_v4.sqf  (hand-written; replaces v3)
  A full-rise street block for a look in Eden: one 48 x 48 m block climbing through every tier,
  built from 3AS props, with its T0 streets round it.
    T0  +0   12 m streets on all four sides, street lights (v4 facing rule)
    T1  +16  deck 48 x 48 m     T2  +32  36 x 36 m     T3  +48  24 x 24 m     T4  +64  12 x 12 m
  Decks: 3AS Sullust 4x12 catwalks laid on their 4 x 12 m plate, railed on every edge, a small
  light on each corner, held up by stacked 3AS pipe pillars standing on the deck or street below.

  Changes from v3, after Kernel's test:
  - v3 built one tier completely before the next, and something in T1's ladder/railing step
    stopped the rest. v4 builds in separate passes (all decks, all pillars, railings, lights,
    streets, test bay), so one failing pass can't stop the others; the final hint says what each
    pass built.
  - No climbs in the block yet: Arma ladders can't be stacked (you step off each one into the
    air), and no 3AS ladder spans a 16 m tier. Instead a CLIMB TEST BAY on the north street holds
    one of each 3AS ladder and stair piece, labelled, against the T1 deck: check which can be
    climbed and which way they face. Their sizes go on the clipboard. The next version builds the
    climbs from that.

  Run in Eden on the VR map, with your scenario loaded: Debug Console (Ctrl+D), paste, LOCAL EXEC
  (or execVM "place_rise_block_v4.sqf" with the file in the scenario folder). It builds at _C,
  clear of the street strip and the checkpoints, and moves the camera there. It says
  "Rise block v4: ..." as it goes. Ctrl+Z undoes the whole block. Undo v3's block first.
*/
if (!is3DEN) exitWith { hint "Run this in the Eden editor"; };
hint "Rise block v4: starting";
private _C = [2200, 2300];          // block centre
// [deck height, target width (x), target length (y)]
private _tiers = [[16, 48, 48], [32, 36, 36], [48, 24, 24], [64, 12, 12]];
private _deckClass = "3AS_Sullust_4x12_catwalk";
private _deckPitch = [4, 12];       // the catwalk's walkway plate; its measured size includes trim
private _railClass = "3AS_Sullust_Railing_4";
private _pillarClass = "3AS_Pipe_Pillar";
private _cornerLight = "land_3AS_light_s_small";
private _lampClass = "land_3AS_street_light";
// climb test bay: one of each, standing on the north street against the T1 deck's edge
private _testLadders = ["land_3as_Pipe_Ladder_10", "land_3as_Pipe_Ladder_20", "land_3as_Ladder10", "land_3as_Ladder5"];
private _testStairs = ["land_3as_GenericStairsL", "land_3as_GenericStairsLongL", "land_3as_GenericLandingL"];
private _pillarPitch = 12;
private _pillarInset = 2;

private _ok = 0;
private _bad = [];
private _sizes = [];
private _done = [];

// size [x, y, z] of a class, measured from a placed copy (removed straight away)
private _measure = {
    params ["_cls"];
    private _e = create3DENEntity ["Object", _cls, [_C select 0, (_C select 1) - 300, 0]];
    if (isNull _e) exitWith { _bad pushBackUnique _cls; [] };
    private _bb = boundingBoxReal _e;
    delete3DENEntities [_e];
    private _lo = _bb select 0;
    private _hi = _bb select 1;
    private _s = [(_hi select 0) - (_lo select 0), (_hi select 1) - (_lo select 1), (_hi select 2) - (_lo select 2)];
    _sizes pushBack format ["%1 %2 x %3 x %4", _cls, (round ((_s select 0) * 100)) / 100, (round ((_s select 1) * 100)) / 100, (round ((_s select 2) * 100)) / 100];
    _s
};

// place a class at block offset (ox, oy), heading, with its bottom at _bot m above the ground
private _put = {
    params ["_cls", "_ox", "_oy", "_dir", "_bot"];
    private _wx = (_C select 0) + _ox;
    private _wy = (_C select 1) + _oy;
    private _e = create3DENEntity ["Object", _cls, [_wx, _wy, 0]];
    if (isNull _e) exitWith { _bad pushBackUnique _cls; objNull };
    _ok = _ok + 1;
    _e set3DENAttribute ["rotation", [0, 0, _dir]];
    _e set3DENAttribute ["position", [_wx, _wy, _bot]];
    private _b = ASLToATL (_e modelToWorldWorld [0, 0, ((boundingBoxReal _e) select 0) select 2]);
    private _err = _bot - (_b select 2);
    if (abs _err > 0.03) then { _e set3DENAttribute ["position", [_wx, _wy, _bot + _err]]; };
    _e
};

private _label = {
    params ["_text", "_ox", "_oy"];
    private _mk = create3DENEntity ["Marker", "mil_dot", [(_C select 0) + _ox, (_C select 1) + _oy, 0]];
    _mk set3DENAttribute ["text", _text];
};

private _phase = {
    params ["_name"];
    hintSilent format ["Rise block v4: %1 (%2 objects so far)", _name, _ok];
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
    ["measuring"] call _phase;
    private _deck = [_deckClass] call _measure;
    private _dh = 0.52;
    if (count _deck == 3) then { _dh = _deck select 2; };
    private _rail = [_railClass] call _measure;
    private _pil = [_pillarClass] call _measure;
    { [_x] call _measure; } forEach (_testLadders + _testStairs + [_cornerLight, _lampClass]);

    // tier geometry: [height, half width, half length, tiles x, tiles y, surface below]
    private _geo = [];
    private _below = 0;
    {
        private _H = _x select 0;
        private _nx = (round ((_x select 1) / (_deckPitch select 0))) max 1;
        private _ny = (round ((_x select 2) / (_deckPitch select 1))) max 1;
        _geo pushBack [_H, _nx * (_deckPitch select 0) / 2, _ny * (_deckPitch select 1) / 2, _nx, _ny, _below];
        _below = _H;
    } forEach _tiers;

    // pass 1: decks, top at the tier height
    ["decks"] call _phase;
    {
        private _H = _x select 0; private _hw = _x select 1; private _hl = _x select 2;
        private _nx = _x select 3; private _ny = _x select 4;
        private _n0 = _ok;
        for "_i" from 0 to _nx - 1 do {
            for "_j" from 0 to _ny - 1 do {
                [_deckClass, -_hw + (_deckPitch select 0) * (_i + 0.5), -_hl + (_deckPitch select 1) * (_j + 0.5), 0, _H - _dh] call _put;
            };
        };
        _done pushBack format ["T%1 deck %2", _forEachIndex + 1, _ok - _n0];
        [format ["T%1 +%2 (%3 x %4 m)", _forEachIndex + 1, _H, round (2 * _hw), round (2 * _hl)], _hw + 2, _hl + 2] call _label;
    } forEach _geo;

    // pass 2: pillars, stacked from the surface below to the deck's underside
    ["pillars"] call _phase;
    if (count _pil == 3) then {
        private _ph = _pil select 2;
        {
            private _H = _x select 0; private _hw = _x select 1; private _hl = _x select 2; private _bl = _x select 5;
            private _n0 = _ok;
            private _span = (_H - _dh) - _bl;
            private _m = (ceil (_span / _ph)) max 1;
            private _step = 0;
            if (_m > 1) then { _step = (_span - _ph) / (_m - 1); };
            private _ys = [-_hl + _pillarInset, _hl - _pillarInset, _pillarPitch] call _spread;
            {
                private _px = _x;
                {
                    private _py = _x;
                    for "_k" from 0 to _m - 1 do { [_pillarClass, _px, _py, 0, _bl + _k * _step] call _put; };
                } forEach _ys;
            } forEach ([-_hw + _pillarInset, _hw - _pillarInset, _pillarPitch] call _spread);
            _done pushBack format ["T%1 pillars %2", _forEachIndex + 1, _ok - _n0];
        } forEach _geo;
    };

    // pass 3: railings on every deck edge
    ["railings"] call _phase;
    if (count _rail == 3) then {
        private _rl = _rail select 0;
        private _n0 = _ok;
        {
            private _H = _x select 0; private _hw = _x select 1; private _hl = _x select 2;
            {
                private _alongX = _x select 0; private _fixed = _x select 1; private _len = _x select 2;
                private _c = floor (_len / _rl);
                for "_i" from 0 to _c - 1 do {
                    private _t = -(_c * _rl) / 2 + _rl * (_i + 0.5);
                    if (_alongX) then { [_railClass, _t, _fixed, 0, _H] call _put; } else { [_railClass, _fixed, _t, 90, _H] call _put; };
                };
            } forEach [[true, _hl - 0.15, 2 * _hw], [true, -_hl + 0.15, 2 * _hw], [false, _hw - 0.15, 2 * _hl], [false, -_hw + 0.15, 2 * _hl]];
        } forEach _geo;
        _done pushBack format ["railings %1", _ok - _n0];
    };

    // pass 4: a small light on each deck corner
    ["corner lights"] call _phase;
    private _n0 = _ok;
    {
        private _H = _x select 0; private _hw = _x select 1; private _hl = _x select 2;
        { [_cornerLight, (_x select 0) * (_hw - 0.6), (_x select 1) * (_hl - 0.6), 0, _H] call _put; } forEach [[1, 1], [1, -1], [-1, 1], [-1, -1]];
    } forEach _geo;
    _done pushBack format ["corner lights %1", _ok - _n0];

    // pass 5: T0 street lights on both kerbs, arms over the street (v4 facing rule, checked in game)
    ["street lights"] call _phase;
    _n0 = _ok;
    {
        private _alongY = _x select 0; private _kerb = _x select 1; private _dir = _x select 2;
        {
            if (_alongY) then { [_lampClass, _kerb, _x, _dir, 0] call _put; } else { [_lampClass, _x, _kerb, _dir, 0] call _put; };
        } forEach [-17, 17];
    } forEach [
        [true, 24.6, 180], [true, 35.4, 0],       // east street
        [true, -24.6, 0], [true, -35.4, 180],     // west street
        [false, 24.6, 90], [false, 35.4, 270],    // north street
        [false, -24.6, 270], [false, -35.4, 90]   // south street
    ];
    _done pushBack format ["street lights %1", _ok - _n0];

    // pass 6: climb test bay on the north street. Ladders stand against T1's north edge, 4 m
    // apart, bottoms on the street; stairs stand out in the street. Each has a marker.
    ["climb test bay"] call _phase;
    _n0 = _ok;
    {
        private _ox = -12 + 4 * _forEachIndex;
        [_x, _ox, 24.6, 180, 0] call _put;
        [format ["%1 (ladder)", _x], _ox, 27] call _label;
    } forEach _testLadders;
    {
        private _ox = 4 + 4.5 * _forEachIndex;
        [_x, _ox, 30, 0, 0] call _put;
        [format ["%1 (stair)", _x], _ox, 33.5] call _label;
    } forEach _testStairs;
    _done pushBack format ["test bay %1", _ok - _n0];

    [ "Rise block v4", 0, -42] call _label;
};
move3DENCamera [[_C select 0, (_C select 1) - 110, 0], true];
copyToClipboard (_sizes joinString endl);
hint format ["Rise block v4 done: %1 objects. %2. Failed classes: %3. Measured sizes are on the clipboard.", _ok, _done joinString ", ", _bad];
