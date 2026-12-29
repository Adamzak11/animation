---
name: a1
description: A1 style and workflow for MamatKilat's 60-second Malay history shorts ("Sejarah Yang Ramai Tak Tahu"), built with HyperFrames and ElevenLabs. It gives a retro paper-collage look with torn-paper wipes, sunbursts and rubber stamps, a storytelling narrator voice, and a closing Follow scene with the creator's sticker photo. Use it when the user says A1, gaya A1 or style A1, or asks for another video like the Emden / Pulau Pinang one, a "kisah sejarah" short, or any video in this series.
---

# A1: kisah sejarah 60 saat (gaya kolaj kertas)

A1 is the house format of the series **"Sejarah Yang Ramai Tak Tahu"**. Each video is a true, little-known history story, mostly Malaysian or Nusantara, told in Malay in 60 seconds:

- **Picture:** 100% code-drawn HyperFrames motion graphics in a retro paper-collage style.
- **Sound:** an ElevenLabs narrator, music and sound effects.
- **Ending:** a Follow call to action with the creator's photo.

The reference build is `videos/emden-pulau-pinang/`. Its `tools/build_scenes.py` shows every scene technique in use: a ship sliding in, a ring drawn round an object, a wanted poster, a torpedo wake, an explosion flash and a ship sinking, lifebuoys, a calendar flip, a map route drawn on, and a tombstone.

**Always talk to the user in Malay.** The user wants a storyboard **before** any render, and a draft preview before the final render. Do not render until they say so.

## Before you start

1. Load the `hyperframes` skill. It holds the render contract: paused timelines, `fromTo`, no randomness, ids on audio. A1 sits on top of it.
2. CLI: `node /root/.claude/skills/hyperframes/scripts/plugin-cli.mjs <cmd>`. Below this is written `hf <cmd>`. Run it from the project folder.
3. Create the project with `hf init videos/<slug> --example blank --resolution portrait --non-interactive`. Then add `.gitignore` with `.hyperframes/`, `renders/`, `node_modules/` and `*.mp4`.
4. Kit: `.claude/skills/a1/scripts/a1kit.py` provides the palette, CSS classes, backgrounds, `scene()` with `pop / out / stamp / count`, the `wipes()` and `paper()` overlays, `cta()` with the creator sticker, and `Kit.index()`, which writes the root `index.html`. Write the project's own builder at `videos/<slug>/tools/build_scenes.py` and start it with:
   ```python
   import sys; sys.path.insert(0, "/home/user/animation/.claude/skills/a1/scripts")
   from a1kit import *
   ```
   Style rules and layout positions: `references/gaya.md`.

## Workflow

### 1. Choose and verify the story
- Pick a true story that has three things: a concrete **date and place** for the hook, a **twist** ("Tapi yang ramai tak tahu…"), and a **trace that survives today** (a grave, a building, a name).
- Check every number and name in at least 2 sources with WebSearch. Keep the links, because the user gets them.
- Use safe wording when sources disagree. For example, write "lebih 80" when sources give 81 to 89.

### 2. Script (Malay, about 150–160 words)
- **Beats:** hook (date + place) → setup → reveal → action → number → twist → ending → trace today → CTA.
- **CTA line, always the same:** "Follow untuk lebih banyak kisah sejarah yang ramai tak tahu."
- **Writing rules:**
  - Write numbers in words (tiga puluh enam).
  - Use "…" for dramatic pauses.
  - Keep foreign names short and say what each one is ("kapal Rusia, Zhemchug").

### 3. Voice (ElevenLabs)
- **Generate:** `creative_generate_speech` with model `eleven_v4`, voice **Zulfikar – Expressive Narrator** (`JxGaUarxt3GRo9esNZZ6`; confirm with `creative_list_voices`) and `generations_count: 2`.
- **Pick a take:** have Gemini compare the takes (`scripts/judge_audio.py` pattern). Keep the other take in `assets/audio/vo_take2_60s.mp3`.
- **Fit to 60 s:** `ffmpeg -i raw.mp3 -af "atempo=<raw/60>,loudnorm=I=-16:TP=-1.5:LRA=11" assets/audio/voiceover.mp3`. Keep atempo at 1.10 or below; if it needs more, shorten the script instead.
- **Word timings:** `hf transcribe assets/audio/voiceover.mp3`. If Malay comes out poorly, use ElevenLabs `creative_transcribe_audio`. Every pop and stamp lands on a word time.

