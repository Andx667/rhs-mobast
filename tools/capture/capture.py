"""Starts Arma 3 in a window with the dev build, runs the mission that photographs every vest, and quits.
Uses its own profile folder, so the normal Arma profile stays untouched. Run `hemtt dev` first.
Usage: python tools/capture/capture.py OUT_DIR [mission folder]"""
import os, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
ARMA = Path(os.environ.get("A3_DIR", r"E:\SteamLibrary\steamapps\common\Arma 3"))
MODS = ["@CBA_A3", "@RHSUSAF", "@BWMod"]
OPTIONAL = []
TIMEOUT = 1200

out = Path(sys.argv[1]).resolve(); out.mkdir(parents=True, exist_ok=True)
mission = Path(sys.argv[2] if len(sys.argv) > 2 else Path(__file__).parent / "rmb_capture.VR").resolve()
mods = [str(ARMA / "!Workshop" / m) for m in MODS + [o for o in OPTIONAL if (ARMA / "!Workshop" / o).is_dir()]] + [str(ROOT / ".hemttout" / "dev")]
for m in mods:
    if not os.path.isdir(m): sys.exit(f"Mod folder not found: {m}")
(out / "autotest.cfg").write_text(f'class TestMissions {{\n    class Capture {{\n        campaign = "";\n        mission = "{mission}";\n    }};\n}};\n')
(out / "video.cfg").write_text("language=\"English\";\nwindowed=1;\nwinWidth=1600;\nwinHeight=900;\nwinX=40;\nwinY=40;\nrefresh=60;\nrenderWidth=1600;\nrenderHeight=900;\nmultiSampleCount=8;\nvsync=0;\n")
args = [str(ARMA / "arma3_x64.exe"), "-window", "-noSplash", "-skipIntro", "-noPause", "-noPauseAudio", "-showScriptErrors", "-noLauncher", "-world=empty",
        f"-profiles={out}", "-name=capture", f"-cfg={out / 'video.cfg'}", f"-autotest={out / 'autotest.cfg'}", "-mod=" + ";".join(mods)]
p = subprocess.Popen(args, cwd=ARMA)
print("Arma started, process", p.pid, flush=True)
try: print("Arma ended with code", p.wait(TIMEOUT))
except subprocess.TimeoutExpired: p.kill(); sys.exit(f"No result after {TIMEOUT} s, Arma stopped")
