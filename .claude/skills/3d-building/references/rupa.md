# Look: materials, light, trees

## Helpers in `scene/alat.js`
Points are names in `ukur.json` or `[timur, utara, tinggi]`.

| Helper | Use |
|---|---|
| `poly([a, b, c, d], mat, lift)` | One roof plane; corrugation runs down the slope |
| `walls([...], mat, inset, drop)` | Walls under a roof outline |
| `quad(a, b, z0, z1a, z1b, mat)` | One vertical wall with a sloping top, for gable ends |
| `face(a, b, t, w, h, z, mat, out)` | Window or door on wall a–b at fraction `t`. Points must run so that outside is on the right; negative `out` flips it |
| `bar`, `post`, `kotak` | Beams and gutters, poles, boxes |
| `kubah(profile, mat, e, z, n)`, `arch(w, h, tip)` | Domes by lathe, pointed arches |
| `up(p, d)`, `lerp(a, b, t)`, `zink('#hex')`, `dua(mat)` | Raise a point, between two points, metal roof, double-sided |

## Materials: `std(colour, three options, look)`
- `pbr` + `s` (metres per tile): `plastered_wall_04`, `brick_wall_10`, `concrete_floor_worn_001`, `roof_tiles_14`, `asphalt_02`, `gravel_floor_02`, `leafy_grass`, `weathered_brown_planks`, `palm_tree_bark`.
- `orto: 'r'` takes roof colours from the drone, `orto: 'g'` ground colours. `zink()` already uses `'r'`.
- `dirt` 0–1 streaks and grime, `rib` corrugation width, `ground` and `pud` for wet reflections, `clean` for glass, metal and signs, `noao` outside the baked area.
- Signs: draw text on a canvas with `tex(w, h, draw)`. Measure the sign; the first one was far too large.
- Darken real colours by about 20% (`zink` does this). Raw photo colours look washed out in the sun.

## Light
Skies are CC0 photo HDRIs that also light the model, so each mood has its own light colour. Moods are in `MOOD` in `stage.js`: `imbas`, `cerah`, `petang`, `ribut`, `reda`, `senja`. If white walls blow out, lower `ex` or `sl`; do not repaint the walls.

## Trees
Three scanned trees baked to images that turn to the camera (`data/pokok-*.png`). They look flat up close, so keep the path away from them. To bake another tree: `python3 -I tools/ambil-bahan.py --pokok`, then `node scene/bakar.mjs <model>`.

## Stills
Add free cameras to `scene/shots.json` and run `node scene/render.mjs 540 kerja/uji 01`. Options per shot: `mood`, `rain`, `wet`, `drops`, `bolt`, `wave`, `scanH`, `cam`, `look`, `fov`, `roll`.
