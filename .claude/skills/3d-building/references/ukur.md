# Measuring from drone footage

## Frames
```bash
ffmpeg -ss 30.0 -i dron.mp4 -frames:v 1 rujukan/dron/30.0.png
```
Pick 3 to 6 sharp frames, from clearly different directions, that share many corners. All frames must come from one camera at one zoom. Name each file by its time.

## Satellite
Screenshot the satellite view, top-down, with the building near the middle. Metres per pixel = `156543.034 × cos(lat) / 2^zoom` (halve it for a 2× screenshot). Check it against something of known size, such as a futsal court or a road. `asal` is the pixel at `lat`/`lon`. Roofs lean in satellite images; the solver handles that.

## `data/titik-piksel.json`
```json
{
 "satelit": {"mpp": 0.148, "asal": [790, 650]},
 "bingkai": {
  "30.0": {"saiz": [1280, 720], "tekaan": [25, -65, 45, -40, -29]},
  "36.0": {"saiz": [1280, 720], "tekaan": [-62, -15, 40, 85, -29]}
 },
 "titik": {
  "gelanggangTL": {"sat": [1065, 827], "36.0": [722, 270], "h": 0},
  "bumbungTimur": {"sat": [802, 652], "30.0": [777, 387], "36.0": [385, 374]},
  "kubah": {"30.0": [332, 155], "36.0": [230, 640]}
 },
 "tegak": [["tapakMenara", "atasMenara"]]
}
```
- `tekaan` is a rough camera guess: east, north, height, heading (0 north, 90 east), pitch. Tested with guesses about 10 m and 10° off; the solver tries several starts.
- `h` is only for known heights, usually ground = 0. Give at least 4 ground points spread over the site.
- Read pixel positions from enlarged crops with a grid drawn on them, not from the whole frame. 25 or more points make a stable result.
- A point needs two views, or one view and `h`.

## Reading the result
- Median under 2 px and focal length between 0.6 and 1.1 × frame width: good. Tested on the mosque data: median 1.1 to 1.3 px, and points within about 0.3 m of the original solution.
- `SEMAK titik ini`: re-click them. An error only in `sat` usually means roof lean or an old satellite photo and is less serious.
- Cost stuck in the thousands: a camera guess is wrong, most often the heading.
- Cars and motorbikes go in by hand: `"kereta": [[timur, utara, arah_rad, "#warna", jenis]]`, `"motosikal": [[timur, utara, arah_rad]]`. `ukur.py` keeps them when it runs again.
- Hidden parts (under roofs, behind walls) are estimates. List them for the user.
