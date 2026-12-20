#include "\x\cba\addons\main\script_macros_common.hpp"

// What every vest sets. role: class name, stringtable key and icon name in one
#define VEST_COMMON(role) \
    author = AUTHOR; \
    dlc = QUOTE(PREFIX); \
    displayName = CSTRING(role); \
    picture = QPATHTOF(data\ui\DOUBLES(role,ca).paa)

// Weight and capacity of the MOBAST vests. Goes into ItemInfo.
// Counted from the pouches on the model. Capacity: 40 for the empty carrier, 20 per full-size pouch (magazine, utility, medical,
// drink bladder, row of 40 mm grenades), 10 per small one (hand grenade, radio, pistol magazines, holster, chest pouch).
// Weight: 70 for the empty carrier, plus a fifth of the capacity the pouches add.
#define MOBAST_LOAD(weight,capacity) \
    mass = weight; \
    containerClass = QUOTE(Supply##capacity)

// Armour level III, with the values of the other vests: for vests whose armour differs from that.
#define HIT_LEVEL_III(part) \
    class part { \
        hitpointName = QUOTE(Hit##part); \
        armor = 16; \
        passThrough = 0.3; \
    }
#define MOBAST_ITEMINFO(weight,capacity) \
    descriptionShort = "$STR_A3_SP_AL_III"; \
    class ItemInfo: ItemInfo { \
        MOBAST_LOAD(weight,capacity); \
        class HitpointsProtectionInfo { \
            HIT_LEVEL_III(Chest); \
            HIT_LEVEL_III(Diaphragm); \
            HIT_LEVEL_III(Abdomen); \
            class Body { \
                hitpointName = "HitBody"; \
                passThrough = 0.3; \
            }; \
        }; \
    }
