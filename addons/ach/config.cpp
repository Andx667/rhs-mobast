#include "script_component.hpp"

class CfgPatches {
    class ADDON {
        name = COMPONENT_NAME;
        author = AUTHOR;
        url = "https://github.com/Andx667/rhs-mobast";
        requiredVersion = REQUIRED_VERSION;
        requiredAddons[] = {"rmb_main", "rhsusf_c_troops"};
        units[] = {};
        weapons[] = {
            QGVAR(plain_green),
            QGVAR(headset_green),
            QGVAR(plain_flecktarn),
            QGVAR(headset_flecktarn),
            QGVAR(plain_tropentarn),
            QGVAR(headset_tropentarn),
            QGVAR(plain_multitarn),
            QGVAR(headset_multitarn)
        };
        VERSION_CONFIG;
    };
};

#include "CfgWeapons.hpp"
