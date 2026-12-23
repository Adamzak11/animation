# Susun semula muzik ikut bar (120 BPM) supaya sepadan dengan laluan dron -> assets/audio/muzik.wav dan data/rentak.json
import subprocess, json, numpy as np
from scipy.signal import butter, sosfilt
sr=48000; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','assets/audio/muzik-mentah.mp3','-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').reshape(-1,2).astype('f8')
# (masa video, masa muzik asal, panjang)
CUT=[(0,18,8),(8,26,12),(20,58,14),(34,38,4),(38,72,8.5)]; T=46.5; y=np.zeros((int(T*sr),2)); xf=int(.012*sr)
for i,(v,m,d) in enumerate(CUT):
    a,b=int(v*sr),int(m*sr); n=min(int(d*sr)+xf,len(x)-b,len(y)-a+xf); pre=xf if i else 0; s=x[b-pre:b+n].copy(); f=np.ones(len(s)); 
    if pre: f[:pre]=np.sin(np.linspace(0,np.pi/2,pre))
    f[-xf:]*=np.cos(np.linspace(0,np.pi/2,xf)); s*=f[:,None]; k=a-pre; e=min(len(y),k+len(s)); y[k:e]+=s[:e-k]
# intro: tapisan dibuka perlahan dan suara naik
n=8*sr; seg=y[:n].copy(); out=np.zeros_like(seg); B=1200; zi=[np.zeros((2,2)),np.zeros((2,2))]
for i in range(0,n,B):
    t=i/sr; fc=140*(9000/140)**min(1,(t/6.4)**1.25); sos=butter(4,fc/(sr/2),output='sos')
    for c in (0,1): out[i:i+B,c],zi[c]=sosfilt(sos,seg[i:i+B,c],zi=zi[c])
g=10**(np.interp(np.arange(n)/sr,[0,.8,5.5,6.3,8],[-30,-9,-3,-1.5,-1.5])/20); y[:n]=out*g[:,None]
t=np.arange(len(y))/sr; y*=np.interp(t,[0,45,46.4],[1,1,0])[:,None]; y/=abs(y).max()/.89
import wave; w=wave.open('assets/audio/muzik.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y*32767).astype('<i2').tobytes()); w.close()
# sampul dram (jalur rendah) 60 fps untuk gerak kamera
m=y.mean(1); lo=sosfilt(butter(4,[35/(sr/2),160/(sr/2)],'band',output='sos'),m); h=sr//60; e=np.array([np.sqrt(np.mean(lo[i*h:(i+1)*h]**2)) for i in range(int(46*60))]); on=np.maximum(e-np.concatenate([[0]*4,e[:-4]]),0); on/=np.percentile(on,99.5); env=np.zeros(len(on)); v=0
for i,o in enumerate(on): v=max(v*.86,min(o,1)); env[i]=v
json.dump({'fps':60,'dram':[round(float(q),3) for q in env]},open('data/rentak.json','w')); pk=[i/60 for i in range(2,len(on)-2) if on[i]>.6 and on[i]==on[max(0,i-8):i+9].max()]; print('hentakan kuat',[round(p,2) for p in pk])
r=[20*np.log10(np.sqrt(np.mean(m[int(i*sr):int((i+1)*sr)]**2))+1e-6) for i in range(46)]; print(' '.join(f'{i}:{a:.0f}' for i,a in enumerate(r)))
