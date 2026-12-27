# Sound

`tools/bunyi.py` mixes voice, music and effects to −14 LUFS. Music drops 16 dB while the narrator speaks and comes back by itself. Target: music 10–14 dB under the voice.

## data/bunyi.json
```json
{ "muzik": { "fail": "muzik-teknologi.mp3", "potong": "auto", "perlahan": ["privasi"], "kuat": 0 },
  "kesan": [["satu+0.9", "tekan", 1, "satu@5$+0.18"], ["satu@terus", "pop", -5, 480]] }
```
- Time: seconds, `"satu+1.2"`, `"satu@terus"` (word starts), `"satu@terus$"` (word ends), `"satu@terus#2"` (second time), plus an offset.
- `perlahan`: scenes where the music turns soft and muffled. `kuat`: music level in dB.
- Automatic: a whoosh at every scene change, a low hit when a step number lands. Do not add these.

| Effect | After dB | |
|---|---|---|
| `pop` | pitch (420–760) | window or card enters |
| `tekan` | time of release | large key pressed and held |
| `taip` | text, gap | keyboard typing by itself; same text and gap as `taip()` in `babak.js` |
| `ketik` | count, per second | typing in a command bar |
| `tulis` | letters, per second | answer being written |
| `nombor`, `naik` | count, gap | number keys; list rows rising |
| `sapu`, `desir` | – ; length, peak | highlight sweep; card changing shape |
| `coret`, `salah` | – | strike-through; error buzz |
| `loceng` | notes in Hz | success |
| `tutup` | – | Follow: key, spark, bell, low hit |
| `dentum`, `kilat` | – | low hit; electric spark |

Levels that worked: pops −4 to −8, typing −7 (loud) to −13 (background), bells −5 to −8.

## Included music
`muzik-teknologi.mp3`, 54 s, 120 BPM, no vocals. 0–8 s opening, 8–40 groove, 40–47 calm, 47–50 build, 50–52 full, final hit at 52. The beat sits 0.04 s early, which `fasa` corrects. `"auto"` puts the groove at the second scene and the final hit one second before the end. To arrange by hand, use `[[video second, music second, length], …]`, cutting only on half seconds.

## New music
`eleven_music_v2_5`, one version, `{"duration_seconds": <film + 2>, "instrumental": true, "lyrics_type": "instrumental"}`:

> Instrumental modern tech explainer background track for a fast vertical tutorial video, exactly 120 BPM, 4/4, minor key, no vocals, no voices, no humming, no vocal chops. Sleek, confident, premium, night-time desk mood. It sits under a male narrator, so keep the midrange open: tight sub bass, dry muted plucks, crisp hi-hats, finger snaps, soft analog synth pulse, little reverb, no lead melody fighting the voice. [one line per section, with seconds]. One short final button hit, then a short clean ring-out.

Fetch it with `python3 -I tools/ambil.py <generation_id> muzik-<nama>`. A new track needs its own `potong` list and `fasa`: measure where the beats and sections really are first.

## Voice
Other Malay voices the user has heard: Aisyah - Fun Tech Tutor (`XmeRlMmuoeaVCOYaIB3U`), Korok (`smkIXUwAKQJ9FYwr8iij`). The user chose Shahrul. With another voice the estimated timing will be less accurate until the voice is generated.
