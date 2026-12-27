#!/usr/bin/env python3
"""Generates the HyperFrames scene files for the Emden / Pulau Pinang short.
Output is plain editable HTML in the project; this script is only a convenience."""
import math, os, sys

P = sys.argv[1]
os.makedirs(f"{P}/compositions", exist_ok=True)

INK = "#2B2522"; CREAM = "#F6EBD3"; GOLD = "#F2B544"; RED = "#B8412E"

CSS = f"""
#root{{position:absolute;inset:0;overflow:hidden;font-family:Poppins,sans-serif}}
.bg{{position:absolute;inset:0}}
.abs{{position:absolute}}
.row{{position:absolute;left:0;right:0;display:flex;justify-content:center;pointer-events:none}}
.label{{background:{INK};color:{CREAM};font-weight:700;font-size:36px;line-height:1.15;padding:12px 26px;border-radius:8px;box-shadow:0 6px 0 rgba(0,0,0,.18);white-space:nowrap}}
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

def sunburst(c1, c2, n=28, op=0.55, cx=540, cy=960):
    R = 2400; d = []
    for i in range(0, n, 2):
        a0 = 2*math.pi*i/n; a1 = 2*math.pi*(i+1)/n
        d.append(f"M{cx},{cy} L{cx+R*math.cos(a0):.0f},{cy+R*math.sin(a0):.0f} L{cx+R*math.cos(a1):.0f},{cy+R*math.sin(a1):.0f} Z")
    return f'<div class="bg" style="background:{c1}"></div><svg class="abs" style="left:-660px;top:-1040px;width:2400px;height:4000px" viewBox="-660 -1040 2400 4000" data-layout-ignore><g class="rays"><path d="{" ".join(d)}" fill="{c2}" opacity="{op}"/></g></svg>'

def waves(top, colors, amp=18, period=120, h=900, ident=""):
    out = []
    for k, c in enumerate(colors):
        y = top + k*70
        pts = [f"M-200,{y}"]
        x = -200
        while x < 1400:
            pts.append(f"Q{x+period/4},{y-amp} {x+period/2},{y} T{x+period},{y}")
            x += period
        pts.append(f"L1400,{y+h} L-200,{y+h} Z")
        out.append(f'<path class="wave{ident} w{k}" d="{" ".join(pts)}" fill="{c}"/>')
    return f'<svg class="abs" style="left:0;top:0;width:1080px;height:1920px" viewBox="0 0 1080 1920" data-layout-ignore>{"".join(out)}</svg>'

def hills(base, c1, c2):
    return (f'<svg class="abs" style="left:0;top:0;width:1080px;height:1920px" viewBox="0 0 1080 1920" data-layout-ignore>'
            f'<path d="M-20,{base} L-20,{base-150} C120,{base-330} 260,{base-380} 420,{base-300} C540,{base-240} 600,{base-200} 700,{base-230} C820,{base-270} 960,{base-200} 1100,{base-120} L1100,{base} Z" fill="{c1}"/>'
            f'<path d="M-20,{base} L-20,{base-60} C160,{base-170} 300,{base-150} 460,{base-110} C620,{base-70} 800,{base-150} 1100,{base-60} L1100,{base} Z" fill="{c2}"/>'
            f'</svg>')

def scene(cid, start, dur, body, script):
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
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""

def write(name, html):
    open(f"{P}/compositions/{name}.html", "w").write(html)

def row(id_, top, inner, cls="label", extra=""):
    return f'    <div class="row" style="top:{top}px"><div id="{id_}" class="{cls}" {extra}>{inner}</div></div>'

# ---------------------------------------------------------------- 1. harbour 0 - 13.65
smoke = "".join(f'<g id="h-smoke{i}" class="abs"><circle cx="0" cy="0" r="16" fill="#CFC6B8" opacity=".75"/><circle cx="18" cy="-20" r="22" fill="#D9D1C4" opacity=".6"/><circle cx="40" cy="-46" r="28" fill="#E3DCD0" opacity=".45"/></g>' for i in range(4))
fx = [454, 516, 577, 639]
badges = "\n".join(f'    <div class="abs" style="left:{x-34}px;top:930px"><div id="h-n{i+1}" style="width:68px;height:68px;border-radius:50%;background:{GOLD};border:5px solid {INK};font:900 38px \'Archivo Black\';color:{INK};display:flex;align-items:center;justify-content:center">{i+1}</div></div>' for i, x in enumerate(fx))
uj = ('<svg width="96" height="60" viewBox="0 0 60 36" style="display:block"><rect width="60" height="36" fill="#22356B"/>'
      '<path d="M0,0 L60,36 M60,0 L0,36" stroke="#F4EEE0" stroke-width="7"/><path d="M0,0 L60,36 M60,0 L0,36" stroke="#C8372D" stroke-width="2.5"/>'
      '<path d="M30,0 V36 M0,18 H60" stroke="#F4EEE0" stroke-width="11"/><path d="M30,0 V36 M0,18 H60" stroke="#C8372D" stroke-width="6"/></svg>')
body = f"""
    <div class="bg" style="background:linear-gradient(180deg,#EDB48C 0%,#F4D3A8 45%,#F7E6C8 70%)"></div>
    <div class="abs" style="left:410px;top:980px"><div id="h-sun" style="width:260px;height:260px;border-radius:50%;background:{GOLD};box-shadow:0 0 120px 40px rgba(242,181,68,.35)"></div></div>
    <div id="h-hills" class="abs" style="left:0;top:0;width:1080px;height:1920px">{hills(1262, "#A7B3A1", "#869C8D")}</div>
    <div class="abs" style="left:150px;top:1190px"><svg id="h-boat1" width="130" height="60" viewBox="0 0 130 60"><path d="M5,30 L125,30 L105,52 L22,52 Z" fill="#5A4A3E"/><path d="M60,30 L60,2 L92,28 Z" fill="#E9DCC0"/></svg></div>
    <div class="abs" style="left:820px;top:1200px"><svg id="h-boat2" width="110" height="50" viewBox="0 0 110 50"><path d="M5,22 L105,22 L88,42 L20,42 Z" fill="#5A4A3E"/><path d="M50,22 L50,0 L76,20 Z" fill="#E9DCC0"/></svg></div>
    <div class="abs" style="left:140px;top:1035px"><img id="h-ship" src="assets/img/emden.svg" style="width:820px;height:246px;display:block" alt=""></div>
    <div class="abs" style="left:0;top:0">{''.join(f'<div class="abs" style="left:{x}px;top:1000px"><svg width="140" height="140" viewBox="-40 -100 140 140" style="overflow:visible"><g id="h-s{i}">{smoke.split("</g>")[i].split(">",1)[1]}</g></svg></div>' for i, x in enumerate(fx))}</div>
{badges}
    <div id="h-sea">{waves(1262, ["#5D8E90", "#4C7D83", "#3D6B73", "#2F5960"], ident="h")}</div>
{row("h-l1", 330, "Pagi...")}
    <div class="row" style="top:410px"><div id="h-date" class="title ink" style="font-size:92px">28 OKTOBER</div></div>
    <div class="row" style="top:520px"><div id="h-year" class="title redink big">1914</div></div>
{row("h-l2", 330, "Pelabuhan...")}
    <div class="row" style="top:420px"><div id="h-penang" class="title ink">PULAU<br>PINANG</div></div>
{row("h-l3", 650, "masih sunyi...", "label light")}
{row("h-l4", 330, "...sebuah kapal perang masuk")}
    <div class="row" style="top:430px"><div id="h-four" class="title ink" style="font-size:94px"><span style="color:{RED}">4</span> CEROBONG<br>ASAP</div></div>
{row("h-l5", 330, "Semua sangka...")}
    <div class="row" style="top:440px"><div id="h-brit" class="stamp gold" style="display:flex;align-items:center;gap:22px">{uj}<span>KAPAL BRITISH?</span></div></div>
