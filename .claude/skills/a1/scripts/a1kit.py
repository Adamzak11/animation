#!/usr/bin/env python3
"""A1 style kit: the retro paper-collage look of the "Sejarah Yang Ramai Tak Tahu" shorts.

Import it from a project's own build script:

    import sys; sys.path.insert(0, "/home/user/animation/.claude/skills/a1/scripts")
    from a1kit import *
    kit = Kit("/path/to/project")          # writes into <project>/compositions/
    kit.write("harbour", scene("harbour", 0, 13.65, body, script))
    kit.write("wipes", wipes([17.0, 22.7]))
    kit.write("paper", paper(60.4))
    kit.write("cta", cta(56.6, 3.8))
    kit.index("Tajuk video", 60.4, scenes=[("harbour", 0, 13.65), ...], audio=[...])

Everything it writes is plain, editable HyperFrames HTML; the kit is only a convenience.
Timing convention: every time you pass is GLOBAL film time in seconds (anchored to the
voice-over words); scene() converts it to scene-local time with T(t).
"""
import math, os, shutil

# ------------------------------------------------------------------ palette
INK = "#2B2522"      # charcoal ink: labels, outlines, text shadow
CREAM = "#F6EBD3"    # paper cream: titles on dark, light labels
GOLD = "#F2B544"     # mustard: highlight word, gold stamp
RED = "#B8412E"      # brick red: stamps, danger, CTA background
TEAL = "#2F5960"     # sea / night
PEACH = "#EDBE96"    # dawn sky
KRAFT = ["#C9A57A", "#B88E5E", "#D4B48A"]  # torn-paper wipe tones

# background pairs for sunburst(c1, c2)
BG = {
    "red": ("#B8412E", "#C9553F"),      # reveal / CTA
    "yellow": ("#E9B949", "#F2CF7A"),   # good news / twist
    "teal": ("#2F5960", "#3A6A70"),     # facts / maps
    "peach": ("#EDBE96", "#F4D2AE"),    # calm opening
    "purple": ("#5B4A6B", "#6E5A7E"),   # dusk / memorial
}

CSS = f"""
#root{{position:absolute;inset:0;overflow:hidden;font-family:Poppins,sans-serif}}
.bg{{position:absolute;inset:0}}
.abs{{position:absolute}}
.row{{position:absolute;left:0;right:0;display:flex;justify-content:center;pointer-events:none}}
.label{{background:{INK};color:{CREAM};font-weight:700;font-size:36px;line-height:1.15;padding:12px 26px;border-radius:8px;box-shadow:0 6px 0 rgba(0,0,0,.18);white-space:nowrap;text-align:center}}
.label.light{{background:{CREAM};color:{INK}}}
.title{{font-family:'Archivo Black',sans-serif;font-size:104px;line-height:1;color:{CREAM};text-align:center;text-shadow:0 8px 0 {INK};white-space:nowrap}}
.title.gold{{color:{GOLD}}}
.title.big{{font-size:150px}}
.title.ink{{color:{INK};text-shadow:0 7px 0 rgba(255,248,232,.85)}}
.title.redink{{color:{RED};text-shadow:0 7px 0 {INK}}}
.stamp{{font-family:'Archivo Black',sans-serif;font-size:76px;line-height:1;color:{CREAM};background:{RED};padding:14px 34px;border:6px solid {CREAM};box-shadow:0 0 0 6px {RED},0 14px 0 rgba(0,0,0,.25);border-radius:10px;white-space:nowrap}}
.stamp.gold{{background:{GOLD};color:{INK};box-shadow:0 0 0 6px {GOLD},0 14px 0 rgba(0,0,0,.25);border-color:{INK}}}
.tag{{background:{CREAM};color:{INK};font-family:'Archivo Black',sans-serif;font-size:40px;padding:8px 20px;border-radius:8px;border:4px solid {INK};white-space:nowrap}}
"""

