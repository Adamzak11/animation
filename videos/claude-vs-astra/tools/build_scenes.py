#!/usr/bin/env python3
"""Claude Opus 5.6 vs GPT-6.3 Astra — A1 style, 30 s. Run from the project folder: python3 tools/build_scenes.py
All times are global film seconds, taken from the voice-over word timings (take 2 / 1.10)."""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "..", "..", ".claude/skills/a1/scripts"))
sys.dont_write_bytecode = True
from a1kit import *

TOTAL = 30.0
k = Kit(ROOT); k.creator()
RAYS = 'tl.fromTo(".rays", {{ rotation: 0, transformOrigin: "1200px 2000px" }}, {{ rotation: {r}, duration: {d}, ease: "none" }}, 0);'
ASTRA, ASTRA_D = "#3F7C86", "#2C5A63"
CLAUDE, CLAUDE_D = "#D9774F", "#A9512F"


def robot(id_, who, mood="happy", w=330):
    """Cut-paper boxer robot (our own drawing, no company logos). 300x400 viewBox."""
    c, d = (ASTRA, ASTRA_D) if who == "astra" else (CLAUDE, CLAUDE_D)
    S = f'stroke="{INK}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"'
    star = "M0,-24 L6,-8 L23,-7 L10,4 L14,20 L0,11 L-14,20 L-10,4 L-23,-7 L-6,-8 Z"
    spark = "".join(f'<rect x="-4" y="-24" width="8" height="48" rx="4" transform="rotate({a})" fill="{CREAM}"/>' for a in (0, 45, 90, 135))
    emblem = f'<path d="{star}" fill="{GOLD}"/>' if who == "astra" else spark
    tip = f'<path d="{star}" fill="{GOLD}" {S} transform="scale(.9)"/>' if who == "astra" else f'<circle r="16" fill="{GOLD}" {S}/>'
    eyes = {
        "happy": f'<path d="M100,112 q14,-20 28,0 M172,112 q14,-20 28,0" fill="none" stroke="{CREAM}" stroke-width="9" stroke-linecap="round"/><path d="M122,134 q28,26 56,0" fill="none" stroke="{CREAM}" stroke-width="8" stroke-linecap="round"/>',
        "bold": f'<circle cx="114" cy="110" r="11" fill="{CREAM}"/><circle cx="186" cy="110" r="11" fill="{CREAM}"/><path d="M96,90 L128,98 M204,90 L172,98 M126,140 H174" fill="none" stroke="{CREAM}" stroke-width="8" stroke-linecap="round"/>',
        "shock": f'<circle cx="114" cy="108" r="15" fill="{CREAM}"/><circle cx="186" cy="108" r="15" fill="{CREAM}"/><circle cx="114" cy="110" r="5" fill="{INK}"/><circle cx="186" cy="110" r="5" fill="{INK}"/><ellipse cx="150" cy="142" rx="11" ry="9" fill="{CREAM}"/>',
    }[mood]
    glove = lambda x, y, f: f'<g transform="translate({x},{y}) scale({f},1)"><path d="M-30,6 C-36,-34 34,-38 34,2 C34,30 14,38 -6,36 C-24,34 -30,24 -30,6 Z" fill="{RED}" {S}/><path d="M-22,2 q12,-12 22,2" fill="none" {S}/></g>'
    return (f'<svg id="{id_}" width="{w}" height="{int(w*4/3)}" viewBox="0 0 300 400" style="overflow:visible;display:block">'
            f'<path d="M150,54 V26" {S}/><g transform="translate(150,16)">{tip}</g>'
            f'<path d="M112,300 V372 M188,300 V372" stroke="{INK}" stroke-width="34" stroke-linecap="round"/><path d="M112,300 V368 M188,300 V368" stroke="{d}" stroke-width="20" stroke-linecap="round"/>'
            f'<path d="M84,384 h52 M164,384 h52" stroke="{INK}" stroke-width="26" stroke-linecap="round"/>'
            f'<path d="M80,212 Q28,232 40,186 M220,212 Q272,232 260,186" fill="none" stroke="{INK}" stroke-width="32" stroke-linecap="round"/><path d="M80,212 Q28,232 40,186 M220,212 Q272,232 260,186" fill="none" stroke="{d}" stroke-width="17" stroke-linecap="round"/>'
            f'<rect x="78" y="182" width="144" height="126" rx="24" fill="{c}" {S}/><circle cx="150" cy="244" r="37" fill="{d}"/><g transform="translate(150,244)">{emblem}</g>'
            f'<rect x="60" y="54" width="180" height="124" rx="34" fill="{c}" {S}/><rect x="80" y="74" width="140" height="86" rx="20" fill="{INK}"/>{eyes}'
            f'{glove(36,160,1)}{glove(264,160,-1)}</svg>')


