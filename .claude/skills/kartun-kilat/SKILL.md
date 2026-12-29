---
name: kartun-kilat
description: Make a MamatKilat clay-style 3D cartoon short (the workflow behind "Kenapa bank asyik OFFLINE?"). Mamat and the yellow bolt mascot Kilat explain a topic in a warung with no narrator, only "ek ok ok ek" babble sounds and big subtitles, plus step cards, comedy music, sound effects and a Follow scene with the TikTok logo, as a 9:16 1080p video of about 20 to 60 seconds. Everything is drawn by code with Three.js. Use it when the user says "kartun kilat", "kartun MamatKilat", "style tanah liat", "style macam video bank", "watak ek ok", or asks for a cute 3D explainer, tips, news or AI-info video for the MamatKilat brand. Not for A1 paper-collage history videos (use a1) or realistic buildings (use 3d-building).
---

# Kartun Kilat: MamatKilat clay cartoon

Two characters talk in a warung at night. **Mamat** (white kopiah, glasses, bolt hoodie) asks what the audience is asking. **Kilat** (yellow bolt) answers in short steps. They babble; the viewer reads the subtitles. One big joke in the middle, daylight at the end, then Follow.

Reference build: `videos/app-bank-offline/` (43 s, 8 scenes). The style came from the breakdown in `reports/threads-zafran-oren/`. Use our own characters only, never the boy or "Oren" from that video.

**Talk to the user in Malay.** Rules this user has set:
- **Storyboard first. No film render until they say so.**
- Pacing is quick: a hook in the first second, one idea per scene.
- Text stays in the TikTok safe zone. The Follow scene uses the MamatKilat TikTok logo (`gambar/logo-tiktok.png`).
- Say plainly what is confirmed and what is not.

All commands run from the project folder, `videos/<slug>/`.

## Workflow

### 1. Facts first
- For news or advice, check every claim with at least one official source and one news source. Write them in `RUJUKAN.md` with a "Jangan dakwa" list.
- If a cause is unconfirmed, a character must say so on screen ("Bank tak sahkan pun."). Attribute claims to who said them ("Menteri kata…").
- News goes stale. Put dates on the card, avoid "sekarang", and search again just before the final render.
- No real company logos, no scannable QR codes, no real banknotes. The props in the set are already generic.

### 2. Start the project (from the repo root)
```bash
python3 .claude/skills/kartun-kilat/scripts/baru.py <slug>
```
The template is a working 19 s sample. Its text is placeholder and must all be replaced.

### 3. Write the topic (five files only)
| File | What it holds |
|---|---|
| `scene/skrip.js` | length, title, scene start times, dialogue, profile text |
| `scene/kad.js` | the step cards, with sources |
| `scene/babak.js` | movement of each scene |
| `data/bunyi.json` | sound effects and music arrangement |
| `boards/frames.json` | which moments go on the storyboard |

Story shape, writing rules and scene recipes: `references/cerita.md`. Characters, props, face options, card types and how to model a new prop: `references/watak-set.md`. Everything else in `scene/` is engine; leave it alone unless adding a character or prop.

Then `node tools/masa.mjs`. Fix every warning before going on (overlaps, long subtitles, scenes off the beat).

### 4. Test, storyboard, then STOP
```bash
node tools/bingkai.mjs 540 kerja/uji 8 2,6,11 && python3 tools/lembar.py kerja/uji kerja/uji.jpg 6   # quick looks while posing
python3 tools/celoteh.py && python3 tools/bunyi.py                                                      # babble and mix
node tools/papan.mjs 1                                                                                  # boards/storyboard.jpg
```
- Delete `boards/stills/` after changing a scene, because existing frames are skipped.
- Look at every panel. Common faults: a hand or phone over a face, cards touching the kopiah, props cut off, subtitles over something that must be read.
- Send `boards/storyboard.jpg` and the sound (`assets/audio/campuran.wav` as MP3) with SendUserFile. Give the sources, what is unconfirmed, the cost and the render time. **Wait for approval.**

### 5. Music
- Default: the included `muzik-komedi.mp3` (120 BPM) costs nothing and is arranged to any length automatically.
- New music only if the user wants a different feel: one version, about 340 ElevenLabs credits. Prompt and arranging notes: `references/bunyi.md`.
- The babble and most effects are made by code and are free. You cannot hear: measure, run `python3 -I tools/dengar.py assets/audio/campuran.wav`, and ask the user to listen.

### 6. Render
```bash
nohup bash tools/render.sh renders/<slug>-final.mp4 > kerja/render.log 2>&1 &   # or run it as a background task
python3 tools/kemajuan.py                                                       # progress and finish time in Malaysian time
```
- One worker per core. 43 s took about 30 minutes on 4 cores without a GPU. It is resumable: finished frames are skipped, and coarse frames come first, so motion can be checked early.
- 3D is drawn at 864 px and scaled up; text is full 1080. Side by side with full size there was no visible difference. Do not go below 12 light samples for a final.
- To fix one scene later, delete only its frames in `renders/filem/` and run the same command. Sound changes need no new frames: `python3 tools/bunyi.py`, then `bash tools/gabung.sh renders/filem <keluar.mp4>`.

### 7. Check and deliver
- `python3 tools/semak.py renders/<slug>-final.mp4`, then look at `kerja/semak.jpg`. Expect 1080×1920, 30 fps, −14 LUFS, and big jumps only at scene cuts and planned flashes.
- Send the MP4 with a caption (template in `references/cerita.md`). Remind the user to keep the file, because MP4s stay out of git, and to turn on TikTok's AI-generated label.
- Keep `STORYBOARD.md` and `RUJUKAN.md` in the project folder. **Do not commit the video project.** The user wants only skills and workflow on GitHub; `videos/` is git-ignored for new projects. If they may want changes in a later session, offer the project folder as a zip. Commit only improvements to this skill (new props, lessons, tool fixes) and push them to the working branch.

## Cost and time
| Item | Guide |
|---|---|
| Voices and effects | 0 credits |
| Music | 0 with the included track, about 340 credits for a new one |
| Storyboard, 15 panels | about 1.5 minutes |
| Final render | about 0.7 minutes per second of film on 4 cores |

Never repeat an ElevenLabs generation call to retry; each call is charged. What went wrong last time: `references/pengajaran.md`.