# ------------------------------------------------------------------ backgrounds
def sunburst(c1, c2, n=28, op=0.55, cx=540, cy=960):
    """Flat background c1 with rotating rays c2. Animate with:
    tl.fromTo(".rays", {rotation:0, transformOrigin:"1200px 2000px"}, {rotation:10, duration:DUR, ease:"none"}, 0)"""
    R = 2400; d = []
    for i in range(0, n, 2):
        a0 = 2 * math.pi * i / n; a1 = 2 * math.pi * (i + 1) / n
        d.append(f"M{cx},{cy} L{cx+R*math.cos(a0):.0f},{cy+R*math.sin(a0):.0f} L{cx+R*math.cos(a1):.0f},{cy+R*math.sin(a1):.0f} Z")
    return (f'<div class="bg" style="background:{c1}"></div><svg class="abs" style="left:-660px;top:-1040px;width:2400px;height:4000px" '
            f'viewBox="-660 -1040 2400 4000" data-layout-ignore><g class="rays"><path d="{" ".join(d)}" fill="{c2}" opacity="{op}"/></g></svg>')

def sky(top, bottom):
    return f'<div class="bg" style="background:linear-gradient(180deg,{top} 0%,{bottom} 100%)"></div>'

def waves(top, colors=("#5E8E8C", "#3E6E72", "#2F5960"), amp=18, period=120, h=900, ident=""):
    """Layered cut-paper sea. Give each scene its own ident so classes don't collide:
    tl.fromTo(".wave<ident>.w0", {x:0}, {x:-120, duration:DUR, ease:"none"}, 0)"""
    out = []
    for k, c in enumerate(colors):
        y = top + k * 70
        pts = [f"M-200,{y}"]; x = -200
        while x < 1400:
            pts.append(f"Q{x+period/4},{y-amp} {x+period/2},{y} T{x+period},{y}"); x += period
        pts.append(f"L1400,{y+h} L-200,{y+h} Z")
        out.append(f'<path class="wave{ident} w{k}" d="{" ".join(pts)}" fill="{c}"/>')
    return f'<svg class="abs" style="left:0;top:0;width:1080px;height:1920px" viewBox="0 0 1080 1920" data-layout-ignore>{"".join(out)}</svg>'

def hills(base, c1="#9FB3A0", c2="#7F9A88"):
    return (f'<svg class="abs" style="left:0;top:0;width:1080px;height:1920px" viewBox="0 0 1080 1920" data-layout-ignore>'
            f'<path d="M-20,{base} L-20,{base-150} C120,{base-330} 260,{base-380} 420,{base-300} C540,{base-240} 600,{base-200} 700,{base-230} C820,{base-270} 960,{base-200} 1100,{base-120} L1100,{base} Z" fill="{c1}"/>'
            f'<path d="M-20,{base} L-20,{base-60} C160,{base-170} 300,{base-150} 460,{base-110} C620,{base-70} 800,{base-150} 1100,{base-60} L1100,{base} Z" fill="{c2}"/>'
            f'</svg>')

# ------------------------------------------------------------------ text helpers
def row(id_, top, inner, cls="label", extra=""):
    """Horizontally centred line at y=top. cls: label | label light | title | title gold | title ink | stamp | stamp gold | tag"""
    return f'    <div class="row" style="top:{top}px"><div id="{id_}" class="{cls}" {extra}>{inner}</div></div>'

def at(id_, left, top, inner, cls="tag", extra=""):
    return f'    <div class="abs" style="left:{left}px;top:{top}px"><div id="{id_}" class="{cls}" {extra}>{inner}</div></div>'

def img(id_, src, left, top, width, extra_style=""):
    return f'    <div class="abs" style="left:{left}px;top:{top}px"><img id="{id_}" src="{src}" style="width:{width}px;height:auto;display:block;{extra_style}" alt=""></div>'

