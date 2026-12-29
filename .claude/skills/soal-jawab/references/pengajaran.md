# Lessons from the first film

| Problem | Fix, already in the template unless noted |
|---|---|
| Mascot shook while talking fast: it flipped sides on every syllable, 3 frames each at 60 fps | One soft sway per word. **Judge motion at 60 fps, not from stills** |
| Landing in a close-up snapped in one frame | Fourth value of `loncat` = 1 |
| Ending changed twice during the render | Only changed frames are redone; ask about the lines before the long render |
| `python3 tools/suara.py \| head` cut the script off and left old mouth data | Files are written before anything is printed |
| "Esok" came out as "Sok" | `kuatkan` helps a little; better to avoid weak first vowels |
| Subtitle stayed 4 frames after the cut | It now ends on the cut |
| One-frame camera flash when Mamat's last line starts with "Follow" | Cuts closer than .25 s are merged |
| Price sticker covered the mouth | Sticker goes on the forehead |
| Grey "dead" mascot too bright to read as dead | Darker grey, glow off, floor light off |
| Revival hop covered the table | Low hop (.16) |
| Mascot first looked flat and sharp-edged | Rounded blocks, glowing rim, floor light. Do not remove |

Check used when this skill was made: the reference film rebuilt with `--contoh claude-percuma` and the original voices gave the same word times and the same pose, camera, props and text in all 2,730 frames. Of 13 frames compared as pictures, only small text that now shrinks to fit inside its card differed. Repeat that comparison after changing engine files: copy `suara-*.mp3` and `kata-*.json` from `videos/claude-percuma/`.
