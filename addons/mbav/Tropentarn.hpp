// The same vests in Tropentarn: our own textures (tools/make_rhs.py).
// Included by CfgWeapons.hpp. Each inherits from its Flecktarn version.
    class GVAR(carrier_tropentarn): GVAR(carrier_flecktarn) {
        VEST_COMMON(carrier_tropentarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_tropentarn_co.paa),
            QPATHTOF(data\mbav_gear_tropentarn_co.paa)
        };
    };

    class GVAR(light_tropentarn): GVAR(light_flecktarn) {
        VEST_COMMON(light_tropentarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_tropentarn_co.paa),
            QPATHTOF(data\mbav_gear_tropentarn_co.paa)
        };
    };

    class GVAR(rifleman_tropentarn): GVAR(rifleman_flecktarn) {
        VEST_COMMON(rifleman_tropentarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_tropentarn_co.paa),
            QPATHTOF(data\mbav_gear_tropentarn_co.paa)
        };
    };

    class GVAR(machinegunner_tropentarn): GVAR(machinegunner_flecktarn) {
        VEST_COMMON(machinegunner_tropentarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_tropentarn_co.paa),
            QPATHTOF(data\mbav_gear_tropentarn_co.paa)
        };
    };

    class GVAR(grenadier_tropentarn): GVAR(grenadier_flecktarn) {
        VEST_COMMON(grenadier_tropentarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_tropentarn_co.paa),
            QPATHTOF(data\mbav_gear_tropentarn_co.paa)
        };
    };

    class GVAR(medic_tropentarn): GVAR(medic_flecktarn) {
        VEST_COMMON(medic_tropentarn);
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\mbav_carrier_tropentarn_co.paa),
            QPATHTOF(data\mbav_gear_tropentarn_co.paa)
        };
    };
