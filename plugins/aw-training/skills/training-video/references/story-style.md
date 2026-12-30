# Story style: the current look

Use this for every new video. It replaces the floating pill labels, header bar and dot-grid stage of the first courses ("classic"). The code is `toolkit/motion.py`, and `examples/story-style/` shows each layout working.

## The idea

The picture acts out the point and the text names it. If a scene would still make sense as a slide, it isn't finished. Before writing one, answer: **who does what, to whom, and what changes by the end?**

| The narration says | Don't | Do |
|---|---|---|
| Three places it can happen | Three boxes with labels | One drive past all three, naming each on arrival |
| A warning sign | An icon and a phrase | A magnifier finds the bruise; the passenger pulls away from a touch |
| Report to an agency | An arrow to a logo | The driver calls, dots travel, the agency's windows light up |
| Follow up in writing | A document icon | The report fills in, folds into an envelope and flies to the door |
| Two duties, sometimes both | Two bullet columns | Act out each in its own place, then pull the camera back to show both |

Keep it calm and respectful. Show harm through marks, reactions and distance, never the act itself. Nothing is played for laughs.

## Text never floats

Every kind of text has one fixed place on the 1920x1080 frame:

- **Split shot** (the default): picture from x 0 to about 1120 with a curved white edge, text column from x 1208 to 1832. Red kicker and logo at y 74, serif heading (72 px) from y 176 to 196, points below.
- **Wide shot:** picture fills the frame, with kicker, heading and one label at top left over clear sky. In-scene labels sit in equal columns on one shared line under the ground.
- **Nothing readable below y 950.** Captions sit there.
- No pills, no boxes around labels, no text over a person or building.

## When there is a lot of text

`story(id, rows, times, z, ...)` shows one point at a time. The point being spoken is large (54 px) with its own moving picture. When the next one starts, it shrinks into a short list above. Use at most three points per shot, then start a new shot.

Words rise out of the line one after another (`words` with `rise`), landing just before Laura says them. On-screen wording must still come from the approved script.

## Layouts

| Call | What it is |
|---|---|
| `SHOT(id, a, z, body)` | One full-screen shot. It wipes in, so old and new text never overlap. Never crossfade two shots that contain text. |
| `stage(id, body)` | The picture side of a split shot. `<id>-cam` is the camera. |
| `story(...)` | The points column |
| `CONVERSATION(id, a, z, kicker, pairs)` | Two lines at a time; the camera moves to the speaker |
| `REFERENCE(id, a, z, title, rows, cite)` | Full-screen table, 2 to 5 rows, highlighted in turn. Keep `siren` for 911. |
| `MODULE_CARD(...)` | Title and module card. `build.py` adds it for you. |

`a` and `z` are the start and end times. Take them from `win[k]`, `C(k, i)` and `T(k, i, off)`, never typed seconds.

## Characters that act

`actor(...)` is a standing adult and `rider(...)` a wheelchair user. Both have jointed arms, eyes, brows and a mouth.

| Call | Motion |
|---|---|
| `alive(id, a, z, seed)` | Breathing and blinking. Give it to every figure, each with a different `seed`. |
| `walk(id, at, dx, d, x0)` | Walks `dx` pixels. Pass `x0` for an entrance. |
| `turn(id, at)` | Turns around before walking the other way |
| `talk(id, at, d)`, `nod`, `look`, `lean` | Speech, agreement, attention, leaning in or away |
| `mood(id, at, worry)` | Worried or at ease |
| `arm(id, at, upper, fore, d, side)` | Shoulder and elbow angles. Reach out: `-78, -6`. Offer help: `-50, -50`. Hold arm to chest: `8, 112`. |
| `call(id, at)`, `hang_up(id, at)` | Raises a phone to the ear, lowers it |

## Things that respond

`signal` (dots along an arc), `office` (rises, then its windows light up at `lit`), `ring` (something arrived), `tick` (done), `drive` (a van whose wheels match the distance), and `live` icons (phone, doc, alert, hand, users). `scenery` draws drifting clouds, swaying trees and a skyline; use `"island"` for Hawaii.

Give every action a result: a call lands, a form gets its checks, a person reacts.

## Camera

Move `<id>-cam` with `cam(...)`. Push in to 1.1–1.25 on a detail or a speaker, pan to follow someone, and pull back for a summary. One move at a time, 1 to 2.5 s.

## Traps

- **Pivots:** when a `fromTo` scales or rotates an SVG part, both ends need the same `svgOrigin`. `tl()` in `motion.py` adds it. Without it, buildings float off the ground and rings land in the wrong place.
- **Loops must end:** use `loop(sel, a, z, ...)`, never `repeat:-1`.
- **One mover per property:** don't let two tweens change the same property of the same element at once. Move the figure, and let its parts animate inside it.
- **Reading time:** the reference card stays calm. Only the highlight and the small pictures move.

## Check it

1. `python3 textcheck.py vN` after building: words touching other words or figures, or outside the safe area. Look at each hit, because a figure's box includes empty space.
2. `python3 motioncheck.py out/vN_final.mp4` after rendering. Title, end and reference cards will show as still. In every other scene, no still stretch should last over 2 s.
3. Look at frames from the middle of movements as well as the end: reaching arms, wipes, camera moves.
