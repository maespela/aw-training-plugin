# HyperFrames and ffmpeg: how the videos are made

## Why HyperFrames

Each video is one HTML page with a paused GSAP timeline. HyperFrames opens it in a headless browser, seeks the timeline frame by frame and encodes the result. That keeps the render deterministic: the same page always gives the same video, and the timeline can be re-timed to new audio without touching the scene code. If the HyperFrames plugin is installed, its `hyperframes-core` and `hyperframes-animation` skills are the full reference.

## The composition `build.py` writes (`comp_vN/index.html`)

```html
<div id="root" data-composition-id="v3" data-start="0" data-width="1920" data-height="1080" data-duration="795.4">
  ...stage, frames, header, progress bar...
</div>
<script>
  window.__timelines = window.__timelines || {};
  const tl = gsap.timeline({paused: true});
  // every animation, placed at an absolute time in seconds
  tl.to({}, {duration: .01}, TOTAL - 0.01);   // pads the timeline to the full length
  window.__timelines["v3"] = tl;
</script>
```

Rules that keep it seek-safe. Breaking them causes flicker or elements stuck in the wrong state when HyperFrames jumps to a frame:

- **Paused timeline, absolute times.** Never use `setTimeout`, CSS animations, `requestAnimationFrame`, `Math.random()` or `Date`.
- **Hide before reveal:** `tl.set(sel, {opacity:0}, 0)` at time 0, then `tl.fromTo(..., {immediateRender:false}, at)`. The `fadein` and `pop` helpers do both.
- **Local assets only.** Fonts, `gsap.min.js` and `aw-logo.png` are copied into `comp_vN/assets/`. No CDN links.
- **One composition id per video**, matching the `window.__timelines` key.

## Render

```bash
npx -y hyperframes render comp_v3 -o out/v3_raw.mp4 -q looks
```

- `-q looks` is the delivery quality used for both courses. It gives 1920x1080, 30 fps, H.264.
- One render at a time: HyperFrames runs a full browser, so a second render in parallel slows both down.
- On a machine where HyperFrames can't find a browser, set `HYPERFRAMES_BROWSER_PATH` to a Chromium executable.
- To preview a single moment without rendering, run `snap.py` / `check.py`. They open the page in Playwright and call `window.__timelines["vN"].seek(t)`.

## Voice and timing pipeline (`render.sh` runs all of it)

| Step | Script | What it does |
|---|---|---|
| Voice | `voice_laura.py` | Sends each run of sentences between holds to Fish Audio in one pass, for natural flow. Saves each run in `audio/vN_runs/` and reuses it; delete the `.wav` to re-voice changed text. faster-whisper (`small.en`) transcribes each run, and the transcript is matched to the script to get a word-match ratio. |
| Segment | `seg.py` | Finds each sentence's start and end inside its run from the word timings. |
| Clips | `clips.py` | Moves every sentence edge to where the audio actually goes quiet, so no syllable is clipped. Writes the real sentence lengths to `audio/vN_cues2.json`. |
| Build | `build.py` | Re-times the whole timeline to those real lengths. |
| Mix | `mix2.py` | Places each sentence clip on its cue, skipping cut sentences, and normalizes to -16 LUFS. |
| Captions | `captions.py` | Times the script's own words (not Whisper's spelling) to the real audio. Cues are at most 2 lines of 42 characters, 1.2 to 7 s on screen, and break at sentence ends. |

## ffmpeg recipes used

```bash
# decode any audio to raw mono float for analysis (16 kHz for Whisper, 48 kHz for mixing)
ffmpeg -v error -i in.wav -f f32le -ac 1 -ar 16000 -

# write the mixed narration track, normalized to delivery loudness
ffmpeg -v error -y -f f32le -ar 48000 -ac 1 -i - -af loudnorm=I=-16:TP=-1.5:LRA=9 -ar 48000 audio/v3_narration.wav

# put the narration under the silent render (video stream copied, not re-encoded)
ffmpeg -v error -y -i out/v3_raw.mp4 -i audio/v3_narration.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out/v3_final.mp4

# checks
ffprobe -v error -show_entries format=duration -of csv=p=0 out/v3_final.mp4          # length matches timing_v3.json "total"
ffmpeg -i out/v3_final.mp4 -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1          # integrated loudness, about -16 LUFS
ffmpeg -i out/v3_final.mp4 -vf blackdetect=d=0.5:pix_th=0.1 -an -f null - 2>&1 | grep -c black_start   # should be 0
ffmpeg -v error -ss 120 -i out/v3_final.mp4 -frames:v 1 frame.jpg                     # grab one frame to look at
```

Keep each `out/vN_raw.mp4`. As long as the timing hasn't changed, it lets you re-mux corrected audio without re-rendering. Once a sentence is re-voiced or cut, the timeline moves and the video must be rendered again. (The Mandated Reporter `DRAFT_silent` files are early renders from before the cuts. They are about 100 s longer than the finals and can't be reused.)

## Delivery checklist

- [ ] 1920x1080, 30 fps, H.264 + AAC 192k, about -16 LUFS integrated
- [ ] No black segments, and the duration matches the plan
- [ ] `edgecheck.py` reports 0 clipped clips, and every word difference from `diff_laura.py` has been reviewed
- [ ] `.en.vtt` and `.en.srt` beside the MP4 with the same base name
- [ ] A contact sheet has been looked at for every scene
- [ ] Story style: `textcheck.py` hits have each been looked at, and `motioncheck.py` shows no still stretch over 2 s outside title, end and reference cards
