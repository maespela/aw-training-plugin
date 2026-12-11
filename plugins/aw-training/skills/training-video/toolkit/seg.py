"""Sentence start/end times inside each voiced run, from word timings. Writes audio/<vid>_runs/segments.json"""
import difflib, importlib, json, re, subprocess, sys
import numpy as np
sys.path.insert(0, ".")
from faster_whisper import WhisperModel
vid = sys.argv[1]
V = importlib.import_module("videos." + vid); S = {k: ss for k, t, ss in V.SCENES}
n = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
m = WhisperModel("small.en", device="cpu", compute_type="int8")
plan = json.load(open(f"audio/{vid}_runs/plan.json")); seg = {}
for p in plan:
    key = p["key"]; ss = S[key]
    idx, i = [], p["first"]
    while i < len(ss) and not ss[i].startswith("<<"): idx.append(i); i += 1
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p["wav"], "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, "f4").copy()
    dur = len(a) / 16000
    H = [(n(w.word), w.start, w.end) for s in m.transcribe(a, language="en", beam_size=5, word_timestamps=True)[0] for w in s.words if n(w.word)]
    sw, own = [], []
    for i in idx:
        for w in ss[i].split():
            if n(w): sw.append(n(w)); own.append(i)
    mm = {}
    for x, y, z in difflib.SequenceMatcher(None, sw, [h[0] for h in H], autojunk=False).get_matching_blocks():
        for q in range(z): mm[x + q] = y + q
    st, en, wd = {}, {}, {}
    pos = {}
    for j, i in enumerate(own):
        pos[i] = pos.get(i, -1) + 1
        if j in mm: st.setdefault(i, H[mm[j]][1]); en[i] = H[mm[j]][2]; wd.setdefault(i, []).append([pos[i], round(H[mm[j]][1], 3), round(H[mm[j]][2], 3)])
    for i in idx:
        seg[f"{key}_{i:02d}"] = [round(st.get(i, -1), 3), round(en.get(i, -1), 3), p["wav"], round(dur, 3), wd.get(i, [])]
json.dump(seg, open(f"audio/{vid}_runs/segments.json", "w"), indent=0)
pauses = []
keys = list(seg)
for a_, b_ in zip(keys, keys[1:]):
    if seg[a_][2] == seg[b_][2] and seg[a_][1] > 0 and seg[b_][0] > 0: pauses.append(seg[b_][0] - seg[a_][1])
print(vid, len(seg), "sentences; missing", sum(1 for v in seg.values() if v[0] < 0), "; pause median %.2f mean %.2f total %.0fs" % (np.median(pauses), np.mean(pauses), sum(pauses)))
