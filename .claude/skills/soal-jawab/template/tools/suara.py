"""Naskah -> masa setiap perkataan, babak, trek suara dan gerak mulut (60 fps).
  python3 tools/suara.py          ada suara (assets/audio/suara-{mamat,sotong}.mp3 + data/kata-*.json): masa sebenar. Belum ada: masa dianggar, 0 kredit
  python3 tools/suara.py --teks   cetak teks untuk ElevenLabs, satu blok setiap watak
Menulis scene/masa.js, data/masa.json, scene/mulut.js dan (jika ada suara) assets/audio/suara.wav"""
import json,math,os,re,subprocess,sys,wave,numpy as np
from scipy.signal import butter,sosfilt
J=json.load(open('data/naskah.json')); FAIL={'M':'mamat','C':'sotong'}; SR=48000; R=lambda x:round(x,3); bersih=lambda w:re.sub(r'\W','',w).lower()
suku=lambda w:{'AI':2,'PDF':3,'OTP':3,'TAC':1}.get(re.sub(r'\W','',w),max(1,len(re.findall('[aeiou]+',re.sub('(?<=[aeiou])(?=[ao])','-',w.lower()))))); RASA={'sedih':'sad','risau':'worried','teruja':'excited','penat':'tired','geram':'annoyed','kejut':'surprised','tanya':'curious'}
sebut=lambda a:a.get('sebut') or a['teks'].replace('*','').replace('|',' ')
for b in J['babak']:
    for a in b['ayat']:
        n,m=len(a['teks'].replace('|',' ').split()),len(sebut(a).split())
        if n!=m: sys.exit(f"naskah.json, babak {b['id']}: \"sebut\" ada {m} perkataan, \"teks\" ada {n}. Mesti sama banyak: {a['teks']}")
        if a['s']=='C' and a.get('rasa','tanya') not in RASA: sys.exit(f"rasa \"{a['rasa']}\" tiada. Pilihan: {', '.join(RASA)}")
if '--teks' in sys.argv:
    for s,f in FAIL.items():
        L=[[a for a in b['ayat'] if a['s']==s] for b in J['babak']]; X='\n\n'.join(' '.join((f"[{RASA[a.get('rasa','tanya')]}] " if s=='C' and i==0 else '')+sebut(a) for i,a in enumerate(q)) for q in L if q)
        print(f"===== {f}: {J['suara'][s]['nama']} ({J['suara'][s]['voice_id']}), {len(X)} aksara\n{X}\n")
    sys.exit()
ada=[s for s,f in FAIL.items() if os.path.exists(f'data/kata-{f}.json') and os.path.exists(f'assets/audio/suara-{f}.mp3')]
if len(ada)==1: sys.exit(f"baru ada suara {FAIL[ada[0]]}; suara satu lagi belum ada")
K={s:[k for k in json.load(open(f'data/kata-{f}.json')) if k[2][0]!='['] for s,f in FAIL.items()} if ada else {}
if ada:   # semak naskah sepadan dengan rakaman sebelum apa-apa ditulis
    for s in FAIL:
        P=[w for b in J['babak'] for a in b['ayat'] if a['s']==s for w in sebut(a).split()]; Q=[k[2] for k in K[s]]; i=next((i for i in range(max(len(P),len(Q))) if i>=len(P) or i>=len(Q) or bersih(P[i])!=bersih(Q[i])),None)
        if i is not None: sys.exit(f"naskah dan rakaman {FAIL[s]} tidak sama pada perkataan ke-{i+1}: naskah \"{' '.join(P[i:i+4])}\", rakaman \"{' '.join(Q[i:i+4])}\"")
KADAR={'M':(.144,.108,.08),'C':(-.017,.163,.12)}   # anggaran: panjang perkataan = a + b x suku kata, selang c; dilaras kepada suara Shahrul dan Aisyah sebenar
ptr={'M':0,'C':0}; B=[]; A=[]; t=0; MEDAN=('label','cap','capLewat','oren','labelMula')
for b in J['babak']:
    t0=math.ceil(t*4-1e-6)/4 if B else 0
    if B: B[-1]['t1']=t0
    B.append({'id':b['id'],'t0':t0,'t1':0}|{k:b[k] for k in MEDAN if k in b}); t=t0+(.1 if len(B)>1 else .12); s0=None
    for a in b['ayat']:
        s=a['s']; P=a['teks'].split('|'); W=[(w,i) for i,p in enumerate(P) for w in p.split()]; S=sebut(a).split(); i=ptr[s]
        if ada: k=K[s][i:i+len(W)]
        else:
            k=[]; x=0
            for q in S: a0,b0,c0=KADAR[s]; d=max(.1,a0+b0*suku(q)); k.append((x,x+d,q)); x+=d+(.22 if q[-1] in '.!?' else c0)
        t+=a.get('jeda',0 if s0 is None else .14 if s0==s else .16); s0=s; d=t-k[0][0]; A.append({'babak':b['id'],'s':s,'rasa':a.get('rasa'),'i':i,'n':len(W),'d':d,'S':S,'W':[{'w':w.replace('*',''),'k':w[0]=='*','p':p,'n':suku(q),'a':R(x+d),'b':R(y+d)} for (w,p),q,(x,y,_) in zip(W,S,k)]}); t=k[-1][1]+d; ptr[s]+=len(W)
    t+=b.get('ekor',.22)
