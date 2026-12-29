"""python3 tools/kemajuan.py [folder]   kemajuan render dan anggaran masa siap (waktu Malaysia)"""
import glob,os,sys,time,json
d=sys.argv[1] if len(sys.argv)>1 else 'renders/filem'; N=round(json.load(open('data/masa.json'))['TAMAT']*60); S={f for p in glob.glob(d+'/jejak-*.json') for f in json.load(open(p))}; now=time.time(); h=lambda x:time.strftime('%H:%M',time.gmtime(x+8*3600)); L=[os.path.getmtime(f) for f in glob.glob(d+'/*.jpg')]; B=[t for t in L if now-t<180]; w=max(20,min(180,now-min(B))) if B else 180; r=len(B)/w
print(f'{len(S)}/{N} bingkai, {r:.2f}/s, kini {h(now)}'+(f', bingkai siap {h(now+(N-len(S))/r)}, dihantar kira-kira {h(now+(N-len(S))/r+420)}' if r else ', render tidak berjalan'))
