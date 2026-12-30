# Characters and motion

> The cue helpers, props and timing rules apply to every video. For new videos, use the jointed characters, entrances and camera in `story-style.md` instead of the figures, `F(...)` entrances and frame changes below, which belong to `STYLE = "classic"`.

Every movement is timed to the narration: an element appears when Laura says the word it stands for. The cue helpers make that easy:

- `C(k, i)` is the time sentence `i` of scene `k` starts.
- `T(k, i, off)` is a time inside that sentence. With `off >= 0` it is that many seconds after the sentence starts. With `-1 < off < 0` it is a fraction of the way through: `-0.5` is halfway, `-0.7` is near the end, where the keyword usually is.
- `L(k, i)` is the sentence's real length once audio exists, or an estimate at 160 wpm before then.

Because everything hangs off these cues, re-voicing a line re-times every visual automatically. Never hard-code seconds.

## The cast (`toolkit/kit.py`)

All figures are flat SVG: navy 3 px outlines, round-cornered limbs, a soft floor shadow and no facial features beyond one eye dot.

| Function | Who | Options |
|---|---|---|
| `person(id, x, y, h=470, skin, shirt, role, facing, hair)` | Standing adult | `role`: `driver` (navy cap with red dot), `dispatcher` (headset), `manager` (ID badge), `supervisor` (clipboard). `shirt`: navy, grey, red, green, light or teal; navy staff shirts get a small red chevron. `skin` 0–4. `facing` right or left. |
| `wheelchair_person(id, x, y, h=400, ...)` | Seated passenger in a wheelchair | `shirt`: light, grey, teal or green |
| Child | `person(...)` at `h=310`, placed at y = 590 so the feet land on the floor | |
| `van(id, x, y, w=640, facing)` | The America West van: white body, navy windows, red stripe, wheelchair symbol | |
| `building(..., label, kind)` | Clinic (red cross), school (peaked roof), plain | Label on a sign over the door |
| `house`, `desk` (monitor with a red button), `tablet`, `doc`, `shield`, `bubble`, `badge`, `icon` (28 glyphs), `strike` (red no-sign) | Props | |

Standard placements on the floor are `person` at y = 430 with h = 470, `wheelchair_person` at y = 500 with h = 400, and `van` at y = 620. The example files define shortcuts for these (`P`, `WC`, `KID`).

### Animatable parts

Each figure exposes ids for its parts: `<id>-arm-l`, `<id>-arm-r` and `<id>-head` on `person`; `<id>-arm`, `<id>-head` and `<id>-wheel` on `wheelchair_person`; `<id>-wheel1` and `<id>-wheel2` on `van`; `<id>-screen` on `desk`.

## Entrances (the `anim` field in `F(...)` elements)

| Kind | Motion | Use for |
|---|---|---|
| `fade` | Opacity 0 to 1 while rising 12 px, 0.45 s, power2.out | Text, terms, pills, cards |
| `rise` | Opacity 0 to 1 while rising 30 px, 0.5 s | People, buildings, vans: anything that stands on the floor |
| `pop` | Scale 0 to 1, 0.45 s, back.out(1.7) | Badges, icons, checks, X marks: something that lands on a keyword |
| `none` | Placed with the frame | Background pieces |

Stagger items in a row by 0.22–0.45 s (`-0.2 - 0.22*n` is the common pattern). Across the six videos the split was about 50% fade, 25% pop and 23% rise. Pop is the punctuation, so keep it rare enough to matter.

## Character gestures (custom `tl(...)` lines)

```python
# raise an arm / point (rotate from the shoulder)
tl(f'tl.to("#drv-arm-r",{{rotation:-35,svgOrigin:"152 130",duration:.6,ease:"power2.inOut"}},{C(k,1)+1.8:.2f});')
# wave or gesture once, then return
tl(f'tl.to("#drv-arm-r",{{rotation:-30,svgOrigin:"152 130",duration:.6,ease:"power2.inOut",yoyo:true,repeat:1}},{T(k,4,0.6):.2f});')
# van drives in from the left
tl(f'tl.fromTo("#van",{{x:-700}},{{x:0,duration:2,ease:"power2.out",immediateRender:false}},{C(k,3):.2f});')
# driver and passenger move off together (walking or rolling)
tl(f'tl.to("#wc, #drv",{{x:-50,duration:1.6,ease:"power1.inOut"}},{T(k,4,2.8):.2f});')
# phone rings
tl(f'tl.to("#ph",{{rotation:12,duration:.09,yoyo:true,repeat:9,ease:"none",transformOrigin:"50% 50%"}},{T(k,5,0.95):.2f});')
# draw the eye to a detail: red ring pops on, then pulses
pop("#bruise", T(k,4,1.4))
tl(f'tl.to("#bruise",{{scale:1.25,duration:.5,ease:"sine.inOut",yoyo:true,repeat:3,transformOrigin:"50% 50%"}},{T(k,4,2.0):.2f});')
# a document slides in, landing straight
tl(f'tl.fromTo("#cmp",{{opacity:0,x:260,rotation:8}},{{opacity:1,x:0,rotation:0,duration:.9,ease:"power3.out",immediateRender:false}},{T(k,6,1.0):.2f});')
```

The shoulder pivot `svgOrigin:"152 130"` is for the right arm. Use `"48 130"` for the left. A figure with `facing="left"` is mirrored inside its SVG, so check the gesture on a contact sheet (`pick.py`) and swap the pivot if the arm swings from the wrong place.

## Camera

- **Frame push:** every frame scales from 1 to 1.035 over its whole life (origin 50% 55%, linear), so a long sentence never sits on a frozen picture. `world()` does this automatically.
- **Frame change:** the new frame slides in from x +70 (0.75 s, power2.out) while the old one slides out to x −70 (0.55 s, power2.in), with a 0.5 s crossfade. `build.py` adds this to every content frame.
- **Camera moves inside one wide scene** (the "three roles" shot in `examples/.../v1_o1.py`). Wrap the world in `<div id="cam">`. Then `cam(at, focus_x, focus_y, 1.4)` moves in over 1.4 s, power2.inOut, and `drift(...)` creeps on to 1.45 until the next move. Pull back to 1.0 over 1.6 s for the summary. While focused, `dim()` everyone else to 28% opacity and `lit()` them back afterwards.
- **Automatic beats:** if nothing has moved for 6 s outside a reading hold, `build.py` gives the most recent element a 1.07 scale pulse every 4.5 s.

## Exits

Most elements leave with their frame. To clear a heading before the illustration takes over, use `("hide", "#id", i, off)`, a 0.4 s fade. Scene terms can also lift out with `y:-30, opacity:0` over 0.5 s.

## Timing rules (`build.py`)

- The title card holds 2.2 s before narration and 1.2 s after. Module cards last 4 s. The end card holds 5 s after its last line.
- Each content scene gets 0.45 s of lead-in and lead-out, and sentences are 0.24 s apart.
- A frame shorter than 2 s prints `SHORT FRAME`. Merge it with its neighbour.
- A visual tied to a cut sentence prints `VISUALS ON CUT SENTENCES`. Move it to a kept sentence.
- Reading holds (`<<hold:N>>`) reveal card rows or dialog bubbles about 0.45 s apart, then leave time to read. Trim long holds in `cuts.py` (`HOLDS`).
