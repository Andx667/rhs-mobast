"""Sheets for RHS's ACH (2048 px): the Bundeswehr's Gefechtshelm in green (bare model), or with a cover.
Original pattern: no RHS pixels are used, only positions read off its layouts.
Usage: python tools/make_helmet.py [green] [camo ...], all of them by default"""
import sys
import numpy as np
import flecktarn
from flecktarn import SIZE, camos, noise, pattern, save, wobble
from paint import BLACK, COLOUR, box, fuzz, mask, ribs

SHELL, STRAPS = (53, 57, 43), (44, 48, 35)
SCALE = 0.85

BARE = [box(250, 0, 1720, 1330)]
INSIDE = [((1700, 750), (1990, 900), (1970, 1080), (1750, 1200), (1540, 1130), (1510, 960))]
SCREWS = [box(150, 0, 660, 145)]
COVER = [box(0, 0, 1680, 870), box(560, 860, 1090, 1450), box(1030, 860, 1370, 1300)]    # sides, middle, rear pocket
LINER = [box(1330, 600, 2010, 1240)]    # inside of the shell, with the folded edge of the cover around it
LINER_DARK = [((1440, 660), (1600, 625), (1780, 650), (1900, 780), (1945, 950), (1890, 1130), (1760, 1210), (1500, 1200), (1380, 1050), (1370, 900))]
VELCRO = [box(770, 672, 875, 792), box(770, 865, 875, 905), box(1060, 1105, 1130, 1145), box(1265, 1090, 1335, 1130)]
BUCKLES = [box(5, 1465, 110, 1660), box(280, 1525, 370, 1690), box(655, 1620, 750, 1870), box(815, 1655, 890, 1800), box(1020, 1640, 1115, 1840), box(1645, 1705, 1720, 1845)]

def layer(img, shapes, colour, texture=1, blur=1):
    m = mask(shapes, blur); return img * (1 - m) + np.array(colour, np.float32) * texture * m

straps = np.full((SIZE, SIZE, 3), STRAPS, np.float32) * ribs

def cloth(name, camo):
    saturation, brightness = COLOUR[name]
    printed = wobble(pattern(camo, SCALE)); grey = printed.mean(2, keepdims=True)
    return (grey + (printed - grey) * saturation) * brightness

wanted = sys.argv[1:] or ["green", *flecktarn.CAMOS]
if "green" in wanted:
    rough = (1 + 0.05 * noise(3) + 0.012 * noise(60))[..., None]    # rough paint of the shell
    img = layer(layer(layer(layer(straps, BARE, SHELL, rough), INSIDE, BLACK), SCREWS, STRAPS), BUCKLES, BLACK, 1.3)
    save(img.astype(np.float32), "ach/data/ach_bare_green_co")
sys.argv[1:] = [w for w in wanted if w != "green"]
if sys.argv[1:]:
    for name, camo in camos():
        printed = cloth(name, camo)
        img = layer(straps, COVER + LINER, printed)
        img = layer(layer(layer(img, LINER_DARK, BLACK, 0.6, 14), VELCRO, camo["velcro"], fuzz), BUCKLES, BLACK, 1.3)
        save(img.astype(np.float32), f"ach/data/ach_cover_{name}_co")
