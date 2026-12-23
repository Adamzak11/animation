# python3 tools/kabur.py <folder asal> <folder keluar>   kabur zum pada bingkai sentakan (nisbah fov daripada scene/sentak.mjs)
import sys,json,subprocess,glob,os,shutil,numpy as np,cv2
src,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True)
js="""import {sentak} from './scene/sentak.mjs'; import fs from 'fs'; const L=JSON.parse(fs.readFileSync('data/laluan.json')),o={}; for(let n=355;n<605;n++){const s=n<360?n:n>=420?n+60:0; let r; if(s) r=L.data[s]; else {const u=(n-360)/60,a=u*u,b=a*u; r=L.data[Math.floor(360*(2*b-3*a+1)+480*(3*a-2*b)+60*(b-2*a+u)+60*(b-a))];} r=Object.fromEntries(L.kunci.map((k,j)=>[k,r[j]])); o[n]=sentak(n,r)?.fov??r.fov;} console.log(JSON.stringify(o))"""
F={int(k):np.tan(np.radians(v/2)) for k,v in json.loads(subprocess.run(['node','--input-type=module','-e',js],capture_output=True,text=True,check=True).stdout).items()}; n=0
for f in sorted(glob.glob(src+'/*.jpg')):
    i=int(f[-9:-4]); z=np.log(F[i-1]/F[i])*.6 if i-1 in F and i in F else 0; z=float(np.clip(z,-.32,.32)); g=f'{out}/{i:05d}.jpg'
    if abs(z)<.008: shutil.copyfile(f,g); continue
    a=(cv2.imread(f).astype('f4')/255)**2.2; h,w=a.shape[:2]; m=max(8,min(90,int(abs(z)*1100/3))); s=np.zeros_like(a)
    for u in np.linspace(0,1,m): c=np.exp(abs(z)*u); s+=cv2.warpAffine(a,np.float32([[c,0,w/2*(1-c)],[0,c,h/2*(1-c)]]),(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    cv2.imwrite(g,((s/m)**(1/2.2)*255).round().clip(0,255).astype('u1'),[cv2.IMWRITE_JPEG_QUALITY,96]); n+=1; print(i,round(z,3),m,end=' | ')
print('dikaburkan',n)