def calendar(id_, day_id, day, month="DISEMBER"):
    return f"""<div id="{id_}" style="width:560px;height:560px;position:relative;background:{CREAM};border-radius:22px;border:8px solid {INK};box-shadow:0 20px 0 rgba(0,0,0,.25);overflow:hidden">
      <div style="height:136px;background:{RED};border-bottom:8px solid {INK};display:flex;align-items:center;justify-content:center;font:900 66px 'Archivo Black';color:{CREAM}">{month}</div>
      <div style="height:320px;display:flex;align-items:center;justify-content:center"><div id="{day_id}" style="font:900 280px 'Archivo Black';line-height:1;color:{INK}">{day}</div></div>
      <div style="text-align:center;font:700 44px Poppins;color:{INK}">2026</div>
    </div>"""


SRC = 'style="font-size:30px;padding:9px 20px"'

# ---------------------------------------------------------------- 1. Astra launches 0 - 6.75
D = 6.75
body = f"""
    {sunburst(*BG["peach"], op=0.9)}
    {hills(1500, "#A7B3A1", "#869C8D")}
    <div class="bg" style="top:1495px;background:#5E7568"></div>
    <div class="row" style="top:450px">{calendar("a-cal", "a-day", "11")}</div>
    <div class="abs" style="left:110px;top:1040px">{robot("a-h1", "astra", "bold", 330)}</div>
    <div class="abs" style="left:640px;top:1040px">{robot("a-h2", "claude", "bold", 330)}</div>
    <div class="row" style="top:1100px"><div id="a-vs" class="stamp" style="font-size:84px">VS</div></div>
{row("a-l1", 330, "OpenAI lancarkan...")}
    <div class="row" style="top:415px"><div id="a-t" class="title ink">GPT ASTRA</div></div>
    <div class="row" style="top:530px"><div id="a-v" class="title redink big">6.3</div></div>
    <div class="row" style="top:740px">{robot("a-bot", "astra", "bold", 570)}</div>
    <div class="row" style="top:1120px"><div id="a-st" class="stamp" style="font-size:70px;text-align:center">PALING HEBAT<br>OPENAI</div></div>
"""
script = f"""
    {RAYS.format(r=10, d=D)}
    tl.fromTo("#a-cal", {{ scale: 0.94, rotation: -4 }}, {{ scale: 1, rotation: -2, duration: 1.2, ease: "back.out(2)" }}, 0);
    tl.fromTo("#a-h1", {{ x: 0, rotation: -3 }}, {{ x: 14, rotation: 3, duration: 0.38, ease: "sine.inOut", yoyo: true, repeat: 5 }}, 0);
    tl.fromTo("#a-h2", {{ x: 0, rotation: 3 }}, {{ x: -14, rotation: -3, duration: 0.38, ease: "sine.inOut", yoyo: true, repeat: 5 }}, 0);
    tl.fromTo("#a-vs", {{ scale: 1.15, rotation: -8 }}, {{ scale: 1, rotation: -8, duration: 0.3, ease: "power2.out" }}, 0);
    tl.to("#a-h1", {{ x: -700, duration: 0.3, ease: "power2.in" }}, T(2.32)); tl.to("#a-h2", {{ x: 700, duration: 0.3, ease: "power2.in" }}, T(2.32));
    tl.to("#a-vs", {{ scale: 0, autoAlpha: 0, duration: 0.2 }}, T(2.32));
    pop("#a-l1", 1.42);
    tl.fromTo("#a-cal", {{ y: 0, autoAlpha: 1 }}, {{ y: -260, autoAlpha: 0, duration: 0.3, ease: "power2.in", immediateRender: false }}, T(2.35));
    pop("#a-t", 2.62); pop("#a-v", 3.76);
    tl.fromTo("#a-bot", {{ y: 1300 }}, {{ y: 0, duration: 0.7, ease: "back.out(1.3)" }}, T(2.5));
    tl.fromTo("#a-bot", {{ y: 0, rotation: -1.5 }}, {{ y: -16, rotation: 1.5, duration: 0.55, ease: "sine.inOut", yoyo: true, repeat: 5, immediateRender: false }}, T(3.25));
    stamp("#a-st", 5.2, -6);
"""
k.write("astra", scene("astra", 0, D, body, script))

