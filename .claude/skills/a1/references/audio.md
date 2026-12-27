# A1 audio

Claude cannot hear audio. Gemini listens instead (`scripts/judge_audio.py`), and ffmpeg measures. Always tell the user that the choices were made this way and ask them to listen.

## Voice
- **Generation:** ElevenLabs `eleven_v4`, voice Zulfikar – Expressive Narrator `JxGaUarxt3GRo9esNZZ6`, 2 takes.
- **Length:** a raw take of about 150 words runs about 64–65 s. atempo 1.08 brings it to 60 s.
- **Loudness:** −16 LUFS, true peak −1.5 dBFS.
- **Lane:** `vo` on track 3, volume 1.

## Music prompt template (`eleven_music_v2_5`, instrumental, total + 2 s)
Write the prompt section by section, to match the scene plan:

> Instrumental cinematic historical documentary score, <era> feel, <N> seconds, no vocals.
> 0-13s: calm, mysterious opening — soft sustained strings, gentle harp and celesta, slow ~80 BPM.
> 13-22s: suspicion builds — low pizzicato strings and ticking snare.
> 22-38s: danger and action — pounding timpani and taiko, urgent staccato strings, dark low brass stabs, ~120 BPM.
> 38-45s: sudden turn to compassion — drums drop out, warm hopeful solo French horn over soft strings.
> 45-52s: resolute and dramatic — steady military snare and full brass, building.
> 52-57s: somber and reflective — solo piano with soft cello, sparse.
> 57-62s: warm uplifting resolution — full strings swell to a gentle final chord.

The model tends to build steadily rather than follow every section. `mix_music.sh` fixes that afterwards:
- **Intro boost:** about +7 dB for the first ~16 s, which are often very quiet.
- **Dips:** ×0.6 under the twist scene and ×0.5 under the memorial scene.
- **Fades and ducking:** fade in and out, plus sidechain ducking under the voice.
- **Lane:** mount at `bgm` track 4, volume 0.55.

## Sound effect library (`eleven_text_to_sound_v3`, prompt_influence 0.4–0.5)
| Event | Prompt (shortened) | Length | When | Volume |
|---|---|---|---|---|
| Opening ambience | calm tropical harbour morning, gentle waves lapping wooden boats, distant seagulls | 14 s | 0 → first wipe, fade out 1.2 s | 0.45 |
| Ship arrives | old coal-fired steamship engine chugging, piston thumps, hissing steam | 5 s | Ship slide, fade in 0.6 s | 0.35 |
| Ship horn | (horn) | 3 s | Ship arrival | 0.4 |
| Reveal / document | vintage telegraph morse code tapping, radio static | 3 s | Poster or document reveal | 0.25 |
| Torpedo / launch | compressed-air thump, splash, underwater propeller whir | 3.5 s | Word "torpedo" − peak_s | 0.7 |
| Explosion | (explosion), trim 1.5 s with a fade for the second hit | 2.5 s | Flash frame | 0.9 / 0.6 |
| **Ship sinking** | large steel warship sinking: rushing water flooding in, heavy bubbling gurgles, metal hull groaning, muffled underwater rumble | 6 s, trim to the scene, fade 0.7 s | 0.4 s after the explosion | 0.85 |
| Splashes | several lifebuoys thrown into the sea, light splashes, water sloshing | 2.5 s | Pop of the lifebuoys − peak_s | 0.75 |
| Time passes | paper calendar pages flipping quickly | 1.5 s | Calendar flip − 0.2 | 0.6 |
| Distant battle | distant naval cannon, three deep booms echoing over water | 4 s | Stamp DITEWASKAN − 0.2 | 0.55 |
| Memorial | single distant solemn church bell toll with long reverb | 4.5 s | Start of memorial scene | 0.4 |
| Sea bed | (reuse a harbour variant) | 6.5 s | Under the rescue scene | 0.3 |
| Stamp | (stamp thump) | 0.52 s | Every stamp landing | 0.7 |
| Paper rip | (paper tear a/b, alternating) | 0.84 s | Every wipe at t − 0.38 | 0.5 |
| Click | (mouse click), media-start 0.17 | 0.35 s | CTA click | 0.8 |

The Emden project's `assets/audio/` already has stamp, paper a/b, click, horn and explosion, all normalised to −18 LUFS. Reuse them, and only generate the sounds that are specific to the new story.

## Audio lanes in index.html
| Lane | Contents |
|---|---|
| 3 | voice |
| 4 | music |
| 5 | stamps and click |
| 6 | paper rips |
| 7 | hits (horn, torpedo, explosions, splash, flip, bell) |
| 8 | long beds (engine, sinking, cannon, morse) |
| 9 | ambience |

Each `<audio>` needs an `id`, `class="clip"`, `data-start` and `data-duration`. A clip that would cut at a scene change must have its fade baked in with `fit_audio.sh <in> <out> <trim> <fade_in> <fade_out>`.

## Mix targets (measured on the final render)
- **Loudness:** `ffmpeg -i final.mp4 -af ebur128=peak=true -f null -` should give about −13.5 to −14 LUFS integrated, with true peak at −1 dBFS or below.
- **Listening check:** `judge_audio.py mix final.mp4 "<each moment>"`. Every moment should come back audible and not masking the voice, with the music level "good".
