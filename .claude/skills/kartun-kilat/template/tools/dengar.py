"""python3 -I tools/dengar.py <fail mp3/wav> ["soalan tambahan"]   minta Gemini mendengar (Claude tidak boleh dengar). Pendapat kedua sahaja; pengguna tetap perlu dengar sendiri"""
import json,base64,urllib.request,sys,subprocess
A=base64.b64encode(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-b:a','96k','-f','mp3','-'],capture_output=True,check=True).stdout).decode()
P='Soundtrack of a cute 3D clay cartoon: bouncy comedy music, two characters babbling in nonsense "ek ok" syllables (one low, one high), cartoon sound effects. JSON only: {"babble_clear_over_music_1_10":n,"babble_cute_1_10":n,"music_too_loud":bool,"harsh_moments":[{"t":n,"why":""}],"mix_quality_1_10":n,"one_improvement":""}. '+(sys.argv[2] if len(sys.argv)>2 else '')
for m in ('gemini-3.5-flash','gemini-flash-latest','gemini-3.1-flash-lite'):
    try:
        b={"contents":[{"parts":[{"text":P},{"inline_data":{"mime_type":"audio/mp3","data":A}}]}],"generationConfig":{"responseMimeType":"application/json","temperature":0.1}}
        print(m,json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",json.dumps(b).encode(),{"Content-Type":"application/json","x-goog-api-key":"proxy"}),timeout=40))['candidates'][0]['content']['parts'][0]['text'][:2000]); break
    except Exception as e: print(m,str(e)[:80])
