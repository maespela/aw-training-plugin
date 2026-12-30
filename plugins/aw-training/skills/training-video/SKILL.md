---
name: training-video
description: Turn an approved America West training script into narrated lesson videos in the America West house style (flat navy and red illustrated characters who act out each point, Laura's voice, English captions), the way the HIPAA and Mandated Reporter courses were made. Use when someone wants to make, re-voice, re-time or fix a training or compliance lesson video from a script.
---

# America West training videos

This is the pipeline that produced the Mandated Reporter course (six videos, 5 to 13 minutes each). It renders with HyperFrames (HTML to video), voices with Fish Audio and assembles with ffmpeg. The engine is in `toolkit/` next to this file. `examples/story-style/` shows the current look with made-up content. `examples/mandated-reporter/` is a real course in the first look (classic).

## Read these first

The look and the motion are what make these videos America West's. Read all four before writing any scene:

- `references/story-style.md`: **the current look.** Acted scenes, fixed places for text, the layouts, jointed characters and camera. Where it differs from the two files below, it wins.
- `references/design-direction.md`: palette, type and tone (always apply), plus the classic canvas, title, module and end cards, the header and progress bar, pills, reference cards, dialog panels and composition rules.
- `references/characters-and-motion.md`: the character kit and its animatable parts, the entrance vocabulary (fade, rise, pop), gestures, van drive-ins, camera pushes and moves, automatic beats, and the timing rules.
- `references/hyperframes-and-ffmpeg.md`: the composition contract, seek-safe animation rules, render settings, the voice and timing pipeline, every ffmpeg recipe and the delivery checklist.

Don't invent a new style, palette, font or character design for an America West video. If a scene needs something the kit doesn't have, build it in the same flat navy-outline style in `kit.py` or `motion.py` and say so.

## Rules that do not bend

- **Narration is verbatim from the approved master script.** Never reword a sentence. You may only *cut* sentences that are pure transitions, restatements, recaps or signposts, and every cut must be listed for the course owner. Never cut a reporting duty, deadline, agency, protection or penalty.
- **One voice:** Laura (Fish Audio voice `e3cd384158934cc9a01029cd7d278634`), `[calm]` tag, speed 0.94, model `s2.1-pro-free`. These are set in `toolkit/voice_laura.py`.
- **Delivery spec:** 1920x1080, 30 fps, H.264 + AAC, narration normalized to -16 LUFS. Captions are English `.vtt` and `.srt` files with at most 2 lines of 42 characters, each on screen for 1.2 to 7 s.
- **It must not look like a slide deck.** Every content scene shows someone doing something, and nothing outside a reference card sits still for more than about 2 s. `motioncheck.py` measures the finished video.
- **No floating text.** Text goes in its fixed place, never in a pill or box over the picture, and never touches other text or a figure. `textcheck.py` checks this.

## What you need before starting

Ask for anything that is missing. Don't invent it.

1. The approved master script, as Markdown or plain text with one paragraph per line. Lesson structure comes from its headings.
2. A Fish Audio API key, either in `FISH_API_KEY` or saved in `~/.fish/key`. Never ask the user to paste the key into chat. Tell them to put it in that file themselves.
3. Tools: `python3` with `numpy`, `faster-whisper`, `Pillow` and `playwright` (`pip install numpy faster-whisper pillow playwright && playwright install chromium`), plus `ffmpeg` and Node (`npx`). The HyperFrames skills (`/hyperframes`, `hyperframes-core`) help when writing scenes; load them if they are installed.

## Set up a project

```bash
mkdir -p <project>/script && cp -R <this skill>/toolkit/* <project>/
cp <project>/course_config.example.py <project>/course_config.py
```

Put the master script in `<project>/script/` and fill in `course_config.py` (course name, title card text, region). Leave `STYLE = "story"`. Use `"classic"` only to rebuild or extend a course made in the first look.

## Build each video

Do one video at a time, `v1`, `v2` and so on. One video is usually the introduction plus a module, or one module.

1. **Map the script.** Write `videos/vN.py` the way `examples/mandated-reporter/videos/v1.py` does it: `SCENES` lists `(key, on-screen title, sentences(para(line numbers)))`. It has a `"title"` scene only for the first video, a `"card"` module card, then content scenes, then `"end"`. `KICK`, `MODTITLE`, `NEXT`, `CRUMB(k)` and `CODE` (the scene files to run) complete the file. A sentence written as `<<hold:9>>` is a 9-second on-screen reading hold with no narration, used for reference cards and dialogs.
2. **Cut redundancy, if the course owner wants a shorter edit.** List the cuts in `cuts.py` (format in the file) and write them up as a Markdown list for the course owner.
3. **Write the scenes** in `videos/vN_<part>.py`. For each one, first write one line saying who does what and what changes. Then build it from the `motion.py` layouts, following `examples/story-style/videos/v1_scenes.py`: `SHOT`, `stage` with `story`, `CONVERSATION` and `REFERENCE`, timed with `C(k, i)` and `T(k, i, off)`. Keep `videos/common.py` first in `CODE`.

   *Classic style only:* each scene is a series of frames, `F(key, "a", first_sentence, last_sentence, [elements])`, built from `kit.py` illustrations (`person`, `wheelchair_person`, `van`, `building`, `desk`, `doc`, `badge`, `icon`, `shield`, `tablet`, `house`, `bubble`) and `videos/common.py` helpers (`term`, `pillc`, `row`, `REF` for reference cards, `DIALOG` for conversations). Every visual is timed to the sentence that mentions it. The patterns are in `examples/mandated-reporter/videos/v1_m1.py` and `v2_scenes.py`.
4. **Preview before voicing.** Run `python3 build.py vN`, which times the video from an estimate of 160 words a minute. Then run `python3 check.py vN` to make contact sheets in `snaps/`, look at them, and fix any overlaps, empty frames and text running off the edge. In story style, also run `python3 textcheck.py vN`.
5. **Voice, render and caption:** `./render.sh vN`. Voicing is cached in `audio/vN_runs/`, and an existing recording is always reused, even if its text changed. To re-voice a scene, delete its `audio/vN_runs/<scene>_<n>.wav` first. The finished files are `out/vN_final.mp4`, `out/vN_final.en.vtt` and `out/vN_final.en.srt`.
6. **Check the result.** Do all of these before calling the video done:
   - `python3 verify.py vN`: duration, spot-checks that the audio matches the script, loudness and black frames.
   - `python3 edgecheck.py vN`: no sentence with a clipped first or last word.
   - `python3 diff_laura.py vN`: every word Laura read differently from the script.
   - `python3 motioncheck.py out/vN_final.mp4`: still stretches in the finished video.
   - `python3 stuck.py vN`, `flash.py vN` and `blank.py vN`: still stretches, visuals that flash on and off, and empty frames.
   - Watch at least the first minute and one reference card yourself.

   Report any mismatch to the user. Don't hide it.
7. **Name and deliver** in the course's pattern, e.g. `MR_Video3_Module3_Laura.mp4` with `.en.vtt` and `.en.srt` beside it.
