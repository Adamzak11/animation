# Story, dialogue and scene recipes

## Shape (43 s version)
| Time | Scene | Job |
|---|---|---|
| 0–4 | `cangkuk` | Title as a question, Mamat with the problem in his hand |
| 4–9.5 | `masuk` | Kilat falls in; Mamat asks the question everyone is asking; one honest answer |
| 9.5–25 | steps 1–3 | One idea, one prop, one card each, about 5 s |
| 25–34 | step 4 | The joke, then the checklist worth saving |
| 34–37 | `siang` | Night turns to day, the problem is solved |
| 37–43 | `follow` | Profile card, cursor presses Follow |

Shorter: 20–30 s with one to three steps. Keep `cangkuk` 4 s, `masuk` 4–5.5 s and `follow` 6 s. Start scenes on multiples of 0.5 s.

## Dialogue
- `['K', 8.8, 'Satu. | Ini *langkah. | …']`: who, second, text. `*` = yellow keyword, `|` = new subtitle.
- Subtitle up to about 20 letters. A line up to about 4 s. Leave 0.2 s between speakers.
- Everyday Malay ("Takpe, meh Kilat cerita!"). Mamat asks and reacts, Kilat explains.
- All capitals = shouting: bigger text, higher babble.
- Speed is 0.15 s a syllable. If a foreign word is counted wrongly, set it in `SUKU`.
- Kilat says the short version; the card carries dates, numbers and sources.

## Scene recipes
Working code is in `videos/app-bank-offline/scene/filem.js`, inside `G`. There `t` is the video second, so change `t - 14.5` to `u` when copying into `babak.js`.
| Recipe | Function there | Idea |
|---|---|---|
| Bank drops in, sign hangs on it | `satu` | prop falls with `lantun`, sign scales up |
| Villain bot with magnifier | `dua` | bot flies in, lens moves to a hole that opens |
| Kilat jumps on the safe | `tiga` | reassurance; dial turns, happy jump |
| Phone struck by lightning | `empat` | finger creeps closer, "JANGAN TEKAN!", `sambar`, soot face, broken phone |
| Night to day, pays cash | `siang` | `siang: 1`, note bounces up |

One strong joke per video is enough. Build it with a pause before and a frozen face after.

## Caption template
```
<Question or problem in the audience's words> 😭

<What is confirmed, in one or two lines. What is not confirmed.>

<3–4 tips, one per line, with ✅ ❌ ☎️>

<Question for comments> 👇

#MamatKilat #<topik> #AI #TeknologiMalaysia
```
