/*
  test_blk48_zeus_cursor_v1.sqf  (hand-written)   What does Zeus see under the cursor on a BLK48 deck?
  12 Dec: Zeus will not let you place a unit on a block deck at all.
  For 90 seconds this shows, live in a hint, what is under the mouse cursor: what Zeus itself
  reports (curatorMouseOver), and which object surfaces a line from the camera through the cursor
  hits in the view, collision and bullet shapes. Every reading taken while the cursor is over a
  BLK48 object is kept, and the last one is copied to the clipboard at the end.
  Run it WHILE PLAYING (Play Scenario > Esc > Debug Console > LOCAL EXEC), close the console,
  open Zeus (Y), and hold the cursor still over a deck for a few seconds, then over the ground.
  Paste the clipboard back after the 90 seconds.
*/
[] spawn {
    private _last = "cursor never over a BLK48 object";
    private _t0 = time;
    waitUntil {
        sleep 0.5;
        private _from = AGLToASL positionCameraToWorld [0, 0, 0];
        private _ground = screenToWorld getMousePosition;
        private _to = _from vectorAdd ((vectorNormalized ((AGLToASL _ground) vectorDiff _from)) vectorMultiply 3000);
        private _hit = {
            params ["_lod"];
            private _r = lineIntersectsSurfaces [_from, _to, objNull, objNull, true, 1, _lod, "NONE"];
            if (_r isEqualTo []) then { "nothing" } else {
                private _h = _r select 0; private _o = _h select 2;
                format ["%1 at +%2 m", if (isNull _o) then { "terrain" } else { typeOf _o }, round (((ASLToAGL (_h select 0)) select 2) * 10) / 10] };
        };
        private _mo = curatorMouseOver;
        private _txt = format ["Zeus cursor test (%1 s)%2Zeus says: %3%2VIEW: %4%2GEOM: %5%2FIRE: %6%2ground point: %7",
            round (time - _t0), endl, _mo, ["VIEW"] call _hit, ["GEOM"] call _hit, ["FIRE"] call _hit, _ground apply { round _x }];
        hintSilent _txt;
        if ((_txt find "Kernel_Streets") >= 0) then { _last = _txt; };
        time - _t0 > 90
    };
    copyToClipboard _last;
    hint ("Zeus cursor test done, copied:" + endl + _last);
};