# ---------------------------------------------------------------- 2. Claude arrives 6.75 - 10.6
S0, D = 6.75, 3.85
body = f"""
    {sunburst(*BG["red"], op=0.8)}
    <div class="bg" style="top:1495px;background:#7A2F24"></div>
    <div class="row" style="top:520px">{calendar("c-cal", "c-day", "11")}</div>
{row("c-l1", 380, "10 HARI KEMUDIAN", "title", 'style="font-size:68px"')}
    <div class="row" style="top:330px"><div id="c-t" class="title" style="font-size:100px">CLAUDE<br>OPUS</div></div>
    <div class="row" style="top:545px"><div id="c-v" class="title gold big">5.6</div></div>
    <div class="row" style="top:740px">{robot("c-bot", "claude", "bold", 570)}</div>
    <div class="row" style="top:1140px"><div id="c-st" class="stamp gold">PENCABAR BARU</div></div>
"""
script = f"""
    {RAYS.format(r=-12, d=D)}
    pop("#c-l1", 6.8);
    tl.fromTo("#c-cal", {{ scale: 0.8, autoAlpha: 0 }}, {{ scale: 1, autoAlpha: 1, rotation: 2, duration: 0.35, ease: "back.out(1.8)" }}, 0);
    {{ const o = {{ v: 11 }}; tl.fromTo(o, {{ v: 11 }}, {{ v: 21, duration: 0.95, ease: "none", onUpdate: () => {{ document.querySelector("#c-day").textContent = Math.round(o.v); }} }}, T(7.05)); }}
    tl.fromTo("#c-day", {{ y: 0 }}, {{ y: -14, duration: 0.095, yoyo: true, repeat: 9, ease: "sine.inOut" }}, T(7.05));
    out(["#c-l1", "#c-cal"], 8.22, 0.2);
    pop("#c-t", 8.42); pop("#c-v", 9.05);
    tl.fromTo("#c-bot", {{ y: -1700, rotation: 8 }}, {{ y: 0, rotation: 0, duration: 0.55, ease: "bounce.out" }}, T(8.4));
    stamp("#c-st", 9.1, 5);
"""
k.write("claude", scene("claude", S0, D, body, script))

