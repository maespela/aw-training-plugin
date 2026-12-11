---
name: video-style
description: America West's video look and motion style (flat navy and red illustrated characters, vans and buildings, EB Garamond titles, the branded title, module and end cards, the header and progress bar, and calm narration-timed motion) for any HyperFrames video, not only full training courses. Use when someone wants an America West announcement, explainer, onboarding clip or other short video to match the training videos, or asks what the house style is.
---

# America West video style

The style guide and the parts live with the `training-video` skill in this plugin. Use them from there; don't copy or restate them.

1. Read `../training-video/references/design-direction.md` and `../training-video/references/characters-and-motion.md` (paths relative to this file).
2. Build with the same parts:
   - `../training-video/toolkit/kit.py`: the characters and props as SVG strings (Python).
   - `../training-video/toolkit/assets/`: EB Garamond, GSAP and the America West logo.
   - `../training-video/toolkit/build.py` and `videos/common.py`: the shell (stage, header, progress bar, title, module and end cards) and the frame helpers.

   For a narrated piece, the full `training-video` pipeline is the quickest route even if it isn't a course. For a short, unnarrated piece (a title sting, a 10-second announcement), write a HyperFrames composition directly using the same palette, type, cards and motion values. The `hyperframes` skills cover the composition rules if they are installed.
3. Follow `../training-video/references/hyperframes-and-ffmpeg.md` for render settings and the delivery checklist (1920x1080, 30 fps, -16 LUFS).

If the person asks for a different size (vertical 1080x1920 for phones, say), keep the palette, type, characters and motion. Re-lay out the cards for the new frame rather than scaling them, and tell the person the layout is new.
