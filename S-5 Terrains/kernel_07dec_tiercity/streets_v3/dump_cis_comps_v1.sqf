/*
  dump_cis_comps_v1.sqf
  The first measure run found the 3AS CIS checkpoint and FOB compositions don't list their
  objects the usual way (one child class per object). This dumps their whole config tree,
  every class and every value at every depth, so we can see where the objects are kept.
  Run in the Eden Debug Console (Ctrl+D), LOCAL EXEC, with 3AS loaded.
  Save the clipboard as cis_comps_v1.txt and attach or commit it
  (S-5 Terrains/kernel_07dec_tiercity/streets_v3/). Please don't paste it into chat.
*/
private _rows = ["CFG;depth;class;inherits;source;values"];
private _dump = {
    params ["_cfg", "_depth"];
    private _vals = (configProperties [_cfg, "!isClass _x", true]) apply {
        private _v = call {
            if (isArray _x) exitWith { str getArray _x };
            if (isNumber _x) exitWith { str getNumber _x };
            getText _x
        };
        format ["%1=%2", configName _x, _v]
    };
    _rows pushBack format ["CFG;%1;%2;%3;%4;%5", _depth, configName _cfg,
        configName (inheritsFrom _cfg), configSourceMod _cfg, _vals joinString " | "];
    { [_x, _depth + 1] call _dump; } forEach ("true" configClasses _cfg);
};
{
    private _cfg = configFile >> "CfgGroups" >> "Empty" >> "3AS_CIS_Comps" >> _x;
    if (isClass _cfg) then { [_cfg, 0] call _dump; } else { _rows pushBack format ["MISSING;%1", _x]; };
} forEach ["3AS_CIS_Checpoint", "3AS_CIS_FOB"];
copyToClipboard (_rows joinString endl);
hint format ["%1 lines copied. Save them as cis_comps_v1.txt", count _rows];
