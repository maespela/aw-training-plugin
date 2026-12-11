"""Place each sentence clip on its cue (cut sentences skipped) and write audio/<vid>_narration.wav at -16 LUFS."""
import json, subprocess, sys, importlib
import numpy as np
sys.path.insert(0, "."); from cuts import is_cut
SR = 48000; vid = sys.argv[1]
tm = json.load(open(f"timing_{vid}.json")); clips = json.load(open(f"audio/{vid}_clips.json"))
track = np.zeros(int((tm["total"] + 2) * SR), dtype=np.float32); cache = {}
for k, (wav, cs, ce) in clips.items():
    key, i = k.rsplit("_", 1); i = int(i)
    if is_cut(vid, key, i): continue
    if wav not in cache:
        cache[wav] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32)
    c = cache[wav][int(cs * SR): int(ce * SR)].copy(); r = min(int(0.008 * SR), len(c) // 2)
    c[:r] *= np.linspace(0, 1, r); c[-r:] *= np.linspace(1, 0, r)
    s = int(tm["cues"][key][i] * SR); track[s:s + len(c)] += c[: len(track) - s]
track = track[: int(tm["total"] * SR)]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-16:TP=-1.5:LRA=9", "-ar", str(SR), f"audio/{vid}_narration.wav"], input=track.tobytes(), check=True)
print("wrote", f"audio/{vid}_narration.wav", tm["total"])
