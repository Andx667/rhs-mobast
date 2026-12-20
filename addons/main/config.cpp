#include "script_component.hpp"

class CfgPatches {
    class ADDON {
        name = COMPONENT_NAME;
        author = AUTHOR;
        url = "https://github.com/Andx667/rhs-mobast";
        requiredVersion = REQUIRED_VERSION;
        requiredAddons[] = {"rhsusf_c_troops"};
        units[] = {};
        weapons[] = {};
        VERSION_CONFIG;
    };
};

// The vests' dlc entry points here, so the arsenal shows this mod's icon instead of RHS's
class CfgMods {
    class PREFIX {
        dir = "@rmb";
        name = QUOTE(MOD_NAME);
        author = AUTHOR;
        picture = "\z\rmb\addons\main\data\icon_ca.paa";
        logo = "\z\rmb\addons\main\data\icon_ca.paa";
        logoOver = "\z\rmb\addons\main\data\icon_ca.paa";
        logoSmall = "\z\rmb\addons\main\data\icon_ca.paa";
        hidePicture = 1;
        hideName = 1;
        actionName = "GitHub";
        action = "https://github.com/Andx667/rhs-mobast";
        description = "The Bundeswehr's MOBAST vest system, recreated with the MBAV of RHS: USAF in Flecktarn, Tropentarn and Multitarn.";
    };
};
