# Dialogue, timing and caption

## Shape
| Scene | Length | Job |
|---|---|---|
| `cangkuk` | 5–7 s | Title at once. The mascot states its problem as a question, Mamat answers in three or four words |
| questions | 4–6 s each | One doubt the viewer has → short answer → the thing itself appears. 4 to 6 of them |
| the catch | 6–8 s | Limits, price, risk. Say it plainly; the drama goes here (the mascot runs out and "dies") |
| `follow` | 6–8 s | One last question whose answer is a small surprise, then "Follow untuk tahu lebih lagi tentang AI!" |

Give the asker a feeling that changes: sad → curious → excited → shocked → happy.

## data/naskah.json
```json
{ "tajuk": { "besar": ["CLAUDE", "PERCUMA"], "kecil": "boleh buat apa je?" },
  "babak": [
  { "id": "had", "label": "HAD PERCUMA", "oren": true, "ayat": [
    { "s": "C", "rasa": "teruja", "teks": "Semua *percuma?!" },
    { "s": "M", "teks": "Ada *had. Setiap 5 jam,|dan setiap minggu.", "sebut": "Ada had. Setiap lima jam, dan setiap minggu." } ] } ] }
```
- `s`: `C` = sotong, `M` = Mamat. In every scene the camera cuts when Mamat starts, so normally `C` speaks first.
- `|` splits a line into subtitle pieces shown one at a time, up to about 3 words. `*` marks a key word (yellow for Mamat, orange for the mascot).
- `sebut`: what is spoken when it differs from the screen (numbers as words). **The word count must match `teks`.**
- `rasa` (mascot only): `tanya sedih risau teruja penat geram kejut`. It sets both the voice tag and the eyes.
- `label`: tag at the top. `cap`: yellow stamp that lands when Mamat answers ("PERCUMA ✓"). `"oren": true`: orange outline for the catch; its `cap` is not animated. `"labelMula": "jawab"`: label appears with the answer.
- `jeda`: pause before a line. `ekor`: hold after the last word of a scene (default .22 s).
- `kuatkan`: `{ "C": [[start, end, dB]] }`, seconds in the original recording, for a swallowed syllable.
- The title shrinks to fit. Two big lines of up to about 9 letters look best.
- The last scene needs a Mamat line with the word "Follow"; the profile card, button press and final hit follow from it. Its id can be anything.

## Writing
- About 85 words for 45 s. Mamat's answers: 3 to 8 words. Spoken Malay: "kau", "je", "bro", "pun".
- Words that start with a weak vowel ("Esok") can get swallowed by the voice; prefer another word at the start of a line.
- The mascot does not know what it can do. Mamat explains it. That is the joke; keep it.

## Caption template
```
<Title as a question>? Dia sendiri pun tak tahu 😂

✅ <answer 1>
✅ <answer 2>
…

Tapi ada had: <the catch>.

<Question for comments> 👇
Follow untuk tahu lebih lagi tentang AI ⚡

Video ini bukan video rasmi Anthropic.

#MamatKilat #Claude #AI #TipsAI #TeknologiMalaysia
```
