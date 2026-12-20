# rmb_main

The mod's base addon: every other addon requires it.

- `config.cpp`: the `CfgPatches` entry the others list in `requiredAddons[]`, and the `CfgMods` entry behind the vests' `dlc`, so the arsenal shows this mod's icon instead of RHS's.
- `script_mod.hpp`: prefix (`rmb`), mod name, author and the minimum Arma version.
- `script_version.hpp`: the version, bumped only for releases.
- `script_macros.hpp`: CBA's common macros (needed for building only), `VEST_COMMON(role)` with the entries every vest sets, and `MOBAST_ITEMINFO(weight,capacity)` for armour level III with weight and capacity counted from the pouches.
