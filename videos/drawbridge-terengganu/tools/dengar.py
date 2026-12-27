# Minta Gemini menilai bunyi (saya sendiri tidak boleh mendengar): python3 tools/dengar.py <fail audio atau video> ["soalan tambahan"]
import base64, json, subprocess, sys, urllib.request
T = json.load(open('scene/tapak.json'))['masa']; d = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-vn', '-ac', '2', '-b:a', '128k', '-f', 'mp3', '-'], capture_output=True, check=True).stdout
q = "Soundtrack or music of a drone film. Report only what you actually hear, with times in seconds. JSON: {events:[{t,sound}], strong_hits_at:[t], sections:[{from,to,desc}], rain:{from,to,level_vs_music:'too quiet|good|too loud'}, voices_or_choir:bool, distortion_or_clicks:[{t,problem}], music_buried_at:[t], power_1_10:n, ending:'natural|cut off', advice:''}" + ' ' + ' '.join(sys.argv[2:])
b = json.dumps({'contents': [{'parts': [{'text': q}, {'inline_data': {'mime_type': 'audio/mp3', 'data': base64.b64encode(d).decode()}}]}], 'generationConfig': {'responseMimeType': 'application/json', 'temperature': 0}}).encode()
print('masa sebenar dalam tapak.json:', T)
for m in ('gemini-3.5-flash', 'gemini-2.5-flash', 'gemini-2.5-flash'):   # kunci API disuntik oleh proksi sesi; 503 = sibuk, cuba model seterusnya
    try: print(m, json.load(urllib.request.urlopen(urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent', b, {'Content-Type': 'application/json', 'x-goog-api-key': 'dummy'}), timeout=60))['candidates'][0]['content']['parts'][0]['text']); break
    except Exception as e: print(m, e)
