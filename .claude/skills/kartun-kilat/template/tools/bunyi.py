"""Muzik + celoteh + kesan bunyi -> assets/audio/campuran.wav (-14 LUFS). Susunannya dalam data/bunyi.json; format diterangkan dalam references/bunyi.md skill kartun-kilat.
  python3 tools/bunyi.py   (selepas tools/masa.mjs dan tools/celoteh.py)"""
import json,subprocess,wave,re
import numpy as np
from scipy.signal import butter,sosfilt,lfilter
SR=48000; D=json.load(open('data/masa.json')); J=json.load(open('data/bunyi.json')); T=D['TAMAT']; N=int(T*SR); rng=np.random.default_rng(3); MULA={b['id']:b['t0'] for b in D['BABAK']}
def saat(x):   # 12.5 atau "follow+3.5"
    if not isinstance(x,str): return float(x)
    g=re.fullmatch(r'(\w+?)([+-][\d.]+)?',x); return MULA[g[1]]+float(g[2] or 0)
def baca(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').reshape(-1,2).astype('f8')
db=lambda d:10**(d/20); t_=lambda d:np.arange(int(d*SR))/SR; nap=lambda y,lo,hi:sosfilt(butter(2,[lo/(SR/2),hi/(SR/2)],'band',output='sos'),y)
# ---------- muzik: susun ikut ketukan (120 BPM) ----------
Z=J['muzik']; m=baca('assets/audio/'+Z['fail']); mu=np.zeros((N+SR,2)); xf=int(.012*SR); P=Z.get('potong','auto')
if P=='auto':   # untuk muzik-komedi.mp3: 0-7 sepi, 8-34 rentak, 36-43 cerah dan pukulan akhir
    a=saat(Z['rentak']); c=saat(Z['cerah']); P=[[0,0,min(7,a),3]]; v=a
    while v<c-1e-6: q=8 if v==a else 14; d=min(34-q,c-v); P.append([v,q,d,0]); v+=d
    L=T-c; r=L-7; v=c
    if r>0:
        b=2*int(np.ceil(r/2-1e-9)); s=36+b-r
        while b>0: d=min(4,b+36-s if b<=4 else 4); P.append([v,s,d,1]); v+=d; b-=2*round((d+s-36)/2); s=36
        P.append([v,43-(T-v),T-v,1])
    else: P.append([c,43-L,L,1])
print('muzik:',[[round(x,2) for x in p] for p in P])
for v,a,d,g in P:
    v=saat(v); i,j,n=int(v*SR),int(a*SR),int(d*SR); p=min(xf,i,j); s=m[j-p:j+n+xf].copy(); f=np.ones(len(s)); f[:p]=np.linspace(0,1,p); f[-xf:]=np.linspace(1,0,xf); k=i-p; e=min(len(mu),k+len(s)); mu[k:e]+=(s*f[:,None]*db(g))[:e-k]
mu=mu[:N]; t=np.arange(N)/SR
for a,b in Z.get('gelap',[]): a,b=saat(a),saat(b); gl=sosfilt(butter(2,1500/(SR/2),output='sos'),mu,axis=0); w=np.interp(t,[a-.1,a+.3,b-.3,b+.1],[0,.65,.65,0])[:,None]; mu=mu*(1-w)+gl*w*1.25
w=mu[int(MULA[D['BABAK'][1]['id']]*SR):]; mu/=np.sqrt(np.mean(w**2))/db(-20)
# ---------- kesan ----------
fx=np.zeros((N+2*SR,2))
def taruh(y,s,g=0,pan=0):
    y=np.asarray(y); y=np.stack([y*(1-max(0,pan)),y*(1+min(0,pan))],1) if y.ndim==1 else y; i=int(s*SR); e=min(len(fx),i+len(y)); fx[i:e]+=y[:e-i]*db(g)
def pop(f=620,d=.09): x=t_(d); ph=2*np.pi*np.cumsum(f*(1+1.1*np.exp(-x/.012)))/SR; return np.sin(ph)*np.exp(-x/.022)*np.minimum(1,x/.001)*.5
def boing(f=190,d=.42,naik=1): x=t_(d); ph=2*np.pi*np.cumsum(f*(1+naik*.9*(x/d))*(1+.16*np.sin(2*np.pi*17*x)*np.exp(-x/.2)))/SR; return (np.sin(ph)+.35*np.sin(2*ph)+.15*np.sin(3*ph))*np.exp(-x/.13)*np.minimum(1,x/.004)*.4
def jatuh(d=.42): x=t_(d); ph=2*np.pi*np.cumsum(1900-1450*(x/d)**1.3+22*np.sin(2*np.pi*24*x))/SR; return np.sin(ph)*np.minimum(1,x/.05)*np.minimum(1,(d-x)/.02)*.28
def desir(d=.5,puncak=.5,lo=500,hi=5200): x=t_(d); n=rng.normal(0,1,len(x)); a,b=nap(n,lo,1600),nap(n,1500,hi); u=x/d; e=np.where(u<puncak,(u/puncak)**2.2,((1-u)/(1-puncak))**1.7); y=(a*(1-u)+b*(.3+u))*e; return y/np.abs(y).max()*.5
def zip_(d=.36): x=t_(d); f=70+30*np.sin(2*np.pi*9*x); s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*rng.uniform(.4,1,len(x)); y=nap(s,900,7000)*np.sin(np.pi*np.minimum(1,x/d))**1.3; return y/np.abs(y).max()*.4
def sambar(): x=t_(.7); n=rng.normal(0,1,len(x)); g=(rng.random(len(x)//240+1)>.35).repeat(240)[:len(x)]; y=nap(n,700,9000)*np.exp(-x/.09)*(.5+.5*g)*1.6+nap(np.sign(np.sin(2*np.pi*np.cumsum(120+60*np.sin(2*np.pi*31*x))/SR))*g,500,6000)*np.exp(-x/.2)+np.sin(2*np.pi*np.cumsum(55+90*np.exp(-x/.04))/SR)*np.exp(-x/.18)*1.6; y=sosfilt(butter(2,5200/(SR/2),output='sos'),y); return y/np.abs(y).max()*.95
def desis(d=1.6): x=t_(d); y=nap(rng.normal(0,1,len(x)),2600,9000)*np.exp(-x/.55)*np.minimum(1,x/.05); y+=np.where(rng.random(len(x))>.9994,1,0)*rng.uniform(-1,1,len(x))*3*np.exp(-x/.5); return y/np.abs(y).max()*.3
def loceng(F=(1318.5,1975.5),d=.9,j=.09):
    y=np.zeros(int((d+j*len(F))*SR)); x=t_(d)
    for i,f in enumerate(F): a=int(i*j*SR); y[a:a+len(x)]+=(np.sin(2*np.pi*f*x)+.3*np.sin(2*np.pi*f*2.76*x)*np.exp(-x/.08))*np.exp(-x/.22)*np.minimum(1,x/.002)
    return y/np.abs(y).max()*.35
def getar(d=.4): x=t_(d); s=np.tanh(3*np.sin(2*np.pi*165*x))*(.7+.3*np.sin(2*np.pi*48*x)); y=nap(s,120,1400)*np.minimum(1,x/.01)*np.minimum(1,(d-x)/.02); return y/np.abs(y).max()*.4
def dengung(d): x=t_(d); f=92*(1+.03*np.sin(2*np.pi*.49*x)); ph=2*np.pi*np.cumsum(f)/SR; s=sum(np.sin(ph*h)/h for h in (1,2,3,5,7))*(1+.35*np.sin(2*np.pi*11*x)); s+=.25*np.sin(2*np.pi*np.cumsum(740+120*np.sign(np.sin(2*np.pi*4*x)))/SR)*(np.sin(2*np.pi*2*x)>.2); e=np.minimum(1,x/.4)*np.minimum(1,(d-x)/.3); return lfilter(*butter(1,2400/(SR/2)),s)*e*.16
def retak(): x=t_(.3); y=nap(rng.normal(0,1,len(x)),300,3800)*sum(np.where(x>=a,np.exp(-(x-a)/.012),0) for a in (0,.035,.06,.11))+np.sin(2*np.pi*90*x)*np.exp(-x/.05); return y/np.abs(y).max()*.6
def ratchet(n=9,j=.075): y=np.zeros(int((n*j+.1)*SR)); x=t_(.02); c=nap(rng.normal(0,1,len(x)),1800,5200)*np.exp(-x/.004); [y.__setitem__(slice(int(i*j*SR),int(i*j*SR)+len(x)),c) for i in range(n)]; return y/np.abs(y).max()*.35
F=lambda n:baca(f'assets/audio/sfx_{n}.mp3'); _c={}
def fail(n,p=.6):
    if n not in _c: y=F(n); _c[n]=y/np.abs(y).max()
    return _c[n]*p
B={'pop':lambda f=640:pop(f),'boing':lambda f=210,d=.4:boing(f,d),'jatuh':lambda:jatuh(),'desir':lambda d=.5,p=.5:desir(d,p),'zip':lambda:zip_(),'sambar':lambda:sambar(),'desis':lambda:desis(),'loceng':lambda *f:loceng(f or (1318.5,1975.5)),'getar':lambda d=.4:getar(d),'dengung':lambda d=4:dengung(d),'retak':lambda:retak(),'gigi':lambda n=9:ratchet(int(n))}
for r in J['kesan']:   # [masa, nama, dB, ...tetapan]
    a,n,g,*q=r; n=n.strip(); taruh(B[n](*q) if n in B else fail(n),saat(a),g)
for b in D['BABAK']:
    if b['id'] in J.get('peralihan',[]): taruh(desir(.6,.5),b['t0']-.3,-4); taruh(zip_(),b['t0']-.18,-8)
fx=fx[:N]
# ---------- celoteh dan adunan ----------
v=wave.open('assets/audio/celoteh.wav'); v=np.frombuffer(v.readframes(v.getnframes()),np.int16)/32768; v=np.pad(v,(0,max(0,N-len(v))))[:N]; e=lfilter([1-np.exp(-1/(SR*.05))],[1,-np.exp(-1/(SR*.05))],np.abs(v)); e=np.minimum(1,e/.05); duk=lfilter([1-np.exp(-1/(SR*.12))],[1,-np.exp(-1/(SR*.12))],e); v*=db(-10.5)/np.sqrt(np.mean(v[np.abs(v)>.02]**2))*.62
senyap=np.ones(N)
for a,b in Z.get('senyap',[]): a,b=saat(a),saat(b); senyap*=np.interp(t,[a-.05,a,b-.05,b],[1,0,0,1])
if __name__=='__main__':
    y=mu*(1-.45*duk[:,None])*senyap[:,None]+fx*.62+v[:,None]; y*=np.interp(t,[T-.25,T],[1,0])[:,None]; y=np.tanh(y*1.15)/1.15
    w=wave.open('kerja/adun.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close()
    o=subprocess.run(['ffmpeg','-i','kerja/adun.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; I=float(o.rsplit('I:',1)[1].split('LUFS')[0]); g=-14-I
    subprocess.run(['ffmpeg','-v','error','-y','-i','kerja/adun.wav','-af',f'volume={g:.2f}dB,alimiter=limit=0.86:attack=2:release=60:level=false','-ar','48000','assets/audio/campuran.wav'],check=True)
    R=lambda z:round(20*np.log10(np.sqrt(np.mean(z**2))+1e-9),1); bc=duk>.5
    print('asal',I,'LUFS, naik',round(g,1),'dB | ketika bercakap: suara',R(v[bc]),'muzik',R((mu*(1-.45*duk[:,None]))[bc]),'kesan',R(fx[bc]*.62))
