"""Voice one video with Laura (Fish Audio), one pass per run of narration, as on the HIPAA course.

Usage: python3 voice_laura.py v1

- A run is the narration sentences of a scene between on-screen holds.
- Each run is read in one pass ([calm] tag, speed 0.94, s2.1-pro-free), saved to audio/<vid>_runs/<key>_<n>.wav
- faster-whisper word timings find where each sentence starts and ends, and the transcript is
  checked against the script (word match ratio per run).
- Writes audio/<vid>_cues.json (sentence durations for build.py) and audio/<vid>_runs/plan.json
  (where each run's audio starts); mix_laura.py places the runs after build.py re-times the video.
"""
import difflib, importlib, json, os, re, subprocess, sys, time, urllib.request, urllib.error
import numpy as np
sys.path.insert(0, ".")
from script_units import GAP

VOICE = "e3cd384158934cc9a01029cd7d278634"   # Laura (Fish Official), as on the HIPAA course
SPEED = 0.94
KEY = os.environ.get("FISH_API_KEY") or open(os.path.expanduser("~/.fish/key")).read().strip()
vid = sys.argv[1]
V = importlib.import_module("videos." + vid)
out = f"audio/{vid}_runs"; os.makedirs(out, exist_ok=True)

def tts(text, path):
    body = dict(text="[calm] " + text, reference_id=VOICE, format="wav", sample_rate=44100, normalize=True,
                latency="normal", chunk_length=300, condition_on_previous_chunks=True, temperature=0.7, top_p=0.7,
                prosody={"speed": SPEED, "volume": 0})
    for attempt in range(5):
        req = urllib.request.Request("https://api.fish.audio/v1/tts", data=json.dumps(body).encode(), method="POST",
              headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json", "model": "s2.1-pro-free"})
        try:
            with urllib.request.urlopen(req, timeout=600) as r: open(path, "wb").write(r.read()); return
        except urllib.error.HTTPError as e:
            msg = e.read()[:200]
            if e.code in (429, 500, 502, 503, 504): time.sleep(20 * (attempt + 1)); continue
            sys.exit(f"Fish Audio HTTP {e.code}: {msg}")
        except Exception as e:
            time.sleep(20 * (attempt + 1))
    sys.exit("Fish Audio: gave up after 5 tries")

def norm(w): return re.sub(r"[^a-z0-9]", "", w.lower())

from faster_whisper import WhisperModel
model = WhisperModel("small.en", device="cpu", compute_type="int8")
def words(path):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                                     capture_output=True).stdout, "f4").copy()
    segs, _ = model.transcribe(a, language="en", beam_size=5, word_timestamps=True)
    return [(norm(w.word), w.start, w.end) for s in segs for w in s.words if norm(w.word)], len(a) / 16000

cues, plan, report = {}, [], []
for key, title, ss in V.SCENES:
    if not ss: continue
    runs, cur = [], []
    for i, s in enumerate(ss):
        if s.startswith("<<hold"):
            if cur: runs.append(cur); cur = []
        else: cur.append(i)
    if cur: runs.append(cur)
    for n, idx in enumerate(runs):
        wav = f"{out}/{key}_{n}.wav"
        text = " ".join(ss[i] for i in idx)
        if not os.path.exists(wav): tts(text, wav)
        heard, dur = words(wav)
        # map script words -> heard words
        sw, owner = [], []
        for i in idx:
            for w in ss[i].split():
                if norm(w): sw.append(norm(w)); owner.append(i)
        sm = difflib.SequenceMatcher(None, sw, [h[0] for h in heard], autojunk=False)
        m = {}
        for a, b, size in sm.get_matching_blocks():
            for k in range(size): m[a + k] = b + k
        report.append((f"{key}_{n}", round(sm.ratio(), 3), round(dur, 1)))
        starts, ends = {}, {}
        for k, i in enumerate(owner):
            if k in m:
                hb = heard[m[k]]
                starts.setdefault(i, hb[1]); ends[i] = hb[2]
        # fill sentences whose words were not matched by spreading between neighbours
        for j, i in enumerate(idx):
            if i not in starts:
                prev = ends.get(idx[j - 1], 0.0) if j else 0.0
                starts[i] = prev; ends[i] = prev + 0.5
        for j, i in enumerate(idx):
            nxt = starts[idx[j + 1]] if j + 1 < len(idx) else ends[i]
            d = (nxt - starts[i] - GAP) if j + 1 < len(idx) else (ends[i] - starts[i])
            cues[f"{key}_{i:02d}"] = round(max(d, 0.4), 3)
        plan.append({"wav": wav, "key": key, "first": idx[0], "offset": round(starts[idx[0]], 3)})
        print(f"{key}_{n}: {len(idx)} sentences, {dur:.1f}s, match {sm.ratio():.3f}", flush=True)

json.dump(cues, open(f"audio/{vid}_cues.json", "w"), indent=1)
json.dump(plan, open(f"{out}/plan.json", "w"), indent=1)
json.dump(report, open(f"{out}/report.json", "w"), indent=1)