"""
script = f"""
    // frame 0 already carries the hook: the date
    tl.fromTo("#h-l1", {{ autoAlpha: 1 }}, {{ autoAlpha: 1, duration: 0.01 }}, 0);
    tl.fromTo("#h-date", {{ autoAlpha: 1, scale: 0.94 }}, {{ autoAlpha: 1, scale: 1, duration: 0.8, ease: "power2.out" }}, 0);
    tl.fromTo("#h-year", {{ autoAlpha: 0, scale: 0.4, rotation: -6 }}, {{ autoAlpha: 1, scale: 1, rotation: -3, duration: 0.5, ease: "back.out(2.4)" }}, T(1.85));
    tl.fromTo("#h-sun", {{ y: 120 }}, {{ y: -40, duration: 13.6, ease: "sine.out" }}, 0);
    tl.fromTo("#h-boat1", {{ y: 0, rotation: -2 }}, {{ y: 6, rotation: 2, duration: 1.6, ease: "sine.inOut", yoyo: true, repeat: 7 }}, 0);
    tl.fromTo("#h-boat2", {{ y: 4, rotation: 2 }}, {{ y: -2, rotation: -2, duration: 1.9, ease: "sine.inOut", yoyo: true, repeat: 6 }}, 0);
    tl.fromTo(".waveh.w0", {{ x: 0 }}, {{ x: -120, duration: 13.6, ease: "none" }}, 0);
    tl.fromTo(".waveh.w1", {{ x: -60 }}, {{ x: 60, duration: 13.6, ease: "none" }}, 0);
    tl.fromTo(".waveh.w2", {{ x: 0 }}, {{ x: -240, duration: 13.6, ease: "none" }}, 0);
    // beat 2: Pulau Pinang
    out(["#h-l1", "#h-date", "#h-year"], 3.25);
    pop("#h-l2", 3.41); pop("#h-penang", 4.45);
    pop("#h-l3", 5.43);
    out(["#h-l2", "#h-penang", "#h-l3"], 5.95);
    // beat 3: the warship slides in
    tl.set("#h-ship", {{ x: -1000 }}, 0);
    tl.fromTo("#h-ship", {{ x: -1000 }}, {{ x: 0, duration: 3.3, ease: "power2.out", immediateRender: false }}, T(6.1));
    tl.fromTo("#h-ship", {{ y: 0 }}, {{ y: 4, duration: 1.4, ease: "sine.inOut", yoyo: true, repeat: 3, immediateRender: false }}, T(9.4));
    pop("#h-l4", 6.15);
    {"".join(f'tl.fromTo("#h-s{i}", {{ autoAlpha: 0, y: 0, x: -1000 }}, {{ autoAlpha: 1, y: -30, x: 0, duration: 3.3, ease: "power2.out" }}, T(6.1));' for i in range(4))}
    {"".join(f'pop("#h-n{i+1}", {9.64 + i*0.15:.2f}, {{ ease: "back.out(3)" }});' for i in range(4))}
    out("#h-l4", 9.3); pop("#h-four", 9.35);
    // beat 4: everyone assumed it was British
    out(["#h-four"], 10.76);
    pop("#h-l5", 10.81);
    stamp("#h-brit", 12.81, -4);