# ---------------------------------------------------------------- 3. Intelligence Index 10.6 - 15.95 (bars start at zero: 7 px per point)
S0, D = 10.6, 5.35
def podium(gid, left, who, val, mood, col, extra=""):
    h = val * 7
    return f"""    <div class="abs" style="left:{left}px;top:{1490-h-400}px"><div id="{gid}" style="width:350px;position:relative">
      <div style="margin-left:25px;width:300px;height:400px;position:relative">{robot(gid + "-r", who, mood, 300)}{extra}</div>
      <div style="width:350px;height:{h}px;background:{col};border:8px solid {INK};border-bottom:0;box-sizing:border-box;text-align:center;padding-top:14px">
        <div id="{gid}-n" style="font:900 120px 'Archivo Black';line-height:1;color:{CREAM}">{val}</div>
        <div style="font:900 36px 'Archivo Black';color:{CREAM};margin-top:6px">{"ASTRA 6.3" if who == "astra" else "OPUS 5.6"}</div></div></div></div>"""
crown = f'<svg id="i-crown" width="150" height="100" viewBox="0 0 150 100" style="position:absolute;left:75px;top:-78px;overflow:visible"><path d="M10,90 L4,22 L42,54 L75,6 L108,54 L146,22 L140,90 Z" fill="{GOLD}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/></svg>'
body = f"""
    {sunburst(*BG["teal"], op=0.9)}
{podium("i-a", 130, "astra", 61, "happy", "#24474D")}
{podium("i-c", 520, "claude", 65, "happy", CLAUDE_D, crown)}
    <div class="bg" style="top:1490px;background:{INK}"></div>
    <div class="row" style="top:296px"><div id="i-t" class="title" style="font-size:84px">INDEKS<br>KECERDASAN</div></div>
{row("i-src", 482, "Penilai bebas: Artificial Analysis v5.1", "label light", SRC)}
"""
script = f"""
    {RAYS.format(r=10, d=D)}
    pop("#i-t", 10.95); pop("#i-src", 11.6);
    tl.fromTo("#i-a", {{ y: 1000 }}, {{ y: 0, duration: 0.8, ease: "back.out(1.1)" }}, T(12.4)); count("#i-a-n", 12.45, 61, 0.95);
    tl.fromTo("#i-c", {{ y: 1000 }}, {{ y: 0, duration: 0.9, ease: "back.out(1.1)" }}, T(14.2)); count("#i-c-n", 14.3, 65, 0.95);
    tl.fromTo("#i-crown", {{ autoAlpha: 0, y: -160, rotation: -20 }}, {{ autoAlpha: 1, y: 0, rotation: 6, duration: 0.35, ease: "bounce.out" }}, T(15.1));
"""
k.write("indeks", scene("indeks", S0, D, body, script))

# ---------------------------------------------------------------- 4. Coding 15.95 - 18.15 (bars: 0-100% over 640 px)
S0, D = 15.95, 2.2
def hbar(gid, top, name, pct, col):
    return f"""      <div style="position:absolute;left:50px;top:{top}px;width:680px">
        <div style="display:flex;justify-content:space-between;font:900 42px 'Archivo Black';color:{CREAM}"><span>{name}</span><span id="{gid}-n">{pct}%</span></div>
        <div style="margin-top:12px;width:680px;height:64px;background:#463C37;border-radius:10px;overflow:hidden"><div id="{gid}" style="width:{pct*6.8:.0f}px;height:64px;background:{col};transform-origin:0 50%"></div></div></div>"""
