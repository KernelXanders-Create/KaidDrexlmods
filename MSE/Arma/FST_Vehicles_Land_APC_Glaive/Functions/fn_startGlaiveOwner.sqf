// One controller on the vehicle owner. Called by Init and the Local handler.
// Same epoch scheme as FST_Raider_fnc_startSabreOwner: a new owner bumps the epoch, which stops
// the previous loop, so two machines never write animations or damage at once.
params ["_vehicle",["_isLocal",true]];
if (isNull _vehicle) exitWith {false};
private _started=false;
isNil {
    private _handle=_vehicle getVariable ["FST_mseOwnerScript",scriptNull];
    if (!_isLocal || {!local _vehicle} || {!alive _vehicle}) then {
        _vehicle setVariable ["FST_mseOwnerEpoch",(_vehicle getVariable ["FST_mseOwnerEpoch",0])+1];
        if (!scriptDone _handle) then {terminate _handle};
        _vehicle setVariable ["FST_mseOwnerScript",nil];
    } else {
        if (scriptDone _handle) then {
            private _epoch=(_vehicle getVariable ["FST_mseOwnerEpoch",0])+1;
            _vehicle setVariable ["FST_mseOwnerEpoch",_epoch];
            // ACE refuel coordinates, authored once by the owner.
            private _hookPos=_vehicle selectionPosition ["ACE_Refuel_Point","Memory"];
            if !(_hookPos isEqualTo [0,0,0]) then {
                if !((_vehicle getVariable ["ace_refuel_hooks",[]]) isEqualTo [_hookPos]) then {
                    _vehicle setVariable ["ace_refuel_hooks",[_hookPos],true];
                };
            };
            _handle=[_vehicle,_epoch] spawn {
                params ["_vehicle","_epoch"];
                while {alive _vehicle && {local _vehicle} && {(_vehicle getVariable ["FST_mseOwnerEpoch",-1])==_epoch}} do {
                    // Finish an update atomically; never yield halfway through.
                    isNil {[_vehicle,_epoch] call FST_Glaive_fnc_updateGlaiveOwner};
                    uiSleep 0.1;
                };
                if (!isNull _vehicle && {(_vehicle getVariable ["FST_mseOwnerEpoch",-1])==_epoch}) then {
                    _vehicle setVariable ["FST_mseOwnerScript",nil];
                };
            };
            _vehicle setVariable ["FST_mseOwnerScript",_handle];
            [_vehicle,_epoch] spawn FST_Glaive_fnc_waterHover;
            _started=true;
        };
    };
};
_started
