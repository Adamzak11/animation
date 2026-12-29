# Props, acting and camera

`scene/babak.js` exports `PROP` (objects, built once) and a default object with one entry per scene:

```js
export const PROP = { arahan: kadTaip('ARAHAN', 'Tolong|ringkaskan nota ni') };
export default { satu: {
  syot: (j, b) => [[b.t0, 'sotong'], [j, 'dua'], [W('satu', 'siap') - .06, 'rapat']],
  gerak({ t, b, jw, jawab, id, G, C, prop, o, loncat }) { … } } };
```
`gerak` runs for every frame after the basic pose is set, so change only what the scene needs. It must depend on `t` alone: no `Math.random`, no stored state. `jw` = moment Mamat starts answering, `jawab` = `t >= jw`. `contoh/claude-percuma/babak.js` uses everything below; copy from there.

Time helpers (`bantu.js`): `W(scene, word, n)` when a word is spoken (lower case, no punctuation, n-th time) · `J(scene)` · `nk(t, start)` 0→1 with a bounce, for things popping in · `kf(t, [time, value], …)` keyframes · `cl` clamp · `lp` mix · `S` sine.

## Camera (`syot`)
`sotong` close on the mascot · `sotongS` the same from the side · `mamat` close on Mamat · `rapat` both, room for a card over the mascot · `dua` both, wider · `tolak` pushes in from `dua` to `rapat` · `jauh` full bodies, used for Follow · `larian` side view for the running game. Cut on a word minus about .06 s. Two or three shots per scene.

## Props (`prop.js`), shown with `prop.name = { di: [x, y, z], putar: [x, y, z], s: nk(t, a), d: {…} }`
Usual place is `[PX, PY, .35]`, above the mascot. `s` 0 hides it. Text shrinks to fit.

| Build | `d` or extra | Shows |
|---|---|---|
| `kadTaip('TITLE', 'line\|line')` | `d: { k: letters }` | prompt typing itself |
| `carian('question', 'sumber')` | `d: { n: letters, b: 0–3 }` | search box, results with buttons |
| `senarai('TOP', [..], 'BOTTOM', [..], 'source')` | `d: { b: rows shown }` | ticked list, optional orange second part. 4 + 2 rows fit |
| `jubin('PDF', '#d42f3f', 'teks')` | – | coloured tile. Icons: `slaid jadual teks gambar main sembang` |
| `pelekat('RM0')` | position is on the mascot; `[.02, 1.67, .9]` = forehead | sticker |
| `kalendar(['HARI INI','14'], ['ESOK','15'])` | `d: { esok: 0/1 }` | page that changes while it spins |
| `kadMarkah('GAME LOMPAT')` | `d: { s: number }` | score |
| `cip('Nama: Aiman')`, `tanda('Isi semula: 5 jam')` | – | small chips and signs |
| `bateri()` | `isi: 0–1` | battery, red when low |
| `gelombang()` | `h: 13 values` | voice bars |
| `halangan()` | `x: larikan(…)` | blocks for the running game |
| `papan(w, h, (x, w, h, d) => …)` | anything in `d` | your own card, drawn on a canvas in units × 100 |

No company logos; write names as text.

## Mamat (`G`)
Hands: `o.gN` (left of screen) and `o.gK` (right, near the mascot) are lists of `[time, pose]`: `rehat pinggang hulur persembah jari kamera angkat jempol lambai cerita`. Face: `G.mata` (0 shut – 1.25 wide, or `[left, right]` for a wink), `G.kening = { y, r }`, `G.pandang`, `G.kepala`.

## Sotong (`C`)
- `C.mata`: `petak besar senang sedih geram pejam picing silang` (`senang` is ^ ^, `picing` is > <, `silang` is X X). A list of two gives each eye its own shape.
- `C.cahaya` glow (.5 sad, 1.3 happy) · `C.pandang = [side, up]` · `C.K.a`, `C.N.a` arms up (1) or down (−.5) · `loncat(start, seconds, height)` hop; add `, 1` as a fourth value for close-ups so the landing is soft.
- Mouth, sway and blinking are automatic. The mouth is a long line when silent.

Ready-made acts from `gerak.js` (pass the whole `x` object):
- `matikan(x, a, z)`: colour drains to grey from `a`, and at `z` it is dead: X eyes, falls over. Time `z` on a word.
- `hidupkan(x, a)`: lights up again and stands. Use it in the next shot, for the rest of that shot.
- `larikan(x, a)`: runs and jumps blocks; returns positions for `halangan()`.

## Layout
Label y 172 · cards above the mascot, within x 60–940 · subtitles y about 1240–1330. The bottom 480 px and right 140 px are covered by TikTok's own buttons.

## Other characters
`karakter/mamatkilat/` holds the character sheets. For a new character, model it as a `THREE.Group` like `scene/sotong.js`, show the user stills first, then add it in `scene/pentas.js`.
