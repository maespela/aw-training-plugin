"""Cut each voiced run into per-sentence clips with tight, click-free edges.
Whisper word times locate each sentence; the edges are then moved to where the audio actually goes quiet,
so no syllable is clipped. Writes audio/<vid>_clips.json {key: [wav, start, end]} and audio/<vid>_cues2.json {key: length}."""
import json, subprocess, sys
import numpy as np
vid = sys.argv[1]; SR = 16000; FR = 160   # 10 ms frames
seg = json.load(open(f"audio/{vid}_runs/segments.json"))
runs = {}
for k, v in seg.items(): runs.setdefault(v[2], []).append(k)
clips, cues = {}, {}
for wav, keys in runs.items():
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, "f4")
    n = len(a) // FR; rms = np.sqrt((a[: n * FR].reshape(n, FR) ** 2).mean(1) + 1e-12)
    thr = max(np.percentile(rms, 95) * 0.03, 1e-4); dur = len(a) / SR
    quiet = rms < thr
    S = [seg[k][0] for k in keys]; E = [seg[k][1] for k in keys]
    for j in range(len(keys)):           # fill any sentence whisper could not place
        if S[j] < 0: S[j] = (E[j - 1] + 0.3) if j else 0.0
    for j in reversed(range(len(keys))):
        if E[j] < 0: E[j] = (S[j + 1] - 0.3) if j + 1 < len(keys) else dur
    fixed = 0
    for j in range(len(keys) - 1):       # whisper sometimes runs one sentence into the next: find the real silence
        if S[j + 1] - E[j] < 0.15:
            f = max(int((E[j] - 0.3) * 100), 0)
            while f < min(int((E[j] + 1.6) * 100), n - 15) and not quiet[f:f + 15].all(): f += 1
            if quiet[f:f + 15].all():
                g = f
                while g < n and quiet[g]: g += 1
                E[j] = f / 100; S[j + 1] = max(g / 100, E[j] + 0.1); fixed += 1
    if fixed: print("  re-split", fixed, "sentence boundaries in", wav)
    for j, k in enumerate(keys):
        lo = (E[j - 1] + 0.02) if j else 0.0; hi = (S[j + 1] - 0.02) if j + 1 < len(keys) else dur
        f = int(S[j] * 100)                 # walk back to the first quiet stretch (80 ms)
        while f > max(int(lo * 100), int((S[j] - 0.5) * 100)) and not quiet[max(f - 8, 0):f].all(): f -= 1
        cs = max(lo, f / 100 - 0.04, 0.0)
        g = int(E[j] * 100)                 # walk forward until 150 ms of quiet (a short dip inside a word is not the end)
        while g < min(int(hi * 100), int((E[j] + 1.3) * 100), n - 15) and not quiet[g:g + 15].all(): g += 1
        ce = min(hi, g / 100 + 0.08, dur)
        clips[k] = [wav, round(cs, 3), round(ce, 3)]; cues[k] = round(ce - cs, 3)
json.dump(clips, open(f"audio/{vid}_clips.json", "w"), indent=0)
json.dump(cues, open(f"audio/{vid}_cues2.json", "w"), indent=0)
old = json.load(open(f"audio/{vid}_cues.json"))
print(vid, len(clips), "clips; speech kept %.0fs of %.0fs (old cue lengths)" % (sum(cues.values()), sum(old[k] for k in cues if k in old)))