"""
write("harbour", scene("harbour", 0, 13.65, body, script))

# ---------------------------------------------------------------- 2. funnel 13.65 - 17.0
def bigfunnel(i, x, fake=False):
    stitches = ('<g id="f-stitch" opacity="0"><path d="M10,80 H130 M10,200 H130 M10,320 H130 M10,440 H130" stroke="#7A6A55" stroke-width="5" stroke-dasharray="14 10"/>'
                '<path d="M70,30 V500" stroke="#7A6A55" stroke-width="5" stroke-dasharray="14 10"/></g>') if fake else ""
    fill = "#8C7B66" if fake else "#4A423E"
    return (f'<div class="abs" style="left:{x}px;top:780px"><svg id="f-fun{i}" width="140" height="560" viewBox="0 0 140 560" style="overflow:visible">'
            f'<rect x="0" y="20" width="140" height="520" rx="8" fill="{fill}"/><rect x="0" y="20" width="140" height="44" fill="{INK}"/>'
            f'<rect x="0" y="230" width="140" height="22" fill="#E9DCC0" opacity=".35"/>{stitches}</svg></div>')
body = f"""
    {sunburst("#F4CFA6", "#EDB68A")}
    {''.join(bigfunnel(i, x, fake=(i == 3)) for i, x in enumerate([100, 330, 560, 790]))}
    <div class="bg" style="top:1300px;background:#5A4F49"></div>
    <div class="abs" style="top:1300px;left:0;width:1080px;height:26px;background:{INK}"></div>
    <div class="abs" style="left:740px;top:740px"><svg width="240" height="660" viewBox="0 0 240 660"><ellipse id="f-ring" cx="120" cy="330" rx="112" ry="318" fill="none" stroke="{RED}" stroke-width="10" stroke-dasharray="12 14" pathLength="100" style="stroke-dasharray:100 120;stroke-dashoffset:110"/></svg></div>
{row("f-l1", 330, "Tapi cerobong keempat itu...")}
    <div class="row" style="top:450px"><div id="f-palsu" class="stamp" style="font-size:120px">PALSU!</div></div>
"""
script = """
    tl.fromTo(".rays", { rotation: 0, transformOrigin: "1200px 2000px" }, { rotation: 10, duration: 3.4, ease: "none" }, 0);
    tl.fromTo(["#f-fun0", "#f-fun1", "#f-fun2", "#f-fun3"], { y: 220, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.5, stagger: 0.08, ease: "back.out(1.6)" }, 0);
    pop("#f-l1", 13.7);
    tl.to("#f-ring", { strokeDashoffset: 0, autoRound: false, duration: 0.6, ease: "power2.out" }, T(14.74));
    tl.to(["#f-fun0", "#f-fun1", "#f-fun2"], { opacity: 0.45, duration: 0.4 }, T(14.9));
    tl.to("#f-stitch", { opacity: 1, duration: 0.25 }, T(16.2));
    stamp("#f-palsu", 16.05, -7);
    tl.fromTo("#f-fun3", { rotation: 0, transformOrigin: "50% 100%" }, { rotation: 7, duration: 0.12, ease: "power1.inOut", yoyo: true, repeat: 3 }, T(16.4));
    tl.to("#f-fun3", { rotation: -9, y: 20, duration: 0.3, ease: "power2.in" }, T(16.62));
"""
write("funnel", scene("funnel", 13.65, 3.35, body, script))

# ---------------------------------------------------------------- 3. poster 17.0 - 22.7
de = '<svg width="78" height="48" viewBox="0 0 60 36"><rect width="60" height="12" fill="#1E1A18"/><rect y="12" width="60" height="12" fill="#F4EEE0"/><rect y="24" width="60" height="12" fill="#C8372D"/><rect width="60" height="36" fill="none" stroke="#1E1A18" stroke-width="2"/></svg>'
body = f"""
    {sunburst("#8E3A2C", "#7A2F24", op=0.6)}
    <div class="abs" style="left:150px;top:330px"><div id="p-card" style="width:780px;height:830px;background:#F3E6C8;border-radius:10px;box-shadow:0 22px 0 rgba(0,0,0,.28);position:relative">
      <div style="position:absolute;left:30px;top:30px;right:30px;bottom:30px;border:4px solid {INK};border-radius:6px"></div>
      <div style="position:absolute;left:0;right:0;top:60px;text-align:center;font:900 44px 'Archivo Black';color:{INK};letter-spacing:6px">— 1914 —</div>
      <div style="position:absolute;left:70px;top:150px;width:640px;height:260px;display:flex;align-items:center;justify-content:center">
        <img id="p-ship" src="assets/img/emden.svg" style="width:620px;height:186px" alt="">
      </div>
      <div style="position:absolute;left:0;right:0;top:430px;display:flex;justify-content:center"><div id="p-q" style="font:900 120px 'Archivo Black';color:{INK}">?</div></div>
      <div style="position:absolute;left:0;right:0;top:440px;display:flex;justify-content:center"><div id="p-name" style="font:900 104px 'Archivo Black';color:{INK};white-space:nowrap">SMS EMDEN</div></div>
      <div style="position:absolute;left:0;right:0;top:590px;display:flex;justify-content:center"><div id="p-de" style="display:flex;align-items:center;gap:18px;font:700 44px Poppins;color:{INK}">{de}<span>Kapal perang Jerman</span></div></div>
      <div style="position:absolute;left:50px;top:-24px"><div style="width:40px;height:40px;border-radius:50%;background:{RED};border:4px solid {INK}"></div></div>
      <div style="position:absolute;right:50px;top:-24px"><div style="width:40px;height:40px;border-radius:50%;background:{RED};border:4px solid {INK}"></div></div>
    </div></div>
    <div class="row" style="top:1045px"><div id="p-dib" class="stamp" style="font-size:84px">PALING DIBURU</div></div>
{row("p-l1", 1215, "Ia sebenarnya...", "label light")}
{row("p-l2", 1215, "...di Lautan Hindi", "label light")}
"""
script = """
    tl.fromTo(".rays", { rotation: 0, transformOrigin: "1200px 2000px" }, { rotation: -12, duration: 5.7, ease: "none" }, 0);
    tl.fromTo("#p-card", { y: 80, rotation: 4, autoAlpha: 0 }, { y: 0, rotation: -2, autoAlpha: 1, duration: 0.6, ease: "back.out(1.5)" }, T(17.05));
    tl.fromTo("#p-ship", { filter: "brightness(0)" }, { filter: "brightness(0)", duration: 0.01 }, 0);
    pop("#p-l1", 17.19);
    tl.fromTo("#p-q", { autoAlpha: 1 }, { autoAlpha: 0, duration: 0.15 }, T(18.0));
    tl.to("#p-ship", { filter: "brightness(1)", duration: 0.5, ease: "power2.out" }, T(18.07));
    pop("#p-name", 18.07);
    pop("#p-de", 19.48);
    stamp("#p-dib", 20.74, -8);
    out("#p-l1", 20.6, 0.15); pop("#p-l2", 21.55);
