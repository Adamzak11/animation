"""python3 tools/bunyi.py    suara + muzik + kesan bunyi (dijana kod, 0 kredit) -> assets/audio/campuran.wav, -14 LUFS. Susunan dalam data/bunyi.json; lihat references/bunyi.md dalam skill soal-jawab"""
import json,math,os,subprocess,wave,re,numpy as np
from scipy.signal import butter,sosfilt,lfilter
SR=48000; D=json.load(open('data/masa.json')); J=json.load(open('data/bunyi.json')); T=D['TAMAT']; N=int(T*SR); rng=np.random.default_rng(5); BB=D['BABAK']; M={b['id']:b for b in BB}; t=np.arange(N)/SR
bersih=lambda w:re.sub(r'^\W+|\W+$','',w).lower()
def saat(x):   # bahasa masa sama seperti tools/saat.mjs
    if isinstance(x,(int,float)): return float(x)
    m=re.fullmatch(r'(\w+?)(?:@([^#$]+?)(?:#(\d+))?(\$)?)?([+-][\d.]+)?',x)
    if not m or m[1] not in M: raise SystemExit(f'data/bunyi.json: masa "{x}" tidak difahami')
    s=M[m[1]]['t0']
    if m[2]:
        W=[w for a in D['AYAT'] if a['babak']==m[1] for w in a['W'] if bersih(w['w'])==bersih(m[2])]; n=int(m[3] or 1)
        if len(W)<n: raise SystemExit(f'data/bunyi.json: "{x}": perkataan tiada dalam babak')
        s=W[n-1]['b' if m[4] else 'a']
    return s+float(m[5] or 0)
db=lambda d:10**(d/20); x_=lambda d:np.arange(int(d*SR))/SR; band=lambda y,lo,hi:sosfilt(butter(2,[lo/(SR/2),hi/(SR/2)],'band',output='sos'),y); rms=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9); norm=lambda y,p:y/np.abs(y).max()*p
def baca(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').reshape(-1,2).astype('f8')
# ---------- muzik ----------
Z=J['muzik']; m=baca('assets/audio/'+Z['fail']); F=Z.get('fasa',.04); P=Z.get('potong','auto'); b1=BB[1]['t0']; akhir=BB[-2]['t0'] if len(BB)>3 else BB[-1]['t0']
if P=='auto':   # muzik-teknologi.mp3 (54 s, 120 BPM): 0-8 pembukaan, 8-40 rentak, 40-47 tenang, 47-50 naik, 50-52 penuh, pukulan akhir pada 52
    P=[[0,8-b1,b1]] if b1<=8 else [[0,40,b1-8],[b1-8,0,8]]; a=8
    for b in BB[1:]:
        if b['t0']>=akhir: break
        v,d=b['t0'],b['t1']-b['t0']
        while d>0:
            if a+min(d,32)>40: a=16 if d<=24 else 8
            e=min(d,40-a); P.append([v,a,e]); v+=e; a+=e; d-=e
    P.append([akhir,53-(T-akhir),T-akhir])
G=[]
for v,a,d in P:   # cantum potongan yang bersambung
    if G and abs(G[-1][0]+G[-1][2]-v)<1e-6 and abs(G[-1][1]+G[-1][2]-a)<1e-6: G[-1][2]+=d
    else: G.append([saat(v),a,d])
print('muzik [video, muzik, panjang]:',G); mu=np.zeros((N+SR,2)); xf=int(.014*SR)
for v,a,d in G:
    i,j,n=int(v*SR),max(0,int((a-F)*SR)),int(d*SR); p=min(xf,i,j); s=m[j-p:j+n+xf].copy(); f=np.ones(len(s)); f[:p]=np.linspace(0,1,p); f[-xf:]=np.linspace(1,0,xf); e=min(len(mu),i-p+len(s)); mu[i-p:e]+=(s*f[:,None])[:e-i+p]
mu=mu[:N]; lo=sosfilt(butter(2,130/(SR/2),output='sos'),mu,axis=0); mu=mu-.5*lo; hi=sosfilt(butter(1,2600/(SR/2),'high',output='sos'),mu,axis=0); mu=mu+.55*hi   # kurangkan sub, tambah kilau supaya kedengaran di telefon
X,Y,V=[0,b1-.4,b1],[-3,-1,0],[.7,.55,0]
for i in Z.get('perlahan',[]): p,q=M[i]['t0'],M[i]['t1']; X+=[p-.2,p+.2,q-1,q]; Y+=[0,-3,-2,0]; V+=[0,.65,.55,0]
X+=[BB[-1]['t0']-.1,BB[-1]['t0'],T]; Y+=[0,1.5,1.5]; V+=[0,0,0]; o=np.argsort(X,kind='stable'); g=np.interp(t,np.array(X)[o],np.array(Y)[o]); gelap=np.interp(t,np.array(X)[o],np.array(V)[o])[:,None]
lp=sosfilt(butter(2,1300/(SR/2),output='sos'),mu,axis=0); mu=(mu*(1-gelap)+lp*gelap*1.15)*db(g)[:,None]; mu*=db(-17+Z.get('kuat',0)-rms(mu[int(b1*SR):int((akhir if akhir>b1 else T-1)*SR)]))
# ---------- kesan ----------
fx=np.zeros((N+3*SR,2))
def taruh(y,s,g=0,pan=0): y=np.stack([y*(1-max(0,pan)),y*(1+min(0,pan))],1); i=max(0,int(s*SR)); e=min(len(fx),i+len(y)); fx[i:e]+=y[:e-i]*db(g)
def kekunci(besar=0,naik=0):   # suis mekanikal
    x=x_(.16); f=(150 if besar else 230)*(1+.06*rng.normal())
    if naik: return norm(band(rng.normal(0,1,len(x)),2400,8000)*np.exp(-x/.005)+.25*np.sin(2*np.pi*f*1.5*x)*np.exp(-x/.015),.6)
    return norm(band(rng.normal(0,1,len(x)),1800,7500)*np.exp(-x/.006)*.9+band(rng.normal(0,1,len(x)),400,1800)*np.exp(-x/.016)*.7+np.sin(2*np.pi*f*x)*np.exp(-x/.028)*(.9 if besar else .45),.6)
def tik(): x=x_(.04); return norm(band(rng.normal(0,1,len(x)),2500,9000)*np.exp(-x/.004),.4)
def pop(f=520,d=.1): x=x_(d); return np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-x/.012)))/SR)*np.exp(-x/.024)*np.minimum(1,x/.001)*.5
def desir(d=.62,p=.52,lo=350): x=x_(d); n=rng.normal(0,1,len(x)); u=x/d; e=np.where(u<p,(u/p)**2.4,((1-u)/(1-p))**1.7); return norm((band(n,lo,1500)*(1-u)+band(n,1400,6000)*(.3+u))*e,.55)
def loceng(*F):
    F=F or (1318.5,1975.5); y=np.zeros(int((.8+.075*len(F))*SR)); x=x_(.8)
    for i,f in enumerate(F): a=int(i*.075*SR); y[a:a+len(x)]+=(np.sin(2*np.pi*f*x)+.25*np.sin(2*np.pi*f*2.76*x)*np.exp(-x/.07))*np.exp(-x/.2)*np.minimum(1,x/.002)
    return norm(y,.35)
