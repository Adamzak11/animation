"""Celoteh sementara untuk ujian dua watak (0 kredit): python3 tools/celoteh-sotong.py <suara.mp3> <keluar.wav>. Tulis kerja/celoteh.json (mula, tamat setiap suku kata) untuk gerak badan sotong."""
import json,sys,re,subprocess,wave,pathlib
import numpy as np
A=pathlib.Path(__file__).resolve().parents[1]; src=(A.parents[1]/'.claude/skills/kartun-kilat/template/tools/celoteh.py').read_text().split('L=[]')[0]
src=re.sub(r"D=json\.load.*?; rng=","rng=",src).replace("; SENG=float(sys.argv[1]) if len(sys.argv)>1 else 1.3; KELUAR=sys.argv[2] if len(sys.argv)>2 else 'assets/audio/celoteh.wav'","; SENG=1.3"); exec(src)
W['S']=dict(f0=355,k=1.2,g=.8); T=7.0; N=int(SR*T); out=np.zeros(N)
KATA=[(4.25,'ek'),(4.41,'ok'),(4.57,'ok'),(4.73,'ek'),(5.02,'ok'),(5.18,'ek'),(5.34,'ok'),(5.62,'ek'),(5.78,'ek')]
for i,(t,j) in enumerate(KATA): y=bunyi(j,W['S'],1.05-.012*i+(.14 if i>6 else 0)); a=int(t*SR); out[a:a+len(y)]+=y
out=out/np.abs(out).max()*.5; v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-t','3.95','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').astype(float); m=min(len(v),N); f=np.ones(m); f[-2400:]=np.linspace(1,0,2400); out[:m]+=v[:m]*f*.9
w=wave.open(sys.argv[2],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes()); json.dump([[t-.02,t+.15] for t,_ in KATA],open(A/'kerja/celoteh.json','w')); print(len(KATA),'suku kata')