code = "".join(f'<div style="height:16px;width:{w}px;margin:0 0 16px {m}px;border-radius:8px;background:{c}"></div>' for w, m, c in [(300, 0, GOLD), (420, 40, "#8FB8B5"), (260, 80, CLAUDE), (380, 80, "#8FB8B5"), (180, 40, GOLD)])
body = f"""
    {sunburst(*BG["purple"], op=0.9)}
{row("k-t", 330, "UJIAN KODING", "title", 'style="font-size:92px"')}
{row("k-src", 450, "Terminal-Bench 4.1 · Artificial Analysis", "label light", SRC)}
    <div class="abs" style="left:150px;top:560px"><div id="k-win" style="position:relative;width:780px;height:660px;background:{INK};border:8px solid {CREAM};border-radius:24px;box-shadow:0 20px 0 rgba(0,0,0,.28);box-sizing:border-box">
      <div style="position:absolute;left:30px;top:26px;display:flex;gap:14px"><i style="width:26px;height:26px;border-radius:50%;background:{RED}"></i><i style="width:26px;height:26px;border-radius:50%;background:{GOLD}"></i><i style="width:26px;height:26px;border-radius:50%;background:#8FB8B5"></i></div>
      <div id="k-code" style="position:absolute;left:50px;top:92px;width:640px">{code}</div>
{hbar("k-c", 290, "OPUS 5.6", 73.2, CLAUDE)}
{hbar("k-a", 450, "ASTRA 6.3", 66.2, ASTRA)}
    </div></div>
    <div class="row" style="top:1270px"><div id="k-bots" style="display:flex;gap:120px">{robot("k-r1", "claude", "happy", 300)}{robot("k-r2", "astra", "shock", 300)}</div></div>
"""
script = f"""
    {RAYS.format(r=8, d=D)}
    pop("#k-t", 15.98); pop("#k-src", 16.1);
    tl.fromTo("#k-win", {{ y: 60, autoAlpha: 0, rotation: 1.5 }}, {{ y: 0, autoAlpha: 1, rotation: -1, duration: 0.35, ease: "back.out(1.5)" }}, 0);
    tl.fromTo("#k-code > div", {{ scaleX: 0, transformOrigin: "0 50%" }}, {{ scaleX: 1, duration: 0.2, stagger: 0.08, ease: "power2.out" }}, T(16.1));
    tl.fromTo("#k-c", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.7, ease: "power2.out" }}, T(16.45));
    tl.fromTo("#k-a", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.7, ease: "power2.out" }}, T(16.45));
    tl.fromTo("#k-r1", {{ y: 0 }}, {{ y: -46, duration: 0.2, ease: "power2.out", yoyo: true, repeat: 3 }}, T(17.24));
"""
k.write("koding", scene("koding", S0, D, body, script))

# ---------------------------------------------------------------- 5. Cost 18.15 - 21.8
S0, D = 18.15, 3.65
def coins(pref, n, left, base):
    return "".join(f'<div class="abs" style="left:{left}px;top:{base-i*38}px"><svg id="{pref}{i}" width="230" height="84" viewBox="0 0 230 84" style="display:block;overflow:visible"><path d="M6,30 V52 C6,86 224,86 224,52 V30" fill="#C98B2B" stroke="{INK}" stroke-width="7"/><ellipse cx="115" cy="30" rx="109" ry="25" fill="{GOLD}" stroke="{INK}" stroke-width="7"/><ellipse cx="115" cy="30" rx="72" ry="14" fill="none" stroke="#C98B2B" stroke-width="6"/></svg></div>' for i in range(n))
body = f"""
    {sunburst(*BG["peach"], op=0.9)}
    <div class="bg" style="top:1155px;background:#8C6A4F"></div><div class="abs" style="top:1155px;left:0;width:1080px;height:16px;background:{INK}"></div>
    {coins("s-a", 9, 215, 1090)}
    {coins("s-c", 3, 625, 1090)}
{at("s-ta", 225, 1180, "ASTRA 6.3", "tag", 'style="font-size:34px"')}
{at("s-tc", 625, 1180, "OPUS 5.6", "tag", 'style="font-size:34px"')}
{row("s-l1", 330, "Untuk markah setara Astra")}
    <div class="row" style="top:420px"><div id="s-t" class="title redink" style="font-size:170px">1/3</div></div>
    <div class="row" style="top:595px"><div id="s-t2" class="title ink" style="font-size:92px">KOS SAJA</div></div>
{row("s-src", 715, "Anggaran Anthropic, mod High", "label light", SRC)}
"""
script = f"""
    {RAYS.format(r=10, d=D)}
    pop("#s-l1", 18.75);
    pop("#s-ta", 18.5); pop("#s-tc", 18.6);
    {"".join(f'tl.fromTo("#s-a{i}", {{ y: -900, autoAlpha: 0 }}, {{ y: 0, autoAlpha: 1, duration: 0.22, ease: "power2.in" }}, T({18.7 + i*0.12:.2f}));' for i in range(9))}
    {"".join(f'tl.fromTo("#s-c{i}", {{ y: -900, autoAlpha: 0 }}, {{ y: 0, autoAlpha: 1, duration: 0.22, ease: "power2.in" }}, T({19.95 + i*0.14:.2f}));' for i in range(3))}
    pop("#s-t2", 20.25); pop("#s-t", 20.7); pop("#s-src", 20.4);
"""
k.write("kos", scene("kos", S0, D, body, script))

