"""Bentuk mulut setiap bingkai daripada suara + masa perkataan.
  python3 tools/mulut.py <suara.mp3> <kata.json [[mula,habis,perkataan],...]> <keluar.json> [mula] [tempoh]
Keluar: {"fps":30,"M":[[bukaan, separuh lebar, gigi, kuat],...]} . Bentuk ikut huruf vokal, besar bukaan ikut kelantangan suara."""
import json,re,subprocess,sys,numpy as np
f,k,o=sys.argv[1:4]; T0=float(sys.argv[4]) if len(sys.argv)>4 else 0; K=json.load(open(k)); D=float(sys.argv[5]) if len(sys.argv)>5 else K[-1][1]+.6; FPS=30; SR=16000; X=8   # X = sampel setiap bingkai
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(T0),'-t',str(D),'-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').astype(float); n=int(round(D*FPS)); x=np.pad(x,(0,max(0,int(D*SR)+SR-len(x))))
V={'a':(.235,.19,.45),'e':(.13,.225,.8),'i':(.095,.245,1),'o':(.2,.135,.3),'u':(.12,.105,.2),'m':(.0,.18,0),'f':(.05,.2,1),'c':(.055,.2,.9)}   # bukaan, separuh lebar, gigi
EJA={'write':'rait','quick':'kuik','claude':'klod','follow':'folo','kilat':'kilat','ai':'eiai','save':'seiv','video':'vidio'}
S=np.tile(np.array([0,.18,.0]),(n*X,1))
for a,b,w in K:
    w=EJA.get(re.sub(r'\W','',w.lower()),re.sub(r'\W','',w.lower())); w=re.sub('ng|ny|sy|kh','c',w); U=[(V[c],1.) if c in 'aeiou' else (V['m'],.5) if c in 'mbp' else (V['f'],.4) if c in 'fv' else (V['u'],.35) if c=='w' else (V['c'],.32) for c in w] or [(V['c'],1.)]; W=sum(u[1] for u in U); t=a-T0
    for v,q in U:
        d=(b-a)*q/W; i,j=int(t*FPS*X),int((t+d)*FPS*X); S[max(0,i):max(0,min(n*X,j+1))]=v; t+=d
h=SR//(FPS*X); e=np.array([np.sqrt(np.mean(x[max(0,i*h-160):i*h+320]**2)) for i in range(n*X)]); e/=np.percentile(e[e>.01],88); g=np.clip(e,0,1.15)
kr=np.hanning(int(X*2.4)+2)[1:-1]; kr/=kr.sum(); L=lambda y:np.convolve(np.pad(y,(len(kr)//2,len(kr)-1-len(kr)//2),'edge'),kr,'valid')
bk=L(S[:,0]*(.45+.6*np.clip(g,0,1))*(g>.06)); lb=L(S[:,1]); gg=L(S[:,2]); M=[[round(float(bk[i*X+X//2]),3),round(float(lb[i*X+X//2]),3),round(float(gg[i*X+X//2]),2),round(float(L(g)[i*X+X//2]),2)] for i in range(n)]
json.dump({'fps':FPS,'M':M},open(o,'w')); print(n,'bingkai; mulut terbuka',sum(m[0]>.04 for m in M),'; bukaan terbesar',max(m[0] for m in M),'; korelasi dengan suara',round(float(np.corrcoef([m[0] for m in M],[m[3] for m in M])[0,1]),2))
