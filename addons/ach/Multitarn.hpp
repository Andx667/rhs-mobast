// The same helmets in Multitarn. Included by CfgWeapons.hpp; each inherits from its Flecktarn version.
    class GVAR(plain_multitarn): GVAR(plain_flecktarn) {
        VEST_COMMON(plain_multitarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\ach_cover_multitarn_co.paa),
            "\rhsusf\addons\rhsusf_infantry\gear\head\data\rhs_helmet_ach_acc_co.paa"
        };
    };

    class GVAR(headset_multitarn): GVAR(headset_flecktarn) {
        VEST_COMMON(headset_multitarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\ach_cover_multitarn_co.paa),
            "\rhsusf\addons\rhsusf_infantry\gear\head\data\rhs_helmet_ach_acc_co.paa"
        };
    };