# ---------------------------------------------------------------- 6. Twist: science 21.8 - 26.5 (liquid level 0-100% over 440 px)
S0, D = 21.8, 4.7
def tube(gid, left, pct, col):
    h = pct * 4.4
    return f"""    <div class="abs" style="left:{left}px;top:880px"><svg width="200" height="500" viewBox="0 0 200 500" style="display:block;overflow:visible">
      <defs><clipPath id="{gid}-cp"><path d="M20,20 H180 V420 Q180,470 130,470 H70 Q20,470 20,420 Z"/></clipPath></defs>
      <path d="M20,20 H180 V420 Q180,470 130,470 H70 Q20,470 20,420 Z" fill="#FBF3DE"/>
      <g clip-path="url(#{gid}-cp)"><g id="{gid}"><rect x="10" y="{470-h:.0f}" width="180" height="{h+20:.0f}" fill="{col}"/><circle cx="60" cy="{520-h:.0f}" r="10" fill="{CREAM}" opacity=".6"/><circle cx="130" cy="{580-h:.0f}" r="14" fill="{CREAM}" opacity=".5"/><circle cx="85" cy="{640-h:.0f}" r="8" fill="{CREAM}" opacity=".6"/></g></g>
      <path d="M20,20 V420 Q20,470 70,470 H130 Q180,470 180,420 V20 M4,20 H196" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>
      <path d="M180,140 h-34 M180,250 h-34 M180,360 h-34" stroke="{INK}" stroke-width="6"/></svg></div>"""
body = f"""
    {sunburst(*BG["yellow"], op=0.9)}
    <div class="bg" style="top:1365px;background:#A9782F"></div><div class="abs" style="top:1365px;left:0;width:1080px;height:16px;background:{INK}"></div>
    {tube("n-a", 330, 82.9, ASTRA)}
    {tube("n-c", 570, 77.6, CLAUDE)}
    <div class="abs" style="left:45px;top:1000px">{robot("n-ra", "astra", "happy", 280)}</div>
    <div class="abs" style="left:775px;top:1000px">{robot("n-rc", "claude", "shock", 280)}</div>
{row("n-l0", 560, "Tapi yang ramai<br>tak tahu...", "title ink", 'style="font-size:88px;line-height:1.1"')}
{row("n-t", 330, "UJIAN SAINS", "title ink", 'style="font-size:86px"')}
{row("n-src", 450, "Terminal-Bench-Science · Artificial Analysis", "label", SRC)}
{row("n-an", 514, "Jadual Anthropic: Claude 79.3%, Astra 78.9%", "label light", 'style="font-size:28px;padding:8px 18px"')}
    <div class="abs" style="left:330px;top:790px;width:200px;display:flex;justify-content:center"><div id="n-na" class="tag" style="font-size:44px">82.9%</div></div>
    <div class="abs" style="left:570px;top:790px;width:200px;display:flex;justify-content:center"><div id="n-nc" class="tag" style="font-size:44px">77.6%</div></div>
    <div class="row" style="top:614px"><div id="n-st" class="stamp" style="font-size:84px">ASTRA MENANG</div></div>
"""
script = f"""
    {RAYS.format(r=10, d=D)}
    pop("#n-l0", 21.9); out("#n-l0", 23.55, 0.15);
    tl.fromTo(["#n-ra", "#n-rc"], {{ y: 0 }}, {{ y: -14, duration: 0.45, ease: "sine.inOut", yoyo: true, repeat: 3 }}, T(21.95));
    pop("#n-t", 23.65); pop("#n-src", 23.75); pop("#n-an", 23.9);
    tl.fromTo("#n-a", {{ y: 480 }}, {{ y: 0, duration: 1.3, ease: "power2.out" }}, T(23.9));
    tl.fromTo("#n-c", {{ y: 480 }}, {{ y: 0, duration: 1.3, ease: "power2.out" }}, T(23.9));
    pop("#n-na", 24.75); pop("#n-nc", 24.9);
    stamp("#n-st", 25.0, -5);
    tl.fromTo("#n-ra", {{ y: 0 }}, {{ y: -70, duration: 0.2, ease: "power2.out", yoyo: true, repeat: 5, immediateRender: false }}, T(25.25));
"""
k.write("sains", scene("sains", S0, D, body, script))

