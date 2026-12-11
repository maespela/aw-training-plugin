"""Transcribe every kept sentence clip on its own and flag any whose first or last word is missing (a clipped edge)."""
import json, re, subprocess, sys, importlib
import numpy as np
sys.path.insert(0, "."); from cuts import is_cut
from faster_whisper import WhisperModel
vid = sys.argv[1]; V = importlib.import_module("videos." + vid); S = {k: ss for k, t, ss in V.SCENES}
n = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=1)
clips = json.load(open(f"audio/{vid}_clips.json")); cache = {}; bad = 0
for k, (wav, cs, ce) in clips.items():
    key, i = k.rsplit("_", 1); i = int(i)
    if is_cut(vid, key, i): continue
    if wav not in cache: cache[wav] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, "f4")
    a = np.concatenate([np.zeros(4000, "f4"), cache[wav][int(cs*16000):int(ce*16000)], np.zeros(4000, "f4")])
    h = [n(w) for s in m.transcribe(a, language="en", beam_size=3)[0] for w in s.text.split() if n(w)]
    sw = [n(w) for w in S[key][i].split() if n(w)]
    if not h or (sw[0] not in h[:3]) or (sw[-1] not in h[-3:]):
        bad += 1; print(f"{k}: script [{' '.join(sw[:3])} ... {' '.join(sw[-3:])}]  heard [{' '.join(h[:3])} ... {' '.join(h[-3:])}]", flush=True)
print(vid, "clips flagged", bad)
