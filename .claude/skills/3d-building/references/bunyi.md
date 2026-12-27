# Music and sound

## Music prompt (`eleven_music_v2_5`, `duration_seconds` 47, `instrumental` true, 2 variants)
> Instrumental epic cinematic hybrid orchestral trailer score for a fast FPV drone flight around [place], exactly 120 BPM, 4/4, D minor resolving to major. No vocals, no choir.
> 0-6s: dark pulsing synth and ticking, rising steadily, no silence before the drop.
> 6s: massive drop, taiko and brass on the downbeat; 6-18s driving percussion.
> 18-26s: breakdown, solo strings and piano, then a riser.
> 26s: second, bigger drop; 26-38s full orchestra and drums, emotional, soaring, heroic.
> 38-44s: one final huge hit at 38s, then a long ringing tail.

The model does not follow these times exactly. That is why the piece is cut to the beat sheet:

1. `python3 tools/muzik.py --analisis` prints loudness every 2 s and the strong hits.
2. Choose raw sections and write `muzik.potong`. For the mosque: `[[0,18,6],[6,26,12],[18,58,14],[32,38,4],[36,72,8.5]]`. Sections start on a bar, so use steps of 2 s in the raw music.
3. `python3 tools/muzik.py` must report `kena` three times. Move a cut by a few hundredths if a hit is slightly off.

The mosque's own `muzik-mentah.mp3` is a working example, but give each new film its own music.

## Sound effects
Included in `assets/audio/`: `imbas` scan, `gelombang` impact, `desir` and `desir2` whooshes, `hujan` rain, `guruh` thunder, `angin` wind. `bunyi.py` places them from `masa`. Set `desir` in `tapak.json` to the moments the camera passes close to something.

New effect: `eleven_text_to_sound_v3`, 4 variants, compare with Gemini, align its peak to the frame.

## Mix targets
- About −14 LUFS, true peak −1 dBFS or below.
- Rain tends to come out too quiet; Gemini flagged it twice, and the default was raised for that reason.
- Gemini's flash model is often busy (503) or slow. `dengar.py` falls back to the next model by itself. Its times are approximate; trust the measured hits.