# ---------------------------------------------------------------- 7. CTA 26.5 - 30
k.write("cta", cta(26.5, 3.5, title="KISAH<br>AI", sub="yang ramai tak tahu", click=27.25, title_t=27.6, sub_t=27.8))

CUTS = [6.75, 10.6, 15.95, 18.15, 21.8, 26.5]
k.write("wipes", wipes(CUTS)); k.write("paper", paper(TOTAL))
A = "assets/audio/"
audio = [dict(id="vo", src=A + "voiceover.mp3", start=0, dur=29.82, track=3, vol=1)]
audio += [dict(id=f"rip{i}", src=A + f"sfx_paper_{'ab'[i % 2]}.mp3", start=round(t - 0.38, 2), dur=0.84, track=6, vol=0.5) for i, t in enumerate(CUTS)]
audio += [dict(id=f"stamp{i}", src=A + "sfx_stamp.mp3", start=t, dur=0.52, track=5, vol=0.7) for i, t in enumerate([5.45, 9.35, 25.25])]
audio += [dict(id="click", src=A + "sfx_click.mp3", start=27.22, dur=0.35, track=5, vol=0.8, media_start=0.17)]
audio += [dict(id=i, src=A + f, start=t, dur=d, track=tr, vol=v) for i, f, t, d, tr, v in [
    ("bgm", "music.mp3", 0, 30.0, 4, 0.55),
    ("gong", "sfx_gong.mp3", 0, 1.9, 7, 0.55),           # hook: round one
    ("land-a", "sfx_land.mp3", 2.8, 1.2, 7, 0.45),       # Astra steps up
    ("flip", "sfx_flip.mp3", 7.05, 1.05, 7, 0.6),        # calendar 11 -> 21
    ("land-c", "sfx_land.mp3", 8.6, 1.2, 7, 0.75),       # Claude drops in
    ("cheer", "sfx_cheer.mp3", 15.6, 1.6, 8, 0.28),      # after "lima", kept under the voice
    ("type", "sfx_type.mp3", 16.1, 1.7, 7, 0.5),
    ("coins-a", "sfx_coins.mp3", 18.88, 1.2, 7, 0.6),    # Astra's stack
    ("coins-c", "sfx_coins.mp3", 20.12, 0.45, 7, 0.6),   # Claude's three coins
    ("kaching", "sfx_kaching.mp3", 20.47, 1.4, 8, 0.6),  # 1/3
    ("pour", "sfx_pour.mp3", 23.85, 1.4, 7, 0.55),       # tubes fill
]]
k.index("Claude Opus 5.6 vs GPT-6.3 Astra", TOTAL,
        [("astra", 0, 6.75), ("claude", 6.75, 3.85), ("indeks", 10.6, 5.35), ("koding", 15.95, 2.2), ("kos", 18.15, 3.65), ("sains", 21.8, 4.7), ("cta", 26.5, 3.5)], audio)
print("built")
