// The same helmets in Tropentarn. Included by CfgWeapons.hpp; each inherits from its Flecktarn version.
    class GVAR(plain_tropentarn): GVAR(plain_flecktarn) {
        VEST_COMMON(plain_tropentarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\ach_cover_tropentarn_co.paa),
            "\rhsusf\addons\rhsusf_infantry\gear\head\data\rhs_helmet_ach_acc_co.paa"
        };
    };

    class GVAR(headset_tropentarn): GVAR(headset_flecktarn) {
        VEST_COMMON(headset_tropentarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\ach_cover_tropentarn_co.paa),
            "\rhsusf\addons\rhsusf_infantry\gear\head\data\rhs_helmet_ach_acc_co.paa"
        };
    };
