// Only the current owner sends global animation/damage changes (10 Hz, from fn_startGlaiveOwner).
params ["_vehicle","_epoch"];
if (isNull _vehicle || {!alive _vehicle} || {!local _vehicle} || {(_vehicle getVariable ["FST_mseOwnerEpoch",-1])!=_epoch}) exitWith {};

private _gunner=gunner _vehicle;
private _vls="FST_VW_Glaive_VLS_Launcher";

// VLS lids: open while the launcher is the gunner's selected weapon (as the Sabre's missile pods).
private _weapon=if (isNull _gunner) then {""} else {currentWeapon _gunner};
private _lids=[0,1] select (_weapon==_vls);
if (abs ((_vehicle animationSourcePhase "vls_hatches")-_lids)>0.01) then {
    _vehicle animateSource ["vls_hatches",_lids,true];
};
// Lid sound once per open/close. playSound3D is heard on every machine, so the owner alone plays it.
private _lastLids=_vehicle getVariable ["FST_mseVlsLidTarget",round (_vehicle animationSourcePhase "vls_hatches")];
if (_lids!=_lastLids) then {
    _vehicle setVariable ["FST_mseVlsLidTarget",_lids];
    private _file=[
        "FST\FST_Vehicles\FST_Vehicles_Land\FST_Vehicles_Land_APC\FST_Vehicles_Land_APC_Glaive\Sounds\Glaive_VLS_LidsClose_v2.ogg",
        "FST\FST_Vehicles\FST_Vehicles_Land\FST_Vehicles_Land_APC\FST_Vehicles_Land_APC_Glaive\Sounds\Glaive_VLS_LidsOpen_v2.ogg"
    ] select _lids;
    playSound3D [_file,_vehicle,false,getPosASL _vehicle,2,1,150];
};

// VLS rockets: cells empty in order 1..8 as the loaded magazine runs down, and refill on a
// reload or rearm. weaponState reports the loaded magazine's ammo for the gunner's turret [0].
private _state=weaponState [_vehicle,[0],_vls];
private _left=if ((_state select 0)==_vls) then {_state select 4} else {0};
private _fired=8-(_left min 8);
for "_i" from 1 to 8 do {
    private _source=format ["vls_rocket_%1",_i];
    private _phase=[0,1] select (_i<=_fired);
    if (abs ((_vehicle animationSourcePhase _source)-_phase)>0.01) then {
        _vehicle animateSource [_source,_phase,true];
    };
};

// Same armor rule as the Sabre: once a side or the rear is breached, hull damage is held at 0.5.
if ((["HitLSideArmor","HitRSideArmor","HitRearArmor"] findIf {_vehicle getHitPointDamage _x>=1})>=0 && {_vehicle getHitPointDamage "HitHull">0.5}) then {
    _vehicle setHitPointDamage ["HitHull",0.5];
};
