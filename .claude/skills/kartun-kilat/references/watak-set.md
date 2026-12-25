# Characters, set, cards and new props

Units: Mamat's head radius is about 1. The table top is y = 0. x is right, z is towards the camera. The camera helper is `pandang(distance, target y, target x, side shift, up shift)`; distance 11 is a close-up, 13–14.6 shows two characters.

## What a scene returns
```js
satu(t, u) { return { ...pandang(13, 1.9), siang: 0, ada: { M: { di: [-1, 0, 0], gaya: {...} }, bank: { di: [-.8, 0, .1], skala: .84, gaya: { lubang: 0 } } } }; }
```
Anything not in `ada` is hidden. Other keys: `skrin` (phone screen), `papan: ['BARIS 1', 'BARIS 2']` (yellow sign), `kilat` 0–1 (white flash, keep it at .35 or less), `sambar: true` (lightning bolt, for about .2 s).

Movement: `kf(u, [time, value, ease], …)` with `kel` (fast then slow), `jat` (falling), `lantun` (bounce), default smooth. Always add `nafas(t)` so nobody freezes. Scenes must be pure functions of time: no `Math.random`, no stored state.

## Who and what
| Key | Object | `gaya` |
|---|---|---|
| `M` | Mamat | `condong, pusing, goyang, picit, kopiah` (lift), `cerminSenget`, `kepala: [down, turn, tilt]`, `L`/`R` hand positions, `sikuL`/`sikuR`, `muka` |
| `K` | Kilat | `condong, pusing, picit, senget, kaki, L, R, muka` |
| `B` | Villain bot | `t` (always pass it), `pusing, goyang, R` (magnifier hand), `lihat, mata` |
| `fon` | Phone | screen from `skrin`: `'scam'`, `'rosak'`, or `{app, cop, kecil, warna}` |
| `bank` | Mini bank | `lubang` 0–1 |
| `peti` | Safe with coins | `dail` in radians |
| `semakan` | Hanging yellow sign | text from `papan` |
| `teh, qr, kon, wang` | Teh tarik, fake QR stand, cone, "TUNAI" note | none |

`muka: muk('M', t, {...})` handles blinking and lip movement. Options: `mulut: [smile −1..1, open 0..1, width]`, `kening: [angle, lift]` (positive angle = sad, negative = angry), `lihat: [x, y]`, `gembira`, `sayu`, `besar`, `putih` (shocked eyes), `jelaga` 0–1 (soot), `peluh`.

Good hand positions: rest `[±1.05, .22, .9]`, holding something in front `[±.6, .95, 1.05]`, raised `[±1.1, 2, .5]`, waving `[-1.35, 1.95, .7]` with `sikuL: [-.35, -.35, .1]`.

## Screen layout (1080×1920)
- Title and step pill from y 176, cards from y 296 to about 700, so keep heads below y 700 when a card is up: use a camera target of 2.4–2.5 with Mamat, 1.8–1.9 with Kilat alone.
- Subtitles at y 1312–1400. Nothing that must be read goes there.
- Safe zone: top 160, bottom 480, left 60, right 140 px.

## Cards (`scene/kad.js`)
`tarikh` (date chip + text), `ya` / `tak` / `tel` (icon rows), `besar` (one big sentence, two lines), `jalur` (one line, up to about 38 letters), `sumber` (small grey source). Reveal items as Kilat says them. `mula` delays the whole card, for a joke that needs an empty screen.

## A new prop
Add it in `scene/set.js` and register it in `OB` in `scene/filem.js`. Shapes are distance functions joined softly, which gives the clay look:
```js
const cawan = new THREE.Group();
cawan.add(jasad(jala(cantum(.08, tong(0, 0, .7, 0, .3, .34, .06), donat(0, .7, 0, .3, .04)), [-.5, -.1, -.5], [.5, .9, .5], .03), liat('#3aa6a0')));
this.cawan = cawan; this.add(cawan);
```
- `jala(shape, min corner, max corner, cell)`: the box must be bigger than the shape. Cell .03 for small props, .045 for large.
- Shapes: `bola, elips, kotak, kapsul, donat, tong, poli` (extruded polygon). `cantum(k, …)` joins, `potong(a, b)` cuts.
- Text or pictures: draw on `kanvas(w, h)` and use `papan(...)` for flat boards or `tampal(...)` to project on a curved surface.
- Then render it once from the front and the side before using it.

`node tools/watak.mjs` renders the characters and expressions to `kerja/w/`. Edit its list to inspect a new character.
