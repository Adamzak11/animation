"""Celoteh "ek ok ok ek": satu bunyi pendek bagi setiap suku kata, dijana dengan kod (tiada kredit). Mamat rendah, Kilat tinggi. Jalankan selepas tools/masa.mjs."""
import json,re,sys,wave
import numpy as np
from scipy.signal import lfilter,butter
SR=48000; D=json.load(open('data/masa.json')); N=int(SR*(D['TAMAT']+.5)); out=np.zeros(N); rng=np.random.default_rng(7); SENG=float(sys.argv[1]) if len(sys.argv)>1 else 1.3; KELUAR=sys.argv[2] if len(sys.argv)>2 else 'assets/audio/celoteh.wav'
F={'ek':[(560,80),(1900,130),(2650,190),(3600,260)],'ok':[(520,75),(900,95),(2500,190),(3400,260)]}
W={'M':dict(f0=222,k=1.06,g=.95),'K':dict(f0=432,k=1.32,g=.8)}
def res(x,f,b): r=np.exp(-np.pi*b/SR); w=2*np.pi*f/SR; return lfilter([1-r],[1,-2*r*np.cos(w),r*r],x)
def bunyi(jenis,o,naik,kuat=1):
    # sumber suara lembut (harmonik jatuh cepat + sedikit nafas), formant bergerak, hujung "k" yang halus
    n=int(SR*.135); t=np.arange(n)/SR; f=o['f0']*naik*(1+.10*np.sin(np.pi*np.minimum(t,.1)/.1)-.10*(t/.135)**2+.006*np.sin(2*np.pi*31*t)); ph=2*np.pi*np.cumsum(f)/SR
    s=sum(np.sin(ph*h+.4*h)*h**-SENG for h in range(1,int(7000/o['f0'])))+lfilter(*butter(1,3000/(SR/2)),rng.normal(0,.10,n))
    y=.55*s/np.abs(s).max()+sum(res(s,fr*o['k'],bw*o['k']*1.5)*a/np.abs(s).max()*2.2 for (fr,bw),a in zip(F[jenis],(1,.5,.18,.06)))
    e=.5-.5*np.cos(np.pi*np.minimum(1,t/.016)); e*=np.where(t<.082,1,.5+.5*np.cos(np.pi*np.minimum(1,(t-.082)/.028))); y=y*e; y/=np.abs(y).max()+1e-9
    b=int(.108*SR); m=n-b; k=lfilter(*butter(2,[1100/(SR/2),3200/(SR/2)],'band'),rng.normal(0,1,m))*np.exp(-np.arange(m)/SR/.005); y[b:]+=k/np.abs(k).max()*.10; return y*o['g']*kuat
L=[]
for b in D['BARIS']:
    K=[k for p in b['P'] for k in p['K']]; T=sum(k['n'] for k in K); i=0; tanya=K[-1]['w'].endswith('?'); jerit=b.get('jerit')
    for k in K:
        v=re.findall('[aeiou]+',k['w'].lower()) or ['e']
        for j in range(k['n']):
            u=i/max(1,T-1); naik=(1.05-.12*u if not tanya else .96+.22*max(0,u-.45))*(1.08 if k['hi'] else 1)*(1.22 if jerit else 1)*(1+rng.uniform(-.035,.035)); hv=v[min(j,len(v)-1)][0]; jenis='ok' if hv in 'ou' or (hv=='a' and i%3==1) else 'ek'
            y=bunyi(jenis,W[b['s']],naik,1.15 if jerit else 1); a=int((k['t0']+j*.15)*SR); out[a:a+len(y)]+=y; i+=1; L.append(jenis)
r=np.zeros(int(.16*SR)); r[0]=1; x=rng.normal(0,1,len(r))*np.exp(-np.arange(len(r))/SR/.035)*.012; r+=lfilter(*butter(1,2600/(SR/2)),x); out=np.convolve(out,r)[:N]  # gema bilik kecil
out=out/np.abs(out).max()*.72; w=wave.open(KELUAR,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); print(len(L),'bunyi:',' '.join(L[:24]),'...')
