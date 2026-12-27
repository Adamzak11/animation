"""Naskah + suara -> masa setiap perkataan, babak dan sari kata.
  python3 tools/suara.py --teks      cetak teks untuk ElevenLabs (salin tepat)
  python3 tools/suara.py             ada suara (assets/audio/suara-asal.mp3 + data/kata-asal.json): potong dan letak ikut babak. Tiada suara: masa dianggar
  python3 tools/suara.py --anggar    paksa anggaran, walaupun suara lama ada
Menulis scene/masa.js, data/masa.json dan (kalau ada suara) assets/audio/suara.wav"""
import json,math,os,re,subprocess,sys,wave
J=json.load(open('data/naskah.json')); BB=J['babak']; ID=[b['id'] for b in BB]; assert len(set(ID))==len(ID),'id babak berulang'; assert all(re.fullmatch(r'\w+',i) for i in ID),'id babak: huruf dan nombor sahaja'
L=[]   # semua ayat
for b in BB:
    for k,a in enumerate(b['ayat']):
        a={'teks':a} if isinstance(a,str) else dict(a); a['babak']=b['id']; a['sebut']=a.get('sebut') or a['teks'].replace('*',''); a['W']=a['teks'].split(); a['S']=a['sebut'].split(); a['pertama']=k==0; L.append(a)
        if len(a['W'])!=len(a['S']): sys.exit(f"{b['id']}: \"teks\" {len(a['W'])} patah, \"sebut\" {len(a['S'])} patah. Mesti sama:\n  {a['teks']}\n  {a['sebut']}")
if '--teks' in sys.argv:
    s='\n\n'.join(' '.join(a['sebut'] for a in L if a['babak']==i) for i in ID); print(s); print(f'\n[{len(s)} aksara, kira-kira {round(len(s)/2)} kredit setiap versi]',file=sys.stderr); sys.exit()
SBT=[w for a in L for w in a['S']]; ada=os.path.exists('data/kata-asal.json') and os.path.exists('assets/audio/suara-asal.mp3') and '--anggar' not in sys.argv
bersih=lambda w:re.sub(r'\W','',w).lower()
if ada:
    K=json.load(open('data/kata-asal.json')); beza=[(i,a,b[2]) for i,(a,b) in enumerate(zip(SBT,K)) if bersih(a)!=bersih(b[2])]
    if len(K)!=len(SBT) or beza: sys.exit(f'suara tidak sama dengan naskah: naskah {len(SBT)} patah, suara {len(K)} patah; beza pertama {beza[:3]}.\nBetulkan naskah, jana suara baharu, atau guna --anggar')
else:   # kadar diukur daripada Shahrul (eleven_v4): ralat purata 0.07 s setiap perkataan
    suku=lambda w:{'AI':2}.get(re.sub(r'\W','',w),max(1,len(re.findall('[aeiou]+',re.sub('(?<=[aeiou])(?=[ao])','-',w.lower()))))+(2 if re.search(r'\d',w) else 0)); K=[]; t=0
    for w in SBT: d=.132+.101*suku(w); K.append([t,t+d-(0 if w[-1] in ',.!?' else .06),w]); t+=d+(.33 if w[-1]==',' else .479 if w[-1] in '.!?' else 0)
# ---------- letak ikut babak ----------
i=0; t_akhir=0; O=[]; BAB=[]; R=lambda x:round(x,3)
for b in BB:
    M=[a for a in L if a['babak']==b['id']]; t0=0 if not BAB else math.ceil((t_akhir+BB[len(BAB)-1].get('ekor',.2 if len(BAB)==1 else .6))*2-1e-6)/2   # babak bermula atas ketukan 0.5 s
    if BAB: BAB[-1]['t1']=t0
    BAB.append({'id':b['id'],'t0':t0,'t1':0,'langkah':bool(b.get('langkah')),'gelap':bool(b.get('gelap'))})
    for a in M:
        n=len(a['W']); k=K[i:i+n]; j=a.get('jeda',.25)
        if a['pertama']: mula=t0+b.get('mula',.2 if len(BAB)>1 else .15)
        elif j=='asal': mula=t_akhir+k[0][0]-K[i-1][1]
        else: mula=t_akhir+j
        d=mula-k[0][0]; a['i'],a['n'],a['d']=i,n,d; O.append({'babak':b['id'],'kad':bool(a.get('kad')),'W':[{'w':w.replace('*',''),'k':w[0]=='*','a':R(p+d),'b':R(q+d)} for w,(p,q,_) in zip(a['W'],k)]}); t_akhir=k[-1][1]+d; i+=n
T=math.ceil((t_akhir+BB[-1].get('ekor',1.3))*2-1e-6)/2; BAB[-1]['t1']=T; D={'TAMAT':T,'BABAK':BAB,'AYAT':O}
open('scene/masa.js','w').write('// dijana oleh tools/suara.py, jangan sunting\nexport const DATA = '+json.dumps(D,ensure_ascii=False)+';\n'); json.dump(D|{'anggaran':not ada,'tajuk':J['tajuk']},open('data/masa.json','w'),ensure_ascii=False)
print(('MASA ANGGARAN (belum ada suara). ' if not ada else 'suara sebenar. ')+f'{T} saat, {len(SBT)} patah kata')
for b in BAB: print(f"  {b['id']:9} {b['t0']:5.1f}-{b['t1']:<5.1f}",' | '.join(' '.join(w['w'] for w in o['W'])+f" ({o['W'][0]['a']:.2f}-{o['W'][-1]['b']:.2f})" for o in O if o['babak']==b['id']))
for o in O:
    if not o['kad'] and sum(len(w['w'])+1 for w in o['W'])>66: print('  AMARAN sari kata lebih 3 baris, pecahkan ayat:',' '.join(w['w'] for w in o['W']))
if ada:
    import numpy as np; from scipy.signal import butter,sosfilt; SR=48000
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','assets/audio/suara-asal.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').astype('f8'); x=sosfilt(butter(2,75/(SR/2),'high',output='sos'),x); y=np.zeros(int(T*SR))
    def titik(j):   # tempat paling senyap antara dua ayat
        if j==0: return 0.0
        if j>=len(K): return len(x)/SR
        a,b=K[j-1][1]-.12,K[j][0]+.04; m=int(.012*SR); e=np.convolve(np.abs(x[int(a*SR):int(b*SR)]),np.ones(m)/m,'same'); return a+float(np.argmin(e))/SR
    G=[]   # ayat berturutan dengan jeda asal kekal satu potongan
    for a in L:
        if a.get('jeda')=='asal' and not a['pertama']: G[-1][1]=a['i']+a['n']
        else: G.append([a['i'],a['i']+a['n'],a['d']])
    for p,q,d in G:
        a,b=titik(p),titik(q); s=x[int(a*SR):int(b*SR)].copy(); f=min(int(.012*SR),len(s)//4); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); i=int((a+d)*SR); s=s[max(0,-i):]; i=max(i,0); y[i:i+len(s)]+=s[:len(y)-i]
    y=np.clip(y*10**(-1)/np.sqrt(np.mean(y[np.abs(y)>.02]**2)),-1,1); w=wave.open('assets/audio/suara.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype('<i2').tobytes()); w.close()
elif os.path.exists('assets/audio/suara.wav'): os.remove('assets/audio/suara.wav')
