"""Textures for RHS: USAF's MBAV. As in the Bundeswehr, the carrier is plain Steingrau-Oliv (RAL 7013) and everything
attached to it has the camouflage, like the band around the stomach of the real MOBAST. Original pattern: no RHS pixels
are used, only positions read off RHS's own layouts (2048 px, see paint.VIEW) and off numbered test grids photographed in
game (tools/make_grids.py).

Sheets and where they show (from the grid test):
- carrier (RHS's mbav_tan): front and back plate bags, shoulder straps. Plain. Two parts of it get the camouflage:
  the front magazine pouches (upper right quarter) and the cummerbund, which also forms the lower front (left strip).
  The front panel lies turned on the sheet: x runs up the chest, y to the right. The flag sits on the upper chest.
- gear (RHS's mbav_gear): radio, admin and side pouches, the back pouch. Camouflage.
Usage: python tools/make_rhs.py [camo ...], all of them by default"""
import numpy as np
from flecktarn import SIZE, camos, pattern, save, wobble
from paint import COLOUR, OLIVE, box, mask, paint, row

POUCH_SCALE = 0.85

def rows(x1, x2, tops, h, *st): return [row(x1, y, x2, y + h, *st) for y in tops]
def columns(lefts, w, y1, y2): return [row(x, y1, x + w, y2) for x in lefts]

CAMO_PARTS = [box(990, 0, 1950, 730),    # front magazine pouches
              box(0, 120, 500, 2048)]    # cummerbund and lower front
CARRIER = dict(
    rows=columns((150, 225, 330), 55, 270, 890) + columns((150, 225, 330), 55, 910, 1390) + columns((95, 215, 330), 55, 1400, 2000)
        + rows(1310, 1790, (1290, 1350, 1410, 1530), 40) + rows(1250, 1880, (1680, 1780, 1900), 40),
    flag=(650, 1211, 750, 1381), turned="clockwise")    # upper chest, right of the admin pouch
GEAR = dict(
    black=[box(610, 1000, 900, 1250), box(1260, 1030, 1720, 1250), box(1580, 0, 2048, 480), box(1600, 280, 1800, 480), box(1500, 540, 1800, 1000),
           box(0, 1260, 640, 1400), box(0, 1780, 420, 2048), box(1440, 1290, 1700, 1345), box(1290, 220, 1440, 660),
           box(1925, 1965, 2045, 2040)],                  # the last: RHS's US flag, a part the MBAV models don't show
    hardware=[box(1170, 60, 1380, 200), box(1640, 1350, 1730, 1440)],
    ochre=[box(900, 1000, 1000, 1250)])                   # torch

def cloth(name, camo, scale):
    saturation, brightness = COLOUR[name]
    printed = wobble(pattern(camo, scale)); grey = printed.mean(2, keepdims=True)
    return (grey + (printed - grey) * saturation) * brightness

olive = np.full((SIZE, SIZE, 3), OLIVE, np.float32)
camo_parts = mask(CAMO_PARTS, 4)
for name, camo in camos():
    printed = cloth(name, camo, POUCH_SCALE)
    save(paint(printed, GEAR), f"mbav/data/mbav_gear_{name}_co")
    save(paint(olive * (1 - camo_parts) + printed * camo_parts, CARRIER), f"mbav/data/mbav_carrier_{name}_co")
