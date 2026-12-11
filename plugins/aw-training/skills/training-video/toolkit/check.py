# Snapshot every sentence end of the given scenes and tile into labelled sheets.
import sys, json, subprocess, glob, os, importlib
from script_units import est
import os as _os, json as _json
_real = _json.load(open(f'audio/{__import__("sys").argv[1]}_cues.json')) if _os.path.exists(f'audio/{__import__("sys").argv[1]}_cues.json') else {}
def dur(k, i, s): return _real.get(f'{k}_{i:02d}', est(s))
vid = sys.argv[1]; V = importlib.import_module("videos." + vid)
d = json.load(open(f"timing_{vid}.json")); ts = []
keys = sys.argv[2].split(",") if len(sys.argv) > 2 else [k for k, t, s in V.SCENES if s]
for k, t, ss in V.SCENES:
    if k in keys:
        for i, c in enumerate(d["cues"][k]): ts.append(round(c + dur(k, i, ss[i]) - 0.1, 2))
os.makedirs("snaps", exist_ok=True)
for f in glob.glob(f"snaps/{vid}_*"): os.remove(f)
for j in range(0, len(ts), 30):
    subprocess.run(["timeout","115","python3","snap.py",vid,f"snaps/{vid}_{j//30}",",".join(map(str,ts[j:j+30]))], check=True)
from PIL import Image, ImageDraw
fs = sorted(glob.glob(f"snaps/{vid}_*_*.png"))
for j in range(0, len(fs), 6):
    c = Image.new("RGB", (1920, 1620), "white")
    for i, f in enumerate(fs[j:j+6]):
        im = Image.open(f).resize((960, 540)); dr = ImageDraw.Draw(im); dr.text((10, 520), os.path.basename(f), fill="red"); c.paste(im, ((i%2)*960, (i//2)*540))
    c.save(f"snaps/{vid}_sheet{j//6}.jpg", quality=85)
print(len(ts), "frames,", (len(fs)+5)//6, "sheets")
