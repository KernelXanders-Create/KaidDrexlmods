// Only the current owner sends global animation/damage changes (10 Hz, from fn_startMSEOwner).
params ["_vehicle","_epoch"];
if (isNull _vehicle || {!alive _vehicle} || {!local _vehicle} || {(_vehicle getVariable ["FST_mseOwnerEpoch",-1])!=_epoch}) exitWith {};

private _gunner=gunner _vehicle;
private _vls="FST_VW_MSE_VLS_Launcher";

// VLS lids: open while the launcher is the gunner's selected weapon (as the Sabre's missile pods).
private _weapon=if (isNull _gunner) then {""} else {currentWeapon _gunner};
private _lids=[0,1] select (_weapon==_vls);
if (abs ((_vehicle animationSourcePhase "vls_hatches")-_lids)>0.01) then {
    _vehicle animateSource ["vls_hatches",_lids,true];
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
