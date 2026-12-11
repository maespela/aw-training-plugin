# Snapshot chosen (scene, sentence) pairs into one sheet. usage: pick.py vid name k:i,k:i...
import sys, json, subprocess, importlib
from script_units import est
import os as _os, json as _json
_real = _json.load(open(f'audio/{__import__("sys").argv[1]}_cues.json')) if _os.path.exists(f'audio/{__import__("sys").argv[1]}_cues.json') else {}
def dur(k, i, s): return _real.get(f'{k}_{i:02d}', est(s))
from PIL import Image, ImageDraw
vid, name, spec = sys.argv[1], sys.argv[2], sys.argv[3]
V = importlib.import_module("videos." + vid); SS = {k: s for k, t, s in V.SCENES}
d = json.load(open(f"timing_{vid}.json"))["cues"]
pairs = [(p.split(":")[0], int(p.split(":")[1])) for p in spec.split(",")]
ts = [round(d[k][i] + dur(k, i, SS[k][i]) - 0.1, 2) for k, i in pairs]
subprocess.run(["timeout","115","python3","snap.py",vid,f"snaps/pk",",".join(map(str,ts))], check=True)
n = len(ts); rows = (n + 1)//2
c = Image.new("RGB", (1920, 540*rows), "white")
for j in range(n):
    im = Image.open(f"snaps/pk_{j:02d}.png").resize((960, 540)); ImageDraw.Draw(im).text((10, 520), f"{pairs[j]}", fill="red")
    c.paste(im, ((j%2)*960, (j//2)*540))
c.save(f"snaps/{name}.jpg", quality=85)
