# Script, timing and caption

## Shape
| Scene | Length | Job |
|---|---|---|
| `cangkuk` | 4–7 s | Title at once, keyboard types by itself, one line on what this is, one on what they get |
| steps (`"langkah": true`) | 6–9 s each | Problem as a question → what to press → result on screen. 2 to 4 steps |
| extra fact (optional) | 5–7 s | Privacy, price, limits. Builds trust; name the source on screen |
| `simpan` | 2.5 s | Numbered list worth saving |
| `follow` | 4 s | The bolt key is pressed together with the Follow button |

Number keycaps at the top come from the scenes marked `langkah`. For a different topic, rename scenes freely (letters and digits only) but keep `follow` last.

## data/naskah.json
```json
{ "id": "satu", "langkah": true, "ayat": [
    "Satu. Tersilap cakap? *Betulkan *terus.",
    { "teks": "Jumpa pukul 3, eh silap, pukul 4.", "sebut": "Jumpa pukul tiga... eh silap, pukul empat.", "kad": true, "jeda": 0.4 } ] }
```
- One entry = one subtitle. `*` marks a yellow word. Keep it under about 60 letters (three lines); the tool warns.
- `sebut` is what the narrator says when it differs from the screen. **The number of words must match.**
- `kad`: spoken and shown in the yellow speech card instead of a subtitle.
- `jeda`: pause before the sentence (default .25 s; use .4–.7 s when something must happen on screen first; `"asal"` keeps the narrator's own pause).
- Scene: `mula` (delay before the first word, .2), `ekor` (hold after the last word, .6; last scene 1.3). Scenes always start on a half second, on the music's beat.

## Writing
- About 105 words for 50 s. Short sentences, one action each, everyday Malay.
- Write numbers as words in `sebut`. English menu names stay in English, exactly as in the app.
- Start with a useful claim, not a greeting. "ramai tak tahu", "tak payah…", "silap cakap?" worked.
- Say "boleh" for what the app can do, not "akan sentiasa".

## Caption template
```
<Number> trik <app> ni ramai tak tahu 🤯

1️⃣ <problem> <what to do>
2️⃣ …

<How to switch it on, one line. Say if it is beta. Mac keys if different>

Trik mana yang korang baru tahu? Komen nombor 👇

#MamatKilat #<app> #AI #TipsAI #TeknologiMalaysia
```
