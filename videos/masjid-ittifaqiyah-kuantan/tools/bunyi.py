# Campuran akhir: muzik + kesan bunyi ikut masa dalam laluan dron -> assets/audio/campuran.wav
import subprocess, wave, numpy as np
from scipy.signal import butter, sosfilt
sr=48000; T=46; N=T*sr
def L(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').reshape(-1,2).astype('f8')
S={k:L(f'assets/audio/sfx_{k}.mp3') for k in ('imbas','gelombang','desir','desir2','hujan','guruh','angin')}
S={k:v/np.sqrt(np.mean(v[np.abs(v).max(1)>.02*np.abs(v).max()]**2)) *.1 for k,v in S.items()}       # purata tenaga disamakan
def on(x): e=np.abs(x).max(1); return int(np.argmax(e>.25*e.max()))
out=np.zeros((N,2))
def put(x,t,db,fi=.005,fo=.15,pan=0,at=None):
    x=x.copy(); n=len(x); a,b=int(fi*sr),int(fo*sr); x[:a]*=np.linspace(0,1,a)[:,None]; x[-b:]*=np.linspace(1,0,b)[:,None]; x*=10**(db/20)*np.array([1-max(pan,0)*.6,1+min(pan,0)*.6])
    s=int(t*sr)-(at or 0); k=max(0,-s); e=min(N,s+n); out[s+k:e]+=x[k:e-s]
def loop(x,d,xf=1.0):
    m,f=int(d*sr),int(xf*sr); y=np.zeros((m+len(x),2)); p=0
    while p<m:
        z=x.copy(); 
        if p: z[:f]*=np.sin(np.linspace(0,np.pi/2,f))[:,None]
        z[-f:]*=np.cos(np.linspace(0,np.pi/2,f))[:,None]; y[p:p+len(z)]+=z; p+=len(z)-f
    return y[:m]
put(S['imbas'],.1,-8,.4,.6)
g=S['gelombang']; g=np.tanh(g*2)/2; put(g,8,4,at=on(g)); put(g,28,1,at=on(g)); put(g,40,0,at=on(g))
r=sosfilt(butter(2,350/(sr/2),'high',output='sos'),loop(S['hujan'],7.6),axis=0); r*=np.interp(np.arange(len(r))/sr,[0,1.3,5.6,7.4,7.6],[0,1,1,0,0])[:,None]; put(r,14.0,6)
h=S['guruh']; h=sosfilt(butter(2,45/(sr/2),'high',output='sos'),np.tanh(h*2.2)/2.2,axis=0); put(h,18.0,10,at=on(h),fo=1.5); put(sosfilt(butter(2,900/(sr/2),output='sos'),h,axis=0),15.05,0,at=on(h),fo=1.5); put(h[:, ::-1],19.5,5,at=on(h),fo=1.5)
a=S['angin']; a=loop(a,8.2); a*=np.interp(np.arange(len(a))/sr,[0,1.5,6.8,8.2],[0,1,1,0])[:,None]; put(a,20.2,-2)
e=loop(S['angin'],5); e*=np.interp(np.arange(len(e))/sr,[0,2,5],[0,1,.2])[:,None]; put(e,41,-6)
pk=lambda x:int(np.argmax(np.convolve((x**2).sum(1),np.ones(2400)/2400,'same')))
for i,(t,db,pan) in enumerate(((9.8,0,-.4),(10.9,-2,.5),(15.4,3,.6),(16.4,1,-.6),(28.7,3,.5),(30.3,1,-.3),(31.4,3,.4),(32.6,0,-.6),(35.5,2,.5),(36.7,2,-.5),(39.0,1,.3))): x=S['desir2' if i%2 else 'desir']; put(x,t,db-2,.05,.3,pan,at=pk(x))
m=L('assets/audio/muzik.wav')[:N]; t=np.arange(len(m))/sr
m=m*10**(np.interp(t,[0,13.9,14.6,17.95,18.02,18.7,20,40.6,43.5,46],[0,0,-1,-1,-3,-1,0,0,9,11])/20)[:,None]
y=out*.8; y[:len(m)]+=m*1.12; y*=np.interp(np.arange(N)/sr,[0,45.2,46],[1,1,0])[:,None]
# saat 6-8 dipadatkan menjadi 6-7: buang 1 s dalam bahagian senyap, drop jatuh pada 7.0 s
c0,c1,f=int(6.6*sr),int(7.6*sr),int(.05*sr); q=np.linspace(0,1,f)[:,None]; y=np.concatenate([y[:c0],y[c0:c0+f]*(1-q)+y[c1:c1+f]*q,y[c1+f:]])
w=wave.open('assets/audio/campuran-mentah.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(y/max(1,np.abs(y).max()/.98),-1,1)*32767).astype('<i2').tobytes()); w.close()
q=subprocess.run(['ffmpeg','-hide_banner','-y','-i','assets/audio/campuran-mentah.wav','-af','loudnorm=I=-13.5:TP=-1.3:LRA=14:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
import json; j=json.loads(q[q.rindex('{'):]); print({k:j[k] for k in ('input_i','input_tp','input_lra')})
gain=-13.6-float(j['input_i']); subprocess.run(['ffmpeg','-v','error','-y','-i','assets/audio/campuran-mentah.wav','-af',f'volume={gain}dB,aresample=192000,alimiter=limit=0.84:attack=3:release=60:level=0,aresample=48000','-c:a','pcm_s16le','assets/audio/campuran.wav'],check=True)
print(subprocess.run(['ffmpeg','-hide_banner','-i','assets/audio/campuran.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1])
