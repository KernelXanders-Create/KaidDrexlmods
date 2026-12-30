// Glaive init (config EventHandlers init). Same shape as FST_Raider_fnc_initSabre:
// one owner-local controller, restarted through the Local event when ownership moves,
// and per-client cosmetics (rear marker lights, armor status display) started once.
params ["_vehicle"];
if (isNull _vehicle) exitWith {};
private _first=false;
isNil {
    if !(_vehicle getVariable ["FST_mseInitLocal",false]) then {
        _vehicle setVariable ["FST_mseInitLocal",true];
        _vehicle addEventHandler ["Local",{_this call FST_Glaive_fnc_startGlaiveOwner}];
        _first=true;
    };
};
if (_first && {local _vehicle} && {alive _vehicle}) then {
    _vehicle setVehicleAmmo 1;
    _vehicle forceSpeed -1;
};
if (local _vehicle) then {[_vehicle] call FST_Glaive_fnc_startGlaiveOwner};
if (!_first || {!hasInterface} || {!alive _vehicle}) exitWith {};
// Cosmetic sources remain local: red marker lights at the tail lights.
[_vehicle] spawn {
    params ["_v"];
    private _lights=[];
    {
        private _l="#lightpoint" createVehicleLocal [0,0,0];
        _l setLightColor [1,0.08,0.08];_l setLightAmbient [0.35,0.03,0.03];
        _l setLightIntensity 2.5;_l setLightUseFlare false;
        _l setLightAttenuation [0,0,0,1,18,30];
        _l lightAttachObject [_v,_v selectionPosition [_x,"Memory"]];
        _lights pushBack _l;
    } forEach ["taillight_l","taillight_r"];
    waitUntil {uiSleep 1;!alive _v};
    {deleteVehicle _x} forEach _lights;
};
// Armor status display: the Sabre APC's shared display, fed a Glaive profile.
// The repulsor strips are TankX "tracks", so mobility reads HitLTrack / HitRTrack.
private _mseProfile = [
    "FST_SabreArmorStatus",
    "FST_SabreArmorStatus",
    "FST_mseArmorStatusRunning",
    [
        [7101, 7122, "HitFrontArmor"],
        [7103, 7123, "HitLSideArmor"],
        [7105, 7124, "HitRSideArmor"],
        [7107, 7125, "HitRearArmor"]
    ],
    "HitHull",
    [
        ["MOB", 7130, [["L", "HitLTrack"], ["R", "HitRTrack"]]],
        ["PWR", 7131, [["ENG", "HitEngine"], ["CELL", "HitFuel"]]],
        ["WPN", 7132, [["TUR", "HitTurret"], ["GUN", "HitGun"]]]
    ]
];
[_vehicle, _mseProfile] execVM "\FST\FST_Vehicles\FST_Vehicles_Land\FST_Vehicles_Land_APC\FST_Vehicles_Land_APC_SabreAPC\Functions\fn_showVehicleArmorStatus.sqf";
