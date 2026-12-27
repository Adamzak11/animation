# A1 gaya (look and motion)

## Palette (a1kit constants)
| Name | Hex | Use |
|---|---|---|
| INK | #2B2522 | dark labels, outlines, title shadow, dark text on light backgrounds |
| CREAM | #F6EBD3 | titles on dark backgrounds, light labels, sticker border |
| GOLD | #F2B544 | highlight word, gold stamp, "+12 HARI" style badges |
| RED | #B8412E | stamps, danger, reveal and CTA backgrounds |
| TEAL | #2F5960 | sea, night, fact scenes |
| PEACH | #EDBE96 | dawn sky, calm opening |
| KRAFT | #C9A57A / #B88E5E / #D4B48A | torn-paper wipes |

Sunburst pairs: `BG["red" | "yellow" | "teal" | "peach" | "purple"]`.

## Fonts
- **Archivo Black** for titles, stamps and tags.
- **Poppins 700** for labels.

Both are bundled with HyperFrames.

## Components (CSS classes in the kit)
| Class | What it is | Typical use |
|---|---|---|
| `.label` / `.label.light` | Small caption pill that repeats the narrator's phrase | Top line, `row(id, 330, "Pagi...")` |
| `.title` (+ `.gold`, `.big`, `.ink`, `.redink`) | Big headline with a hard 8 px shadow | y ≈ 410–450, 92–104 px, `.big` 150 px for numbers |
| `.stamp` / `.stamp.gold` | Rubber stamp with a double border, slammed in at an angle | The key word: PALSU!, TENGGELAM, DITEWASKAN |
| `.tag` | Cream name tag with an ink border | Name a ship, person or place next to its drawing |
| `sunburst()` | Rotating rays | Reveal, twist and CTA scenes |
| `sky() + hills() + waves()` | Layered cut-paper landscape | Establishing scenes |
| `wipes(times)` | Torn kraft sheet sweeping across, 1.0 s, alternating direction | Every scene cut |
| `paper(total)` | Grain and vignette over everything | Always on |
| `cta()` | Follow button, cursor click → ✓ DIIKUTI, gold title, creator sticker rising | Last 3.8 s |

## Layout (1080×1920)
- **Safe zone for text:** x 120–888, y 288–1248. The bottom and right are covered by TikTok, Reels and Shorts UI. Text that sits on the drawing (`.tag`) can go a little outside, but keep it left of x 880.
- **Text stack:** label at 330, title at 410–450, stamp just under the title or across the drawing, secondary label at 650–900.
- **Drawing:** horizon or sea around y 1240–1500. Ships and objects sit on it.
- **Creator sticker in CTA:** left 160, top 860, width 760, so the bottom is cropped below the frame. Put the text above it: title at 580, sub-label at 790.

## Motion vocabulary (all in a1kit `scene()`)
- **`pop(sel, t)`:** back.out pop for labels and titles. Start it on the spoken word.
- **`stamp(sel, t, rot)`:** lands 0.28 s after `t`, so start it about 0.25 s before the word. Play `sfx_stamp` at the landing.
- **`count(sel, t, to, d)`:** counter for any number in the script (80+, 36).
- **`out(sel, t)`:** clears a line before the next phrase. **A line must stay on screen for at least 0.5 s + 0.3 s per word, and the last line of the film for at least 2 s.**
- **Things that move:**
  - Ships slide in with `power2.out` over about 3 s, then bob with a yoyo sine.
  - Waves drift with linear x.
  - Rays rotate 10° over the scene.
- **Drawing a ring or route:** use `strokeDashoffset` with `pathLength=100`.
- **Explosion:** a white flash with a scale and fade over 0.15 s. Then the ship sinks with y plus rotation over 2–3 s and fades.
- **Scene cuts:** a wipe centred on the cut, with the paper rip SFX at t − 0.38.

## Lessons from the Emden build (the check flags these)
1. **Contrast:**
   - Cream titles on peach or yellow fail. Use `.title.ink` (dark text with a cream shadow) on light backgrounds.
   - Gold titles on peach fail. Use `.title.redink`.
   - Counters on yellow must be INK.
2. **A stamp covering a sentence:** place stamps below the text they emphasise, or on the drawing. Never put a stamp across a readable line. Fade a label out before a stamp lands on its zone.
3. **Lines that leave too fast:** a 3-word title needs about 1.4 s, so pop it earlier rather than cutting it later.
4. **The last CTA line needs 2 s:** pop "yang ramai tak tahu" at about +1.75 s into the CTA, slightly before the voice says it.
5. **Long labels near the right edge:** break them into 2 lines with `<br>` and `text-align:center`.
6. **Overlapping badges:** keep +N badges off important text such as a year on a calendar.
7. **Map labels:** 30 px or more (the minimum reading size is 28 px).
8. **Emoji** (📍 ⚓ ✓) render fine with the bundled fonts.
9. **Duplicate tweens:** never add a second `fromTo` on the same property before a `set`. The generator fails silently, so check the snapshot.
10. **Audio clips:** always set `data-duration`, otherwise lint thinks every clip runs to the end and reports overlaps.

## Scene table of the reference (Emden, 60.4 s)
| Scene | Time | Background | Key visual |
|---|---|---|---|
| harbour | 0–13.65 | peach sky, hills, sea | Date hook, ship slides in, funnel badges 1-2-3-4, stamp KAPAL BRITISH? |
| funnel | 13.65–17.0 | peach rays, dark deck | 4 funnels, red ring drawn, stamp PALSU!, fake funnel wobbles |
| poster | 17.0–22.7 | red sunburst | Wanted poster, silhouette becomes SMS EMDEN, stamp PALING DIBURU |
| torpedo | 22.7–32.4 | night teal | TORPEDO!, wake, tag ZHEMCHUG, flash, sink, TENGGELAM, counter 80+ |
| mousquet | 32.4–38.3 | grey sky | Second ship, explosion, KAPAL KEDUA |
| rescue | 38.3–44.8 | yellow sunburst | EMDEN BERHENTI, lifebuoys, counter 36 |
| cocos | 44.8–51.9 | teal sunburst | Calendar 28 OKT → 9 NOV, +12 HARI, DITEWASKAN, map route |
| kubur | 51.9–56.6 | purple dusk | Tombstone 1914 with flag, KUBUR KELASI RUSIA |
| cta | 56.6–60.4 | red sunburst | Follow click, KISAH SEJARAH, creator sticker |
