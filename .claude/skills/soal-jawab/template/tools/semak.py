"""python3 tools/semak.py <video.mp4>   ukuran, kelantangan, bingkai hitam/beku, lompatan luar jangka, dan helaian kerja/semak.jpg (2 gambar sesaat)"""
import subprocess as sp,sys,json,re,os,numpy as np
from concurrent.futures import ThreadPoolExecutor as E
V=sys.argv[1]; os.path.exists(V) or sys.exit(f'{V} belum ada'); D=json.load(open('data/masa.json')); C=[b['t0'] for b in D['BABAK']]+(json.load(open('data/potongan.json')) if os.path.exists('data/potongan.json') else []); R=lambda *a:sp.run(['ffmpeg','-hide_banner',*a],capture_output=True)
def bunyi(): s=R('-i',V,'-af','ebur128=peak=true','-vn','-f','null','-').stderr.decode().rsplit('Summary',1)[-1]; return 'bunyi: '+re.search(r'I:\s*(\S+)',s)[1]+' LUFS, puncak '+re.search(r'Peak:\s*(\S+)',s)[1]+' dBFS (sasaran -14, bawah -1)'
def beku(): s=R('-i',V,'-vf','blackdetect=d=0.05,freezedetect=n=0.0005:d=0.5','-an','-f','null','-').stderr.decode(); return 'hitam/beku: '+(', '.join(re.findall(r'(?:black_start|freeze_start)[:=] ?[\d.]+',s)) or 'tiada')
def lompat():
    x=np.frombuffer(R('-i',V,'-vf','scale=108:192,format=gray','-f','rawvideo','-').stdout,np.uint8).reshape(-1,192,108).astype('f4'); d=np.abs(np.diff(x,axis=0)).mean((1,2)); J=[(round((i+1)/60,2),round(float(d[i]),1)) for i in range(2,len(d)-2) if d[i]>5 and d[i]>4*np.median(np.r_[d[i-2:i],d[i+1:i+3]])]
    return f'{len(x)} bingkai; lompatan besar: '+(', '.join(f'{t}s'+(' (potongan)' if min(abs(t-c) for c in C)<.05 else ' (sejurus selepas potongan)' if any(0<t-c<.45 for c in C) else ' <- semak') for t,_ in J) or 'tiada')
def helai(): n=int(D['TAMAT']*2); R('-v','error','-y','-i',V,'-vf',f'fps=2,scale=150:-1,tile=15x{-(-n//15)}:padding=2','-frames:v','1','kerja/semak.jpg'); return 'lihat kerja/semak.jpg'
with E(4) as e: [print(f.result()) for f in [e.submit(g) for g in (bunyi,beku,lompat,helai)]]
