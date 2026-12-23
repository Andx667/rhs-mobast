// RHS's ACH, the RHS helmet closest to the Bundeswehr's Gefechtshelm: same full cut, but without rails.
// Bare model with our own green sheet (tools/make_helmet.py), RHS's black front mount and headset.
    class rhsusf_ach_bare;
    class GVAR(plain_green): rhsusf_ach_bare {
        VEST_COMMON(plain_green);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\ach_bare_green_co.paa),
            "\rhsusf\addons\rhsusf_infantry\gear\head\data\rhs_helmet_ach_acc_co.paa"
        };
    };

    class rhsusf_ach_bare_headset;
    class GVAR(headset_green): rhsusf_ach_bare_headset {
        VEST_COMMON(headset_green);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\ach_bare_green_co.paa),
            "\rhsusf\addons\rhsusf_infantry\gear\head\data\rhs_helmet_ach_acc_co.paa"
        };
    };
