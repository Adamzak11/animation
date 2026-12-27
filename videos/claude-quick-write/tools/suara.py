"""python3 tools/suara.py   potong rakaman ikut ayat, letak ikut masa babak -> assets/audio/suara.wav, scene/kata.js (masa setiap perkataan)"""
import json,subprocess,wave,numpy as np
from scipy.signal import butter,sosfilt
SR=48000; K=json.load(open('data/kata-asal.json')); A=json.load(open('data/ayat.json')); T=A['TAMAT']
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','assets/audio/suara-shahrul.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').astype('f8')
x=sosfilt(butter(2,75/(SR/2),'high',output='sos'),x); y=np.zeros(int(T*SR)); O=[]; i=0; n=len(A['AYAT'])
W=[len(a[1].split()) for a in A['AYAT']]; assert sum(W)==len(K),(sum(W),len(K))
B=[0]+list(np.cumsum(W)); env=lambda a,b:np.abs(x[int(a*SR):int(b*SR)])
def titik(j):   # tempat paling senyap antara dua ayat
    if j==0: return 0.0
    if j>=len(K): return len(x)/SR
    a,b=K[j-1][1]-.12,K[j][0]+.04; m=int(.012*SR); e=np.convolve(env(a,b),np.ones(m)/m,'same'); return a+float(np.argmin(e))/SR
P=[titik(j) for j in B]
for k,(t0,s) in enumerate(A['AYAT']):
    a,b=P[k],P[k+1]; d=t0-K[B[k]][0]; s0=x[int(a*SR):int(b*SR)].copy(); f=min(int(.012*SR),len(s0)//4); s0[:f]*=np.linspace(0,1,f); s0[-f:]*=np.linspace(1,0,f); i=int((a+d)*SR); q=max(0,-i); s0=s0[q:]; i=max(i,0); y[i:i+len(s0)]+=s0[:len(y)-i]
    O+=[[round(w[0]+d,3),round(w[1]+d,3),w[2]] for w in K[B[k]:B[k+1]]]
for p,q in zip(O,O[1:]): assert q[0]>=p[1]-.06,(p,q)
v=np.abs(y); g=10**(-20/20)/np.sqrt(np.mean(y[v>.02]**2)); y=np.clip(y*g*1.0,-1,1)
w=wave.open('assets/audio/suara.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype('<i2').tobytes()); w.close()
open('scene/kata.js','w').write('// dijana oleh tools/suara.py\nexport const KATA = '+json.dumps(O,ensure_ascii=False)+';\n')
print(len(O),'patah kata; potongan pada',[round(p,2) for p in P]); print([(o[2],o[0]) for o in O if o[2] in ('Satu.','Dua.','Tiga.','Empat.','Pasal','Save','Follow','lagi.')], O[-1])
