"""Ambil hasil ElevenLabs daripada rekod sesi ini, supaya masa setiap perkataan tak perlu disalin tangan. Jalankan sebaik status "completed" (pautan luput dalam kira-kira sehari).
  python3 -I tools/ambil.py <generation_id> mamat        -> assets/audio/suara-mamat.mp3 dan data/kata-mamat.json (begitu juga: sotong)
  python3 -I tools/ambil.py <generation_id> muzik-baru   -> assets/audio/muzik-baru.mp3"""
import glob,json,os,re,subprocess,sys
g,n=sys.argv[1:3]; assert re.fullmatch(r'[\w-]+',g) and re.fullmatch(r'[\w-]+',n); url=None; W=None
for f in sorted(glob.glob(os.path.expanduser('~/.claude/projects/*/*.jsonl')),key=os.path.getmtime,reverse=True)[:12]:
    for l in open(f,errors='ignore'):
        if g not in l: continue
        s=l.replace('\\\\','\\').replace('\\"','"'); m=re.findall(r'"content_url":"(https://[^"]*'+re.escape(g)+r'[^"]*)"',s); w=re.findall(r'\{"text":"([^"]+)","type":"word","start":([\d.]+),"end":([\d.]+)\}',s)
        if m: url=m[0].replace('\\u0026','&')
        if m and w:   # rekod boleh mengulang senarai yang sama: ambil satu salinan sahaja
            k=next((i for i in range(1,len(w)) if w[i]==w[0]),len(w)); W=w[:k]
    if url: break
if not url: sys.exit(f'{g} tidak dijumpai dalam rekod sesi. Panggil creative_get_flow_run_status dahulu, sehingga "completed".')
if n in ('mamat','sotong'):
    if not W: sys.exit('masa perkataan tiada dalam rekod')
    json.dump([[float(a),float(b),w] for w,a,b in W],open(f'data/kata-{n}.json','w'),ensure_ascii=False); print(len(W),'patah kata:',W[0][0],'...',W[-1][0],W[-1][2])
o='assets/audio/'+(f'suara-{n}' if n in ('mamat','sotong') else n)+'.mp3'; r=subprocess.run(['curl','-sSfL','-m','60','-o',o+'.muat',url],capture_output=True,text=True)
if r.returncode: sys.exit(f'muat turun gagal ({r.stderr.strip()}). Pautan mungkin sudah luput: panggil creative_get_flow_run_status sekali lagi (tidak dicaj), kemudian ulang arahan ini.')
os.replace(o+'.muat',o); print(o,os.path.getsize(o)//1024,'KB')
