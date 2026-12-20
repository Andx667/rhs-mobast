"""Turns the photos from capture.py into the inventory pictures (addons/<carrier>/data/ui/<role>_ca.paa) and two overview sheets.
Each view was taken against black and against white: what differs between the two is background, so the vest can be cut out cleanly.
Usage: python tools/capture/build_icons.py OUT_DIR [--sheets-only]"""
import os, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parents[2]
PAA = Path(os.environ.get("A3_TOOLS", r"E:\SteamLibrary\steamapps\common\Arma 3 Tools")) / "ImageToPAA" / "ImageToPAA.exe"
SIZE = 256    # like the CUP MOBAST pictures
GAMMA = 0.75    # brightens the pictures, which are small and sit on a dark inventory

def cutout(shots, name, view):
    black, white = (np.asarray(Image.open(shots / f"{name}_{view}_{shade}.png").convert("RGB"), np.float32) for shade in ("black", "white"))
    base_black, base_white = black[:20, :20].mean((0, 1)), white[:20, :20].mean((0, 1))    # a corner, always background
    alpha = 1 - ((white - black) / (base_white - base_black)).mean(2).clip(0, 1)
    alpha = ((alpha - 0.04) / 0.92).clip(0, 1)
    colour = (black - base_black * (1 - alpha[..., None])) / np.maximum(alpha, 0.05)[..., None]
    im = Image.fromarray(np.dstack([colour.clip(0, 255), alpha * 255]).astype(np.uint8), "RGBA")
    return im.crop(im.getchannel("A").point(lambda a: 255 * (a > 40)).getbbox())

def fit(im, size, margin):
    im = im.convert("RGBa")    # premultiplied, so the edges don't pick up a dark rim when shrinking
    k = (size - 2 * margin) / max(im.size)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS).convert("RGBA")
    out = Image.new("RGBA", (size, size)); out.paste(im, ((size - im.width) // 2, (size - im.height) // 2)); return out

out = Path(sys.argv[1]); shots = next(out.rglob("rmb_*_black.png")).parent
names = sorted({p.name.rsplit("_", 2)[0] for p in shots.glob("rmb_*_black.png")})
for view in ("front", "back"):
    sheet = Image.new("RGB", (8 * 300, -(-len(names) // 8) * 330), (120, 122, 126)); d = ImageDraw.Draw(sheet)
    for i, name in enumerate(names):
        im = cutout(shots, name, view); _, carrier, role = name.split("_", 2); x, y = i % 8 * 300, i // 8 * 330
        big = fit(im, 300, 6); sheet.paste(big, (x, y), big); d.text((x + 8, y + 306), name, fill=(255, 255, 255))
        if view == "front" and "--sheets-only" not in sys.argv:
            folder = ROOT / "addons" / carrier / "data" / "ui"; folder.mkdir(parents=True, exist_ok=True)
            png = out / f"{role}_ca.png"; icon = np.asarray(fit(im, SIZE, 2)).copy()
            icon[..., :3] = 255 * (icon[..., :3] / 255) ** GAMMA; Image.fromarray(icon, "RGBA").save(png)
            subprocess.run([PAA, png, folder / f"{role}_ca.paa"], check=True, capture_output=True); png.unlink()
    sheet.save(out / f"overview_{view}.png")
print(len(names), "vests")
