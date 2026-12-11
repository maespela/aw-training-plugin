"""Captions from the script text, timed to the narration's real word timings.
Usage: python3 captions.py v1 OUTNAME   -> out/OUTNAME.en.vtt and .en.srt
Cue rules: at most 2 lines of 42 characters, 1.2 to 7 s on screen, breaks at sentence ends and after punctuation."""
import difflib, importlib, json, re, subprocess, sys
import numpy as np
sys.path.insert(0, ".")
vid, name = sys.argv[1], sys.argv[2]
V = importlib.import_module("videos." + vid)
n = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
from cuts import is_cut
tm = json.load(open(f"timing_{vid}.json"))
seg = json.load(open(f"audio/{vid}_runs/segments.json")); clips = json.load(open(f"audio/{vid}_clips.json"))
# script words with sentence ids; each sentence's words are timed from its own clip, placed where the mix put it
W = []
for k, t, ss in V.SCENES:
    for i, s in enumerate(ss):
        if s.startswith("<<") or is_cut(vid, k, i): continue
        key = f"{k}_{i:02d}"; off = tm["cues"][k][i] - clips[key][1]
        cs_, ce_ = clips[key][1], clips[key][2]
        tw = {p: (t0 + off, min(t1, ce_) + off) for p, t0, t1 in seg[key][4] if cs_ - 0.05 <= t0 < ce_ - 0.05}
        sw = [w for w in s.split()]; pos = -1; start = len(W)
        for w in sw:
            x = {"w": w, "sid": (k, i)}
            if n(w):
                pos += 1
                if pos in tw: x["t0"], x["t1"] = tw[pos]
            W.append(x)
        if "t0" not in W[start]: W[start]["t0"] = W[start]["t1"] = tm["cues"][k][i] + 0.05
        if "t0" not in W[-1]: W[-1]["t0"] = W[-1]["t1"] = tm["cues"][k][i] + (clips[key][2] - clips[key][1]) - 0.05
matched = sum(1 for x in W if "t0" in x)
j = 0
while j < len(W):
    if "t0" in W[j]: j += 1; continue
    e = j
    while e < len(W) and "t0" not in W[e]: e += 1
    t_a = W[j - 1]["t1"]; t_b = W[e]["t0"]
    tot = sum(len(W[q]["w"]) + 1 for q in range(j, e)); acc = 0
    for q in range(j, e):
        W[q]["t0"] = t_a + (t_b - t_a) * acc / tot; acc += len(W[q]["w"]) + 1
        W[q]["t1"] = t_a + (t_b - t_a) * acc / tot
    j = e
def lines(t):
    if len(t) <= 42: return t
    words, best = t.split(), None
    for b in range(1, len(words)):
        l1, l2 = " ".join(words[:b]), " ".join(words[b:])
        sc = abs(len(l1) - len(l2)) + (0 if l1.endswith((",", ";", ":")) else 6)
        if max(len(l1), len(l2)) <= 42 and (best is None or sc < best[0]): best = (sc, l1, l2)
    return f"{best[1]}\n{best[2]}" if best else t
# build cues
cues, cur = [], []
def flush():
    if cur: cues.append(list(cur)); cur.clear()
for j, x in enumerate(W):
    if cur and x["sid"] != cur[-1]["sid"]: flush()
    text = " ".join(y["w"] for y in cur + [x])
    rest = " ".join(y["w"] for y in W[j:] if y["sid"] == x["sid"])
    whole = " ".join(y["w"] for y in cur) + " " + rest
    fits = len(whole) <= 84 and all(len(l) <= 42 for l in lines(whole).split("\n"))
    if cur and len(text) > 74 and not fits: flush()
    cur.append(x)
    dur = cur[-1]["t1"] - cur[0]["t0"]
    tail = " ".join(y["w"] for y in W[j + 1:] if y["sid"] == x["sid"])
    if 0 < len(tail) <= 16: continue
    if len(" ".join(y["w"] for y in cur)) > 50 and re.search(r"[,;:]$", x["w"]): flush()
    elif dur > 6.5: flush()
flush()
# rebalance: a cue of 1-2 words takes words from the previous cue of the same sentence
for ci in range(1, len(cues)):
    c, pc = cues[ci], cues[ci - 1]
    while len(c) < 3 and len(pc) > 4 and pc[-1]["sid"] == c[0]["sid"]:
        c.insert(0, pc.pop())
out = []
for c in cues:
    t0, t1 = c[0]["t0"], c[-1]["t1"]
    t1 = max(t1 + 0.25, t0 + 1.2)
    out.append([t0, t1, lines(" ".join(y["w"] for y in c))])
for p, q in zip(out, out[1:]): p[1] = min(p[1], q[0] - 0.04)
def ts(s, sep): h, r = divmod(s, 3600); mi, se = divmod(r, 60); return f"{int(h):02d}:{int(mi):02d}:{int(se):02d}{sep}{int(round((se % 1) * 1000)) % 1000:03d}"
with open(f"out/{name}.en.vtt", "w") as f:
    f.write("WEBVTT\n\n")
    for i, (a_, b_, t) in enumerate(out, 1): f.write(f"{i}\n{ts(a_, '.')} --> {ts(b_, '.')}\n{t}\n\n")
with open(f"out/{name}.en.srt", "w") as f:
    for i, (a_, b_, t) in enumerate(out, 1): f.write(f"{i}\n{ts(a_, ',')} --> {ts(b_, ',')}\n{t}\n\n")
cps = max(len(t.replace("\n", " ")) / (b_ - a_) for a_, b_, t in out)
print(f"{vid}: {len(out)} cues, words matched {matched}/{len(W)}, max {cps:.1f} chars/s")
