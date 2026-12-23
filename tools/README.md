# Tools

Python 3.12 with `numpy` and `pillow`, and Arma 3 Tools for `ImageToPAA` (set `A3_TOOLS` if they aren't in the default folder of `flecktarn.py`).

| Script | What it does |
| --- | --- |
| `make_rhs.py [CAMO ...]` | MBAV: carrier with camouflaged cummerbund and front pouches and the flag, gear sheet |
| `make_helmet.py [green] [CAMO ...]` | The Gefechtshelm on RHS's ACH |
| `make_logos.py` | Logo, icons and Workshop preview from `img/src/*.svg`, rendered with Microsoft Edge (set `EDGE` if it isn't in its default folder) |
| `flecktarn.py` | The three patterns with their colours, and the painting functions all of them use. The same as in CUP MOBAST: change both |
| `paint.py` | Steingrau-Oliv, MOLLE rows, black and olive gear, the flag patch: taken from CUP MOBAST's `make_ciras.py` |
| `make_grids.py OUT_DIR` | Numbered test grids for reading a new model's UV layout in game |
| `capture/capture.py OUT_DIR` | Starts Arma 3 with the dev build and photographs every vest, front and back |
| `capture/build_icons.py OUT_DIR` | Turns those photos into the inventory pictures and two overview sheets. Add `--sheets-only` to keep the inventory pictures as they are |
| `capture/capture.py OUT_DIR tools/capture/rmb_gallery.Stratis` | The outdoor pictures for `img/gallery_*.jpg` (needs BWMod) |
| `show_vests.sqf` | For the debug console: all vests of one camouflage on soldiers |
| `config_style_checker.py`, `stringtable_validator.py` | The CI checks |

## After changing a texture

1. `python tools/make_rhs.py`. Without a name (`flecktarn`, `tropentarn`, `multitarn`) it makes every camouflage. Set the variable `PREVIEW` to a folder to get PNGs as well
2. `hemtt dev`
3. `python tools/capture/capture.py OUT_DIR`, then `python tools/capture/build_icons.py OUT_DIR --sheets-only`, and look at `OUT_DIR/overview_front.png` and `overview_back.png`
4. For new inventory pictures, run `build_icons.py` without `--sheets-only`

## Reading a new model's layout

1. `python tools/make_grids.py SOME_DIR` and copy the grids into a temporary addon
2. Give each texture slot of the vests its own grid, build, and photograph them with `capture.py`
3. Each grid shows its slot by letter and the place by column and row: read off which parts of the texture the model uses, then remove the temporary addon
