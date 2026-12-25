# Sound

`tools/bunyi.py` mixes three layers to −14 LUFS: music, babble (`tools/celoteh.py`) and effects. Music ducks under the babble by itself.

## data/bunyi.json
```json
{ "muzik": { "fail": "muzik-komedi.mp3", "potong": "auto", "rentak": "masuk", "cerah": "follow",
             "gelap": [["dua", "tiga"]], "senyap": [["empat+4.2", "empat+5"]] },
  "peralihan": ["satu", "dua"],
  "kesan": [["satu+0.82", "pop", -8, 700]] }
```
- Times are seconds, or `"<babak>+<seconds>"`. Prefer the second form: it survives timing changes.
- `rentak`: where the groove starts. `cerah`: where the bright part starts (`siang` if there is one, else `follow`).
- `gelap` muffles the music for a villain. `senyap` cuts it for a joke; restart it on the beat.
- `peralihan`: scenes that open with the lightning wipe. Keep it the same as `PUSAT` in `babak.js`.
- `kesan`: `[time, name, dB, …options]`.

| Made by code | Options | Recorded | |
|---|---|---|---|
| `pop` | pitch (600–900) | `land` | something heavy lands |
| `boing` | pitch, length | `click` | cursor |
| `jatuh` | falling whistle, .42 s | `stamp` | sign, stamp |
| `desir` | length, peak | `coins` | coins |
| `loceng` | notes in Hz | `kaching` | payment |
| `getar` | length, phone buzz | `flip` | paper |
| `sambar`, `desis` | lightning, sizzle | `guruh` | thunder |
| `dengung` | length, bot hum | | |
| `retak`, `gigi` | crack; dial clicks (count) | | |

Levels that worked: pops −8, landings −1 to −7, jokes +2, boings −5 to −13. For lightning use `sambar` 2, `guruh` −6, then `desis` −7 at +0.35 s.

## Babble
One 135 ms "ek" or "ok" per syllable, Mamat about 230 Hz, Kilat about 430 Hz. The first version sounded like a harsh synth; softer harmonics, a smooth start and a little room echo fixed it. Do not raise the brightness.

## New music
ElevenLabs `eleven_music_v2_5`, one version, `{"duration_seconds": <film + 2>, "instrumental": true, "lyrics_type": "instrumental"}`:

> Instrumental playful quirky claymation comedy score for a cute 3D cartoon explainer, exactly 120 BPM, 4/4, no vocals, no voices, no humming. Tight, bouncy, clean mix with lots of space for dialogue. 0-4s: sneaky, muted pizzicato, sparse. 4s: a clear hit, then a bouncy groove: plucky bass, finger snaps, marimba, light drums. [one line per scene, with seconds]. [day scene]s: big bright happy drop with claps, ukulele, brass, full drums. Last second: one short button hit and stop.

Then measure where the parts really are (level per second in low, mid and high bands). The included track was asked for a drop at 34 s and gave it at 36 s. Write `potong` as a list of `[video second, music second, length, dB]`, cutting only on multiples of 0.5 s, and starting repeats 2 s apart so bars stay in step.
