"""Renders the logos and icons from img/src/*.svg with Microsoft Edge (headless) and converts them for Arma.
Writes img/logo.png, img/logo_ca.paa, img/icon_ca.paa, addons/main/data/icon_ca.paa and workshop/preview.png.
Usage: python tools/make_logos.py (set EDGE if Edge is not in its default folder)"""
import os, subprocess, tempfile
from pathlib import Path
import numpy as np
from PIL import Image
ROOT = Path(__file__).resolve().parents[1]
EDGE = os.environ.get("EDGE", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
PAA = Path(os.environ.get("A3_TOOLS", r"E:\SteamLibrary\steamapps\common\Arma 3 Tools")) / "ImageToPAA" / "ImageToPAA.exe"

def render(svg, size, transparent=False):
    """The SVG as an image of the given size. For a transparent one it is rendered on black and on white, like build_icons.py."""
    def shot(background):
        with tempfile.TemporaryDirectory() as t:
            page, png = Path(t) / "page.html", Path(t) / "shot.png"
            page.write_text(f'<html><body style="margin:0;background:{background}"><img src="{(ROOT / "img" / "src" / svg).as_uri()}" '
                            f'width="{size[0]}" height="{size[1]}" style="display:block"></body></html>')
            subprocess.run([EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", f"--window-size={size[0]},{size[1]}",
                            f"--screenshot={png}", page.as_uri()], check=True, capture_output=True)
            return Image.open(png).convert("RGB").crop((0, 0, *size)).copy()
    if not transparent: return shot("#000")
    black, white = (np.asarray(shot(c), np.float32) for c in ("#000", "#fff"))
    alpha = 1 - (white - black).mean(2) / 255    # what differs between the two is background
    colour = black / np.maximum(alpha, 1 / 255)[..., None]
    return Image.fromarray(np.dstack([colour, alpha * 255]).clip(0, 255).astype(np.uint8), "RGBA")

def paa(im, dst):
    with tempfile.TemporaryDirectory() as t:
        png = Path(t) / (dst.stem + ".png"); im.save(png)
        subprocess.run([str(PAA), str(png), str(dst)], check=True, capture_output=True)
    print(dst.relative_to(ROOT), dst.stat().st_size)

logo = render("logo_2048x1024.svg", (2048, 1024))
logo.save(ROOT / "img" / "logo.png"); paa(logo, ROOT / "img" / "logo_ca.paa")
icon = render("icon_512.svg", (512, 512), transparent=True)
paa(icon, ROOT / "img" / "icon_ca.paa"); paa(icon, ROOT / "addons" / "main" / "data" / "icon_ca.paa")
render("workshop_1024.svg", (1024, 1024)).save(ROOT / "workshop" / "preview.png")
print("img/logo.png, workshop/preview.png")
