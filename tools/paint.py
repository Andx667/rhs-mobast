"""Painting functions of the vest texture scripts, taken from cup-mobast's make_ciras.py.
As in the Bundeswehr, the carrier is plain Steingrau-Oliv (RAL 7013) and everything attached to it has the camouflage.
Positions are in pixels of a VIEW px wide view of the texture (2048: the size of RHS's own textures)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from flecktarn import SIZE, webbing, xx, yy
VIEW = 2048
COLOUR = dict(flecktarn=(1.0, 0.85), tropentarn=(1.0, 0.79), multitarn=(0.95, 0.78))    # saturation, brightness
OLIVE = (56, 55, 47)    # RAL 7013, darker and greyer than the goal, as Arma brightens and saturates it
BLACK, RED, OCHRE = (24, 25, 24), (50, 25, 22), (68, 57, 34)
# subdued German flag: black, middle and lower stripe, rim, letters. The same patch on every camouflage
FLAG = dict(black=(23, 24, 20), middle=(47, 42, 24), lower=(73, 72, 60), rim=(64, 63, 51))

def box(x1, y1, x2, y2): return ((x1, y1), (x2, y1), (x2, y2), (x1, y2))
def row(x1, y1, x2, y2, *stitches): return box(x1, y1, x2, y2), stitches
def bent(height, stitches, *top):
    """Strap that follows the points of its top edge."""
    return (*top, *((x, y + height) for x, y in reversed(top))), stitches

def scaled(points): return [(x * SIZE / VIEW, y * SIZE / VIEW) for x, y in points]

def mask(shapes, blur=1):
    m = Image.new("L", (SIZE, SIZE)); d = ImageDraw.Draw(m)
    for s in shapes: d.polygon(scaled(s), fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(blur)), np.float32)[..., None] / 255

def flag(img, corners, turned=False, light=1):
    """Sews on a woven patch: black, brown and grey-olive stripe with a dark 'DEU', dark line and stitched rim around it."""
    x1, y1, x2, y2 = (v * SIZE / VIEW for v in corners); w, h, big = round(x2 - x1), round(y2 - y1), 8
    if turned: w, h = h, w
    patch = Image.new("RGB", (w * big, h * big), FLAG["rim"]); d = ImageDraw.Draw(patch)
    rim = round(h * big * 0.06); line = max(big, rim // 3); stripe = (h * big - 2 * rim) / 3
    d.rectangle((rim, rim, w * big - rim, h * big - rim), fill=FLAG["black"])
    for i, colour in ((1, "middle"), (2, "lower")):
        d.rectangle((rim + line, rim + i * stripe, w * big - rim - line, rim + (i + 1) * stripe - (line if i == 2 else 0)), fill=FLAG[colour])
    font = ImageFont.truetype("arialbd.ttf", round(stripe * 1.12))
    for dx, letter in ((-0.175, "D"), (0, "E"), (0.175, "U")):
        d.text((w * big * (0.5 + dx), h * big / 2), letter, font=font, fill=FLAG["black"], anchor="mm")
    for x in range(rim, w * big - rim, 5 * big):    # seam
        for y in (rim / 2, h * big - rim / 2): d.line((x, y, x + 3 * big, y), fill=FLAG["lower"], width=big)
    px = np.asarray(patch.resize((w, h), Image.LANCZOS), np.float32)
    px = px * np.where((xx[:h, :w] + yy[:h, :w]) % 4 < 2, 1.05, 0.95)[..., None]    # twill
    px *= light
    if turned: px, w, h = np.rot90(px, -1 if turned == "clockwise" else 1), h, w    # turned: True (counter-clockwise) or "clockwise"
    x, y = round(x1), round(y1)
    img = img * (1 - 0.4 * mask([box(*corners)], 4))
    img[y:y + h, x:x + w] = px
    return img

fuzz = np.random.default_rng(7).normal(1, 0.09, (SIZE, SIZE, 1)).astype(np.float32)
ribs = np.where((yy // 4 + (xx // 6) % 2) % 2, 1.08, 0.90).astype(np.float32)[..., None]
def paint(cloth, part, light=1):
    """One sheet or half: cloth everywhere, then gear, webbing and flag. light: factor for the fixed colours."""
    img = cloth
    for key, colour, texture in (("black", BLACK, 1), ("hardware", OLIVE, 0.85), ("red", RED, 1), ("ochre", OCHRE, 1), ("webbing", OLIVE, ribs),
                                 ("zips", OLIVE, 0.55), ("velcro", OLIVE, 0.9 * fuzz)):
        if key in part:
            m = mask(part[key])
            img = img * (1 - m) + np.array(colour, np.float32) * light * texture * m
    img = webbing(img, [(scaled(q), [s * SIZE / VIEW for s in st]) for q, st in part.get("rows", [])], cloth * 1.05)
    if "flag" in part: img = flag(img, part["flag"], part.get("turned", False), light)
    return img.astype(np.float32)