### 4. Scene plan and build
- **Shape:** 8–10 scenes of 3–10 s each, with the CTA as the last 3.8 s. Total length is the voice length plus about 0.4 s.
- **Background per mood:** peach for a calm opening, red for a reveal, teal for facts, yellow for a twist, purple for a memorial, red for the CTA.
- **Topic art:** draw flat SVG art in `assets/img/` using the palette. No photos except the creator.
- **Overlays:** call `kit.write("wipes", wipes(cut_times))` and `kit.write("paper", paper(total))`.
- **CTA:** `kit.creator()` copies the sticker into the project, then `kit.write("cta", cta(start, 3.8, ship=...))`.
- **Root:** `kit.index(title, total, scenes, audio)`. Audio lanes are listed in `references/audio.md`.

### 5. Check
- Run `hf check --json`. Fix every error, and fix warnings about contrast, overlap, safe zone and line holds.
- Then run `hf snapshot --at …` and look at the frames yourself.
- Common fixes: `references/gaya.md` § Lessons.

### 6. Storyboard, then stop
- Snapshot about 14 stills: `hf snapshot --at a,b,… --no-end -o boards/stills`.
- Write `boards/frames.json`, then run `python3 .claude/skills/a1/scripts/storyboard.py videos/<slug> boards/frames.json --title "…"`.
- Send `boards/storyboard.jpg` and `assets/audio/voiceover.mp3` with SendUserFile.
- In Malay, tell the user the story, the sources and the voice.
- **Wait for approval.**

### 7. Music and sound effects (ElevenLabs)
- **Music:** `eleven_music_v2_5`, instrumental, 2 s longer than the film, with a prompt written section by section to follow the story. Templates are in `references/audio.md`.
- **Sound effects:** one per story event (ambience, ship, weapon, sinking water, splash, flip, cannon, bell, morse), using `eleven_text_to_sound_v3`. You get 4 variants by default.
  - Download every variant.
  - Choose with `judge_audio.py pick`, and line its `peak_s` up with the frame.
  - Normalise and fade with `scripts/fit_audio.sh` so nothing cuts hard at a wipe.
- **Mix the music bed:** `scripts/mix_music.sh` does the intro boost, the dips under quiet scenes and the ducking under the voice. Mount it at `data-volume 0.55`.

### 8. Draft preview, then final
- **Draft:** `hf render -q draft -o renders/<slug>-preview.mp4` (about 3 min).
- **Check the draft:**
  - Run `judge_audio.py mix renders/…mp4 "<list of moments>"`.
  - Measure loudness with ffmpeg `ebur128`. Target about −14 LUFS with true peak at −1 dBFS or below.
  - Extract a strip of frames and look at it.
- Send the draft and wait for the user's word.
- **Final:** `hf render -q delivery -o renders/<slug>-final.mp4`, verify it the same way, then send it.
- MP4s stay out of git, so remind the user to keep the copy you sent.

### 9. Publishing pack (when asked)
Give the user:
- 3 captions
- hashtags
- SEO title, description and keywords
- 2–3 cover prompts with the title included (use `gpt-image-2`)
- the playlist name **"Sejarah Yang Ramai Tak Tahu"** (alternative: "Sejarah Kilat ⚡")

Templates are in `references/terbit.md`.

### 10. Save
**Do not commit the video project.** The user wants only skills and workflow on GitHub; `videos/` is git-ignored for new projects. If they may want changes in a later session, offer the project folder as a zip. Commit only improvements to this skill (kit, templates, lessons) and push them to the working branch.

## Credits (ElevenLabs, rough guide)
| Item | Credits |
|---|---|
| Voice, 2 takes | about 900 |
| Music, 62 s | about 465 |
| Sound effects, 9 kinds × 4 variants | about 300 |

Speech, music and sound effects need no cost confirmation. Never repeat a generation call to retry, because each call is charged again.
