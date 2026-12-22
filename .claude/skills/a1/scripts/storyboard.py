#!/usr/bin/env python3
"""Build the A1 storyboard from a frames JSON + stills already snapshotted into <project>/boards/stills/.

usage: python3 storyboard.py <project> <frames.json> [--title "..."] [--voice "..."]
frames.json: [{"title":"Tarikh cangkuk","time":"0.0–3.3","vo":"...","screen":"...","sound":"...","still":"frame-00-at-0.8s.png"}, ...]
Writes boards/storyboard.html, boards/storyboard.jpg (one sheet to send the user) and STORYBOARD.md.
Stills: `hyperframes snapshot --at a,b,c --no-end -o boards/stills` (PNG names frame-NN-at-Xs.png)."""
import argparse, glob, html, json, os, subprocess
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("project"); ap.add_argument("frames")
ap.add_argument("--title", default="Storyboard"); ap.add_argument("--voice", default="ElevenLabs Zulfikar – Expressive Narrator")
ap.add_argument("--duration", default="60 s"); ap.add_argument("--message", default=""); ap.add_argument("--arc", default="")
a = ap.parse_args()
P = a.project; F = json.load(open(a.frames)); e = html.escape
st = f"{P}/boards/stills"
# shrink PNG stills to JPG so the repo stays small
for f in glob.glob(f"{st}/*.png"):
    Image.open(f).convert("RGB").resize((540, 960), Image.LANCZOS).save(f[:-4] + ".jpg", quality=88); os.remove(f)
for f in glob.glob(f"{st}/contact-sheet*"): os.remove(f)
for fr in F: fr["still"] = fr["still"].replace(".png", ".jpg")
cols = 7 if len(F) > 8 else len(F)
cards = "".join(
    f'<div class="frame"><img src="stills/{fr["still"]}"><div class="meta"><div class="title">{i+1:02d}: {e(fr["title"])}</div>'
    f'<div class="time">{e(fr["time"])} s</div><div class="words">“{e(fr["vo"])}”</div>'
    f'<div class="act"><b>Skrin:</b> {e(fr["screen"])}</div><div class="act"><b>Bunyi:</b> {e(fr["sound"])}</div></div></div>'
    for i, fr in enumerate(F))
page = f'''<!doctype html><html lang="ms"><head><meta charset="utf-8"><title>{e(a.title)}</title><style>
body{{margin:0;background:#1f1b19;color:#f4eee0;font-family:Poppins,system-ui,sans-serif;padding:48px}}
h1{{font-size:44px;margin:0 0 6px}} .sub{{opacity:.75;font-size:20px;margin-bottom:32px}}
.grid{{display:grid;grid-template-columns:repeat({cols},1fr);gap:22px}}
.frame{{background:#2c2622;border-radius:12px;overflow:hidden}} .frame img{{width:100%;display:block;aspect-ratio:9/16}}
.meta{{padding:12px 14px 16px}} .title{{font-weight:800;font-size:19px;color:#f2b544}}
.time{{font-size:15px;opacity:.7;margin:2px 0 8px}} .words{{font-size:15px;line-height:1.35;font-style:italic;margin-bottom:8px}}
.act{{font-size:13.5px;line-height:1.35;opacity:.85;margin-top:4px}}
</style></head><body><h1>{e(a.title)}</h1>
<div class="sub">9:16 · {e(a.duration)} · Suara: {e(a.voice)} · Gaya A1: kolaj kertas retro · {len(F)} panel</div>
<div class="grid">{cards}</div></body></html>'''
open(f"{P}/boards/storyboard.html", "w").write(page)
md = ["---", "format: 9:16 (1080×1920)", f"duration: {a.duration}", f"message: {a.message}", f"arc: {a.arc}", "---", "", f"# {a.title}", ""]
for i, fr in enumerate(F):
    md += [f"## Frame {i+1} — {fr['title']}", f"- scene: {fr['screen']}", f"- duration: {fr['time']} s", f"- voiceover: “{fr['vo']}”",
           f"- reads: boards/stills/{fr['still']}", f"- sound: {fr['sound']}", "- status: draf, menunggu kelulusan", ""]
open(f"{P}/STORYBOARD.md", "w").write("\n".join(md))
js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2400,height:1200}});"
      f"await p.goto('file://{os.path.abspath(P)}/boards/storyboard.html');await p.waitForTimeout(500);"
      f"await p.screenshot({{path:'{os.path.abspath(P)}/boards/storyboard.png',fullPage:true}});await b.close()}})()")
subprocess.run(["node", "-e", js], check=True)
Image.open(f"{P}/boards/storyboard.png").convert("RGB").save(f"{P}/boards/storyboard.jpg", quality=90)
os.remove(f"{P}/boards/storyboard.png")
print(f"{P}/boards/storyboard.jpg")