"""
write("poster", scene("poster", 17.0, 5.7, body, script))

# ---------------------------------------------------------------- 4. torpedo 22.7 - 32.4
ru = '<svg width="60" height="40" viewBox="0 0 60 40"><rect width="60" height="40" fill="#F4EEE0" stroke="#1E1A18" stroke-width="3"/><path d="M0,0 L60,40 M60,0 L0,40" stroke="#2F5DA8" stroke-width="8"/></svg>'
body = f"""
    <div id="t-world" class="bg">
    <div class="bg" style="background:linear-gradient(180deg,#2C4650 0%,#4D6C72 55%,#7E8E86 75%)"></div>
    {hills(1262, "#2F444A", "#263A40")}
    <div class="abs" style="left:-40px;top:1105px"><img id="t-emden" src="assets/img/emden.svg" style="width:480px;height:144px;display:block" alt=""></div>
    <div class="abs" style="left:520px;top:1060px"><img id="t-zhem" src="assets/img/zhemchug.svg" style="width:600px;height:180px;display:block" alt=""></div>
    <div class="abs" style="left:720px;top:1040px"><div id="t-boom" style="width:260px;height:260px;border-radius:50%;background:radial-gradient(circle,#FFF4C8 0%,#F7A440 45%,rgba(214,80,40,0) 72%)"></div></div>
    <div id="t-sea">{waves(1262, ["#3E6A72", "#335C64", "#284D55", "#1F4047"], ident="t")}</div>
    <svg class="abs" style="left:0;top:0;width:1080px;height:1920px" viewBox="0 0 1080 1920" data-layout-ignore>
      <path id="t-wake" d="M420,1300 C560,1330 680,1320 820,1290" pathLength="100" fill="none" stroke="#F3E7CC" stroke-width="8" stroke-linecap="round" stroke-dasharray="6 10" style="stroke-dasharray:100 120;stroke-dashoffset:110"/>
    </svg>
    <div class="abs" style="left:0;top:0"><div id="t-torp" style="width:70px;height:16px;border-radius:8px;background:{INK};border:3px solid #F3E7CC"></div></div>
    <div class="abs" style="left:670px;top:935px"><div id="t-tag" class="tag" style="display:flex;align-items:center;gap:14px">{ru}<span>ZHEMCHUG</span></div></div>
    <div class="abs" style="left:700px;top:1350px"><div id="t-anch" class="label light" style="font-size:30px">⚓ sedang berlabuh</div></div>
    </div>
    <div id="t-flash" class="bg" style="background:#FFF6DA"></div>
{row("t-l1", 330, "Dalam beberapa minit...")}
    <div class="row" style="top:420px"><div id="t-torpt" class="title gold">TORPEDO!</div></div>
{row("t-l2", 560, "ke arah kapal Rusia", "label light")}
    <div class="row" style="top:410px"><div id="t-sink" class="stamp">TENGGELAM</div></div>
    <div class="row" style="top:560px"><div id="t-80" class="title big" style="font-size:220px">0</div></div>
{row("t-l3", 810, "kelasi terkorban", "label light")}
"""
script = """
    tl.fromTo(".wavet.w0", { x: 0 }, { x: -120, duration: 9.7, ease: "none" }, 0);
    tl.fromTo(".wavet.w2", { x: 0 }, { x: -240, duration: 9.7, ease: "none" }, 0);
    tl.fromTo("#t-emden", { x: -200 }, { x: 0, duration: 2.0, ease: "power2.out" }, 0);
    tl.fromTo("#t-zhem", { y: 0, rotation: 0 }, { y: 3, duration: 1.3, ease: "sine.inOut", yoyo: true, repeat: 3 }, 0);
    tl.set("#t-flash", { autoAlpha: 0 }, 0);
    tl.set("#t-boom", { autoAlpha: 0, scale: 0.2 }, 0);
    pop("#t-l1", 22.89);
    tl.set("#t-torp", { autoAlpha: 0, x: 420, y: 1292 }, 0);
    tl.to("#t-wake", { strokeDashoffset: 0, autoRound: false, duration: 4.0, ease: "power1.inOut" }, T(24.19));
    tl.to("#t-torp", { autoAlpha: 1, duration: 0.15 }, T(24.19));
    tl.to("#t-torp", { motionPath: undefined, x: 780, y: 1282, duration: 4.0, ease: "power1.inOut" }, T(24.19));
    pop("#t-torpt", 24.19);
    pop("#t-l2", 25.56);
    pop("#t-tag", 26.37);
    pop("#t-anch", 27.56);
    // impact
    out(["#t-l1", "#t-torpt", "#t-l2", "#t-anch", "#t-torp"], 28.15, 0.15);
    tl.fromTo("#t-flash", { autoAlpha: 0.85 }, { autoAlpha: 0, duration: 0.5, ease: "power2.out" }, T(28.33));
    tl.fromTo("#t-boom", { autoAlpha: 1, scale: 0.2 }, { autoAlpha: 0, scale: 2.6, duration: 1.1, ease: "power2.out" }, T(28.33));
    tl.fromTo("#t-world", { x: 0 }, { x: 14, duration: 0.05, ease: "none", yoyo: true, repeat: 7 }, T(28.33));
    tl.to("#t-zhem", { rotation: 9, y: 230, duration: 2.6, ease: "power2.in" }, T(28.6));
    tl.to("#t-tag", { autoAlpha: 0, duration: 0.3 }, T(28.6));
    stamp("#t-sink", 28.9, -6);
    tl.fromTo("#t-80", { autoAlpha: 0, scale: 0.7 }, { autoAlpha: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, T(30.0));
    count("#t-80", 30.0, 80, 0.9, "+");
    pop("#t-l3", 31.04);
"""
write("torpedo", scene("torpedo", 22.7, 9.7, body, script.replace('motionPath: undefined, ', '')))

# ---------------------------------------------------------------- 5. mousquet 32.4 - 38.3
body = f"""
    <div class="bg" style="background:linear-gradient(180deg,#B9B7A6 0%,#DCD2B6 60%,#E9DFC4 75%)"></div>
    <div class="abs" style="left:-40px;top:1130px"><img id="m-emden" src="assets/img/emden.svg" style="width:440px;height:132px;display:block" alt=""></div>
    <div class="abs" style="left:600px;top:1160px"><div id="m-mwrap"><img id="m-mous" src="assets/img/mousquet.svg" style="width:380px;height:114px;display:block" alt=""></div></div>
    <div class="abs" style="left:640px;top:1090px"><div id="m-boom" style="width:240px;height:240px;border-radius:50%;background:radial-gradient(circle,#FFF4C8 0%,#F7A440 45%,rgba(214,80,40,0) 72%)"></div></div>
    {waves(1262, ["#5E8E90", "#4B7C82", "#3B6A72", "#2E5960"], ident="m")}
    <div class="abs" style="left:470px;top:1000px"><div id="m-tag" class="tag">MOUSQUET</div></div>
    <div id="m-flash" class="bg" style="background:#FFF6DA"></div>
{row("m-l1", 330, "Ketika keluar...")}
{row("m-l2", 420, "kapal Perancis", "label light")}
    <div class="row" style="top:520px"><div id="m-two" class="stamp">KAPAL KEDUA</div></div>
"""
script = """
    tl.fromTo(".wavem.w0", { x: 0 }, { x: -120, duration: 5.9, ease: "none" }, 0);
    tl.fromTo(".wavem.w2", { x: 0 }, { x: -240, duration: 5.9, ease: "none" }, 0);
    tl.fromTo("#m-emden", { x: -120 }, { x: 140, duration: 5.9, ease: "none" }, 0);
    tl.set("#m-flash", { autoAlpha: 0 }, 0);
    tl.set("#m-boom", { autoAlpha: 0, scale: 0.2 }, 0);
    tl.set("#m-mous", { scaleX: -1 }, 0);
    tl.fromTo("#m-mwrap", { x: 600 }, { x: 0, duration: 3.6, ease: "power2.out" }, T(33.3));
    pop("#m-l1", 32.59);
    pop("#m-l2", 35.04);
    pop("#m-tag", 35.85);
    tl.fromTo("#m-flash", { autoAlpha: 0.75 }, { autoAlpha: 0, duration: 0.45, ease: "power2.out" }, T(36.89));
    tl.fromTo("#m-boom", { autoAlpha: 1, scale: 0.2 }, { autoAlpha: 0, scale: 2.4, duration: 1.0, ease: "power2.out" }, T(36.89));
    tl.to("#m-mwrap", { rotation: -10, y: 200, duration: 1.3, ease: "power2.in" }, T(37.05));
    tl.to("#m-tag", { autoAlpha: 0, duration: 0.25 }, T(37.05));
    stamp("#m-two", 37.2, -6);
"""
write("mousquet", scene("mousquet", 32.4, 5.9, body, script))

# ---------------------------------------------------------------- 6. rescue 38.3 - 44.8
rings = [(150, 1330), (330, 1400), (520, 1340), (700, 1420), (870, 1350), (430, 1500)]
ringsvg = '<svg width="92" height="92" viewBox="0 0 92 92"><circle cx="46" cy="46" r="34" fill="none" stroke="#F4EEE0" stroke-width="18"/><circle cx="46" cy="46" r="34" fill="none" stroke="#C8372D" stroke-width="18" stroke-dasharray="26.7 26.7"/><circle cx="46" cy="40" r="15" fill="#E3B98F"/><rect x="34" y="18" width="24" height="10" rx="4" fill="#2F4FA0"/></svg>'
body = f"""
    {sunburst("#F2C35A", "#F6D98A", op=0.7)}
    <div class="abs" style="left:310px;top:1150px"><img id="r-ship" src="assets/img/emden.svg" style="width:460px;height:138px;display:block" alt=""></div>
    {waves(1262, ["#5E8E90", "#4B7C82", "#3B6A72", "#2E5960"], ident="r")}
    {''.join(f'<div class="abs" style="left:{x}px;top:{y}px"><div id="r-ring{i}">{ringsvg}</div></div>' for i, (x, y) in enumerate(rings))}
{row("r-l1", 330, "Tapi yang ramai tak tahu...")}
    <div class="row" style="top:420px"><div id="r-stop" class="title ink">EMDEN<br><span style="color:{RED}">BERHENTI</span></div></div>
    <div class="row" style="top:640px"><div id="r-36" class="title big" style="font-size:230px;color:{INK};text-shadow:0 9px 0 rgba(255,248,232,.85)">0</div></div>
{row("r-l2", 900, "kelasi musuh<br>diselamatkan", extra='style="text-align:center"')}
"""
script = """
    tl.fromTo(".rays", { rotation: 0, transformOrigin: "1200px 2000px" }, { rotation: 14, duration: 6.5, ease: "none" }, 0);
    tl.fromTo(".waver.w0", { x: 0 }, { x: -120, duration: 6.5, ease: "none" }, 0);
    tl.fromTo(".waver.w2", { x: 0 }, { x: -240, duration: 6.5, ease: "none" }, 0);
    tl.fromTo("#r-ship", { x: -260 }, { x: 0, duration: 2.3, ease: "power3.out" }, T(38.3));
    pop("#r-l1", 38.52);
    pop("#r-stop", 40.26);
    out("#r-l1", 41.6);
    tl.fromTo("#r-stop", { y: 0, scale: 1 }, { y: -40, scale: 0.8, duration: 0.4, ease: "power2.inOut", immediateRender: false }, T(42.3));
    ["#r-ring0","#r-ring1","#r-ring2","#r-ring3","#r-ring4","#r-ring5"].forEach((s, i) => {
      pop(s, 41.78 + i * 0.12, { ease: "back.out(3)" });
      tl.fromTo(s, { y: 0 }, { y: 8, duration: 0.9, ease: "sine.inOut", yoyo: true, repeat: 2, immediateRender: false }, T(42.3 + i * 0.1));
    });
    tl.fromTo("#r-36", { autoAlpha: 0, scale: 0.7 }, { autoAlpha: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, T(42.52));
    count("#r-36", 42.52, 36, 0.8);
    pop("#r-l2", 43.26);
"""
write("rescue", scene("rescue", 38.3, 6.5, body, script))

# ---------------------------------------------------------------- 7. cocos 44.8 - 51.9
def proj(lon, lat): return ((lon-92)/14*740, (8-lat)/22*470)
def poly(pts): return "M" + " L".join(f"{proj(a,b)[0]:.0f},{proj(a,b)[1]:.0f}" for a, b in pts) + " Z"
sumatra = [(95.3,5.6),(97.5,5.2),(100.4,2.2),(103.8,-1.0),(106.0,-3.0),(106.0,-5.9),(104.5,-5.9),(102.3,-4.0),(100.3,-1.0),(98.7,1.7),(97.1,3.0)]
malaya = [(99.6,8),(100.6,8),(101.5,6.9),(102.3,6.2),(103.4,4.0),(104.3,1.4),(103.5,1.3),(101.3,2.8),(100.4,5.0),(100.3,6.4)]
java = [(105.2,-6.8),(106.0,-6.0),(106.0,-7.0)]
pen = proj(100.3, 5.4); coc = proj(96.85, -12.15)
body = f"""
    {sunburst("#24464D", "#2D5560", op=0.8)}
    <div class="abs" style="left:240px;top:300px"><div id="c-cal" style="width:600px;height:330px;background:#F3E6C8;border-radius:14px;box-shadow:0 16px 0 rgba(0,0,0,.3);overflow:hidden;position:relative">
      <div style="height:86px;background:{RED};display:flex;align-items:center;justify-content:center;font:900 46px 'Archivo Black';color:{CREAM};letter-spacing:4px">1914</div>
      <div id="c-d1" style="position:absolute;left:0;right:0;top:110px;text-align:center;font:900 150px 'Archivo Black';color:{INK}">28 OKT</div>
      <div id="c-d2" style="position:absolute;left:0;right:0;top:110px;text-align:center;font:900 150px 'Archivo Black';color:{INK}">9 NOV</div>
    </div></div>
    <div class="abs" style="left:612px;top:300px"><div id="c-plus" class="stamp gold" style="font-size:54px">+12 HARI</div></div>
    <div class="abs" style="left:170px;top:720px"><div id="c-map" style="width:740px;height:470px;background:#9FC2C2;border-radius:14px;border:6px solid #F3E6C8;box-shadow:0 16px 0 rgba(0,0,0,.3);position:relative;overflow:hidden">
      <svg width="740" height="470" viewBox="0 0 740 470" style="position:absolute;left:-6px;top:-6px">
        <path d="{poly(sumatra)}" fill="#D8C79F" stroke="#8C7B5E" stroke-width="3"/><path d="{poly(malaya)}" fill="#D8C79F" stroke="#8C7B5E" stroke-width="3"/>
        <path id="c-route" d="M{pen[0]:.0f},{pen[1]:.0f} C{pen[0]-250:.0f},{pen[1]+60:.0f} {coc[0]-80:.0f},{coc[1]-220:.0f} {coc[0]:.0f},{coc[1]:.0f}" pathLength="100" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="100 120" stroke-dashoffset="110"/>
        <circle cx="{pen[0]:.0f}" cy="{pen[1]:.0f}" r="11" fill="{RED}" stroke="{CREAM}" stroke-width="4"/>
        <text x="{pen[0]+20:.0f}" y="{pen[1]+8:.0f}" font-family="Poppins" font-weight="700" font-size="30" fill="{INK}">Pulau Pinang</text>
        <circle id="c-cocos" cx="{coc[0]:.0f}" cy="{coc[1]:.0f}" r="13" fill="{GOLD}" stroke="{INK}" stroke-width="4"/>
      </svg>
      <div style="position:absolute;left:{coc[0]+30:.0f}px;top:{coc[1]-70:.0f}px"><img id="c-syd" src="assets/img/sydney.svg" style="width:260px;height:78px;display:block" alt=""></div>
    </div></div>
    <div class="abs" style="left:360px;top:1230px"><div id="c-pin" class="tag">📍 KEPULAUAN COCOS</div></div>
    <div class="row" style="top:560px"><div id="c-dead" class="stamp" style="font-size:80px">DITEWASKAN</div></div>
{row("c-l1", 1180, "oleh kapal Australia")}
    <div class="abs" style="left:430px;top:1050px"><div id="c-syt" class="tag" style="font-size:34px">HMAS SYDNEY</div></div>
"""
script = """
    tl.fromTo(".rays", { rotation: 0, transformOrigin: "1200px 2000px" }, { rotation: -12, duration: 7.1, ease: "none" }, 0);
    tl.fromTo("#c-cal", { y: -80, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.5, ease: "back.out(1.6)" }, T(44.85));
    tl.set("#c-d2", { autoAlpha: 0 }, 0);
    tl.to("#c-d1", { y: -160, autoAlpha: 0, duration: 0.35, ease: "power2.in" }, T(45.7));
    tl.fromTo("#c-d2", { y: 160, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.4, ease: "back.out(1.8)", immediateRender: false }, T(46.0));
    stamp("#c-plus", 45.2, 8);
    stamp("#c-dead", 47.33, -7);
    tl.fromTo("#c-map", { y: 120, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.6, ease: "back.out(1.4)" }, T(48.0));
    tl.to("#c-route", { strokeDashoffset: 0, autoRound: false, duration: 2.4, ease: "power1.inOut" }, T(48.4));
    pop("#c-l1", 48.22);
    tl.fromTo("#c-syd", { x: 160, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.7, ease: "power2.out" }, T(49.3));
    pop("#c-syt", 49.3);
    out("#c-l1", 50.5, 0.15);
    pop("#c-pin", 50.67);
    tl.fromTo("#c-cocos", { scale: 1, transformOrigin: "50% 50%" }, { scale: 1.6, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }, T(50.7));
"""
write("cocos", scene("cocos", 44.8, 7.1, body, script))

# ---------------------------------------------------------------- 8. kubur 51.9 - 56.6
body = f"""
    <div class="bg" style="background:linear-gradient(180deg,#5E4E6E 0%,#B9788A 45%,#EBAA82 70%)"></div>
    <div class="abs" style="left:640px;top:1080px"><div id="k-sun" style="width:200px;height:200px;border-radius:50%;background:#F6C27A;opacity:.9"></div></div>
    {hills(1300, "#4A3E52", "#3A3044")}
    <div class="bg" style="top:1300px;background:#3E3A2E"></div>
    <div class="abs" style="left:330px;top:820px"><svg id="k-stone" width="420" height="520" viewBox="0 0 420 520">
      <path d="M210,0 V120 M175,30 H245 M160,70 H260 M182,100 L238,88" stroke="#CFC8B8" stroke-width="16" stroke-linecap="round" fill="none"/>
      <path d="M60,500 V230 Q60,130 210,130 Q360,130 360,230 V500 Z" fill="#9C978C"/>
      <path d="M90,500 V240 Q90,160 210,160 Q330,160 330,240 V500 Z" fill="#B3AEA2"/>
      <text x="210" y="300" text-anchor="middle" font-family="Archivo Black" font-size="64" fill="#5A554C">1914</text>
      <rect x="160" y="340" width="100" height="66" fill="#F4EEE0" stroke="#5A554C" stroke-width="4"/><path d="M160,340 L260,406 M260,340 L160,406" stroke="#2F5DA8" stroke-width="12"/>
      <rect x="20" y="490" width="380" height="30" rx="6" fill="#7C776C"/>
    </svg></div>
    <div class="abs" style="left:250px;top:1230px"><svg id="k-fl1" width="110" height="110" viewBox="0 0 110 110"><circle cx="35" cy="40" r="16" fill="#E9DCC0"/><circle cx="60" cy="30" r="16" fill="#F2B544"/><circle cx="80" cy="50" r="16" fill="#E9DCC0"/><path d="M50,60 L55,110 M70,60 L60,110" stroke="#5B7B55" stroke-width="6"/></svg></div>
    <div class="abs" style="left:740px;top:1230px"><svg id="k-fl2" width="110" height="110" viewBox="0 0 110 110"><circle cx="35" cy="40" r="16" fill="#F2B544"/><circle cx="60" cy="30" r="16" fill="#E9DCC0"/><circle cx="80" cy="50" r="16" fill="#C8372D"/><path d="M50,60 L55,110 M70,60 L60,110" stroke="#5B7B55" stroke-width="6"/></svg></div>
{row("k-l1", 330, "Sampai hari ini...")}
    <div class="row" style="top:420px"><div id="k-title" class="title">KUBUR KELASI<br><span style="color:{GOLD}">RUSIA</span></div></div>
{row("k-l2", 660, "📍 masih ada di Pulau Pinang", "label light")}
"""
script = """
    tl.fromTo("#k-sun", { y: 0 }, { y: 80, duration: 4.7, ease: "sine.in" }, 0);
    tl.fromTo("#k-stone", { y: 140, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.8, ease: "power3.out" }, T(52.0));
    tl.fromTo(["#k-fl1", "#k-fl2"], { scale: 0, transformOrigin: "50% 100%" }, { scale: 1, duration: 0.4, stagger: 0.15, ease: "back.out(2)" }, T(52.6));
    pop("#k-l1", 52.07);
    pop("#k-title", 53.44);
    pop("#k-l2", 54.74);
"""
write("kubur", scene("kubur", 51.9, 4.7, body, script))

# ---------------------------------------------------------------- 9. cta 56.6 - 60.4
body = f"""
    {sunburst("#B8412E", "#C9553F", op=0.8)}
    {waves(1500, ["#2F5960", "#244A50"], ident="c")}
    <div class="abs" style="left:0;top:1390px"><img id="x-ship" src="assets/img/emden.svg" style="width:420px;height:126px;display:block" alt=""></div>
{row("x-l1", 330, "Follow untuk lebih banyak")}
    <div class="row" style="top:440px"><div id="x-btn" style="position:relative;width:420px;height:104px;border-radius:60px;background:{INK};border:5px solid {CREAM};box-shadow:0 10px 0 rgba(0,0,0,.25)">
      <div id="x-f" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:900 46px 'Archivo Black';color:{CREAM}">+ FOLLOW</div>
      <div id="x-d" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:900 46px 'Archivo Black';color:{GOLD}">✓ DIIKUTI</div>
    </div></div>
    <div class="abs" style="left:160px;top:860px;width:760px"><img id="x-me" src="assets/img/creator.png" style="width:760px;height:auto;display:block;filter:drop-shadow(0 18px 0 rgba(30,26,24,.35))" alt=""></div>
    <div class="abs" style="left:0;top:0"><svg id="x-cur" width="70" height="86" viewBox="0 0 70 86"><path d="M8,4 L8,64 L24,50 L36,78 L48,72 L36,46 L58,46 Z" fill="{CREAM}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></svg></div>
    <div class="row" style="top:580px"><div id="x-title" class="title gold" style="font-size:92px">KISAH<br>SEJARAH</div></div>
{row("x-l2", 790, "yang ramai tak tahu", "label light")}
"""
script = """
    tl.fromTo(".rays", { rotation: 0, transformOrigin: "1200px 2000px" }, { rotation: 10, duration: 3.8, ease: "none" }, 0);
    tl.fromTo(".wavec.w0", { x: 0 }, { x: -120, duration: 3.8, ease: "none" }, 0);
    tl.fromTo("#x-ship", { x: -440 }, { x: 640, duration: 3.8, ease: "none" }, 0);
    tl.fromTo("#x-me", { y: 1100, rotation: -6 }, { y: 0, rotation: -2, duration: 0.7, ease: "back.out(1.3)" }, T(56.7));
    tl.fromTo("#x-me", { rotation: -2, y: 0 }, { rotation: 1, y: -10, duration: 1.4, ease: "sine.inOut", yoyo: true, repeat: 1, immediateRender: false }, T(57.4));
    pop("#x-l1", 56.78);
    pop("#x-btn", 56.85);
    tl.set("#x-d", { autoAlpha: 0 }, 0);
    tl.fromTo("#x-cur", { x: 860, y: 760, autoAlpha: 0 }, { x: 600, y: 520, autoAlpha: 1, duration: 0.5, ease: "power2.out" }, T(56.9));
    tl.to("#x-cur", { scale: 0.85, duration: 0.08, yoyo: true, repeat: 1 }, T(57.4));
    tl.to("#x-btn", { scale: 0.94, duration: 0.08, yoyo: true, repeat: 1 }, T(57.4));
    tl.to("#x-f", { autoAlpha: 0, duration: 0.1 }, T(57.45));
    tl.to("#x-d", { autoAlpha: 1, duration: 0.1 }, T(57.45));
    tl.to("#x-cur", { x: 900, y: 900, autoAlpha: 0, duration: 0.5, ease: "power2.in" }, T(57.8));
    pop("#x-title", 57.85);
    pop("#x-l2", 58.35);
"""
write("cta", scene("cta", 56.6, 3.8, body, script))

# ---------------------------------------------------------------- wipes overlay (torn kraft paper)
WIPES = [17.0, 22.7, 32.4, 38.3, 44.8, 51.9, 56.6]
def torn_edge(x0, seed, h=1920, step=40, amp=26):
    s = seed; pts = []
    for y in range(0, h + step, step):
        s = (s * 1103515245 + 12345) & 0x7fffffff
        j = (s % 1000) / 1000.0
        pts.append((x0 + (j - 0.5) * 2 * amp + 14 * math.sin(y / 170.0 + seed), y))
    return pts
sheets = []
for i, t in enumerate(WIPES):
    L = torn_edge(0, 11 + i); R = torn_edge(1400, 97 + i)
    d = "M" + " L".join(f"{x:.0f},{y}" for x, y in R) + " L" + " L".join(f"{x:.0f},{y}" for x, y in reversed(L)) + " Z"
    core = "M" + " L".join(f"{x+10:.0f},{y}" for x, y in R)
    tone = ["#C9A57A", "#B88E5E", "#D4B48A"][i % 3]
    sheets.append(f'<div class="abs" style="left:-160px;top:0"><svg id="w-s{i}" width="1420" height="1920" viewBox="-10 0 1420 1920" style="overflow:visible;display:block">'
                  f'<path d="{d}" fill="{tone}"/><path d="{core}" fill="none" stroke="#F3E7CC" stroke-width="12" stroke-linejoin="round"/>'
                  f'<path d="{"M" + " L".join(f"{x-8:.0f},{y}" for x, y in L)}" fill="none" stroke="#F3E7CC" stroke-width="10" stroke-linejoin="round"/></svg></div>')
wscript = "\n".join(
    f'    tl.fromTo("#w-s{i}", {{ x: {(-1600 if i % 2 == 0 else 1600)} }}, {{ x: {(1600 if i % 2 == 0 else -1600)}, duration: 1.0, ease: "power2.inOut" }}, {t - 0.5:.2f});'
    for i, t in enumerate(WIPES))
wipes = f"""<template>
  <style>#root{{position:absolute;inset:0;overflow:hidden;pointer-events:none}} .abs{{position:absolute}}</style>
  <div id="root" data-composition-id="wipes" data-width="1080" data-height="1920" data-layout-ignore>
    {''.join(sheets)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(f'    tl.set("#w-s{i}", {{ x: {(-1600 if i % 2 == 0 else 1600)} }}, 0);' for i in range(len(WIPES)))}
{wscript}
    window.__timelines["wipes"] = tl;
  </script>
</template>
"""
write("wipes", wipes)

# ---------------------------------------------------------------- paper texture overlay (static)
paper = f"""<template>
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
    tl.set({{}}, {{}}, 60.4);
    window.__timelines["paper"] = tl;
  </script>
</template>
"""
write("paper", paper)
print("ok")