if not any(bersih(w['w'])=='follow' for a in A if a['babak']==B[-1]['id'] and a['s']=='M' for w in a['W']): sys.exit('babak terakhir mesti ada ayat Mamat dengan perkataan "Follow"')
T=math.ceil((t+1.3)*2)/2; B[-1]['t1']=T; D={'TAMAT':T,'tajuk':J['tajuk'],'BABAK':B,'AYAT':[{k:v for k,v in a.items() if k in('babak','s','rasa','W') and v is not None} for a in A]}
json.dump(D|{'anggaran':not ada},open('data/masa.json','w'),ensure_ascii=False); open('scene/masa.js','w').write('// dijana oleh tools/suara.py\nexport const DATA = '+json.dumps(D,ensure_ascii=False)+';\n')
Y=np.zeros(int(T*SR)); M={}; [os.makedirs(d,exist_ok=True) for d in ('kerja','assets/audio')]; PR=[]; PRN=[]
def tulis(f,y): w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close()
for s,f in FAIL.items():
    y=np.zeros(len(Y)); L=[a for a in A if a['s']==s]
    if ada:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'assets/audio/suara-{f}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').astype('f8'); x=sosfilt(butter(2,85/(SR/2),'high',output='sos'),x); Q=K[s]
        for a,b,g in J.get('kuatkan',{}).get(s,[]): i,j=int(a*SR),int(b*SR); m=int(.015*SR); e=np.ones(j-i); e[:m]=np.linspace(0,1,m); e[-m:]=np.linspace(1,0,m); x[i:j]*=1+(10**(g/20)-1)*e   # kuatkan bunyi yang terlalu perlahan [mula, habis, dB] dalam suara asal
        def titik(j):   # tempat paling senyap antara dua ayat
            if j==0: return 0.0
            if j>=len(Q): return len(x)/SR
            a,b=Q[j-1][1]-.1,Q[j][0]+.03; m=int(.012*SR); e=np.convolve(np.abs(x[int(a*SR):int(b*SR)]),np.ones(m)/m,'same'); return a+float(np.argmin(e))/SR
        for a in L: p,q=titik(a['i']),titik(a['i']+a['n']); z=x[int(p*SR):int(q*SR)].copy(); m=int(.012*SR); z[:m]*=np.linspace(0,1,m); z[-m:]*=np.linspace(1,0,m); i=int((p+a['d'])*SR); z=z[max(0,-i):]; i=max(0,i); y[i:i+len(z)]+=z[:len(y)-i]
        y*=.125/np.sqrt(np.mean(y[np.abs(y)>.02]**2)); Y+=y
    else:   # suara palsu hanya untuk menggerakkan mulut dalam storyboard
        for a in L:
            for w in a['W']: i,j=int(w['a']*SR),int(w['b']*SR); u=np.arange(j-i)/(j-i); y[i:j]=.3*np.sin(2*np.pi*200*u*(w['b']-w['a']))*np.abs(np.sin(np.pi*u*w['n']))**.5
    tulis(f'kerja/{f}.wav',y); json.dump([[w['a'],w['b'],q] for a in L for w,q in zip(a['W'],a['S'])],open(f'kerja/kata-{f}.json','w')); PR.append((s,f,subprocess.Popen([sys.executable,'tools/mulut.py',f'kerja/{f}.wav',f'kerja/kata-{f}.json',f'kerja/mulut-{f}.json','0',str(T)],env=os.environ|{'FPS':'60'},stdout=subprocess.PIPE,text=True)))
for s,f,p in PR:
    r=p.communicate()[0].strip(); p.returncode and sys.exit(f'mulut.py gagal untuk {f}'); PRN.append(f'{f} {r}'); M[s]=json.load(open(f'kerja/mulut-{f}.json'))['M']
if ada: tulis('assets/audio/suara.wav',Y*.8)
elif os.path.exists('assets/audio/suara.wav'): os.remove('assets/audio/suara.wav')
open('scene/mulut.js','w').write('// dijana oleh tools/suara.py: [bukaan, separuh lebar, gigi, kuat] setiap 1/60 s\nexport const MULUT = '+json.dumps(M,separators=(',',':'))+';\n')
# cetak selepas SEMUA fail ditulis, supaya paip yang terputus (| head) tidak meninggalkan fail separuh jalan
print(T,'saat','(masa sebenar)' if ada else '(ANGGARAN, belum ada suara)')
for b in B: print(f"  {b['id']:8} {b['t0']:5.2f}-{b['t1']:<5.2f}",' / '.join(a['s']+': '+' '.join(w['w'] for w in a['W'])+f" ({a['W'][0]['a']:.2f}-{a['W'][-1]['b']:.2f})" for a in A if a['babak']==b['id']))
print(*PRN,sep='\n')
