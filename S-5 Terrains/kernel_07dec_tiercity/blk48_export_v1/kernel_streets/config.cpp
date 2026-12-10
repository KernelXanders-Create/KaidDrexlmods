// kernel_streets: our own models for the tier city (D18: tag Kernel_Streets, folder kernel_streets)
// The ten BLK48 greybox blocks (greybox v2, D12), each one object (D6 block-as-building).
// Pack with Addon Builder: prefix kernel_streets, Binarize off, copy list + ;*.p3d;*.cpp
class CfgPatches
{
    class kernel_streets
    {
        name = "Kernel Streets";
        author = "Kernel";
        units[] = {"Kernel_Streets_BLK48_A", "Kernel_Streets_BLK48_B", "Kernel_Streets_BLK48_C", "Kernel_Streets_BLK48_D", "Kernel_Streets_BLK48_E", "Kernel_Streets_BLK48_F", "Kernel_Streets_BLK48_G", "Kernel_Streets_BLK48_H", "Kernel_Streets_BLK48_I", "Kernel_Streets_BLK48_J"};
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
    class Kernel_Streets_BLK48_Base: House_F
    {
        scope = 0;
        scopeCurator = 0;
        editorCategory = "Kernel_Streets";
        editorSubcategory = "EdSubcat_Default";
        vehicleClass = "Structures";
        mapSize = 96;  // was 48. Test (10 Dec): collision more than ~35 m from the centre went missing depending on where the block stood; checking whether a bigger mapSize makes Arma file the block in enough map squares
        armor = 100000;
        destrType = "DestructNo";
        class DestructionEffects {};
    };
    class Kernel_Streets_BLK48_A: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 A Atrium (greybox)";
        model = "\kernel_streets\data\blk48_a.p3d";
    };
    class Kernel_Streets_BLK48_B: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 B Market Stack (greybox)";
        model = "\kernel_streets\data\blk48_b.p3d";
    };
    class Kernel_Streets_BLK48_C: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 C Courtyard (greybox)";
        model = "\kernel_streets\data\blk48_c.p3d";
    };
    class Kernel_Streets_BLK48_D: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 D Bridgehead (greybox)";
        model = "\kernel_streets\data\blk48_d.p3d";
    };
    class Kernel_Streets_BLK48_E: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 E Terraces (greybox)";
        model = "\kernel_streets\data\blk48_e.p3d";
    };
    class Kernel_Streets_BLK48_F: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 F Spire (greybox)";
        model = "\kernel_streets\data\blk48_f.p3d";
    };
    class Kernel_Streets_BLK48_G: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 G Gantry (greybox)";
        model = "\kernel_streets\data\blk48_g.p3d";
    };
    class Kernel_Streets_BLK48_H: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 H Sump Frame (greybox)";
        model = "\kernel_streets\data\blk48_h.p3d";
    };
    class Kernel_Streets_BLK48_I: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 I Crossroads (greybox)";
        model = "\kernel_streets\data\blk48_i.p3d";
    };
    class Kernel_Streets_BLK48_J: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 J Canyon (greybox)";
        model = "\kernel_streets\data\blk48_j.p3d";
    };
};
