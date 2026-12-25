"""python3 tools/bunyi.py   suara + muzik + kesan bunyi (semua kesan dijana kod) -> assets/audio/campuran.wav, -14 LUFS"""
import json,subprocess,wave,re,numpy as np
from scipy.signal import butter,sosfilt,lfilter
SR=48000; D=json.load(open('data/masa.json')); T=D['TAMAT']; N=int(T*SR); rng=np.random.default_rng(5); M={b['id']:b['t0'] for b in D['BABAK']}; t=np.arange(N)/SR
db=lambda d:10**(d/20); x_=lambda d:np.arange(int(d*SR))/SR; band=lambda y,lo,hi:sosfilt(butter(2,[lo/(SR/2),hi/(SR/2)],'band',output='sos'),y); rms=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9)
def baca(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').reshape(-1,2).astype('f8')
# muzik: ketukan pada .46 + k*.5; disambung pada pertukaran babak. [masa filem, masa muzik, panjang]
m=baca('assets/audio/muzik-asal.mp3'); F=.04; mu=np.zeros((N+SR,2)); xf=int(.014*SR)
for v,a,d in [[0,1-F,7],[7,8-F,9.5],[16.5,16-F,8.5],[25,25-F,14],[39,40-F,7],[46,46.5-F,6.5]]:
    i,j,n=int(v*SR),int(a*SR),int(d*SR); p=min(xf,i); s=m[j-p:j+n+xf].copy(); f=np.ones(len(s)); f[:p]=np.linspace(0,1,p); f[-xf:]=np.linspace(1,0,xf); s*=f[:,None]; e=min(len(mu),i-p+len(s)); mu[i-p:e]+=s[:e-i+p]
mu=mu[:N]; lo=sosfilt(butter(2,130/(SR/2),output='sos'),mu,axis=0); mu=mu-.5*lo; hi=sosfilt(butter(1,2600/(SR/2),'high',output='sos'),mu,axis=0); mu=mu+.55*hi   # kurangkan sub, tambah kilau supaya kedengaran di telefon
g=np.interp(t,[0,6.6,7,38.8,39.1,45.8,46.1,48.4,48.5,T],[-3,-1,0,0,-3,-2,-.5,.5,1.5,1.5]); gelap=np.interp(t,[0,5,7,38.9,39.3,44.5,46,T],[.7,.55,0,0,.65,.55,0,0])[:,None]; lp=sosfilt(butter(2,1300/(SR/2),output='sos'),mu,axis=0); mu=(mu*(1-gelap)+lp*gelap*1.15)*db(g)[:,None]; mu*=db(-17-rms(mu[int(7*SR):int(38*SR)]))
# kesan
fx=np.zeros((N+2*SR,2))
def taruh(y,s,g=0,pan=0): y=np.stack([y*(1-max(0,pan)),y*(1+min(0,pan))],1); i=max(0,int(s*SR)); e=min(len(fx),i+len(y)); fx[i:e]+=y[:e-i]*db(g)
def kekunci(besar=0,naik=0):   # tekan suis mekanikal
    x=x_(.16); f=(150 if besar else 230)*(1+.06*rng.normal()); y=band(rng.normal(0,1,len(x)),1800,7500)*np.exp(-x/.006)*.9+band(rng.normal(0,1,len(x)),400,1800)*np.exp(-x/.016)*.7+np.sin(2*np.pi*f*x)*np.exp(-x/.028)*(.9 if besar else .45)
    if naik: y=band(rng.normal(0,1,len(x)),2400,8000)*np.exp(-x/.005)+.25*np.sin(2*np.pi*f*1.5*x)*np.exp(-x/.015)
    return y/np.abs(y).max()*.6
def tik(): x=x_(.04); y=band(rng.normal(0,1,len(x)),2500,9000)*np.exp(-x/.004); return y/np.abs(y).max()*.4
def pop(f=520,d=.1): x=x_(d); return np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-x/.012)))/SR)*np.exp(-x/.024)*np.minimum(1,x/.001)*.5
def desir(d=.62,p=.52,lo=350,hi=6000): x=x_(d); n=rng.normal(0,1,len(x)); u=x/d; e=np.where(u<p,(u/p)**2.4,((1-u)/(1-p))**1.7); y=(band(n,lo,1500)*(1-u)+band(n,1400,hi)*(.3+u))*e; return y/np.abs(y).max()*.55
def loceng(F=(1318.5,1975.5),d=.8,j=.075):
    y=np.zeros(int((d+j*len(F))*SR)); x=x_(d)
    for i,f in enumerate(F): a=int(i*j*SR); y[a:a+len(x)]+=(np.sin(2*np.pi*f*x)+.25*np.sin(2*np.pi*f*2.76*x)*np.exp(-x/.07))*np.exp(-x/.2)*np.minimum(1,x/.002)
    return y/np.abs(y).max()*.35
