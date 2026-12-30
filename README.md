# America West tools for Claude Code

A plugin marketplace with one plugin, **aw-training**, the workflow used to build the HIPAA and Mandated Reporter training courses. At its centre is the house design direction, the character and motion system, and the HyperFrames and ffmpeg pipeline that renders and assembles the videos.

| Skill | Run it with | What it does |
|---|---|---|
| training-video | `/aw-training:training-video` | Turns an approved script into narrated lesson videos: America West illustration style, Laura's voice (Fish Audio), English captions, loudness and quality checks. |
| video-style | `/aw-training:video-style` | The America West look and motion (characters, palette, type, branded cards) for any video, not just courses. |

You can also just describe the job ("make the lesson videos for this script") and Claude will pick the skill.

## What's new in 1.1

**Story style** is now the default look. Characters walk, talk and react, so each point is acted out instead of listed, and text has one fixed place instead of floating in labels. Set `STYLE = "classic"` in `course_config.py` to keep the first look.

Already installed? Run `/plugin marketplace update america-west-tools`, then `/plugin update aw-training@america-west-tools`, and restart Claude Code.

## Install

1. In Claude Code, add the marketplace, then install the plugin:
   ```
   /plugin marketplace add maespela/aw-training-plugin
   /plugin install aw-training@america-west-tools
   ```
2. Restart Claude Code.

## What each person needs for videos

- A Fish Audio API key, saved in `~/.fish/key` (or set as `FISH_API_KEY`). Each person uses their own key. Never put a key in this folder.
- `python3` with `pip install numpy faster-whisper pillow playwright`, then `playwright install chromium`
- `ffmpeg` and Node.js (`brew install ffmpeg node` on a Mac)
- Recommended: the HyperFrames plugin, for help writing scenes

## What's inside

```
plugins/aw-training/skills/
  training-video/
    SKILL.md                     the workflow and the rules
    references/                  story style, design direction, characters and motion, HyperFrames and ffmpeg
    toolkit/                     the engine, copied into each new project
    examples/story-style/        the current look, with made-up content
    examples/mandated-reporter/  Video 1 and 2 scene code (classic look)
  video-style/SKILL.md           points any video at the same style and parts
```
