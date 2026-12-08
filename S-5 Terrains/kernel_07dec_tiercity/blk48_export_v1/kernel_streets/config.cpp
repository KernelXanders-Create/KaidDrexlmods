// kernel_streets: our own models for the tier city (D18: tag Kernel_Streets, folder kernel_streets)
// First test content: BLK48 H sump_frame, greybox, one object (D6 block-as-building).
class CfgPatches
{
    class kernel_streets
    {
        name = "Kernel Streets";
        author = "Kernel";
        units[] = {"Kernel_Streets_BLK48_H"};
        weapons[] = {};
        requiredVersion = 0.1;
        requiredAddons[] = {"A3_Structures_F"};
    };
};

class CfgEditorCategories
{
    class Kernel_Streets
    {
        displayName = "Kernel Streets";
    };
};

class CfgVehicles
{
    class House_F;
    class Kernel_Streets_BLK48_H: House_F
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 H Sump Frame (greybox)";
        model = "\kernel_streets\data\blk48_h.p3d";
        editorCategory = "Kernel_Streets";
        editorSubcategory = "EdSubcat_Default";
        vehicleClass = "Structures";
        mapSize = 48;
        armor = 100000;
        destrType = "DestructNo";
        class DestructionEffects {};
    };
};
