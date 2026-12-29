# Plugging the kit into each kind of scene

The story film is the normal case. The MamatKilat engines are here only for the times the user asks for it by name.

## New story film: `Studio`
Copy `contoh/beranda/index.html` and `adegan.js` and replace the scene. `Studio` averages many light directions per frame, which gives soft shadows, real corner darkness and smooth edges at once.
```js
const S = new Studio(w, h, canvas, R);
S.papar(scene, cam, { pusat: [0, 1.5, 0], luas: 9,                      // centre and half-width of what must cast shadows, in metres
  matahari: { arah: [-.95, .62, .42], warna: '#ffc48a', kuat: 4.6, lebar: .06 },
  langit: '#b8c8ee', tanah: '#8a6a50', latar: '#eec3a0', ambien: .62, dedah: 1 }, n);
```
`n` = light samples: 6 for tests, 16 or more for the film. Keep `luas` as small as the shot allows, or shadows turn blurry.

The page must offer `window.ready = true` and `window.bingkai(t, n)`, where `t` is seconds. The same `t` must always give the same picture, because frames are rendered out of order by several processes.

## Our engines, only when the user asks
| Engine | Example file | Where the call goes |
|---|---|---|
| `kartun-kilat` | `contoh/warung/rupa.js` | `scene/filem.js`, after the characters and set are built |
| `soal-jawab` | `contoh/soal-jawab/rupa.js` | `scene/pentas.js`, right after `P.pasang(s)`, because the renderer is built during the first frame |
| `3d-lawa` | `contoh/3d-lawa/rupa.js` | `scene/filem.js`, after the last `S.add(...)` |

These engines already have soft shadows, corner darkness, bloom and a weak rim. What they gain is mostly texture, bump, wet and dry, light through surfaces and film colour. On the two black stages the change is small.

`3d-building` already has real textures, wet reflection, fog, bloom, ACES and shadows in its own code. Do not add this kit there: tune `scene/tapak.json` instead. The kit was not tested on it.

## Blender (for example the Tahajud project)
Cycles already gives corner darkness, shadows, reflection and light through surfaces. Do not use this kit. Use the list as a checklist: noise and bump nodes on every plain material, a roughness map, a little subsurface on skin and cloth, a volume or mist pass for distance, emission plus glare for lamps, and a filmic view transform.

## Flat 2D (A1 paper collage)
Not suitable: there is no light or depth to work with. If the user asks for it, offer paper texture, a soft shadow under each paper layer and a warm colour grade instead, and say that this is a different effect.

## Render time
Measured on this 4-core machine without a GPU:

| Scene | Without | With all layers |
|---|---|---|
| `Studio`, `contoh/beranda`, 1080x1920, 16 samples (another test was running) | 11.8 s per frame | 19.0 s per frame |
| `kartun-kilat` warung, 540x960, 12 samples | 3.6 s per frame | 7.4 to 8.0 s per frame |

So count on 1.6 to 2.2 times longer. A 45 s film at 30 fps is 1,350 frames, which means hours at full size. Before the full render, time a few frames of the real film. To save time: render the 3D at 720 or 864 wide and enlarge it, keep titles at 1080, use 8 to 10 samples, and render still shots once.

## Checks already done
- With every layer off (`R.set(0)`), the picture is **identical** to the original on all three engines above: difference 0 at two moments each.
- All 12 stages run without errors on `contoh/beranda`, also from a fresh folder set up with the steps in `SKILL.md`.
- A partial request (`kasar`, `pantulan`, `lampu` only) changes only those parts of the picture.
- Not tested: a whole film rendered from start to finish with this kit, and `InstancedMesh` or skinned characters from outside files. Test one frame first.