def coret(): x=x_(.3); y=band(rng.normal(0,1,len(x)),1500,6500)*np.sin(np.pi*x/.3)*(.6+.4*np.sin(2*np.pi*38*x)); return y/np.abs(y).max()*.4
def salah(): x=x_(.3); y=np.sign(np.sin(2*np.pi*150*x))*((x<.11)|((x>.15)&(x<.28))); y=sosfilt(butter(2,1100/(SR/2),output='sos'),y)*np.minimum(1,x/.004)*np.minimum(1,(.3-x)/.02); return y*.3
def dentum(d=1.1): x=x_(d); y=np.sin(2*np.pi*np.cumsum(48+70*np.exp(-x/.05))/SR)*np.exp(-x/.32)+.25*band(rng.normal(0,1,len(x)),200,5000)*np.exp(-x/.09); return y/np.abs(y).max()*.8
def kilat(): x=x_(.6); n=rng.normal(0,1,len(x)); g=(rng.random(len(x)//240+1)>.35).repeat(240)[:len(x)]; y=band(n,900,7000)*np.exp(-x/.1)*(.4+.6*g); return y/np.abs(y).max()*.5
for i,c in enumerate('SAYA LAMBAT SEPULUH MINIT'): taruh(kekunci(c==' '),.3+i*.17,-7 if c!=' ' else -5,rng.uniform(-.35,.35))
for j in range(4): taruh(kekunci(),4.6+(j+1)*.17,-4,-.3+.1*j); taruh(pop(440*2**(j*3/12)),4.62+(j+1)*.17,-8)
taruh(pop(700),5.42,-6)
for i in ('satu','dua','tiga','empat','privasi','simpan','follow'): taruh(desir(),M[i]-.33,-2)
for i in ('satu','dua','tiga','empat'): taruh(dentum(.7),M[i]+.12,-7); taruh(pop(300),M[i]+.12,-4)
def tekan(a,b): taruh(kekunci(1),a,1); taruh(pop(180,.16),a,-5); taruh(kekunci(0,1),b,-4)
u=M['satu']; tekan(u+.9,u+6.5); taruh(pop(420),u+1.12,-8); taruh(pop(520),u+3.2,-4); taruh(coret(),u+6.4,-3); taruh(desir(.4,.4),u+6.85,-9); taruh(desir(.45,.7),u+7.2,-7); taruh(pop(640),u+7.68,-3); taruh(loceng(),u+7.75,-7)
u=M['dua']; taruh(pop(480),u+.38,-5); taruh(desir(.45,.6,900),u+1.72,-9); tekan(u+2.95,u+6.05); taruh(pop(420),u+3.12,-8); taruh(pop(600),u+4.32,-5)
for i in range(22): taruh(kekunci(),u+4.55+i/18,-13,rng.uniform(-.2,.2))
for i in range(0,75,3): taruh(tik(),u+6.2+i/56,-9,rng.uniform(-.2,.2))
taruh(loceng(),u+7.65,-7)
u=M['tiga']; taruh(pop(480),u+.32,-5); taruh(desir(.85,.7,900),u+2.75,-8); tekan(u+3.95,u+5.2); taruh(pop(600),u+3.98,-6)
for i in range(9): taruh(kekunci(),u+4.2+i/14,-11,rng.uniform(-.2,.2))
taruh(desir(.5,.7),u+5.05,-5); taruh(pop(760),u+5.68,-4); taruh(loceng((1568,2093)),u+5.7,-7)
u=M['empat']; taruh(pop(480),u+.38,-5); taruh(salah(),u+1.72,-5); taruh(pop(520),u+2.78,-5)
for i in range(10): taruh(kekunci(),u+3.8+i/13,-11,rng.uniform(-.2,.2))
taruh(pop(760),u+4.8,-4); taruh(loceng((1318.5,1661.2,1975.5)),u+5.4,-5)
u=M['privasi']; taruh(pop(420),u+.35,-6); taruh(loceng((1568,)),u+1.72,-8); taruh(pop(560),u+3.0,-5)
u=M['simpan']; [taruh(pop(440*2**(i*2/12)),u+.28+i*.16,-5) for i in range(4)]
u=M['follow']; taruh(pop(480),u+.28,-5); taruh(kekunci(1),u+1.58,1); taruh(kilat(),u+1.62,-7); taruh(loceng((1318.5,1661.2,1975.5,2637)),u+1.68,-4); taruh(dentum(),u+1.6,-5)
fx=fx[:N]
v=wave.open('assets/audio/suara.wav'); v=np.frombuffer(v.readframes(v.getnframes()),np.int16)/32768; v=np.pad(v,(0,max(0,N-len(v))))[:N]
v=v+.35*sosfilt(butter(1,3200/(SR/2),'high',output='sos'),v); e=lfilter([1-np.exp(-1/(SR*.008))],[1,-np.exp(-1/(SR*.008))],np.abs(v)); th=.16; k=np.where(e>th,(th/np.maximum(e,1e-9))**.55,1); v=v*k; v*=db(-16)/np.sqrt(np.mean(v[np.abs(v)>.02]**2))
e=lfilter([1-np.exp(-1/(SR*.04))],[1,-np.exp(-1/(SR*.04))],np.abs(v)); e=np.minimum(1,e/.035); c=np.exp(-1/(SR*.22)); duk=np.maximum(lfilter([1-c],[1,-c],e),0); duk=np.minimum(1,duk*1.15); MG=db(-16*duk)[:,None]
y=mu*MG+fx*(.62*db(-3*duk))[:,None]+v[:,None]; y*=np.interp(t,[T-.35,T],[1,0])[:,None]; y=np.tanh(y*1.1)/1.1
w=wave.open('kerja/adun.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close()
def lufs(f): o=subprocess.run(['ffmpeg','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.rsplit('Summary',1)[1]; return float(re.search(r'I:\s*(\S+)',o)[1]),float(re.search(r'Peak:\s*(\S+)',o)[1])
I,_=lufs('kerja/adun.wav'); subprocess.run(['ffmpeg','-v','error','-y','-i','kerja/adun.wav','-af',f'volume={-14-I+.5:.2f}dB,aresample=192000,alimiter=limit=0.70:attack=1:release=50:level=false,aresample=48000','-ar','48000','assets/audio/campuran.wav'],check=True)
bc=duk>.6; print('asal',I,'-> akhir',lufs('assets/audio/campuran.wav'),'| ketika bercakap: suara',round(rms(v[bc]),1),'muzik',round(rms((mu*MG)[bc]),1),'kesan',round(rms(fx[bc]*.62),1),'| muzik selepas suara',round(rms(mu[int(51.1*SR):int(51.55*SR)]),1))
