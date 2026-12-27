"""python3 tools/kemajuan.py [folder]   kemajuan render dan anggaran masa siap (waktu Malaysia)"""
import glob,os,sys,time,json
d=sys.argv[1] if len(sys.argv)>1 else 'renders/filem'; N=round(json.load(open('data/masa.json'))['TAMAT']*30); L=[os.path.getmtime(f) for f in glob.glob(d+'/*.jpg')]; now=time.time(); h=lambda x:time.strftime('%H:%M',time.gmtime(x+8*3600)); w=min(180,max(20,now-min(L))) if L else 180; r=sum(now-t<w for t in L)/w
print(f'{len(L)}/{N} bingkai, {r:.2f}/s, kini {h(now)}'+(f', bingkai siap {h(now+(N-len(L))/r)}, video siap dihantar kira-kira {h(now+(N-len(L))/r+300)}' if r else ', render tidak berjalan'))
