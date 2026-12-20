// The same vests in Multitarn: our own textures (tools/make_rhs.py).
// Included by CfgWeapons.hpp. Each inherits from its Flecktarn version.
    class GVAR(carrier_multitarn): GVAR(carrier_flecktarn) {
        VEST_COMMON(carrier_multitarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_multitarn_co.paa),
            QPATHTOF(data\mbav_gear_multitarn_co.paa)
        };
    };

    class GVAR(light_multitarn): GVAR(light_flecktarn) {
        VEST_COMMON(light_multitarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_multitarn_co.paa),
            QPATHTOF(data\mbav_gear_multitarn_co.paa)
        };
    };

    class GVAR(rifleman_multitarn): GVAR(rifleman_flecktarn) {
        VEST_COMMON(rifleman_multitarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_multitarn_co.paa),
            QPATHTOF(data\mbav_gear_multitarn_co.paa)
        };
    };

    class GVAR(machinegunner_multitarn): GVAR(machinegunner_flecktarn) {
        VEST_COMMON(machinegunner_multitarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_multitarn_co.paa),
            QPATHTOF(data\mbav_gear_multitarn_co.paa)
        };
    };

    class GVAR(grenadier_multitarn): GVAR(grenadier_flecktarn) {
        VEST_COMMON(grenadier_multitarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_multitarn_co.paa),
            QPATHTOF(data\mbav_gear_multitarn_co.paa)
        };
    };

    class GVAR(medic_multitarn): GVAR(medic_flecktarn) {
        VEST_COMMON(medic_multitarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_multitarn_co.paa),
            QPATHTOF(data\mbav_gear_multitarn_co.paa)
        };
    };
