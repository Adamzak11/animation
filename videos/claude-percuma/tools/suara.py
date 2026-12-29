"""Naskah + dua suara sebenar -> masa perkataan, babak, trek suara dan gerak mulut (60 fps).
  python3 tools/suara.py      baca assets/audio/suara-{mamat,sotong}.mp3 + data/kata-*.json (masa perkataan ElevenLabs)
Menulis scene/masa.js, data/masa.json, scene/mulut.js, assets/audio/suara.wav. tools/masa.py = anggaran sebelum ada suara"""
import json,math,os,re,subprocess,sys,wave,numpy as np
from scipy.signal import butter,sosfilt
J=json.load(open('data/naskah.json')); FAIL={'M':'mamat','C':'sotong'}; SR=48000; R=lambda x:round(x,3); suku=lambda w:{'AI':2,'PDF':3}.get(re.sub(r'\W','',w),max(1,len(re.findall('[aeiou]+',re.sub('(?<=[aeiou])(?=[ao])','-',w.lower()))))); bersih=lambda w:re.sub(r'\W','',w).lower()
K={s:[k for k in json.load(open(f'data/kata-{f}.json')) if k[2][0]!='['] for s,f in FAIL.items()}; ptr={'M':0,'C':0}; B=[]; A=[]; t=0
for b in J['babak']:
    t0=math.ceil(t*4-1e-6)/4 if B else 0
    if B: B[-1]['t1']=t0
    B.append({'id':b['id'],'t0':t0,'t1':0}); t=t0+(.1 if len(B)>1 else .12); s0=None
    for a in b['ayat']:
        s=a['s']; P=a['teks'].split('|'); W=[(w,i) for i,p in enumerate(P) for w in p.split()]; S=(a.get('sebut') or a['teks'].replace('*','').replace('|',' ')).split(); i=ptr[s]; k=K[s][i:i+len(W)]
        for x,y in zip(S,k): assert bersih(x)==bersih(y[2]),(x,y)
        t+=a.get('jeda',0 if s0 is None else .14 if s0==s else .16); s0=s; d=t-k[0][0]; A.append({'babak':b['id'],'s':s,'i':i,'n':len(W),'d':d,'W':[{'w':w.replace('*',''),'k':w[0]=='*','p':p,'n':suku(q),'a':R(x+d),'b':R(y+d)} for (w,p),q,(x,y,_) in zip(W,S,k)]}); t=k[-1][1]+d; ptr[s]+=len(W)
    t+=b.get('ekor',.22)
assert all(ptr[s]==len(K[s]) for s in K); T=math.ceil((t+1.3)*2)/2; B[-1]['t1']=T; D={'TAMAT':T,'BABAK':B,'AYAT':[{k:v for k,v in a.items() if k in('babak','s','W')} for a in A]}
json.dump(D|{'anggaran':False,'tajuk':J['tajuk']},open('data/masa.json','w'),ensure_ascii=False); open('scene/masa.js','w').write('// dijana oleh tools/suara.py\nexport const DATA = '+json.dumps(D,ensure_ascii=False)+';\n'); print(T,'saat')
for b in B: print(f"  {b['id']:8} {b['t0']:5.2f}-{b['t1']:<5.2f}",' / '.join(a['s']+': '+' '.join(w['w'] for w in a['W'])+f" ({a['W'][0]['a']:.2f}-{a['W'][-1]['b']:.2f})" for a in A if a['babak']==b['id']))
Y=np.zeros(int(T*SR)); M={}; os.makedirs('kerja',exist_ok=True)
for s,f in FAIL.items():
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'assets/audio/suara-{f}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').astype('f8'); x=sosfilt(butter(2,85/(SR/2),'high',output='sos'),x); Q=K[s]; y=np.zeros(len(Y))
    for a,b,g in J.get('kuatkan',{}).get(s,[]): i,j=int(a*SR),int(b*SR); m=int(.015*SR); e=np.ones(j-i); e[:m]=np.linspace(0,1,m); e[-m:]=np.linspace(1,0,m); x[i:j]*=1+(10**(g/20)-1)*e   # kuatkan bunyi yang terlalu perlahan [mula, habis, dB] dalam suara asal
    def titik(j):   # tempat paling senyap antara dua ayat
        if j==0: return 0.0
        if j>=len(Q): return len(x)/SR
        a,b=Q[j-1][1]-.1,Q[j][0]+.03; m=int(.012*SR); e=np.convolve(np.abs(x[int(a*SR):int(b*SR)]),np.ones(m)/m,'same'); return a+float(np.argmin(e))/SR
    for a in [a for a in A if a['s']==s]:
        p,q=titik(a['i']),titik(a['i']+a['n']); z=x[int(p*SR):int(q*SR)].copy(); m=int(.012*SR); z[:m]*=np.linspace(0,1,m); z[-m:]*=np.linspace(1,0,m); i=int((p+a['d'])*SR); z=z[max(0,-i):]; i=max(0,i); y[i:i+len(z)]+=z[:len(y)-i]
    y*=.125/np.sqrt(np.mean(y[np.abs(y)>.02]**2)); Y+=y; tulis=lambda f,y:(w:=wave.open(f,'wb'),w.setnchannels(1),w.setsampwidth(2),w.setframerate(SR),w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()),w.close()); tulis(f'kerja/{f}.wav',y)
    json.dump([[w['a'],w['b'],w['w'].replace('5','lima')] for a in A if a['s']==s for w in a['W']],open(f'kerja/kata-{f}.json','w')); print(f,subprocess.run([sys.executable,'tools/mulut.py',f'kerja/{f}.wav',f'kerja/kata-{f}.json',f'kerja/mulut-{f}.json','0',str(T)],env=os.environ|{'FPS':'60'},capture_output=True,text=True,check=True).stdout.strip()); M[s]=json.load(open(f'kerja/mulut-{f}.json'))['M']
tulis('assets/audio/suara.wav',Y*.8); open('scene/mulut.js','w').write('// dijana oleh tools/suara.py: [bukaan, separuh lebar, gigi, kuat] setiap 1/60 s\nexport const MULUT = '+json.dumps(M,separators=(',',':'))+';\n')
