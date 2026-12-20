"""Shared camouflage patterns for the vest texture scripts. Original pattern: no CUP, RHS or BWMod files used."""
import os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
ADDONS = os.path.abspath(os.path.join(HERE, "..", "addons"))
PAA = os.path.join(os.environ.get("A3_TOOLS", r"E:\SteamLibrary\steamapps\common\Arma 3 Tools"), "ImageToPAA", "ImageToPAA.exe")
SIZE = int(os.environ.get("FLECK_SIZE", 2048))    # set before importing to make a larger texture
CELL = SIZE // 16
rng = np.random.default_rng(1990)
yy, xx = np.mgrid[0:SIZE, 0:SIZE]

def noise(wavelength):
    """Tileable smooth noise, zero mean, unit deviation."""
    f = np.fft.fftfreq(SIZE) * SIZE
    r = np.hypot(*np.meshgrid(f, f))
    n = np.fft.ifft2(np.fft.fft2(rng.standard_normal((SIZE, SIZE))) * np.exp(-(r * wavelength / SIZE) ** 2 / 2)).real
    return (n - n.mean()) / n.std()

def dots(count, radii, wavelength, cut):
    """Round spots that clump into solid patches where the field is high and scatter around the edges."""
    field = noise(wavelength)
    p = 1 / (1 + np.exp(-(field - cut) * 5))
    im = Image.new("L", (SIZE, SIZE)); d = ImageDraw.Draw(im)
    xy = rng.integers(0, SIZE, (count, 2))
    keep = rng.random(count) < p[xy[:, 1], xy[:, 0]]
    for x, y in xy[keep]:
        r = rng.uniform(*radii)
        for ox in (-SIZE, 0, SIZE):
            for oy in (-SIZE, 0, SIZE):
                if -r < x + ox < SIZE + r and -r < y + oy < SIZE + r:
                    d.ellipse((x + ox - r, y + oy - r, x + ox + r, y + oy + r), fill=255)
    return np.asarray(im) > 127

# Order and colours matched by eye and measurement to in-game screenshots of BWMod gear; no BWMod files used.
# Texture values are darker and greyer than they look in game: Arma brightens and saturates them.
# layers, bottom to top: colour, spot attempts, spot radius px, patch size px, threshold (higher = less coverage)
CAMOS = {
    "flecktarn": dict(
        hardware=(33, 34, 29), webbing=(40, 42, 34), velcro=(37, 40, 31), ground=(51, 54, 44), layers=[
            ((38, 42, 35), 14000, (6, 16), 260, 0.35),    # dark green
            ((89, 90, 62), 15000, (5, 14), 300, 0.75),    # light green, in speckled clusters
            ((67, 47, 38), 13000, (6, 15), 240, 0.75),    # red-brown
            ((51, 54, 44), 5000, (4, 9), 300, 0.90),      # grey-green specks breaking up the patches
            ((27, 26, 26), 12000, (5, 13), 220, 1.05),    # charcoal
            ((89, 90, 62), 2600, (4, 8), 330, 0.60),      # loose light dots
        ]),
    "tropentarn": dict(
        hardware=(104, 95, 79), webbing=(120, 111, 93), velcro=(110, 102, 85), ground=(142, 131, 112), layers=[
            ((86, 67, 47), 12000, (7, 17), 230, 0.75),    # brown
            ((86, 67, 47), 1800, (6, 11), 330, 0.40),     # loose brown spots
            ((64, 67, 51), 12000, (6, 15), 300, 1.55),    # green, in a few dense clusters
        ]),
    "multitarn": dict(
        hardware=(46, 48, 35), webbing=(58, 60, 40), velcro=(54, 57, 39), ground=(134, 125, 103), layers=[
            ((104, 102, 92), 13000, (7, 17), 280, 0.85),  # grey
            ((60, 66, 47), 12000, (6, 16), 260, 0.75),    # dark green
            ((99, 111, 64), 12000, (6, 16), 240, 0.75),   # light green
            ((78, 63, 42), 11000, (6, 15), 220, 0.75),    # brown
            ((134, 125, 103), 4000, (5, 11), 260, 0.80),  # sand breaking up the patches
            ((152, 147, 129), 1500, (4, 8), 200, 1.10),   # loose pale dots
        ]),
}

