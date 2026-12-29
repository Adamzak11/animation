---
name: realistik
description: Turn a flat code-drawn 3D scene into a film-like one with 11 render layers (texture noise, bump, wet/dry roughness, ambient occlusion, sun shadow, light through leaves, puddle reflection, rim light, distance fog, glowing lamps, ACES film colour) without changing any model. Use it ONLY in two cases. (1) The video is storytelling in a movie style, meaning a told story with a cinematic look ("video cerita", "storytelling", "style movie", "gaya filem", "cinematic story"); then it is part of the look by default. (2) The user asks for it by name, such as "/realistik", "apply realistik", "11 lapisan", "macam video 11 prompt", and says what to apply it to. Do NOT add it on your own to kartun-kilat, 3d-lawa, soal-jawab, a1, 3d-building or any other video.
---

# Realistik: 11 render layers for storytelling films

The model stays exactly as it is. Only its surface, light and colour change. Everything is code, so it costs **0 ElevenLabs credits**.

**Talk to the user in Malay.**

## When to apply (the user's own rule)

| Situation | What to do |
|---|---|
| Storytelling video in a movie style | Apply all fitting layers as part of the look. No need to ask. |
| User names it for another graphic and gives details | Apply **exactly what they describe**, nothing more. |
| User names it for another graphic, no details | Apply it to the graphic they mean, show before and after, and let them trim it. |
| Any other video (`kartun-kilat`, `3d-lawa`, `soal-jawab`, `a1`, `3d-building`, ...) | **Do not apply. Do not offer it as a step.** |

Details from the user always win over the defaults here. "Tanpa kabus" means `kabus` stays 0. "Lopak air dengan lampu je" means only `pantulan` and `lampu`, plus `kasar`, which puddles need.

## The 11 layers

| No. | Name in code | What the viewer sees |
|---|---|---|
| 1 | `hingar` | wood grain, stone, plaster, cloth weave |
| 2 | `timbul` | gaps and grain look deep |
| 3 | `kasar` | some parts wet or shiny, others dry |
| 4 | `celah` | corners and contact points go dark, so objects sit on the ground |
| 5 | `bayang` | one clear sun with long shadows |
| 6 | `tembus` | light passes through leaves, cloth, ears, tea |
| 7 | `pantulan` | puddles and polished floors mirror the scene |
| 8 | `tepi` | edges catch the light |
| 9 | `kabus` | far things fade |
| 10 | `lampu` | lamps are on and light the things near them |
| 11 | `filem` | film colour (ACES) |

Settings, common mistakes and a ready Malay prompt for each layer: `references/lapisan.md`.

## Workflow

### 1. Look before adding
Render the graphic as it is. List which of the 11 it already has and which would make no sense: no fog inside a small room, no puddles on a table. Tell the user in one or two lines which layers you will use.

### 2. Copy the kit into the project
```bash
SK=/home/user/animation/.claude/skills/realistik
cp $SK/kit/realistik.js scene/ && mkdir -p tools && cp $SK/kit/banding.mjs tools/
```
It needs `three` in `node_modules` and an import map for it, as in `contoh/beranda/index.html`.

### 3. Say what each thing is made of
Write `scene/rupa.js`. This is the real work: the layers only look right when every surface has the right material.
```js
import { Realistik } from './realistik.js';
const R = new Realistik({ kabus: { warna: '#e6b590', dekat: 11, jauh: 46, kuat: .8 }, tepi: '#ffd7a0' });
R.poles(dinding, 'kayu', { acak: true }).poles(baldi, 'logam').poles(pokok, 'daun').poles(orang, 'watak');
R.lantai(jalan, 'batu', { basah: .7, aras: 0 });   // puddles and reflection
R.lampu(mentol, { warna: '#ffc070' });             // a lamp that is on
R.baki(scene, 'plastik');                          // everything not named yet
```
- **Materials:** `batu kayu logam dinding kain daun kulit plastik seramik tanahliat asfalt cat cecair watak`.
- **Scene with no renderer yet** (the usual case for a new film): use `Studio`. Start from `contoh/beranda/adegan.js`, a complete working scene.
- **One of our own engines:** `R.sambung(pemapar)`. Where to put the line for each engine: `references/enjin.md`.

### 4. Compare, one layer at a time
```bash
export PW=$(node -e "console.log(require.resolve('playwright'))")
node tools/banding.mjs 3.5 540 8        # second 3.5, 540 px wide, 8 light samples
```
This writes `sebelum-selepas.jpg` and `sebelas-lapis.jpg` to `kerja/realistik/`. Look at both yourself.
- A layer that changes nothing is set too low or does not belong. Turn it up or drop it.
- A layer that is the first thing you notice is too strong. Lower it with `had: { filem: .45 }`.
- `R.set(0)` must match the original picture. If it does not, the kit is in the wrong place.
- Check **faces, text and logos** last. They must stay as readable as before.

### 5. Show the user, then stop
Send `sebelum-selepas.jpg`, plus `sebelas-lapis.jpg` when they want to see each layer. For a film, show the look inside the storyboard panels. **Do not render the film until they approve.**

### 6. Render
Use the project's own render steps. Time a few full-size frames first and give the user a clock time in Malaysian time: this kit makes each frame slower (`references/enjin.md` has measured numbers).

## Rules
- Never change model shapes, positions or camera to make the effect look better. If the scene itself is weak, say so and propose the change separately.
- Characters use `watak`, which is deliberately mild. Their face and colours belong to the brand.
- Do not write "buat bagi realistik" as an instruction to yourself or to another tool. Name the layer, the object and the strength.
- The idea of the 11 layers comes from a TikTok by @rbdigitalll. The code, scene and prompts here are our own; do not copy that video's stall or its paid prompts.
- **Do not commit the video project.** Only skills and workflow go to GitHub.
