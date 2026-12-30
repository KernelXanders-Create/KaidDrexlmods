// Over water, hold the Glaive upright and on the surface (after fn_forceSabreWaterHover).
// Started by fn_startGlaiveOwner for the current owner; stops when ownership moves (epoch) so
// only one machine ever repositions the vehicle.
params ["_veh","_epoch"];
if (isNull _veh) exitWith {};

private _targetWaterHeightASL = 2;
private _hardResetDepth = 1.6;
private _orientationBlend = 0.06;
private _uprightMinZ = 0.75;

while {alive _veh && {local _veh} && {(_veh getVariable ["FST_mseOwnerEpoch",-1])==_epoch}} do {
    if (surfaceIsWater (getPosWorld _veh)) then {
        private _posASL = getPosASL _veh;
        private _upNow = vectorUp _veh;
        // Keep the vehicle upright over water while preserving heading control.
        if ((_upNow select 2) < _uprightMinZ) then {
            _veh setVectorUp [
                (_upNow select 0) * (1 - _orientationBlend),
                (_upNow select 1) * (1 - _orientationBlend),
                ((_upNow select 2) * (1 - _orientationBlend)) + _orientationBlend
            ];
        };
        if ((_posASL select 2) < (_targetWaterHeightASL - _hardResetDepth)) then {
            private _velBeforeReset = velocity _veh;
            _veh setPosASL [_posASL select 0, _posASL select 1, _targetWaterHeightASL];
            _veh setVelocity _velBeforeReset;
            if ((vectorUp _veh select 2) < 0.55) then {
                _veh setVectorUp [0,0,1];
            };
        };
        uiSleep 0.15;
    } else {
        uiSleep 0.25;
    };
};
