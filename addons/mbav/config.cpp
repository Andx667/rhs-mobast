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
            QGVAR(carrier_flecktarn),
            QGVAR(light_flecktarn),
            QGVAR(rifleman_flecktarn),
            QGVAR(machinegunner_flecktarn),
            QGVAR(grenadier_flecktarn),
            QGVAR(medic_flecktarn),
            QGVAR(carrier_tropentarn),
            QGVAR(light_tropentarn),
            QGVAR(rifleman_tropentarn),
            QGVAR(machinegunner_tropentarn),
            QGVAR(grenadier_tropentarn),
            QGVAR(medic_tropentarn),
            QGVAR(carrier_multitarn),
            QGVAR(light_multitarn),
            QGVAR(rifleman_multitarn),
            QGVAR(machinegunner_multitarn),
            QGVAR(grenadier_multitarn),
            QGVAR(medic_multitarn)
        };
        VERSION_CONFIG;
    };
};

#include "CfgWeapons.hpp"
