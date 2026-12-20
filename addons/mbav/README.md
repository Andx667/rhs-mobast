# rmb_mbav

6 versions of RHS's MBAV (`rhsusf_mbav*`, from RHSUSAF) in three camouflages, one file each (`Flecktarn.hpp`, `Tropentarn.hpp`, `Multitarn.hpp`). Tropentarn and Multitarn inherit from the Flecktarn vests.

| Version | RHS vest | Pouches |
| --- | --- | --- |
| `carrier` | `rhsusf_mbav` | none |
| `light` | `rhsusf_mbav_light` | three magazine pouches, admin pouch, side pouch |
| `rifleman` | `rhsusf_mbav_rifleman` | magazine pouches, radio, side pouches |
| `machinegunner` | `rhsusf_mbav_mg` | two large pouches, admin pouch, side pouches, back pouch |
| `grenadier` | `rhsusf_mbav_grenadier` | row of 40 mm grenades, magazine pouches, radio, side pouches |
| `medic` | `rhsusf_mbav_medic` | medic pouch, admin pouch, magazine pouches, radio, side pouches |

RHS's other MBAV vests inherit from `rhsusf_mbav_light`, which itself inherits from `rhsusf_mbav` and that from `rhsusf_iotv_ocp_base`; the declarations in `Flecktarn.hpp` follow that chain.

The textures in `data/` are our own, made by `tools/make_rhs.py`:

- `mbav_carrier_<camo>_co.paa` (`camo`): the carrier in plain Steingrau-Oliv, with the cummerbund (which also forms the lower front) and the front magazine pouches in camouflage, and the subdued German flag on the upper chest. The front panel lies turned on the sheet, so the flag patch is turned as well.
- `mbav_gear_<camo>_co.paa` (`camo2`): all other pouches and the radio.