# ------------------------------------------------------------------ scene wrapper
def scene(cid, start, dur, body, script):
    """One sub-composition. In `script` use GLOBAL times with these helpers:
    pop(sel, t)            pop in (back.out)
    out(sel, t, d=.25)     fade up and out
    stamp(sel, t, rot=-8)  rubber-stamp slam (lands ~0.28 s after t: start it ~0.25 s before the word)
    count(sel, t, to, d, suffix="")  number counter
    T(t)                   global -> local time, for your own tl.fromTo(..., T(t))"""
    return f"""<template>
  <style>{CSS}</style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920">
{body}
  </div>
  <script>
    const S = {start};
    const T = (t) => Math.max(0, +(t - S).toFixed(3));
    const tl = gsap.timeline({{ paused: true }});
    const pop = (sel, t, extra = {{}}) => tl.fromTo(sel, {{ autoAlpha: 0, scale: 0.6, y: 20 }}, Object.assign({{ autoAlpha: 1, scale: 1, y: 0, duration: 0.42, ease: "back.out(2.2)" }}, extra), T(t));
    const out = (sel, t, d = 0.25) => tl.to(sel, {{ autoAlpha: 0, y: -16, duration: d, ease: "power2.in" }}, T(t));
    const stamp = (sel, t, rot = -8) => tl.fromTo(sel, {{ autoAlpha: 0, scale: 2.2, rotation: rot - 6 }}, {{ autoAlpha: 1, scale: 1, rotation: rot, duration: 0.28, ease: "power4.in" }}, T(t));
    const count = (sel, t, to, d, suffix = "") => {{ const o = {{ v: 0 }}; tl.fromTo(o, {{ v: 0 }}, {{ v: to, duration: d, ease: "power2.out", onUpdate: () => {{ document.querySelector(sel).textContent = Math.round(o.v) + suffix; }} }}, T(t)); }};
{script}
    tl.set({{}}, {{}}, {dur});
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""

# ------------------------------------------------------------------ overlays
def _torn_edge(x0, seed, h=1920, step=40, amp=26):
    s = seed; pts = []
    for y in range(0, h + step, step):
        s = (s * 1103515245 + 12345) & 0x7fffffff
        j = (s % 1000) / 1000.0
        pts.append((x0 + (j - 0.5) * 2 * amp + 14 * math.sin(y / 170.0 + seed), y))
    return pts

def wipes(times):
    """Torn kraft-paper sheets that sweep across at each scene cut (centred on t, 1.0 s, alternating direction).
    Mount full-length on track 1, z-index above scenes. Pair each with a paper-rip SFX at t-0.38."""
    sheets = []
    for i, t in enumerate(times):
        L = _torn_edge(0, 11 + i); R = _torn_edge(1400, 97 + i)
        d = "M" + " L".join(f"{x:.0f},{y}" for x, y in R) + " L" + " L".join(f"{x:.0f},{y}" for x, y in reversed(L)) + " Z"
        core = "M" + " L".join(f"{x+10:.0f},{y}" for x, y in R)
        edge = "M" + " L".join(f"{x-8:.0f},{y}" for x, y in L)
        sheets.append(f'<div class="abs" style="left:-160px;top:0"><svg id="w-s{i}" width="1420" height="1920" viewBox="-10 0 1420 1920" style="overflow:visible;display:block">'
                      f'<path d="{d}" fill="{KRAFT[i % 3]}"/><path d="{core}" fill="none" stroke="#F3E7CC" stroke-width="12" stroke-linejoin="round"/>'
                      f'<path d="{edge}" fill="none" stroke="#F3E7CC" stroke-width="10" stroke-linejoin="round"/></svg></div>')
    sets = "\n".join(f'    tl.set("#w-s{i}", {{ x: {(-1600 if i % 2 == 0 else 1600)} }}, 0);' for i in range(len(times)))
    moves = "\n".join(f'    tl.fromTo("#w-s{i}", {{ x: {(-1600 if i % 2 == 0 else 1600)} }}, {{ x: {(1600 if i % 2 == 0 else -1600)}, duration: 1.0, ease: "power2.inOut" }}, {t - 0.5:.2f});'
                      for i, t in enumerate(times))
    return f"""<template>
  <style>#root{{position:absolute;inset:0;overflow:hidden;pointer-events:none}} .abs{{position:absolute}}</style>
  <div id="root" data-composition-id="wipes" data-width="1080" data-height="1920" data-layout-ignore>
    {''.join(sheets)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{sets}
{moves}
    window.__timelines["wipes"] = tl;
  </script>
</template>
"""

def paper(total):
    """Static paper grain + vignette over everything (track 2, top z-index)."""
    return f"""<template>
  <style>#root{{position:absolute;inset:0;pointer-events:none}}</style>
  <div id="root" data-composition-id="paper" data-width="1080" data-height="1920" data-layout-ignore>
    <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;mix-blend-mode:multiply;opacity:.22">
      <filter id="pp-n"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" seed="7" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .38  0 0 0 0 .30  0 0 0 .9 0"/></filter>
      <rect width="1080" height="1920" filter="url(#pp-n)"/>
    </svg>
    <div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 55%,rgba(40,25,15,.38) 100%)"></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.set({{}}, {{}}, {total});
    window.__timelines["paper"] = tl;
  </script>
