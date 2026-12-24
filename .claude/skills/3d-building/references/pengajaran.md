# Lessons from the Masjid Ittifaqiyah film

| What happened | Do this |
|---|---|
| Minaret guessed at 23 m; it was 18 m | Measure from drone frames before modelling |
| Whole neighbourhood modelled from guesses; the user asked for confirmed parts only | Put the camera on what was measured; keep the rest as background |
| Sign stood in the driveway and was too big; a wooden hut was modelled as a steel shed | Compare every object with the footage, one by one, from the drone's camera |
| Storyboard looked like plastic | Drone colours on roofs and ground, photo sky light, baked shade, wet reflections, scanned trees |
| Intro held until 8 s: "terlalu lambat" | Drop at 6 s, scan done by 4.6 s, no silent gap before the drop |
| "Sentakkan lagi" was read as adding zoom jolts; the user meant cut it shorter | When they ask for faster, remove time first. If the wording is unclear, ask in one line before rendering |
| Credit line sat where the user wanted their name | Signature under the title, map credit alone at the very bottom |
| Titles were under TikTok's buttons | Text within x 60–940, y 160–1440. `tajuk.mjs` shrinks long names and warns |
| Lightning vanished in a single frame | Bolts fade by opacity (already in the engine) |
| White line on the horizon, trees popping | Fog takes its colour from the sky strip (already in the engine) |
| Missing import left the page hanging for minutes | `render.mjs` and `filem.mjs` stop on page errors. Read the `PAGE` line |
| Old frames mixed with new ones after a change | Finished frames are skipped, so render changes to a new folder or delete the affected frames |

## Render notes
- No GPU: about 2 to 3.5 s per 1080p frame per process, 3 processes on 4 cores.
- The first frame of each process takes up to a minute. This is normal.
- Rain, dense trees and mood changes are the slow parts.
- Dense city: OSM can return hundreds of buildings. If frames get slow, use a smaller radius (`python3 tools/osm.py 500`) or fewer trees.
- Restyle or shorten without re-rendering: titles and sound are separate layers.
