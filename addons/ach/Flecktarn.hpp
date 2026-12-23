// RHS's ACH with fabric cover, in our own Flecktarn sheet (tools/make_helmet.py), RHS's black front mount and headset.
// Included by CfgWeapons.hpp, before Tropentarn and Multitarn: they inherit from these helmets.
    class rhsusf_ach_helmet_ocp;
    class GVAR(plain_flecktarn): rhsusf_ach_helmet_ocp {
        VEST_COMMON(plain_flecktarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\ach_cover_flecktarn_co.paa),
            "\rhsusf\addons\rhsusf_infantry\gear\head\data\rhs_helmet_ach_acc_co.paa"
        };
    };

    class rhsusf_ach_helmet_headset_ocp;
    class GVAR(headset_flecktarn): rhsusf_ach_helmet_headset_ocp {
        VEST_COMMON(headset_flecktarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\ach_cover_flecktarn_co.paa),
            "\rhsusf\addons\rhsusf_infantry\gear\head\data\rhs_helmet_ach_acc_co.paa"
        };
    };
