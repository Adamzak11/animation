---
name: 3d-lawa
description: Make a MamatKilat "3D lawa" tech short (the workflow behind "4 trik Claude ramai tak tahu"). A close-up 3D keyboard on a dark desk is the stage, keys glow yellow and get pressed, clean app windows float above it, and an energetic Malay narrator (ElevenLabs, Shahrul) explains tips while subtitles rise word by word in time with the voice, ending with a save-this list and a Follow scene. 9:16, 1080p, 30 fps, about 20 to 60 seconds, all drawn by code with Three.js. Use it when the user says "3d lawa", "style 3d lawa", "style papan kekunci", "macam video 4 trik Claude", or asks for a tips, tutorial, app-feature or AI-info video with a narrator and a premium 3D look for MamatKilat. Not for the ek-ok cartoon (use kartun-kilat), real buildings (use 3d-building) or A1 history videos (use a1).
---

# 3D Lawa: keyboard stage, floating windows, real voice

One 3D keyboard stays on screen for the whole film. The camera moves; the place does not change. Every tip is shown as an action: a key lights up, a window appears, something in it changes. The narrator's voice sets all the timing.

Reference build: `videos/claude-quick-write/` (52.5 s, 8 scenes). The style came from the breakdown in `reports/tiktok-zulhilmi-quickwrite/`. Never reuse that creator's script, voice, footage or window designs.

**Talk to the user in Malay.** Rules this user has set:
- **Storyboard first. No voice, music or film render until they say so.**
- Pacing is quick: title readable in the first half second, one idea per scene.
- Text stays in the TikTok safe zone. Say plainly what is confirmed and what is an illustration.
- They care about ElevenLabs credits: state the cost before, and the total after.

All commands run from the project folder, `videos/<slug>/`.

## Workflow

### 1. Facts first
- Read the official help page or changelog of the app itself. Write every claim and its source in `RUJUKAN.md`, with a "Jangan dakwa" list.
- If the user gave a reference video, use different information from it, not a rewording.
- Windows are drawn by code. No company logos; write names as text. If a real settings screen is shown, add a `nota` saying the real one may look different.

### 2. Start the project
```bash
python3 .claude/skills/3d-lawa/scripts/baru.py <slug>                        # short 25 s sample, 5 scenes
python3 .claude/skills/3d-lawa/scripts/baru.py <slug> --contoh quick-write   # the full 52 s film as a starting point
```
Either way the text is a placeholder and must all be replaced.

### 3. Write the topic (four files only)
| File | What it holds |
|---|---|
| `data/naskah.json` | title, voice, and the script scene by scene. Subtitles and scene lengths come from it |
| `scene/babak.js` | camera and windows for each scene |
| `data/bunyi.json` | sound effects and music |
| `boards/frames.json` | which moments go on the storyboard |

Script rules, story shape and caption: `references/cerita.md`. Every camera move and window, with examples: `references/komponen.md`. Everything else in `scene/` is engine; leave it alone.

Then `python3 tools/suara.py`. Without a voice file it **estimates** the timing (about 4% off for the first film), so the storyboard needs no credits.

Tie events to words, not seconds: `di('satu', 'terus')` in `babak.js`, `"satu@terus$+0.3"` in the JSON files. Then nothing needs retiming when the real voice arrives.

### 4. Test, storyboard, then STOP
```bash
node tools/bingkai.mjs 432 kerja/uji 4 satu+1.4,satu@terus,dua+6 && python3 tools/lembar.py kerja/uji kerja/uji.jpg 6
node tools/papan.mjs 1          # boards/storyboard.jpg
```
- Delete `boards/stills/` after changing a scene, because existing panels are skipped.
- Look at every panel. Common faults: subtitles over a lit key, a label over the title, a window lower than y 1150, half-typed text.
- Send `boards/storyboard.jpg` with SendUserFile. Give the sources, what is new, the voice, credits and render time. **Wait for approval.**

### 5. Voice and music (after approval)
1. `python3 tools/suara.py --teks` prints the exact text. Generate with `creative_generate_speech`: `eleven_v4`, voice **Shahrul - Energetic Social Media Creator** (`1uDSnuWUOvbosqTWAzfW`, confirm with `creative_list_voices`), `generations_count: 1`.
2. Poll `creative_get_flow_run_status` until completed, then straight away `python3 -I tools/ambil.py <generation_id> suara` (audio plus word times; the link expires in about a day).
3. `python3 tools/suara.py` cuts the voice at the quietest points and places each sentence. Check the scene list it prints.
4. Music: the included `muzik-teknologi.mp3` costs nothing and is arranged to any length. New music only if asked. Details: `references/bunyi.md`.
5. `python3 tools/bunyi.py`, then `python3 -I tools/dengar.py assets/audio/campuran.wav`. You cannot hear: Gemini gives a second opinion, and the user should listen. Send the mix as MP3 before the long render.

### 6. Render
```bash
UJI=1 bash tools/render.sh kerja/draf.mp4 kerja/filem-draf                       # rough draft of the motion, look at kerja/semak.jpg
nohup bash tools/render.sh renders/<slug>-final.mp4 > kerja/render.log 2>&1 &    # or run it as a background task
python3 tools/kemajuan.py                                                        # progress and finish time in Malaysian time
```
- Resumable: finished frames are skipped, and coarse frames come first, so motion can be checked early.
- Scenes marked `"gelap": true` render smaller and faster; use it only when `malap` dims the keyboard behind a large window.
- To fix one scene, delete only its frames in `renders/filem/` (frame = second × 30) and run the same command. Sound changes need no new frames: `python3 tools/bunyi.py`, then `bash tools/gabung.sh renders/filem <keluar.mp4>`.

### 7. Check and deliver
- `render.sh` ends with `semak.py`. Look at `kerja/semak.jpg`. Expect 1080×1920, 30 fps, about −14 LUFS, peak below −1, and jumps only at scene cuts or when a window enters.
- Send the MP4 with a caption (template in `references/cerita.md`). Remind the user to keep the file, because MP4s stay out of git, and to turn on TikTok's AI-generated label.
- Keep `STORYBOARD.md` and `RUJUKAN.md` in the project folder. **Do not commit the video project.** The user wants only skills and workflow on GitHub; `videos/` is git-ignored for new projects. If they may want changes in a later session, offer the project folder as a zip. Commit only improvements to this skill (new props, lessons, tool fixes) and push them to the working branch.

## Cost and time (52 s film)
| Item | Guide |
|---|---|
| Voice, 1 version | about 310 credits (half a credit per character) |
| Music | 0 with the included track, about 405 credits for a new one |
| Sound effects | 0, made by code |
| Storyboard, 14 panels | about 1 minute |
| Final render | about 30 minutes on 4 cores, no GPU |

Never repeat an ElevenLabs generation call to retry; each call is charged. What went wrong last time: `references/pengajaran.md`.
