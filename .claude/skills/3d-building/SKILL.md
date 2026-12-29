---
name: 3d-building
description: Build a realistic 3D drone-style film of a real building and its surroundings with Three.js, measured from the user's own drone footage (the workflow behind the Masjid Ittifaqiyah Kuantan video). It gives a blue scan intro that bursts into colour, a storm, a sunset, a beat-locked FPV flight, music and sound effects, and a title in the TikTok safe zone, as a 9:16 1080p60 video. Use it when the user says "3d building", "bangunan 3D", "buat 3D masjid/sekolah/rumah/kedai ...", "video dron 3D", or asks for another video like the Masjid Ittifaqiyah one. Not for A1 paper-collage history videos (use a1).
---

# 3D Building: a real place as a 3D drone film

The user names a building and, if possible, gives drone footage. You measure it, model it in metres, show a storyboard, and only then render a 44 s film. Everything is drawn by code. No AI video model is used.

Reference build: `videos/masjid-ittifaqiyah-kuantan/` (`scene/mosque.js` is the full example of a measured building).

**Talk to the user in Malay.** Rules this user has set:
- **Storyboard first. Do not render the film until they say so.**
- Focus on parts whose shape is confirmed. Say plainly what is measured and what is estimated.
- Pacing is quick. No waiting before the drop. "Potong" or "cepatkan" means cut time, not add effects.
- Text stays in the TikTok safe zone. The signature under the title is **Adamzak11**. The map credit sits at the very bottom.
- Music must hit hard and land on the drone's moves.

All commands below run from the project folder, `videos/<slug>/`. Set `export PW=$(node -e "console.log(require.resolve('playwright'))")` once.

## Workflow

### 1. Research the place
- Find photos (Google Maps, official sites), the satellite view and the coordinates. Ask the user for **their own drone footage**; it decides how accurate the model is. TikTok links download with `yt-dlp`.
- Photos by other people are for looking only. Never commit them or use them as textures. The user's own footage may be used as texture.
- No footage at all: tell the user the shape will be an estimate from photos, and ask whether that is all right before modelling.

### 2. Start the project (from the repo root)
```bash
python3 .claude/skills/3d-building/scripts/baru.py <slug> --nama "NAMA BANGUNAN" --lat 3.1419 --lon 101.6917
```
This copies the engine, installs three, downloads roads and buildings from OpenStreetMap, and reuses textures already in the repo (about 400 MB download otherwise). Then fill in `scene/tapak.json`: every site setting is explained in `references/tapak.md`.

### 3. Measure
- Extract 3 or more sharp frames from different directions to `rujukan/dron/<detik>.png`. Mark the same corners in each frame and on the satellite image in `data/titik-piksel.json`.
- `python3 tools/ukur.py` solves the cameras and gives every point in metres (`data/ukur.json`). Good result: median error under 2 px. Fix any point it flags. Full method: `references/ukur.md`.
- Do not guess heights from photos. The mosque's minaret was guessed at 23 m and measured at 18 m.

### 4. Model the building
- Rewrite `scene/bangunan.js`. The shape in the template is only a placeholder; never show it to the user as their building. Build from the measured points with the helpers in `scene/alat.js`.
- Check every object against the footage: signs, sheds, tents, parked cars, trees.
- Compare from the drone's own camera, then look at the result:
  ```bash
  node scene/render.mjs 1280 kerja/semak semua semak.json 720 && python3 tools/banding.py rujukan/dron
  ```

### 5. Make it realistic
`node scene/render.mjs 540 kerja/topo topo && python3 tools/orto.py rujukan/dron`, then inspect `kerja/orto-semak.jpg`. This bakes shade and puts the real roof and ground colours on the model. Run it again after any change of shape. Without footage run `python3 tools/orto.py` alone for the shade. Materials, sky and tree notes: `references/rupa.md`.

### 6. Flight path and storyboard, then STOP
- Adapt `KUNCI` in `tools/laluan.py` and run it until it reports `tiada pelanggaran`. It also needs `data/ao.png` from step 5.
- Storyboard frames come from the real path, so what the user approves is what gets rendered:
  ```bash
  node scene/filem.mjs 1080 boards/stills $(node tools/board.cjs --senarai) && node tools/board.cjs
  ```
  Delete old files in `boards/stills/` first when the path or model changed: existing frames are skipped.
- Look at every panel yourself. Send `boards/storyboard.jpg` and `boards/banding.jpg` with SendUserFile, list what is measured and what is estimated, and **wait for approval**.

### 7. Music and sound
- Music: ElevenLabs `eleven_music_v2_5`, instrumental, exactly 120 BPM, 2 variants. Prompt and mixing notes: `references/bunyi.md`. Save as `assets/audio/muzik-mentah.mp3`.
- `python3 tools/muzik.py --analisis`, set `muzik.potong` in `tapak.json`, then `python3 tools/muzik.py`. All three lines must say `kena`, with no silence warning.
- Run `python3 tools/laluan.py` again (the camera pulses with the drums), then `python3 tools/bunyi.py`.
- Sound effects are already included and cost nothing. Generate new ones only for something special to the place.
- You cannot hear audio. Measure it, ask Gemini with `python3 tools/dengar.py assets/audio/campuran.wav`, and tell the user to listen.

### 8. Render
1. Test strip first, one frame in 30 at 270 px: `node scene/filem.mjs 270 kerja/uji 0-2639:30`, then `python3 tools/lembar.py kerja/uji kerja/uji.jpg`. Look for clipping, jumps and empty frames.
2. Time 6 full-size frames, then give the user a clock time in Malaysian time.
3. Full render in the background, 3 processes on 4 cores. It is resumable, because finished frames are skipped:
   ```bash
   for r in 0-879 880-1759 1760-2639; do node scene/filem.mjs 1080 renders/filem $r > kerja/filem-$r.log 2>&1 & done; wait
   ```
   The mosque took about 42 minutes for 2,760 frames without a GPU.
4. `node tools/tajuk.mjs`, then `bash tools/gabung.sh renders/filem renders/<slug>-final.mp4` (about 3 minutes, in the background).
5. `bash tools/semak.sh renders/<slug>-final.mp4` and look at `kerja/semak-video.jpg`. Expect 1080×1920, 60 fps, about −14 LUFS, peak at −1 dBFS or below.

For a later fix, delete and re-render only the frames that changed. Sound and title changes need no new frames.

### 9. Deliver and save
- Send the MP4. Remind the user to keep it, because MP4s stay out of git, and to put "Peta © OpenStreetMap contributors" in the caption: TikTok's own caption can cover the line at the bottom.
- Keep `STORYBOARD.md` (measured, estimated, dropped) and `RUJUKAN.md` (sources) in the project folder. **Do not commit the video project.** The user wants only skills and workflow on GitHub; `videos/` is git-ignored for new projects. If they may want changes in a later session, offer the project folder as a zip. Commit only improvements to this skill (tools, lessons) and push them to the working branch.

## Never
- No azan and no AI-sung vocals. If the user wants azan, ask for a real recording.
- No invented details presented as real. Weather and sunset are story effects; say so.
- No people's faces or number plates in ground textures.

## Cost and time
| Item | Guide |
|---|---|
| Music, 2 variants | about 700 ElevenLabs credits |
| New sound effects, if any | about 35 credits each |
| Storyboard, 12 panels at 1080 | about 1 to 2 minutes |
| Full film, 44 s at 1080p60 | about 45 minutes of rendering, no GPU |

Never repeat a generation call to retry; each call is charged. What went wrong last time and how it was fixed: `references/pengajaran.md`.
