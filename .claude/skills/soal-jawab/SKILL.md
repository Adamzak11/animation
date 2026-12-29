---
name: soal-jawab
description: Make a MamatKilat question-and-answer 3D short (the workflow behind "Claude PERCUMA boleh buat apa je?"). Two 3D characters on a black stage with a gold grid floor, Mamat (cap, beard, lightning shirt) and the glowing orange Claude mascot "sotong", talk to each other with real Malay voices (ElevenLabs, Shahrul and Aisyah). Mouths move with the voice, subtitles pop word by word, 3D cards fly out of the mascot, and it ends with a Follow scene. 9:16, 1080p, 60 fps, about 15 to 60 seconds, all drawn by code with Three.js. Use it when the user says "soal jawab", "style soal jawab", "video Mamat dan sotong", "macam video Claude percuma", "dua karakter berbual", or asks for a talking, Q&A or explainer video with the Claude mascot and MamatKilat. Not for the ek-ok cartoon in the warung (use kartun-kilat), tips on a 3D keyboard (use 3d-lawa), real buildings (use 3d-building) or A1 history videos (use a1).
---

# Soal jawab: Mamat and the Claude mascot

One character asks, the other answers, one question per scene. The asker says what the viewer is thinking; every answer is **shown** as a 3D object, not only spoken. The voices set all the timing.

Reference build: `videos/claude-percuma/` (45.5 s, 8 scenes). The format came from the breakdown in `reports/tiktok-whatif-claude-code/`. Never reuse that creator's script, voices or characters.

**Talk to the user in Malay.** Rules this user has set:
- **Storyboard first. No voice or film render until they say so.**
- Voices: **Shahrul = Mamat, Aisyah = sotong**. In the reference film the mascot asks and Mamat answers; ask which way round only if the topic makes it unclear.
- When the mascot is silent its mouth is a long straight line.
- Final render: 1080×1920, 60 fps, 12 Mbps. Quick pacing. Text in the TikTok safe zone.
- Ending line: "Follow untuk tahu lebih lagi tentang AI!" No "Nak tahu caranya?".
- They care about ElevenLabs credits: state the cost before, and the total after.

The mascot belongs to Anthropic. Use it for sharing about Claude, put "Video ini bukan video rasmi Anthropic" in the caption, and never make it MamatKilat's logo.

All commands run from the project folder, `videos/<slug>/`.

## Workflow

### 1. Facts first
Read the official pages of the app itself. Write every claim with its source and the date in `RUJUKAN.md`, plus a "Jangan dakwa" list. Say what is an illustration (search box, scores, names).

### 2. Start the project
```bash
python3 .claude/skills/soal-jawab/scripts/baru.py <slug>                          # short 20 s sample, 4 scenes
python3 .claude/skills/soal-jawab/scripts/baru.py <slug> --contoh claude-percuma  # the full film as a starting point
```
Either way the text is a placeholder and must all be replaced.

### 3. Write the topic (four files only)
| File | What it holds |
|---|---|
| `data/naskah.json` | title, voices, dialogue scene by scene, labels, the mascot's mood |
| `scene/babak.js` | props (`PROP`), camera cuts and acting for each scene |
| `data/bunyi.json` | sound effects and music |
| `boards/frames.json` | which moments go on the storyboard |

Dialogue rules, story shape and caption: `references/cerita.md`. Props, poses, eyes and camera: `references/komponen.md`. Everything else in `scene/` is engine; leave it alone. A scene with no entry in `babak.js` still works: they look at each other, talk, and the mascot hops at the end.

Then `python3 tools/suara.py`. Without voice files it **estimates** the timing (46.5 s against 45.5 s real for the reference film), so the storyboard needs no credits.

Tie events to words, not seconds: `W('had', 'opus')` in `babak.js`, `"had@opus$+0.3"` in the JSON files. Then nothing needs retiming when the real voices arrive.

