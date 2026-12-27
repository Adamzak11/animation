"""Muzik + celoteh + kesan bunyi -> assets/audio/campuran.wav. Kesan "pop", "boing", "zap" dijana kod; yang lain guna semula fail daripada projek lain dalam repo."""
import json,subprocess,wave,os
import numpy as np
from scipy.signal import butter,sosfilt,lfilter
SR=48000; D=json.load(open('data/masa.json')); T=D['TAMAT']; N=int(T*SR); rng=np.random.default_rng(3); A='/'.join(os.path.abspath(__file__).split('/')[:-4]); K=lambda f:f'{A}/videos/claude-vs-astra/assets/audio/{f}.mp3'; B3=f'{A}/.claude/skills/3d-building/template/assets/audio/'
def baca(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').reshape(-1,2).astype('f8')
db=lambda d:10**(d/20); t_=lambda d:np.arange(int(d*SR))/SR; nap=lambda y,lo,hi:sosfilt(butter(2,[lo/(SR/2),hi/(SR/2)],'band',output='sos'),y)
# ---------- muzik: susun ikut bar (2 s) ----------
m=baca('assets/audio/muzik-mentah.mp3'); mu=np.zeros((N+SR,2)); xf=int(.012*SR)
for v,a,d,g in [(0,0,4,3),(4,8,10,0),(14,18,2,-1.5),(16,14,4,-1.5),(20,20,6,0),(26,26,3.2,1.5),(30,30,4,0),(34,36,4,1),(38,38,5.4,1)]:
    i,j,n=int(v*SR),int(a*SR),int(d*SR); p=min(xf,i,j); s=m[j-p:j+n+xf].copy(); f=np.ones(len(s)); f[:p]=np.linspace(0,1,p); f[-xf:]=np.linspace(1,0,xf); k=i-p; e=min(len(mu),k+len(s)); mu[k:e]+=(s*f[:,None]*db(g))[:e-k]
mu=mu[:N]; t=np.arange(N)/SR; gelap=sosfilt(butter(2,1500/(SR/2),output='sos'),mu,axis=0); w=np.interp(t,[14.4,14.8,19.2,19.6],[0,.65,.65,0])[:,None]; mu=mu*(1-w)+gelap*w*1.25
mu/=np.sqrt(np.mean(mu[4*SR:29*SR]**2))/db(-20.5)
# ---------- kesan ----------
fx=np.zeros((N+2*SR,2))
def taruh(y,s,g=0,pan=0):
    y=np.asarray(y); y=np.stack([y*(1-max(0,pan)),y*(1+min(0,pan))],1) if y.ndim==1 else y; i=int(s*SR); e=min(len(fx),i+len(y)); fx[i:e]+=y[:e-i]*db(g)
def pop(f=620,d=.09): x=t_(d); ph=2*np.pi*np.cumsum(f*(1+1.1*np.exp(-x/.012)))/SR; return np.sin(ph)*np.exp(-x/.022)*np.minimum(1,x/.001)*.5
def boing(f=190,d=.42,naik=1): x=t_(d); ph=2*np.pi*np.cumsum(f*(1+naik*.9*(x/d))*(1+.16*np.sin(2*np.pi*17*x)*np.exp(-x/.2)))/SR; return (np.sin(ph)+.35*np.sin(2*ph)+.15*np.sin(3*ph))*np.exp(-x/.13)*np.minimum(1,x/.004)*.4
def jatuh(d=.42): x=t_(d); ph=2*np.pi*np.cumsum(1900-1450*(x/d)**1.3+22*np.sin(2*np.pi*24*x))/SR; return np.sin(ph)*np.minimum(1,x/.05)*np.minimum(1,(d-x)/.02)*.28
def desir(d=.5,puncak=.5,lo=500,hi=5200): x=t_(d); n=rng.normal(0,1,len(x)); a,b=nap(n,lo,1600),nap(n,1500,hi); u=x/d; e=np.where(u<puncak,(u/puncak)**2.2,((1-u)/(1-puncak))**1.7); y=(a*(1-u)+b*(.3+u))*e; return y/np.abs(y).max()*.5
def zip_(d=.36): x=t_(d); f=70+30*np.sin(2*np.pi*9*x); s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*rng.uniform(.4,1,len(x)); y=nap(s,900,7000)*np.sin(np.pi*np.minimum(1,x/d))**1.3; return y/np.abs(y).max()*.4
def zap(): x=t_(.7); n=rng.normal(0,1,len(x)); g=(rng.random(len(x)//240+1)>.35).repeat(240)[:len(x)]; y=nap(n,700,9000)*np.exp(-x/.09)*(.5+.5*g)*1.6+nap(np.sign(np.sin(2*np.pi*np.cumsum(120+60*np.sin(2*np.pi*31*x))/SR))*g,500,6000)*np.exp(-x/.2)+np.sin(2*np.pi*np.cumsum(55+90*np.exp(-x/.04))/SR)*np.exp(-x/.18)*1.6; y=sosfilt(butter(2,5200/(SR/2),output='sos'),y); return y/np.abs(y).max()*.95
def desis(d=1.6): x=t_(d); y=nap(rng.normal(0,1,len(x)),2600,9000)*np.exp(-x/.55)*np.minimum(1,x/.05); y+=np.where(rng.random(len(x))>.9994,1,0)*rng.uniform(-1,1,len(x))*3*np.exp(-x/.5); return y/np.abs(y).max()*.3
def loceng(F=(1318.5,1975.5),d=.9,j=.09):
    y=np.zeros(int((d+j*len(F))*SR)); x=t_(d)
    for i,f in enumerate(F): a=int(i*j*SR); y[a:a+len(x)]+=(np.sin(2*np.pi*f*x)+.3*np.sin(2*np.pi*f*2.76*x)*np.exp(-x/.08))*np.exp(-x/.22)*np.minimum(1,x/.002)
    return y/np.abs(y).max()*.35
def getar(d=.4): x=t_(d); s=np.tanh(3*np.sin(2*np.pi*165*x))*(.7+.3*np.sin(2*np.pi*48*x)); y=nap(s,120,1400)*np.minimum(1,x/.01)*np.minimum(1,(d-x)/.02); return y/np.abs(y).max()*.4
def dengung(d): x=t_(d); f=92*(1+.03*np.sin(2*np.pi*.49*x)); ph=2*np.pi*np.cumsum(f)/SR; s=sum(np.sin(ph*h)/h for h in (1,2,3,5,7))*(1+.35*np.sin(2*np.pi*11*x)); s+=.25*np.sin(2*np.pi*np.cumsum(740+120*np.sign(np.sin(2*np.pi*4*x)))/SR)*(np.sin(2*np.pi*2*x)>.2); e=np.minimum(1,x/.4)*np.minimum(1,(d-x)/.3); return lfilter(*butter(1,2400/(SR/2)),s)*e*.16
def retak(): x=t_(.3); y=nap(rng.normal(0,1,len(x)),300,3800)*sum(np.where(x>=a,np.exp(-(x-a)/.012),0) for a in (0,.035,.06,.11))+np.sin(2*np.pi*90*x)*np.exp(-x/.05); return y/np.abs(y).max()*.6
def ratchet(n=9,j=.075): y=np.zeros(int((n*j+.1)*SR)); x=t_(.02); c=nap(rng.normal(0,1,len(x)),1800,5200)*np.exp(-x/.004); [y.__setitem__(slice(int(i*j*SR),int(i*j*SR)+len(x)),c) for i in range(n)]; return y/np.abs(y).max()*.35
hent=baca(K('sfx_land')); klik=baca(K('sfx_click')); cop=baca(K('sfx_stamp')); kaching=baca(K('sfx_kaching')); syiling=baca(K('sfx_coins')); guruh=baca(B3+'sfx_guruh.mp3'); flip=baca(K('sfx_flip'))
def kuat(y,p=.6): return y/np.abs(y).max()*p
for i,s in enumerate((.02,.12,.22,.32)): taruh(pop(560+60*i),s,-7)
taruh(getar(.22),.55,-15); taruh(getar(.22),2.6,-15)
taruh(jatuh(),4.0,-3); taruh(kuat(hent),4.40,-1); taruh(boing(150,.5),4.44,-5); taruh(kuat(flip,.4),4.46,-14)
for b in (9.5,14.5,19.5,25.0,34.0): taruh(desir(.6,.5),b-.3,-4); taruh(zip_(),b-.18,-8)
taruh(kuat(hent),10.06,-7); [taruh(pop(700+50*i),s,-8) for i,s in enumerate((10.32,11.02,11.72,12.22))]; taruh(kuat(cop),11.66,-9); taruh(boing(240,.3),11.93,-14)
taruh(dengung(4.9),14.6,-5); taruh(desir(.7,.7,300,2500),14.7,-9,-.3); [taruh(pop(420),s,-10) for s in (15.22,16.62,17.32)]; taruh(retak(),17.03,-3); taruh(loceng((330,311),.6,.13),17.4,-9)
taruh(boing(230,.4),20.9,-8); taruh(kuat(hent),21.44,-8); taruh(ratchet(),21.45,-6); taruh(pop(660),20.42,-9); taruh(kuat(syiling),23.35,-10)
taruh(getar(.4),26.4,-3); taruh(loceng((880,740),.5,.11),26.42,-6); taruh(boing(250,.35),28.4,-6)
taruh(kuat(zap(),.95),29.2,2); taruh(kuat(guruh,.8),29.2,-6); taruh(kuat(hent),29.48,-7); taruh(desis(),29.55,-7)
[taruh(pop(640+70*i),s,-6) for i,s in enumerate((29.97,30.37,30.77,31.17))]; taruh(loceng((1046.5,1318.5),.4,.06),31.2,-14)
taruh(loceng((1046.5,1318.5,1568,2093),1.0,.055),34.05,-5); taruh(kuat(kaching),34.38,-8); [taruh(boing(260+20*i,.26),s,-13) for i,s in enumerate((35.9,36.4))]
taruh(pop(620),37.1,-7); taruh(pop(760),37.3,-7); taruh(desir(.45,.55),37.42,-7); taruh(boing(210,.4),37.68,-6); taruh(loceng((1568,),.7),37.85,-10)
taruh(kuat(klik),40.47,2); taruh(loceng((1318.5,1568,2093),1.1,.07),40.53,-3); [taruh(boing(260+20*i,.26),s,-13) for i,s in enumerate((40.55,41.0,41.5))]
fx=fx[:N]
# ---------- celoteh dan adunan ----------
v=wave.open('assets/audio/celoteh.wav'); v=np.frombuffer(v.readframes(v.getnframes()),np.int16)/32768; v=np.pad(v,(0,max(0,N-len(v))))[:N]; e=lfilter([1-np.exp(-1/(SR*.05))],[1,-np.exp(-1/(SR*.05))],np.abs(v)); e=np.minimum(1,e/.05); duk=lfilter([1-np.exp(-1/(SR*.12))],[1,-np.exp(-1/(SR*.12))],e); v*=db(-10.5)/np.sqrt(np.mean(v[np.abs(v)>.02]**2))*.62
senyap=np.interp(t,[29.15,29.2,29.95,30.0],[1,.0,.0,1])
if __name__=='__main__':
    y=mu*(1-.45*duk[:,None])*senyap[:,None]+fx*.62+v[:,None]; y*=np.interp(t,[T-.25,T],[1,0])[:,None]; y=np.tanh(y*1.15)/1.15
    w=wave.open('kerja/adun.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close()
    o=subprocess.run(['ffmpeg','-i','kerja/adun.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; I=float(o.rsplit('I:',1)[1].split('LUFS')[0]); g=-14-I
    subprocess.run(['ffmpeg','-v','error','-y','-i','kerja/adun.wav','-af',f'volume={g:.2f}dB,alimiter=limit=0.86:attack=2:release=60:level=false','-ar','48000','assets/audio/campuran.wav'],check=True)
    R=lambda z:round(20*np.log10(np.sqrt(np.mean(z**2))+1e-9),1); bc=duk>.5
    print('asal',I,'LUFS, naik',round(g,1),'dB | ketika bercakap: suara',R(v[bc]),'muzik',R((mu*(1-.45*duk[:,None]))[bc]),'kesan',R(fx[bc]*.62))
