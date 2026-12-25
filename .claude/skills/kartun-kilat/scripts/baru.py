#!/usr/bin/env python3
"""Mulakan video kartun-kilat baharu daripada templat.
  python3 .claude/skills/kartun-kilat/scripts/baru.py <slug> [--dir videos]
"""
import argparse,glob,json,os,re,shutil,subprocess,sys,importlib.util
a=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument('slug'); a.add_argument('--dir',default='videos'); o=a.parse_args()
if not re.fullmatch(r'[a-z0-9-]+',o.slug): sys.exit('slug: huruf kecil, nombor dan sempang sahaja')
SK=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); AK=os.path.dirname(os.path.dirname(os.path.dirname(SK))); D=os.path.abspath(os.path.join(o.dir,o.slug))
if os.path.exists(D): sys.exit(f'{D} sudah ada, tidak ditulis ganti')
shutil.copytree(os.path.join(SK,'template'),D); [os.makedirs(os.path.join(D,d),exist_ok=True) for d in ('kerja','renders','boards/stills')]
json.dump({'name':o.slug,'private':True,'type':'module','dependencies':{'three':'0.188.0'}},open(os.path.join(D,'package.json'),'w'),indent=1)
L=[p for p in glob.glob(os.path.join(AK,'videos','*','node_modules','three')) if json.load(open(p+'/package.json'))['version']=='0.188.0']
if L: shutil.copytree(L[0],os.path.join(D,'node_modules','three'))
else: subprocess.run(['npm','i','--silent','--no-audit','--no-fund'],cwd=D,check=True)
K=[p for m,p in (('numpy','numpy'),('scipy','scipy'),('PIL','pillow')) if not importlib.util.find_spec(m)]
if K: subprocess.run([sys.executable,'-m','pip','install','-q',*K],check=True)
if not shutil.which('ffmpeg'): print('AMARAN: ffmpeg tiada')
if 'Inter Display' not in subprocess.run(['fc-list'],capture_output=True,text=True).stdout: print('AMARAN: fon Inter Display tiada (apt-get install fonts-inter); teks akan nampak lain')
print('projek:',D,'\ntukar: scene/skrip.js, scene/kad.js, scene/babak.js, data/bunyi.json, boards/frames.json')
