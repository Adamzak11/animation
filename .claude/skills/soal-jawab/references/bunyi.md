# Sound

`tools/bunyi.py` mixes voices, music and effects to −14 LUFS. Music drops 16 dB while someone speaks. Target: music 10–14 dB under the voice.

```json
{ "muzik": { "fail": "muzik-teknologi.mp3", "potong": "auto", "perlahan": ["had"], "kuat": 0 },
  "desir": { "ingat": -10 },
  "kesan": [["fail@word-0.04", "pop", -3, 494], ["had@dan-0.04", "jatuh", -1]] }
```
- Time: seconds, `"satu+1.2"`, `"satu@siap"` (word starts), `"satu@siap$"` (word ends), `"satu@siap#2"` (second time), plus an offset.
- `perlahan`: scenes where the music turns soft and muffled. `desir`: whoosh level per scene.
- Automatic: opening hit, whoosh at every scene change, and the Follow button (`tutup`) one second before the end. `"auto": false` turns off the first and last.

| Effect | After dB | |
|---|---|---|
| `pop` | pitch (420–760) | something appears; raise the pitch step by step for a row of things |
| `boing` | – | hop, funny reaction |
| `ketik` | count, per second | typing in a card |
| `loceng` | notes in Hz | success, yellow stamp |
| `lompatan`, `syiling` | – | game jump and coin, .42 s apart |
| `padam` | seconds | power running out; start it with `matikan` |
| `jatuh` | – | body hits the floor, .1 s after "dead" |
| `hidup` | – | power back, with `hidupkan` |
| `salah`, `coret` | – | error buzz; strike-through |
| `desir`, `sapu`, `dentum`, `kilat` | – | whoosh, sweep, low hit, spark |

Levels that worked: pops −3 to −7, bells −9 to −13, typing −13, boing −6 to −12.

Music: `muzik-teknologi.mp3`, 54 s, 120 BPM. `"auto"` puts the groove at the second scene and the final hit one second before the end, for any length up to about a minute. New music only if the user asks (about 405 credits); prompt and arranging notes are in the `3d-lawa` skill, `references/bunyi.md`.
