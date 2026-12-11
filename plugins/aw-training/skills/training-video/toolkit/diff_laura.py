"""List word differences between the script and Laura's reading (medium.en transcriber), for runs under 0.99.
Usage: python3 diff_laura.py v2"""
import difflib, importlib, json, re, subprocess, sys
import numpy as np
sys.path.insert(0, ".")
from faster_whisper import WhisperModel
vid = sys.argv[1]
V = importlib.import_module("videos." + vid); S = {k: ss for k, t, ss in V.SCENES}
rep = json.load(open(f"audio/{vid}_runs/report.json"))
n = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
m = WhisperModel("medium.en", device="cpu", compute_type="int8")
for run, ratio, dur in rep:
    if ratio >= 0.99: continue
    key, k = run.rsplit("_", 1); k = int(k)
    runs, cur = [], []
    for i, s in enumerate(S[key]):
        if s.startswith("<<hold"):
            if cur: runs.append(cur); cur = []
        else: cur.append(i)
    if cur: runs.append(cur)
    script = [n(w) for i in runs[k] for w in S[key][i].split() if n(w)]
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"audio/{vid}_runs/{run}.wav", "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                                     capture_output=True).stdout, "f4").copy()
    heard = [n(w) for s in m.transcribe(a, language="en", beam_size=5)[0] for w in s.text.split() if n(w)]
    for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, script, heard, autojunk=False).get_opcodes():
        if op != "equal":
            print(f"{run}: {' '.join(script[max(0,a1-3):a2+2])}  ->  heard: {' '.join(heard[b1:b2])}", flush=True)
