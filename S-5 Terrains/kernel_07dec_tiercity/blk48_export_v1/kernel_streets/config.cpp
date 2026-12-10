// kernel_streets: our own models for the tier city (D18: tag Kernel_Streets, folder kernel_streets)
// The ten BLK48 greybox blocks (greybox v2, D12). Since 10 Dec each block is the 48 m block itself
// plus its split-off main ramp and bridge stubs (separate objects): Arma loses collision more than
// about 34 m from an object's centre, depending on where it stands, and the ramp and stubs reached
// 41-42 m. Each block class lists its parts in kernel_parts[] ({class, offset x, y, z} from the
// block centre, same heading); each part names its block in kernel_block. Place them together.
// Pack with Addon Builder: prefix kernel_streets, copy list + ;*.p3d;*.cpp (Binarize on or off).
class CfgPatches
{
    class kernel_streets
    {
        name = "Kernel Streets";
        author = "Kernel";
        units[] = {"Kernel_Streets_BLK48_A", "Kernel_Streets_BLK48_A_Ramp", "Kernel_Streets_BLK48_A_Stub_T1_E", "Kernel_Streets_BLK48_A_Stub_T2_N", "Kernel_Streets_BLK48_B", "Kernel_Streets_BLK48_B_Ramp", "Kernel_Streets_BLK48_B_Stub_T1_W", "Kernel_Streets_BLK48_B_Stub_T2_E", "Kernel_Streets_BLK48_B_Stub_T3_N", "Kernel_Streets_BLK48_C", "Kernel_Streets_BLK48_C_Stub_T1_S", "Kernel_Streets_BLK48_C_Stub_T2_W", "Kernel_Streets_BLK48_D", "Kernel_Streets_BLK48_D_Stub_T1_E", "Kernel_Streets_BLK48_D_Stub_T1_S", "Kernel_Streets_BLK48_D_Stub_T1_W", "Kernel_Streets_BLK48_D_Stub_T2_W", "Kernel_Streets_BLK48_E", "Kernel_Streets_BLK48_E_Ramp", "Kernel_Streets_BLK48_E_Stub_T1_W", "Kernel_Streets_BLK48_E_Stub_T3_E", "Kernel_Streets_BLK48_E_Stub_T4_W", "Kernel_Streets_BLK48_F", "Kernel_Streets_BLK48_F_Stub_T1_E", "Kernel_Streets_BLK48_F_Stub_T2_N", "Kernel_Streets_BLK48_F_Stub_T3_N", "Kernel_Streets_BLK48_F_Stub_T4_E", "Kernel_Streets_BLK48_G", "Kernel_Streets_BLK48_G_Ramp", "Kernel_Streets_BLK48_G_Stub_T1_W", "Kernel_Streets_BLK48_G_Stub_T2_E", "Kernel_Streets_BLK48_G_Stub_T2_W", "Kernel_Streets_BLK48_H", "Kernel_Streets_BLK48_H_Ramp", "Kernel_Streets_BLK48_H_Stub_T1_N", "Kernel_Streets_BLK48_H_Stub_T1_W", "Kernel_Streets_BLK48_I", "Kernel_Streets_BLK48_I_Stub_T1_E", "Kernel_Streets_BLK48_I_Stub_T1_N", "Kernel_Streets_BLK48_I_Stub_T1_S", "Kernel_Streets_BLK48_I_Stub_T1_W", "Kernel_Streets_BLK48_J", "Kernel_Streets_BLK48_J_Ramp", "Kernel_Streets_BLK48_J_Stub_T1_W", "Kernel_Streets_BLK48_J_Stub_T2_E", "Kernel_Streets_BLK48_J_Stub_T3_E"};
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
        mapSize = 48;  // 96 was tried on 10 Dec: no effect on the missing collision
        armor = 100000;
        destrType = "DestructNo";
        class DestructionEffects {};
    };
    class Kernel_Streets_BLK48_PartBase: Kernel_Streets_BLK48_Base
    {
        scope = 0;
        scopeCurator = 0;
        mapSize = 12;
    };
    class Kernel_Streets_BLK48_A: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 A Atrium (greybox)";
        model = "\kernel_streets\data\blk48_a.p3d";
        // split-off outer parts: {class, offset x, y, z} from this block's centre, same heading
        kernel_parts[] = {
            {"Kernel_Streets_BLK48_A_Ramp", 12.0, -27.0, 0.0},
            {"Kernel_Streets_BLK48_A_Stub_T1_E", 27.0, -6.0, 0.0},
            {"Kernel_Streets_BLK48_A_Stub_T2_N", -18.0, 27.0, 0.0}
        };
    };
    class Kernel_Streets_BLK48_A_Ramp: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 A main ramp (greybox, place with block A)";
        model = "\kernel_streets\data\blk48_a_ramp.p3d";
        kernel_block = "Kernel_Streets_BLK48_A";
        kernel_offset[] = {12.0, -27.0, 0.0};
    };
    class Kernel_Streets_BLK48_A_Stub_T1_E: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 A bridge stub T1 east (greybox, place with block A)";
        model = "\kernel_streets\data\blk48_a_stub_t1_e.p3d";
        kernel_block = "Kernel_Streets_BLK48_A";
        kernel_offset[] = {27.0, -6.0, 0.0};
    };
    class Kernel_Streets_BLK48_A_Stub_T2_N: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 A bridge stub T2 north (greybox, place with block A)";
        model = "\kernel_streets\data\blk48_a_stub_t2_n.p3d";
        kernel_block = "Kernel_Streets_BLK48_A";
        kernel_offset[] = {-18.0, 27.0, 0.0};
    };
    class Kernel_Streets_BLK48_B: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 B Market Stack (greybox)";
        model = "\kernel_streets\data\blk48_b.p3d";
        // split-off outer parts: {class, offset x, y, z} from this block's centre, same heading
        kernel_parts[] = {
            {"Kernel_Streets_BLK48_B_Ramp", 12.0, -27.0, 0.0},
            {"Kernel_Streets_BLK48_B_Stub_T1_W", -27.0, 6.0, 0.0},
            {"Kernel_Streets_BLK48_B_Stub_T2_E", 27.0, -18.0, 0.0},
            {"Kernel_Streets_BLK48_B_Stub_T3_N", -18.0, 27.0, 0.0}
        };
    };
    class Kernel_Streets_BLK48_B_Ramp: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 B main ramp (greybox, place with block B)";
        model = "\kernel_streets\data\blk48_b_ramp.p3d";
        kernel_block = "Kernel_Streets_BLK48_B";
        kernel_offset[] = {12.0, -27.0, 0.0};
    };
    class Kernel_Streets_BLK48_B_Stub_T1_W: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 B bridge stub T1 west (greybox, place with block B)";
        model = "\kernel_streets\data\blk48_b_stub_t1_w.p3d";
        kernel_block = "Kernel_Streets_BLK48_B";
        kernel_offset[] = {-27.0, 6.0, 0.0};
    };
    class Kernel_Streets_BLK48_B_Stub_T2_E: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 B bridge stub T2 east (greybox, place with block B)";
        model = "\kernel_streets\data\blk48_b_stub_t2_e.p3d";
        kernel_block = "Kernel_Streets_BLK48_B";
        kernel_offset[] = {27.0, -18.0, 0.0};
    };
    class Kernel_Streets_BLK48_B_Stub_T3_N: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 B bridge stub T3 north (greybox, place with block B)";
        model = "\kernel_streets\data\blk48_b_stub_t3_n.p3d";
        kernel_block = "Kernel_Streets_BLK48_B";
        kernel_offset[] = {-18.0, 27.0, 0.0};
    };
    class Kernel_Streets_BLK48_C: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 C Courtyard (greybox)";
        model = "\kernel_streets\data\blk48_c.p3d";
        // split-off outer parts: {class, offset x, y, z} from this block's centre, same heading
        kernel_parts[] = {
            {"Kernel_Streets_BLK48_C_Stub_T1_S", -6.0, -27.0, 0.0},
            {"Kernel_Streets_BLK48_C_Stub_T2_W", -27.0, -6.0, 0.0}
        };
    };
    class Kernel_Streets_BLK48_C_Stub_T1_S: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 C bridge stub T1 south (greybox, place with block C)";
        model = "\kernel_streets\data\blk48_c_stub_t1_s.p3d";
        kernel_block = "Kernel_Streets_BLK48_C";
        kernel_offset[] = {-6.0, -27.0, 0.0};
    };
    class Kernel_Streets_BLK48_C_Stub_T2_W: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 C bridge stub T2 west (greybox, place with block C)";
        model = "\kernel_streets\data\blk48_c_stub_t2_w.p3d";
        kernel_block = "Kernel_Streets_BLK48_C";
        kernel_offset[] = {-27.0, -6.0, 0.0};
    };
    class Kernel_Streets_BLK48_D: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 D Bridgehead (greybox)";
        model = "\kernel_streets\data\blk48_d.p3d";
        // split-off outer parts: {class, offset x, y, z} from this block's centre, same heading
        kernel_parts[] = {
            {"Kernel_Streets_BLK48_D_Stub_T1_E", 27.0, -18.0, 0.0},
            {"Kernel_Streets_BLK48_D_Stub_T1_S", -6.0, -27.0, 0.0},
            {"Kernel_Streets_BLK48_D_Stub_T1_W", -27.0, -6.0, 0.0},
            {"Kernel_Streets_BLK48_D_Stub_T2_W", -27.0, 18.0, 0.0}
        };
    };
    class Kernel_Streets_BLK48_D_Stub_T1_E: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 D bridge stub T1 east (greybox, place with block D)";
        model = "\kernel_streets\data\blk48_d_stub_t1_e.p3d";
        kernel_block = "Kernel_Streets_BLK48_D";
        kernel_offset[] = {27.0, -18.0, 0.0};
    };
    class Kernel_Streets_BLK48_D_Stub_T1_S: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 D bridge stub T1 south (greybox, place with block D)";
        model = "\kernel_streets\data\blk48_d_stub_t1_s.p3d";
        kernel_block = "Kernel_Streets_BLK48_D";
        kernel_offset[] = {-6.0, -27.0, 0.0};
    };
    class Kernel_Streets_BLK48_D_Stub_T1_W: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 D bridge stub T1 west (greybox, place with block D)";
        model = "\kernel_streets\data\blk48_d_stub_t1_w.p3d";
        kernel_block = "Kernel_Streets_BLK48_D";
        kernel_offset[] = {-27.0, -6.0, 0.0};
    };
    class Kernel_Streets_BLK48_D_Stub_T2_W: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 D bridge stub T2 west (greybox, place with block D)";
        model = "\kernel_streets\data\blk48_d_stub_t2_w.p3d";
        kernel_block = "Kernel_Streets_BLK48_D";
        kernel_offset[] = {-27.0, 18.0, 0.0};
    };
    class Kernel_Streets_BLK48_E: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 E Terraces (greybox)";
        model = "\kernel_streets\data\blk48_e.p3d";
        // split-off outer parts: {class, offset x, y, z} from this block's centre, same heading
        kernel_parts[] = {
            {"Kernel_Streets_BLK48_E_Ramp", 12.0, -27.0, 0.0},
            {"Kernel_Streets_BLK48_E_Stub_T1_W", -27.0, -18.0, 0.0},
            {"Kernel_Streets_BLK48_E_Stub_T3_E", 27.0, 6.0, 0.0},
            {"Kernel_Streets_BLK48_E_Stub_T4_W", -27.0, 18.0, 0.0}
        };
    };
    class Kernel_Streets_BLK48_E_Ramp: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 E main ramp (greybox, place with block E)";
        model = "\kernel_streets\data\blk48_e_ramp.p3d";
        kernel_block = "Kernel_Streets_BLK48_E";
        kernel_offset[] = {12.0, -27.0, 0.0};
    };
    class Kernel_Streets_BLK48_E_Stub_T1_W: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 E bridge stub T1 west (greybox, place with block E)";
        model = "\kernel_streets\data\blk48_e_stub_t1_w.p3d";
        kernel_block = "Kernel_Streets_BLK48_E";
        kernel_offset[] = {-27.0, -18.0, 0.0};
    };
    class Kernel_Streets_BLK48_E_Stub_T3_E: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 E bridge stub T3 east (greybox, place with block E)";
        model = "\kernel_streets\data\blk48_e_stub_t3_e.p3d";
        kernel_block = "Kernel_Streets_BLK48_E";
        kernel_offset[] = {27.0, 6.0, 0.0};
    };
    class Kernel_Streets_BLK48_E_Stub_T4_W: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 E bridge stub T4 west (greybox, place with block E)";
        model = "\kernel_streets\data\blk48_e_stub_t4_w.p3d";
        kernel_block = "Kernel_Streets_BLK48_E";
        kernel_offset[] = {-27.0, 18.0, 0.0};
    };
    class Kernel_Streets_BLK48_F: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 F Spire (greybox)";
        model = "\kernel_streets\data\blk48_f.p3d";
        // split-off outer parts: {class, offset x, y, z} from this block's centre, same heading
        kernel_parts[] = {
            {"Kernel_Streets_BLK48_F_Stub_T1_E", 27.0, 6.0, 0.0},
            {"Kernel_Streets_BLK48_F_Stub_T2_N", 6.0, 27.0, 0.0},
            {"Kernel_Streets_BLK48_F_Stub_T3_N", -6.0, 27.0, 0.0},
            {"Kernel_Streets_BLK48_F_Stub_T4_E", 27.0, 6.0, 0.0}
        };
    };
    class Kernel_Streets_BLK48_F_Stub_T1_E: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 F bridge stub T1 east (greybox, place with block F)";
        model = "\kernel_streets\data\blk48_f_stub_t1_e.p3d";
        kernel_block = "Kernel_Streets_BLK48_F";
        kernel_offset[] = {27.0, 6.0, 0.0};
    };
    class Kernel_Streets_BLK48_F_Stub_T2_N: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 F bridge stub T2 north (greybox, place with block F)";
        model = "\kernel_streets\data\blk48_f_stub_t2_n.p3d";
        kernel_block = "Kernel_Streets_BLK48_F";
        kernel_offset[] = {6.0, 27.0, 0.0};
    };
    class Kernel_Streets_BLK48_F_Stub_T3_N: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 F bridge stub T3 north (greybox, place with block F)";
        model = "\kernel_streets\data\blk48_f_stub_t3_n.p3d";
        kernel_block = "Kernel_Streets_BLK48_F";
        kernel_offset[] = {-6.0, 27.0, 0.0};
    };
    class Kernel_Streets_BLK48_F_Stub_T4_E: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 F bridge stub T4 east (greybox, place with block F)";
        model = "\kernel_streets\data\blk48_f_stub_t4_e.p3d";
        kernel_block = "Kernel_Streets_BLK48_F";
        kernel_offset[] = {27.0, 6.0, 0.0};
    };
    class Kernel_Streets_BLK48_G: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 G Gantry (greybox)";
        model = "\kernel_streets\data\blk48_g.p3d";
        // split-off outer parts: {class, offset x, y, z} from this block's centre, same heading
        kernel_parts[] = {
            {"Kernel_Streets_BLK48_G_Ramp", 12.0, -27.0, 0.0},
            {"Kernel_Streets_BLK48_G_Stub_T1_W", -27.0, 6.0, 0.0},
            {"Kernel_Streets_BLK48_G_Stub_T2_E", 27.0, -6.0, 0.0},
            {"Kernel_Streets_BLK48_G_Stub_T2_W", -27.0, -6.0, 0.0}
        };
    };
    class Kernel_Streets_BLK48_G_Ramp: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 G main ramp (greybox, place with block G)";
        model = "\kernel_streets\data\blk48_g_ramp.p3d";
        kernel_block = "Kernel_Streets_BLK48_G";
        kernel_offset[] = {12.0, -27.0, 0.0};
    };
    class Kernel_Streets_BLK48_G_Stub_T1_W: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 G bridge stub T1 west (greybox, place with block G)";
        model = "\kernel_streets\data\blk48_g_stub_t1_w.p3d";
        kernel_block = "Kernel_Streets_BLK48_G";
        kernel_offset[] = {-27.0, 6.0, 0.0};
    };
    class Kernel_Streets_BLK48_G_Stub_T2_E: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 G bridge stub T2 east (greybox, place with block G)";
        model = "\kernel_streets\data\blk48_g_stub_t2_e.p3d";
        kernel_block = "Kernel_Streets_BLK48_G";
        kernel_offset[] = {27.0, -6.0, 0.0};
    };
    class Kernel_Streets_BLK48_G_Stub_T2_W: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 G bridge stub T2 west (greybox, place with block G)";
        model = "\kernel_streets\data\blk48_g_stub_t2_w.p3d";
        kernel_block = "Kernel_Streets_BLK48_G";
        kernel_offset[] = {-27.0, -6.0, 0.0};
    };
    class Kernel_Streets_BLK48_H: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 H Sump Frame (greybox)";
        model = "\kernel_streets\data\blk48_h.p3d";
        // split-off outer parts: {class, offset x, y, z} from this block's centre, same heading
        kernel_parts[] = {
            {"Kernel_Streets_BLK48_H_Ramp", 12.0, -27.0, 0.0},
            {"Kernel_Streets_BLK48_H_Stub_T1_N", -18.0, 27.0, 0.0},
            {"Kernel_Streets_BLK48_H_Stub_T1_W", -27.0, -6.0, 0.0}
        };
    };
    class Kernel_Streets_BLK48_H_Ramp: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 H main ramp (greybox, place with block H)";
        model = "\kernel_streets\data\blk48_h_ramp.p3d";
        kernel_block = "Kernel_Streets_BLK48_H";
        kernel_offset[] = {12.0, -27.0, 0.0};
    };
    class Kernel_Streets_BLK48_H_Stub_T1_N: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 H bridge stub T1 north (greybox, place with block H)";
        model = "\kernel_streets\data\blk48_h_stub_t1_n.p3d";
        kernel_block = "Kernel_Streets_BLK48_H";
        kernel_offset[] = {-18.0, 27.0, 0.0};
    };
    class Kernel_Streets_BLK48_H_Stub_T1_W: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 H bridge stub T1 west (greybox, place with block H)";
        model = "\kernel_streets\data\blk48_h_stub_t1_w.p3d";
        kernel_block = "Kernel_Streets_BLK48_H";
        kernel_offset[] = {-27.0, -6.0, 0.0};
    };
    class Kernel_Streets_BLK48_I: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 I Crossroads (greybox)";
        model = "\kernel_streets\data\blk48_i.p3d";
        // split-off outer parts: {class, offset x, y, z} from this block's centre, same heading
        kernel_parts[] = {
            {"Kernel_Streets_BLK48_I_Stub_T1_E", 27.0, -6.0, 0.0},
            {"Kernel_Streets_BLK48_I_Stub_T1_N", -6.0, 27.0, 0.0},
            {"Kernel_Streets_BLK48_I_Stub_T1_S", 6.0, -27.0, 0.0},
            {"Kernel_Streets_BLK48_I_Stub_T1_W", -27.0, 6.0, 0.0}
        };
    };
    class Kernel_Streets_BLK48_I_Stub_T1_E: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 I bridge stub T1 east (greybox, place with block I)";
        model = "\kernel_streets\data\blk48_i_stub_t1_e.p3d";
        kernel_block = "Kernel_Streets_BLK48_I";
        kernel_offset[] = {27.0, -6.0, 0.0};
    };
    class Kernel_Streets_BLK48_I_Stub_T1_N: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 I bridge stub T1 north (greybox, place with block I)";
        model = "\kernel_streets\data\blk48_i_stub_t1_n.p3d";
        kernel_block = "Kernel_Streets_BLK48_I";
        kernel_offset[] = {-6.0, 27.0, 0.0};
    };
    class Kernel_Streets_BLK48_I_Stub_T1_S: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 I bridge stub T1 south (greybox, place with block I)";
        model = "\kernel_streets\data\blk48_i_stub_t1_s.p3d";
        kernel_block = "Kernel_Streets_BLK48_I";
        kernel_offset[] = {6.0, -27.0, 0.0};
    };
    class Kernel_Streets_BLK48_I_Stub_T1_W: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 I bridge stub T1 west (greybox, place with block I)";
        model = "\kernel_streets\data\blk48_i_stub_t1_w.p3d";
        kernel_block = "Kernel_Streets_BLK48_I";
        kernel_offset[] = {-27.0, 6.0, 0.0};
    };
    class Kernel_Streets_BLK48_J: Kernel_Streets_BLK48_Base
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 J Canyon (greybox)";
        model = "\kernel_streets\data\blk48_j.p3d";
        // split-off outer parts: {class, offset x, y, z} from this block's centre, same heading
        kernel_parts[] = {
            {"Kernel_Streets_BLK48_J_Ramp", 12.0, -27.0, 0.0},
            {"Kernel_Streets_BLK48_J_Stub_T1_W", -27.0, -18.0, 0.0},
            {"Kernel_Streets_BLK48_J_Stub_T2_E", 27.0, -18.0, 0.0},
            {"Kernel_Streets_BLK48_J_Stub_T3_E", 27.0, 6.0, 0.0}
        };
    };
    class Kernel_Streets_BLK48_J_Ramp: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 J main ramp (greybox, place with block J)";
        model = "\kernel_streets\data\blk48_j_ramp.p3d";
        kernel_block = "Kernel_Streets_BLK48_J";
        kernel_offset[] = {12.0, -27.0, 0.0};
    };
    class Kernel_Streets_BLK48_J_Stub_T1_W: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 J bridge stub T1 west (greybox, place with block J)";
        model = "\kernel_streets\data\blk48_j_stub_t1_w.p3d";
        kernel_block = "Kernel_Streets_BLK48_J";
        kernel_offset[] = {-27.0, -18.0, 0.0};
    };
    class Kernel_Streets_BLK48_J_Stub_T2_E: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 J bridge stub T2 east (greybox, place with block J)";
        model = "\kernel_streets\data\blk48_j_stub_t2_e.p3d";
        kernel_block = "Kernel_Streets_BLK48_J";
        kernel_offset[] = {27.0, -18.0, 0.0};
    };
    class Kernel_Streets_BLK48_J_Stub_T3_E: Kernel_Streets_BLK48_PartBase
    {
        scope = 2;
        scopeCurator = 2;
        displayName = "BLK48 J bridge stub T3 east (greybox, place with block J)";
        model = "\kernel_streets\data\blk48_j_stub_t3_e.p3d";
        kernel_block = "Kernel_Streets_BLK48_J";
        kernel_offset[] = {27.0, 6.0, 0.0};
    };
};
