"""python3 -I tools/dengar.py <audio>   pendapat kedua Gemini tentang adunan (Claude tidak boleh dengar)"""
import json,base64,urllib.request,sys,subprocess
A=base64.b64encode(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-b:a','96k','-f','mp3','-'],capture_output=True,check=True).stdout).decode()
P='Final soundtrack of a short Malay TikTok 3D cartoon: a young man (Mamat) answers questions from a cute mascot with a female cartoon voice (Claude). Electronic music bed, pops, whooshes, game jump/coin sounds near 23-26 s, a power-down sound near 33 s. Listen carefully. JSON only: {"transcript":"exact words heard","mispronounced_or_unclear":[{"t":n,"word":"","why":""}],"voice_clear_over_music_1_10":n,"voice_energy_1_10":n,"music_level":"too_loud|good|too_quiet","sfx_level":"too_loud|good|too_quiet","harsh_or_odd_moments":[{"t":n,"why":""}],"speakers_easy_to_tell_apart_1_10":n,"mascot_emotion":"","voice_cut_or_glitch":[{"t":n,"why":""}],"ending":"natural|abrupt","mix_quality_1_10":n,"one_improvement":""}'
for m in ('gemini-3.5-flash','gemini-flash-latest','gemini-3.1-flash-lite'):
    try:
        b={"contents":[{"parts":[{"text":P},{"inline_data":{"mime_type":"audio/mp3","data":A}}]}],"generationConfig":{"responseMimeType":"application/json","temperature":0.1}}
        print(m,json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",json.dumps(b).encode(),{"Content-Type":"application/json","x-goog-api-key":"proxy"}),timeout=40))['candidates'][0]['content']['parts'][0]['text'][:3000]); break
    except Exception as e: print(m,str(e)[:80])
