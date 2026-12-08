/*
  export_mod_classes_v1.sqf
  Paste into the Eden editor's Debug Console (Ctrl+D) with the full modset loaded, press LOCAL EXEC.
  Copies to the clipboard one line per placeable object (scope 2) that comes from a mod,
  plus every Eden composition the mods ship. Paste the result into a text file and send it.
  Columns (semicolon separated):
    OBJ;class;mod;displayName;editorCategory;editorSubcategory;model
    COMP;category;class;name
*/
private _rows = ["OBJ;class;mod;displayName;editorCategory;editorSubcategory;model"];
{
    private _mod = configSourceMod _x;
    if (_mod != "") then {
        _rows pushBack format ["OBJ;%1;%2;%3;%4;%5;%6",
            configName _x, _mod, getText (_x >> "displayName"),
            getText (_x >> "editorCategory"), getText (_x >> "editorSubcategory"),
            getText (_x >> "model")];
    };
} forEach ("getNumber (_x >> 'scope') >= 2" configClasses (configFile >> "CfgVehicles"));

_rows pushBack "COMP;category;class;name";
{
    private _cat = _x;
    {
        _rows pushBack format ["COMP;%1;%2;%3", configName _cat, configName _x, getText (_x >> "name")];
    } forEach ("true" configClasses _cat);
} forEach ("true" configClasses (configFile >> "CfgGroups" >> "Empty"));

copyToClipboard (_rows joinString endl);
hint format ["%1 lines copied to the clipboard", count _rows];