def coret(): x=x_(.3); return norm(band(rng.normal(0,1,len(x)),1500,6500)*np.sin(np.pi*x/.3)*(.6+.4*np.sin(2*np.pi*38*x)),.4)
def salah(): x=x_(.3); y=np.sign(np.sin(2*np.pi*150*x))*((x<.11)|((x>.15)&(x<.28))); return sosfilt(butter(2,1100/(SR/2),output='sos'),y)*np.minimum(1,x/.004)*np.minimum(1,(.3-x)/.02)*.3
def dentum(d=1.1): x=x_(d); return norm(np.sin(2*np.pi*np.cumsum(48+70*np.exp(-x/.05))/SR)*np.exp(-x/.32)+.25*band(rng.normal(0,1,len(x)),200,5000)*np.exp(-x/.09),.8)
def kilat(): x=x_(.6); n=rng.normal(0,1,len(x)); g=(rng.random(len(x)//240+1)>.35).repeat(240)[:len(x)]; return norm(band(n,900,7000)*np.exp(-x/.1)*(.4+.6*g),.5)
def boing(f=300,d=.34): x=x_(d); return norm(np.sin(2*np.pi*np.cumsum(f*(1+.55*x/d+.12*np.sin(2*np.pi*13*x)))/SR)*np.exp(-x/.11)*np.minimum(1,x/.004),.42)
def lompatan(f=330): x=x_(.16); y=np.sign(np.sin(2*np.pi*np.cumsum(f*(1+1.1*x/.16))/SR)); return sosfilt(butter(2,3200/(SR/2),output='sos'),y)*np.exp(-x/.07)*.22
def syiling(): x=x_(.34); y=np.where(x<.07,np.sign(np.sin(2*np.pi*988*x)),np.sign(np.sin(2*np.pi*1319*x))); return sosfilt(butter(2,5000/(SR/2),output='sos'),y)*np.exp(-np.maximum(0,x-.07)/.09)*.16
def padam(d=1.05): x=x_(d); f=520*np.exp(-x/.42)+45; y=np.sin(2*np.pi*np.cumsum(f)/SR)+.35*np.sin(4*np.pi*np.cumsum(f)/SR); return norm(y*np.minimum(1,x/.02)*(1-x/d)**.7,.42)
def hidup(d=.5): x=x_(d); f=110+620*(x/d)**1.8; return norm((np.sin(2*np.pi*np.cumsum(f)/SR)+.3*np.sin(4*np.pi*np.cumsum(f)/SR))*np.minimum(1,x/.03)*np.minimum(1,(d-x)/.08),.36)
def jatuh(): x=x_(.42); return norm(np.sin(2*np.pi*np.cumsum(64+110*np.exp(-x/.03))/SR)*np.exp(-x/.1)+.5*band(rng.normal(0,1,len(x)),180,1800)*np.exp(-x/.035),.75)
B={'boing':boing,'lompatan':lompatan,'syiling':syiling,'padam':padam,'hidup':hidup,'jatuh':jatuh,'pop':pop,'loceng':loceng,'coret':coret,'salah':salah,'dentum':dentum,'kilat':kilat,'desir':desir,'sapu':lambda:desir(.45,.6,900)}
def tekan(s,g,hujung): taruh(kekunci(1),s,g); taruh(pop(180,.16),s,g-6); taruh(kekunci(0,1),saat(hujung),g-5)
def taip(s,g,teks,sela=.17): [taruh(kekunci(c==' '),s+i*sela,g+(2 if c==' ' else 0),rng.uniform(-.35,.35)) for i,c in enumerate(teks)]
def ketik(s,g,n,laju): [taruh(kekunci(),s+i/laju,g,rng.uniform(-.2,.2)) for i in range(int(n))]
def tulis(s,g,n,laju): [taruh(tik(),s+i/laju,g,rng.uniform(-.2,.2)) for i in range(0,int(n),3)]
def nombor(s,g,n,sela=.17): [(taruh(kekunci(),s+j*sela,g,-.3+.1*j),taruh(pop(440*2**(j*3/12)),s+j*sela+.02,g-4)) for j in range(int(n))]
def naik(s,g,n,sela=.16): [taruh(pop(440*2**(i*2/12)),s+i*sela,g) for i in range(int(n))]
def tutup(s,g): taruh(kekunci(1),s-.02,g+1); taruh(kilat(),s+.02,g-7); taruh(loceng(1318.5,1661.2,1975.5,2637),s+.08,g-4); taruh(dentum(),s,g-5)
SIRI={'tekan':tekan,'taip':taip,'ketik':ketik,'tulis':tulis,'nombor':nombor,'naik':naik,'tutup':tutup}
for b in BB[1:]:   # automatik: desir setiap pertukaran babak, dentum setiap nombor langkah
    taruh(desir(),b['t0']-.33,J.get('desir',{}).get(b['id'],-2))
    if b.get('langkah'): taruh(dentum(.7),b['t0']+.12,-7); taruh(pop(300),b['t0']+.12,-4)
AUTO=[] if J.get('auto') is False else [[.02,'dentum',-6],[.03,'pop',-6,300],[T-1,'tutup',0]]   # pukulan pembuka dan butang Follow
for r in AUTO+J['kesan']:   # [masa, nama, dB, ...tetapan]
    s,n,g,*q=r
    if n in SIRI: SIRI[n](saat(s),g,*q)
    elif n in B: taruh(B[n](*q),saat(s),g)
    else: raise SystemExit(f'data/bunyi.json: kesan "{n}" tiada. Pilihan: {" ".join([*B,*SIRI])}')
fx=fx[:N]
# ---------- suara dan adunan ----------
if os.path.exists('assets/audio/suara.wav'):
    v=wave.open('assets/audio/suara.wav'); v=np.frombuffer(v.readframes(v.getnframes()),np.int16)/32768; v=np.pad(v,(0,max(0,N-len(v))))[:N]
    v=v+.35*sosfilt(butter(1,3200/(SR/2),'high',output='sos'),v); e=lfilter([1-np.exp(-1/(SR*.008))],[1,-np.exp(-1/(SR*.008))],np.abs(v)); th=.16; v=v*np.where(e>th,(th/np.maximum(e,1e-9))**.55,1); v*=db(-16)/np.sqrt(np.mean(v[np.abs(v)>.02]**2))
else: v=np.zeros(N); print('AMARAN: belum ada suara, campuran ini muzik dan kesan sahaja')
e=lfilter([1-np.exp(-1/(SR*.04))],[1,-np.exp(-1/(SR*.04))],np.abs(v)); e=np.minimum(1,e/.035); c=np.exp(-1/(SR*.22)); duk=np.minimum(1,np.maximum(lfilter([1-c],[1,-c],e),0)*1.15); MG=db(-16*duk)[:,None]
y=mu*MG+fx*(.62*db(-3*duk))[:,None]+v[:,None]; y*=np.interp(t,[T-.35,T],[1,0])[:,None]; y=np.tanh(y*1.1)/1.1; os.makedirs('kerja',exist_ok=True)
w=wave.open('kerja/adun.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close()
def lufs(f): o=subprocess.run(['ffmpeg','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.rsplit('Summary',1)[1]; return float(re.search(r'I:\s*(\S+)',o)[1]),float(re.search(r'Peak:\s*(\S+)',o)[1])
I,_=lufs('kerja/adun.wav'); subprocess.run(['ffmpeg','-v','error','-y','-i','kerja/adun.wav','-af',f'volume={-14-I+.5:.2f}dB,aresample=192000,alimiter=limit=0.70:attack=1:release=50:level=false,aresample=48000','-ar','48000','assets/audio/campuran.wav'],check=True)
bc=duk>.6; print('LUFS, puncak:',lufs('assets/audio/campuran.wav'),*(['| ketika bercakap: suara',round(rms(v[bc]),1),'muzik',round(rms((mu*MG)[bc]),1),'(sasaran: muzik 10-14 dB di bawah suara)'] if bc.any() else []))