</template>
"""

# ------------------------------------------------------------------ CTA (follow) scene with the creator
def cta(start, dur, lead="Follow untuk lebih banyak", title="KISAH<br>SEJARAH", sub="yang ramai tak tahu",
        creator="assets/img/creator.png", ship=None, click=None, title_t=None, sub_t=None):
    """Red sunburst, +FOLLOW button clicked by a cursor -> ✓ DIIKUTI, gold title, and the creator sticker
    rising from the bottom. Times default to the A1 rhythm: click 0.8 s in, title 1.25 s, sub 1.75 s.
    ship: optional "assets/img/x.svg" that sails along the horizon behind the creator."""
    click = click if click is not None else start + 0.8
    title_t = title_t if title_t is not None else start + 1.25
    sub_t = sub_t if sub_t is not None else start + 1.75
    ship_html = (f'    <div class="abs" style="left:0;top:1390px"><img id="x-ship" src="{ship}" style="width:420px;height:126px;display:block" alt=""></div>' if ship else "")
    ship_js = (f'    tl.fromTo("#x-ship", {{ x: -440 }}, {{ x: 640, duration: {dur}, ease: "none" }}, 0);' if ship else "")
    body = f"""
    {sunburst(*BG["red"], op=0.8)}
    {waves(1500, ["#2F5960", "#244A50"], ident="x")}
{ship_html}
{row("x-l1", 330, lead)}
    <div class="row" style="top:440px"><div id="x-btn" style="position:relative;width:420px;height:104px;border-radius:60px;background:{INK};border:5px solid {CREAM};box-shadow:0 10px 0 rgba(0,0,0,.25)">
      <div id="x-f" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:900 46px 'Archivo Black';color:{CREAM}">+ FOLLOW</div>
      <div id="x-d" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:900 46px 'Archivo Black';color:{GOLD}">✓ DIIKUTI</div>
    </div></div>
    <div class="abs" style="left:160px;top:860px;width:760px"><img id="x-me" src="{creator}" style="width:760px;height:auto;display:block;filter:drop-shadow(0 18px 0 rgba(30,26,24,.35))" alt=""></div>
    <div class="abs" style="left:0;top:0"><svg id="x-cur" width="70" height="86" viewBox="0 0 70 86"><path d="M8,4 L8,64 L24,50 L36,78 L48,72 L36,46 L58,46 Z" fill="{CREAM}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></svg></div>
    <div class="row" style="top:580px"><div id="x-title" class="title gold" style="font-size:92px">{title}</div></div>
{row("x-l2", 790, sub, "label light")}
"""
    script = f"""
    tl.fromTo(".rays", {{ rotation: 0, transformOrigin: "1200px 2000px" }}, {{ rotation: 10, duration: {dur}, ease: "none" }}, 0);
    tl.fromTo(".wavex.w0", {{ x: 0 }}, {{ x: -120, duration: {dur}, ease: "none" }}, 0);
{ship_js}
    tl.fromTo("#x-me", {{ y: 1100, rotation: -6 }}, {{ y: 0, rotation: -2, duration: 0.7, ease: "back.out(1.3)" }}, T({start + 0.1}));
    tl.fromTo("#x-me", {{ rotation: -2, y: 0 }}, {{ rotation: 1, y: -10, duration: 1.4, ease: "sine.inOut", yoyo: true, repeat: 1, immediateRender: false }}, T({start + 0.8}));
    pop("#x-l1", {start + 0.18});
    pop("#x-btn", {start + 0.25});
    tl.set("#x-d", {{ autoAlpha: 0 }}, 0);
    tl.fromTo("#x-cur", {{ x: 860, y: 760, autoAlpha: 0 }}, {{ x: 600, y: 520, autoAlpha: 1, duration: 0.5, ease: "power2.out" }}, T({click - 0.5}));
    tl.to("#x-cur", {{ scale: 0.85, duration: 0.08, yoyo: true, repeat: 1 }}, T({click}));
    tl.to("#x-btn", {{ scale: 0.94, duration: 0.08, yoyo: true, repeat: 1 }}, T({click}));
    tl.to("#x-f", {{ autoAlpha: 0, duration: 0.1 }}, T({click + 0.05}));
    tl.to("#x-d", {{ autoAlpha: 1, duration: 0.1 }}, T({click + 0.05}));
    tl.to("#x-cur", {{ x: 900, y: 900, autoAlpha: 0, duration: 0.5, ease: "power2.in" }}, T({click + 0.4}));
    pop("#x-title", {title_t});
    pop("#x-l2", {sub_t});