def camos():
    """The camouflages named on the command line, or all. Each starts from the same random state, so it can be made alone."""
    global rng
    for name in sys.argv[1:] or CAMOS:
        rng = np.random.default_rng(1990)
        yield name, CAMOS[name]

def pattern(camo, scale=1.0):
    """The flat camo. scale shrinks or grows spots to suit how large the model shows the texture."""
    img = np.empty((SIZE, SIZE, 3), np.float32); img[:] = camo["ground"]
    for colour, count, radii, patch, cut in camo["layers"]:
        img[dots(round(count * (SIZE / 2048) ** 2 / scale ** 2), (radii[0] * scale, radii[1] * scale), patch * scale, cut)] = colour
    return img

def wobble(img, sx=xx):
    """Roughens the spot edges so they read as printed cloth, not perfect circles. sx: source column per pixel."""
    wx, wy = noise(34) * 2.6, noise(34) * 2.6
    return img[(yy + wy).round().astype(int) % SIZE, (sx + wx).round().astype(int) % SIZE]

def webbing(img, rows, colour):
    """Paints plain MOLLE rows. rows: outline points (four corners, or more for a bent strap), stitch positions along the strap."""
    for quad, stitches in rows:
        xs, ys = zip(*quad); upright = max(ys) - min(ys) > max(xs) - min(xs)
        along, across = (yy, xx) if upright else (xx, yy)
        m = Image.new("L", (SIZE, SIZE)); ImageDraw.Draw(m).polygon(quad, fill=255)
        inside = np.asarray(m.filter(ImageFilter.GaussianBlur(0.8)), np.float32)[..., None] / 255
        shadow = np.asarray(m.filter(ImageFilter.GaussianBlur(6)), np.float32)[..., None] / 255
        ribs = np.where((across // 4 + (along // 6) % 2) % 2, 1.08, 0.90).astype(np.float32)
        for pos in stitches:    # each loop bulges a little and dips at its stitching
            ribs *= 1 - 0.30 * np.exp(-((along - pos) / 5.0) ** 2)
        edge = 0.80 + 0.20 * np.clip((shadow[..., 0] - 0.5) / 0.35, 0, 1)
        strap = np.array(colour, np.float32) * (ribs * edge)[..., None]
        img = img * (1 - 0.45 * shadow) * (1 - inside) + strap * inside
    return img

def save(img, name, hole=None):
    """Adds a faint weave and fading, then writes addons/<name>.paa. hole: polygon to leave fully transparent.
    With the variable PREVIEW set to a folder, also saves a PNG there."""
    weave = np.where((xx // 2 + yy // 2) % 2, 1.025, 0.975)
    grain = weave * (1 + 0.02 * noise(1.2) + 0.025 * noise(600))
    img = img * np.tile(grain, (1, img.shape[1] // SIZE))[:img.shape[0], :, None]    # img may be several sheets side by side, or lower than wide
    out = Image.fromarray(img.clip(0, 255).astype(np.uint8)); dst = os.path.join(ADDONS, *name.split("/")) + ".paa"
    if hole:
        alpha = Image.new("L", out.size, 255); ImageDraw.Draw(alpha).polygon(hole, fill=0); out.putalpha(alpha)
    with tempfile.TemporaryDirectory() as t:
        png = os.path.join(t, os.path.basename(name) + ".png"); out.save(png)
        subprocess.run([PAA, png, dst], check=True, capture_output=True)
    if "PREVIEW" in os.environ: out.save(os.path.join(os.environ["PREVIEW"], os.path.basename(name) + ".png"))
    print(os.path.basename(dst), os.path.getsize(dst))
