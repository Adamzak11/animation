# Lessons from the first film

| Problem | Fix, already in the template unless noted |
|---|---|
| Lit key too bright to read | Lower glow, dark legend kept |
| Subtitles over a bright key | Close-ups place the key above y 1100. **Check every storyboard panel** |
| Label covered the window or the title | Title is protected; for windows adjust `dx`, `dy` |
| Speech card cross-faded into the message, text looked doubled | One object that shrinks into the bubble (`kadUcap`) |
| "Balasan" area appeared in one frame | It grows over .3 s |
| Follow logo half drawn in one frame | Page waits for the logo to decode |
| Music peaked at 0 dBFS after AAC encoding | Limiter works at 192 kHz, 320 kb/s audio |
| Render estimate was 45 minutes | Dark scenes at 648 px and 8 samples: about 30 minutes, no visible difference |
| ElevenLabs links expired after a day | Run `ambil.py` as soon as the status is completed |
| All timing was written by hand and redone after the voice came | Times now follow the words |

Regression check used when this skill was made: the reference film rebuilt with `--contoh quick-write` and the original voice gave the same word times, and 14 frames matched pixel for pixel apart from the sound-wave dots and one small note that sits a few pixels lower. Repeat that comparison after changing engine files:
`python3 .claude/skills/3d-lawa/scripts/baru.py uji --contoh quick-write --dir <scratch folder>`, copy `suara-shahrul.mp3` (as `suara-asal.mp3`) and `kata-asal.json` from `videos/claude-quick-write/`, then compare frames made with `tools/filem.mjs`.
