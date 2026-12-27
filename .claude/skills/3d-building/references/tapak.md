# `scene/tapak.json`: settings for one place

Units are metres. `[timur, utara]` counts from `lat`/`lon`. Azimuth is in degrees from north, clockwise.

| Key | Meaning |
|---|---|
| `nama` | Title at the end, in capitals |
| `pusat` | Landmark the film turns around (the minaret, the tower, the main door). The colour wave spreads from here |
| `tinggi` | Height of that landmark, measured. Drives the scan and the starter flight path |
| `jejari` | Rough radius of the site. Scales the starter flight path (mosque: 45) |
| `petak` | Area with baked shade and real colours: `x0 x1 n0 n1`. `tinggiMaks` must exceed the tallest thing inside it, or its top goes dark |
| `cahaya`, `bayang` | Centre and half-width of the sharp-shadow area |
| `azSiang`, `azSenja` | Sun direction by day and at sunset. Sunset in Malaysia is about 246° in December and 294° in June |
| `azRakaman` | Sun direction in the drone footage, for the comparison sheet |
| `kilat` | Two lightning bolts `[timur, utara, tinggi, benih]`. Put them behind the building as seen from the camera at 16 s and 17.5 s |
| `kawasan` | Outline of the grounds. Trees, houses and OSM buildings are kept out of it, so everything inside must be modelled in `bangunan.js` |
| `pagar`, `pintu` | Fence round `kawasan`; `pintu` lists the sides that have a gate gap (default `[0]`). Use `false` and draw your own when the real fence differs |
| `rumah` | Polygons where terrace houses line the OSM residential roads. Use it where OSM has no building outlines |
| `sungai` | `[{"p": [[timur, utara], ...], "w": 46}]` traced from satellite. OSM rivers and canals are added by themselves |
| `tiadaPokok` | Polygons with no random trees, such as fields and view corridors |
| `pokok` | `bilangan` trees, `mula` first distance from `pusat`, `semak` shrubs, `palma` roadside palms, `palmaTetap` `[timur, utara, skala]` |
| `masa` | Beat sheet, below |
| `halangan` | `[timur, utara, jejari, tinggi]` for trees and poles near the path. The collision check cannot see trees |
| `teraAir` | Watermark areas in the drone frames, `[x0, y0, x1, y1]` as fractions |
| `bumbungRakaman` | Polygons whose roofs take the drone colours. Empty means `kawasan` plus 3 m |
| `buangTanah` | Ground polygons where the drone colours are wrong, such as under trees |
| `desir` | Whooshes `[saat, dB, pan]`, at moments when the drone passes close to something |
| `muzik.potong` | `[[masa video, masa muzik mentah, panjang], ...]` |
| `tajuk` | First title, place line, signature, map credit |
| `papan` | Storyboard heading |

## Beat sheet (`masa`), 120 BPM, so 1 beat = 0.5 s = 30 frames

| Time | Event |
|---|---|
| 0–4.6 s | Blue scan builds the building |
| **6 s** `drop` | Colour bursts out. Never later than 6 s, and nothing waits before it |
| 12 s `hujan` | Storm. Far flash at 13 s, lightning at 16 s and 17.5 s |
| 18 s `reda` | Rain stops, camera climbs round the landmark |
| **26 s** `drop2` | Dive across the site, sunset |
| **38 s** `akhir` | Last hit, title |
| 44 s `tamat` | End |

Change a time here and the path, sky, sound, titles and assembly all follow. Keep big events on even seconds, where the bars start. `tamat` × 60 is the number of frames, so change the render ranges too.