### 4. Test, storyboard, then STOP
```bash
export PW=$(node -e "console.log(require.resolve('playwright'))")
node tools/bingkai.mjs 432 kerja/uji 5 cangkuk+1,satu@siap+0.3,dua@habis+0.6 && python3 tools/lembar.py kerja/uji kerja/uji.jpg 6
node tools/papan.mjs 1          # boards/storyboard.jpg
```
- Delete `boards/stills/` after changing a scene, because existing panels are skipped.
- Look at every panel. Common faults: a card behind the label or off the right edge, a prop over a face, half-typed text.
- For a big moment (the mascot "dying", a new trick) also send a short silent test clip.
- Send `boards/storyboard.jpg` with SendUserFile. Give the sources, voices, credits and render time. **Wait for approval.**

### 5. Voices (after approval)
1. `python3 tools/suara.py --teks` prints the exact text for each character. Make **one** `creative_generate_speech` call per character: `eleven_v4`, `generations_count: 1`, Shahrul - Energetic Social Media Creator (`1uDSnuWUOvbosqTWAzfW`) and Aisyah - Energetic Anime Character (`AHZrC3koSCQHU4zbOI0Z`). Confirm both with `creative_list_voices`.
2. Poll `creative_get_flow_run_status` until completed, then straight away `python3 -I tools/ambil.py <generation_id> mamat` and the same with `sotong` (audio plus word times; links expire in about a day).
3. `python3 tools/suara.py` checks the script against the recording, places every line, and makes both mouths move. Check the scene list it prints.
4. `python3 tools/bunyi.py`, then `python3 -I tools/dengar.py assets/audio/campuran.wav`. You cannot hear: Gemini gives a second opinion and the user should listen. Send the mix as MP3 **before** the long render and ask whether any line should change. Details: `references/bunyi.md`.

### 6. Render
```bash
LEBAR=216 CAHAYA=1 bash tools/render.sh renders/draf     # rough draft, checks motion and errors
bash tools/render.sh                                     # full quality, run it as a background task
python3 tools/kemajuan.py                                # progress and finish time in Malaysian time
bash tools/gabung.sh renders/filem renders/<slug>-final.mp4
```
- **After a late change,** run `suara.py` and `bunyi.py`, then the same render command: only frames that really changed are redone, and extra frames past the new end are removed. A change near the end is cheap; a line near the start that changes length moves everything after it, so most frames are redone. Stop your own running render first (by its task id).
- The tool cannot see a change in how a prop is **drawn**. After editing one, use `PAKSA=<prop name> bash tools/render.sh`; after editing the engine, `PAKSA=semua`.
- Sound changes need no new frames: `bunyi.py`, then `gabung.sh`.

### 7. Check and deliver
- `python3 tools/semak.py renders/<slug>-final.mp4`, then look at `kerja/semak.jpg`. Expect 1080×1920, 60 fps, about 12 Mbps, −14 LUFS, peak below −1, and jumps only at cuts. Look closely at anything marked `semak`.
- Send the MP4 with a caption (template in `references/cerita.md`). Remind the user to keep the file, because MP4s stay out of git, and to turn on TikTok's AI-generated label.
- Keep `STORYBOARD.md` and `RUJUKAN.md` in the project folder. **Do not commit the video project.** The user wants only skills and workflow on GitHub; `videos/` is git-ignored for new projects. If they may want changes in a later session, offer the project folder as a zip. Commit only improvements to this skill (new props, lessons, tool fixes) and push them to the working branch.

## Cost and time (45 s film)
| Item | Guide |
|---|---|
| Two voices, 1 version each | about 315 credits (half a credit per character, tags included) |
| Changing one line later | about 35 credits, or 0 if words are only cut |
| Music and effects | 0, included track and effects made by code |
| Storyboard, 18 panels | about 2 minutes |
| Final render, 2,730 frames | about 35 to 45 minutes on 4 cores, no GPU |

Never repeat an ElevenLabs generation call to retry; each call is charged. What went wrong last time: `references/pengajaran.md`.
