"""Numbered test grids for reading a model's UV layout in-game. One tinted grid per texture slot
(A, B, ...): the letter shows the slot, the column/row label the place, the arrow which way is up.
Usage: python tools/make_grids.py OUT_DIR. Only for laying out a new vest; keep the grids out of the mod."""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1]
PAA = os.path.join(os.environ.get("A3_TOOLS", r"E:\SteamLibrary\steamapps\common\Arma 3 Tools"), "ImageToPAA", "ImageToPAA.exe")
SIZE, N = 2048, 16
TINTS = [(225, 95, 85), (95, 165, 230), (110, 195, 110), (235, 190, 70), (180, 120, 215), (80, 200, 195), (240, 140, 60), (200, 200, 200)]
C = SIZE // N
small = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 44)
tag = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 30)
for slot, tint in enumerate(TINTS):
    im = Image.new("RGB", (SIZE, SIZE)); d = ImageDraw.Draw(im); letter = chr(65 + slot)
    for y in range(N):
        for x in range(N):
            k = 1.0 if (x + y) % 2 else 0.72
            box = (x * C, y * C, (x + 1) * C - 1, (y + 1) * C - 1)
            d.rectangle(box, fill=tuple(int(c * k) for c in tint), outline=(0, 0, 0), width=2)
            cx = x * C + C // 2
            d.polygon([(cx, y * C + 6), (cx - 12, y * C + 26), (cx + 12, y * C + 26)], fill=(0, 0, 0))
            d.text((cx, y * C + 64), f"{chr(65 + x)}{y + 1}", font=small, fill=(0, 0, 0), anchor="mm")
            d.text((cx, y * C + 106), letter * 2, font=tag, fill=(255, 255, 255), anchor="mm")
    with tempfile.TemporaryDirectory() as t:
        png = os.path.join(t, "g.png"); im.save(png)
        dst = os.path.abspath(os.path.join(OUT, f"grid_{letter.lower()}_co.paa"))
        subprocess.run([PAA, png, dst], check=True, capture_output=True)
    if slot == 0: im.resize((1024, 1024)).save(os.path.join(os.environ["PREVIEW"], "grid.png")) if "PREVIEW" in os.environ else None
    print(os.path.basename(dst), os.path.getsize(dst))
