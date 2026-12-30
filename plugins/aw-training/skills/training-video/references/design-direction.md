# America West video design direction

> **Feel, palette, type and tone apply to every video.** The canvas, fixed pieces, content frames (pills, reference cards, dialog panels) and composition sections describe the first look, `STYLE = "classic"`. For new videos, use `story-style.md` for layout and motion.

This is the first look of the HIPAA and Mandated Reporter courses. It is rebuilt from the approved HIPAA brief, and every value below is in `toolkit/kit.py` and `toolkit/build.py`. Use these values exactly. A new course should look like part of the same series.

## Feel

Calm, clear, respectful. It is flat editorial illustration, not stock footage, cartoons or corporate clip art. The subject matter is serious (abuse, privacy, fraud), so nothing is played for laughs and nothing is graphic. Harm is shown through symbols (a red ring around a bruise, a red X, a strike-through sign), never depicted.

## Canvas

- 1920x1080 at 30 fps.
- **Stage:** background `#F2F5FA` with a dot grid (dots `#C9D3E6`, 1.6 px, 44 px spacing).
- **Glows:** a navy radial glow at top left and a red one at bottom right, each about 6% opacity. They give depth without drawing attention.
- **Floor:** a soft band from y = 900 down (`#E6EBF4` to `#EDF1F7`, top line `#DCE3EF`). Characters, vans and buildings stand on it, with feet at y = 900.
- **Safe area:** keep content between y = 130 and y = 1000. The header takes the top 96 px and the progress bar the bottom 8 px.

## Palette

| Name | Hex | Use |
|---|---|---|
| NAVY | `#1F3568` | Primary: outlines, driver uniform, panels, icons |
| NAVYD | `#14285A` | Shadows, trousers, doors, gradient ends |
| RED | `#B31F23` | Accent only: alerts, the progress bar, the title-card edge, "wrong" pills |
| Salmon | `#E8837F` | Kickers on navy (letter-spaced small caps) |
| INK | `#0E1E42` | Body text |
| MUTED | `#5A6B85` | Secondary text, citations |
| LINE | `#E3E8F1` | Dividers, placeholder text lines |
| TINT | `#EAEFF8` | Card footers |
| GREEN | `#1E8A50` | "Correct" check badges only |
| BG | `#F2F5FA` | Stage |

Red is the only loud colour, and it marks what matters in a frame. Never use it for decoration.

## Type

- **EB Garamond 500** (serif) for titles, scene headings (`term`), reference-card headers and speech bubbles (italic). The font files are in `toolkit/assets/`.
- **Inter** for everything else: labels and pills at 700, header crumbs at 700 with 0.16em tracking, kickers at 700 with 0.32em tracking in capitals.
- Sizes: title card 88 px, end card 96 px, scene term 66–84 px, pills 34 px, labels 36–40 px, reference-card rows 31 px. Nothing on screen is smaller than 18 px.

## Fixed pieces of every video

- **Title card** (first video of a course only). On the left is a navy diagonal panel (`#21386E` to `#14285A`, 12% slant) with a thin red edge. The panel holds a salmon kicker "AMERICA WEST TRAINING", the 88 px serif title, an 80 px red bar, a white subtitle and a muted region line, plus a faint EKG line with one salmon segment. On the right, the logo sits on white inside two thin concentric rings.
- **Module card:** the same layout, with the kicker "MODULE N" and the module title.
- **Header**, during content scenes: a white 96 px bar with the logo at left. At right is a red crumb ("MODULE 2 · MANDATED REPORTING") above the navy scene title, with a red gradient rule under the right end.
- **Progress bar:** 8 px across the bottom, a red fill over `#DDE3EE`, running the whole video.
- **End card:** a navy gradient with a faint 120 px grid, a salmon kicker "NEXT: MODULE N", the next module's title as a 96 px serif, a red bar, and the logo on a light rounded tile.

## Content frames

- **Scene term:** the scene's key idea as a centred serif heading near the top (y ≈ 150). It often fades out once the illustration takes over.
- **Pills** (`pill`, `pillc`): white rounded labels with a 3 px navy border and soft shadow, naming what the narration names. Red-bordered pills mark wrong or harmful options.
- **Icon badges** (`badge`, `icon`, `row`): round navy badges with a white glyph, lined up in rows of 3 to 5. A green check badge means correct and a red X or alert means wrong or a warning.
- **Reference cards** (`REF`): a white card with a navy header bar (salmon kicker plus serif title) and label/value rows separated by thin lines. A muted citation footer sits on TINT. Use them for statutes, agencies, deadlines and phone numbers, which the narration doesn't read out word by word. They run as on-screen holds.
- **Dialog panels** (`DIALOG`): a conversation as chat bubbles. Speaker A is white with a navy border on the left. Speaker B is solid navy with white text on the right. Each bubble has a small capitalized speaker label. Use them for "what to say / what not to say" moments.
- **Documents** (`doc`): a white sheet with a navy header and a title such as REPORT, COMPLAINT or SOC 341. Any example document carries the stamp "FICTIONAL EXAMPLE".

## Composition rules

- Each frame makes one point, with one to five elements. When the narration moves to a new point, move to a new frame.
- People stand on the floor line and face the subject of the frame. Staff usually face left toward the passenger.
- Show a range of skin tones (`skin=0..4`) and ages (grey hair `#C9CDD6` or `#BFC4CF` for older adults) in every group scene. Wheelchair users appear as ordinary passengers, not as a symbol of need.
- Text on screen paraphrases at most. It names the term, the agency or the deadline. It never repeats the whole sentence Laura is saying, because captions do that.
- Labels must never touch the frame edge or overlap a character's head. Check the contact sheets (`check.py`).
