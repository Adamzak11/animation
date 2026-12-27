#!/usr/bin/env python3
"""Let Gemini listen (Claude cannot hear audio). Two modes:
  pick:  python3 -I judge_audio.py pick "<what it should sound like>" a.mp3 b.mp3 c.mp3 d.mp3
         -> scores each candidate, its peak time (to line the hit up with the picture) and the best file
  mix:   python3 -I judge_audio.py mix final.mp4 "0-13s harbour waves; 28.7-32.5s ship sinking; ..."
         -> says whether each listed sound is audible, fits, masks the voice; music level; voice intelligible
Uses the session's proxy-injected Gemini key (header value is a dummy). Retries on 429/503."""
import base64, json, subprocess, sys, tempfile, time, urllib.request, os

def ask(parts):
    body = {"contents": [{"parts": parts}], "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2}}
    for model in ["gemini-2.5-flash", "gemini-3.5-flash"]:
        for attempt in range(3):
            try:
                req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                             data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": "dummy-proxy-injected"})
                r = json.load(urllib.request.urlopen(req, timeout=300))
                return r["candidates"][0]["content"]["parts"][0]["text"]
            except Exception as e:
                print(model, attempt, e, file=sys.stderr); time.sleep(6 * (attempt + 1))
    sys.exit("Gemini did not answer")

def audio_part(path):
    if not path.endswith(".mp3"):
        tmp = tempfile.mktemp(suffix=".mp3")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-vn", "-ac", "1", "-b:a", "96k", tmp], check=True); path = tmp
    return {"inline_data": {"mime_type": "audio/mp3", "data": base64.b64encode(open(path, "rb").read()).decode()}}

mode = sys.argv[1]
if mode == "pick":
    desc, files = sys.argv[2], sys.argv[3:]
    parts = [{"text": f"You will hear {len(files)} sound effect candidates. Target: {desc}. Rate each 1-10 for match and clean realistic sound, note problems (voices, music, artifacts, wrong sound), and give the time in seconds of its main hit/peak. JSON only: {{\"ratings\":[{{\"file\":\"...\",\"score\":n,\"peak_s\":x,\"notes\":\"...\"}}],\"best\":\"file\"}}"}]
    for f in files: parts += [{"text": f"Candidate: {os.path.basename(f)}"}, audio_part(f)]
    print(ask(parts))
elif mode == "mix":
    media, moments = sys.argv[2], sys.argv[3]
    parts = [{"text": f"This is the soundtrack of a Malay-language history short (narration + music + sound effects). For each listed moment say whether the sound is clearly audible and fitting and whether it masks the narration: {moments}. Also rate music level vs narration (too loud/too quiet/good) and whether the narration is always intelligible. JSON only: {{\"moments\":[{{\"t\":\"..\",\"audible\":bool,\"fits\":bool,\"masks_voice\":bool,\"note\":\"..\"}}],\"music_level\":\"..\",\"voice_intelligible\":bool,\"other_issues\":\"..\"}}"}, audio_part(media)]
    print(ask(parts))
else:
    sys.exit(__doc__)