"""
    return scene("cta", start, dur, body, script)

# ------------------------------------------------------------------ project writer
class Kit:
    def __init__(self, project):
        self.P = project
        os.makedirs(f"{project}/compositions", exist_ok=True)

    def write(self, name, html):
        open(f"{self.P}/compositions/{name}.html", "w").write(html)

    def creator(self, dest="assets/img/creator.png"):
        """Copy the creator sticker that ships with the skill into the project."""
        src = os.path.join(os.path.dirname(__file__), "..", "assets", "creator.png")
        os.makedirs(os.path.dirname(f"{self.P}/{dest}"), exist_ok=True)
        shutil.copy(src, f"{self.P}/{dest}")
        return dest

    def index(self, title, total, scenes, audio, lang="ms"):
        """Root index.html. scenes: [(id, start, dur)] in order (track 0).
        audio: [dict(id, src, start, dur, track, vol[, media_start])]. wipes + paper overlays are mounted automatically."""
        hosts = "\n".join(
            f'      <div id="{c}" class="clip" data-composition-id="{c}" data-composition-src="compositions/{c}.html" data-start="{s}" data-duration="{d}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:1"></div>'
            for c, s, d in scenes)
        aud = "\n".join(
            f'      <audio id="{a["id"]}" class="clip" src="{a["src"]}" data-start="{a["start"]}" data-duration="{a["dur"]}"'
            + (f' data-media-start="{a["media_start"]}"' if a.get("media_start") is not None else "")
            + f' data-track-index="{a["track"]}" data-volume="{a["vol"]}"></audio>'
            for a in audio)
        html = f"""<!doctype html>
<html lang="{lang}" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>{title}</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #2b2522; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
{hosts}
      <div id="wipes" class="clip" data-composition-id="wipes" data-composition-src="compositions/wipes.html" data-start="0" data-duration="{total}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:20"></div>
      <div id="paper" class="clip" data-composition-id="paper" data-composition-src="compositions/paper.html" data-start="0" data-duration="{total}" data-track-index="2" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:30"></div>
{aud}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
        open(f"{self.P}/index.html", "w").write(html)
