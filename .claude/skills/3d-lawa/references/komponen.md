# Camera moves and windows

A scene is `{ kamera(u), ui(u, Kx) }`, where `u` is seconds since the scene started. Both must be pure functions of `u`: no `Math.random`, no stored state. Every component is used in `contoh/quick-write/babak.js`; copy from there.

`di('satu', 'terus')` = when that word is spoken. `di('satu', 'terus', 1, true)` = when it ends. `panjang('satu')` = scene length. `Kx('CtrlR')` = the key's position on screen.

## Camera (scene/gerak.js)
| Function | Use |
|---|---|
| `buka(u, T)` | opening, whole keyboard in the lower half |
| `rapat(u, key, a, b, { undur, T })` | dive to one key, held from `a` to `b`; back off at `undur` to make room for a card |
| `sampai(u, key, a, b, { T })` | window first, camera arrives as the key is pressed at `a` |
| `latar(u, x, { T, malap, masuk, tekan, a, b })` | dim background behind a large window. `x` −6 to 6 picks the part of the keyboard; vary it between scenes |
| `tutup(u, 'Kilat', a, T)` | ending, key pressed with the Follow button |
| `K(x, z, distance, tilt, side, height)` | anything else. Lower height = keyboard higher in frame |

Add to what they return: `taip(u, 'TEKS')` (types by itself; spread it: `...taip(…)`), `kira(u, n, start, S)` (number keys light one by one; return it as `sudah`), `malap` (0–1 brightness), `g` (darkness behind the subtitles, .3 on wood, .8 on keys).

Key names: letters and digits as printed, `Space`, `Enter`, `Backspace`, `Tab`, `Esc`, `F1`–`F12`, `Del`, `↑ ← ↓ →`, `ShiftL/R`, `CtrlL/R`, `AltL/R`, `Win`, `Menu`, and **`Kilat`**, the yellow bolt key.

## Windows and text (scene/komponen.js)
| Function | Shows |
|---|---|
| `tajuk(u, a, ['Line', '*yellow'], { z, y })` | big title. About 13 letters a line at the default size |
| `tajukNombor(u, 1, [...])`, `tajukIkon(u, 'buku', [...])` | step title; icon title |
| `tetingkap(u, a, 'Name', html, { x, y, w })` | a window. Everything below goes inside it unless noted |
| `mesejTaip(u, 'text')` | chat message typed letter by letter, then "Dihantar ✓" |
| `serlah(u, a, 'text')` | highlight sweeping over one line |
| `balasan(u, a, 'text')` | window grows and an answer is typed |
| `barisFakta(u, [{ a, ikon, kecil, besar }])` | rows with icons: `mic senarai buku kunci jam duit awas betul` |
| `betulkan(u, [before, wrong, right, after], { ralat, betulPada })` | misspelling fixed |
| `ringkas(u, { panjang, pendek, serlah, tukar })` | stands alone: long paragraph → one line with word counts |
| `tetapan(u, a, { nama, judul, item, lain })` | stands alone: settings card with chips |
| `kadUcap(u, ucap('satu'), { buang, nota })` | stands alone: yellow speech card, wrong words cut, shrinks into a message. Words kept must fit one line (about 22 letters) |
| `pil(u, a, b, 'Alt', 'text', { y })` | stands alone: black command bar |
| `label(u, a, b, Kx(key), 'Ctrl kanan', 'Mac: …', dx, dy)` | stands alone: tag pointing at a key |
| `senarai(u, 'Name', [['text', 'key'], ...])`, `follow(u, { a })` | save list; profile card |
| `nota(u, a, y, 'text')`, `kursor(x, y)` | small source note; mouse pointer |

## Layout (1080 × 1920)
Keycaps y 164 · title y 262–560 · windows x 64–940, y 470–1150 · subtitles y 1206–1440. The bottom 480 px and right 140 px are covered by TikTok's own buttons.

## Rules that keep it looking good
- One subject at a time. A card **turns into** the next thing (see `kadUcap`); never cross-fade two versions of the same text.
- Windows that grow must grow over about .3 s, never in one frame.
- One accent colour, yellow. Green and red only for right and wrong.
- Show the Mac key on every key label.
- Nothing stands still for more than about a second: the camera always drifts.

## A different 3D object
The stage is a keyboard, which fits computer, AI and app tips. For a topic that needs another object (a phone, a card), model it as a `THREE.Group` like `scene/kekunci.js`, add it in `scene/filem.js`, and show the user stills of it before the storyboard. This has not been done yet, so allow extra time.
