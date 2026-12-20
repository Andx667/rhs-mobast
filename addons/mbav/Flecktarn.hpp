// RHS's MBAV: plain carrier (camo), the gear sheet (camo2) in camouflage: our own textures (tools/make_rhs.py).
// Included by CfgWeapons.hpp, before the other camouflages: they inherit from these vests.
    class rhsusf_iotv_ocp_base;
    class rhsusf_mbav: rhsusf_iotv_ocp_base {
        class ItemInfo;
    };
    class GVAR(carrier_flecktarn): rhsusf_mbav {
        VEST_COMMON(carrier_flecktarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_flecktarn_co.paa),
            QPATHTOF(data\mbav_gear_flecktarn_co.paa)
        };
        MOBAST_ITEMINFO(70,40);
    };

    class rhsusf_mbav_light: rhsusf_mbav {
        class ItemInfo;
    };
    class GVAR(light_flecktarn): rhsusf_mbav_light {
        VEST_COMMON(light_flecktarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_flecktarn_co.paa),
            QPATHTOF(data\mbav_gear_flecktarn_co.paa)
        };
        MOBAST_ITEMINFO(88,130);
    };

    class rhsusf_mbav_rifleman: rhsusf_mbav_light {
        class ItemInfo;
    };
    class GVAR(rifleman_flecktarn): rhsusf_mbav_rifleman {
        VEST_COMMON(rifleman_flecktarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_flecktarn_co.paa),
            QPATHTOF(data\mbav_gear_flecktarn_co.paa)
        };
        MOBAST_ITEMINFO(96,170);
    };

    class rhsusf_mbav_mg: rhsusf_mbav_light {
        class ItemInfo;
    };
    class GVAR(machinegunner_flecktarn): rhsusf_mbav_mg {
        VEST_COMMON(machinegunner_flecktarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_flecktarn_co.paa),
            QPATHTOF(data\mbav_gear_flecktarn_co.paa)
        };
        MOBAST_ITEMINFO(94,160);
    };

    class rhsusf_mbav_grenadier: rhsusf_mbav_light {
        class ItemInfo;
    };
    class GVAR(grenadier_flecktarn): rhsusf_mbav_grenadier {
        VEST_COMMON(grenadier_flecktarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_flecktarn_co.paa),
            QPATHTOF(data\mbav_gear_flecktarn_co.paa)
        };
        MOBAST_ITEMINFO(102,200);
    };

    class rhsusf_mbav_medic: rhsusf_mbav_light {
        class ItemInfo;
    };
    class GVAR(medic_flecktarn): rhsusf_mbav_medic {
        VEST_COMMON(medic_flecktarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_flecktarn_co.paa),
            QPATHTOF(data\mbav_gear_flecktarn_co.paa)
        };
        MOBAST_ITEMINFO(98,180);
    };
