import numpy as np,cv2,json
from scipy import ndimage as nd
OUT='/home/user/animation/videos/masjid-ittifaqiyah-kuantan/data/'
W,H=2800,2960;X0,N1,r=-62,70,.05
ld=lambda c:np.fromfile(f'topo/topo{c}_2800x2960.f32','f4').reshape(H,W,2)[::-1]
A=ld(0);B=ld(1);hz=np.maximum(A[...,0],0);hc=np.maximum(B[...,0],0);idm=A[...,1].astype(int)
o=np.load('topo/o.npz');I=o['img'].astype('f4');w=o['w']
e=X0+(np.arange(W)+.5)*r;n=N1-(np.arange(H)+.5)*r;E,N=np.meshgrid(e,n)
pix=lambda p:[(p[0]-X0)/r,(N1-p[1])/r]
T=json.load(open('ukur2.json'))['titik'];car=(B[...,1]==9999)
el=lambda m:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(m/r)*2+1,)*2)
dil=lambda m,s:cv2.dilate(m.astype('u1'),el(s))>0
ero=lambda m,s:cv2.erode(m.astype('u1'),el(s))>0
def fill(img,ok): # isi lubang daripada piramid, lancar
    im,m=img*ok[...,None],ok.astype('f4');P=[(im,m)]
    while min(P[-1][1].shape)>4: a,b=P[-1];P.append((cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),cv2.resize(b,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)))
    c=P[-1][0]/np.maximum(P[-1][1],1e-4)[...,None]
    for a,b in P[-2::-1]: c=cv2.resize(c,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_CUBIC);k=np.clip(b,0,1)[...,None];c=np.where(k>.02,a/np.maximum(b,1e-4)[...,None]*k+c*(1-k),c)
    return np.clip(c,0,255)
def pick(ok): # bingkai terbaik bagi setiap titik, sempadan dilembutkan
    q=np.stack([cv2.GaussianBlur(np.where(ok[i],w[i],0),(0,0),6)*ok[i] for i in range(3)])**6;s=q.sum(0);return (I*q[...,None]).sum(0)/np.maximum(s,1e-9)[...,None],s>1e-7
# --- bumbung
roof=(hz>1.9);lab,cnt=nd.label(ero(roof,.0) if 0 else roof);R=np.zeros((H,W,3),'f4');M=np.zeros((H,W),'f4')
ids,num=np.unique(idm[roof&(E>-32)&(E<62)&(N>-60)&(N<62)&~((E>46)&(N>20))],return_counts=True)
ok=(w>0);tank=dil(np.hypot(E-T['tank2'][0],N-T['tank2'][1])<1.3,.3)|dil(np.hypot(E-T['tank3'][0],N-T['tank3'][1])<1.3,.3)
for i,c in zip(ids,num):
    if c<400: continue
    m=(idm==i)&roof;ys,xs=np.where(m);s=np.s_[max(ys.min()-30,0):ys.max()+30,max(xs.min()-30,0):xs.max()+30];mm=m[s];core=ero(mm,.28)&~tank[s]
    im,g=[z for z in pick_s(s,core)] if 0 else (None,None)
    q=np.stack([cv2.GaussianBlur(np.where(ok[k][s]&core,w[k][s],0),(0,0),6)*(ok[k][s]&core) for k in range(3)])**6;t=q.sum(0);good=t>1e-7
    cov=good.sum()/mm.sum()
    if cov<.25: continue
    im=(I[(slice(None),)+s]*q[...,None]).sum(0)/np.maximum(t,1e-9)[...,None]
    fl=fill(im,ero(good,.05));R[s][mm]=fl[mm];M[s][mm]=1
R=fill(R,M>0)
# --- tanah
comp=np.zeros((H,W),'u1');px=lambda a,b:((a-790)*.148,(650-b)*.148)
cv2.fillPoly(comp,[np.array([pix(px(*p)) for p in [(478,425),(560,440),(1200,528),(1072,1066),(457,910),(400,800)]],'i4')],1);comp=comp>0
court=np.zeros((H,W),'u1');cv2.fillPoly(court,[np.array([pix(T[k]) for k in ('courtNW','courtNE','courtSE','courtSW')],'i4')],1);court=court>0
bad=dil(car,.75)|dil(hz>.35,.6)
G0=np.stack([(w[i]>0)&~bad for i in range(3)])
g,gok=pick(G0);lab_=cv2.cvtColor(np.clip(g,0,255).astype('u1'),cv2.COLOR_BGR2LAB).astype('f4')
gok&=comp;lot=comp&~dil(court,.4)
# latar kelabu/tanah sahaja: buang motosikal, orang, pokok, bayang
L,a_,b_=lab_[...,0],lab_[...,1]-128,lab_[...,2]-128
odd=(L<100)|(a_<-9)|(b_<-17)|(L>222)|(a_>30)
loc=cv2.GaussianBlur(np.where(gok&lot&~odd,L,0),(0,0),50)/np.maximum(cv2.GaussianBlur((gok&lot&~odd).astype('f4'),(0,0),50),1e-3)
odd|=(L<loc-34)|(L>loc+42)
odd|=(N>8)&(E>-27)&~((E>9)&(N<16)&(hz<.3)&(a_>-3))
odd=lot&dil(cv2.morphologyEx((odd&lot).astype('u1'),cv2.MORPH_OPEN,el(.08))>0,.3);gl=gok&lot&~odd
gl=cv2.morphologyEx(gl.astype('u1'),cv2.MORPH_OPEN,el(.4))>0;print('tanah sah',(gl&lot).sum()/lot.sum())
med=np.median(g[gl],0);LOT=fill(g,gl);dd=nd.distance_transform_edt(~gl[::4,::4])*4*r;dd=cv2.resize(dd.astype('f4'),(W,H))
k=np.clip((dd-1.5)/6,0,1)[...,None];LOT=LOT*(1-k)+med*k
# gelanggang: buang kereta dan bangsal, isi ikut warna jalur kuning/hijau berasingan
hs=cv2.cvtColor(np.clip(g,0,255).astype('u1'),cv2.COLOR_BGR2HSV);yel=(hs[...,0]>12)&(hs[...,0]<33)&(hs[...,1]>110);grn=(hs[...,0]>36)&(hs[...,0]<85)&(hs[...,1]>60);
I2=np.zeros((H,W),'u1');cen=np.mean([T[k][:2] for k in ('courtNW','courtNE','courtSE','courtSW')],0)
def ins(d): return [pix([T[k][0]+(cen[0]-T[k][0])*d/np.hypot(cen[0]-T[k][0],cen[1]-T[k][1]),T[k][1]+(cen[1]-T[k][1])*d/np.hypot(cen[0]-T[k][0],cen[1]-T[k][1])]) for k in ('courtNW','courtNE','courtSE','courtSW')]
cv2.fillPoly(I2,[np.array(ins(2.1),'i4')],1);inn=(I2>0)
sh=np.zeros((H,W),'u1');cv2.fillPoly(sh,[np.array([pix(T[k]) for k in ('sr1','sr2','sr3','sr4')],'i4')],1);cok=gok&court&~dil(car,.9)&~dil(sh,3.2)&~((L>205)&~yel&dil(sh,7))
C1=fill(g,cok&~inn&yel);C2=fill(g,cok&ero(inn,.15)&(L>95));K=np.where(inn[...,None],C2,C1)
s=cv2.GaussianBlur(court.astype('f4'),(0,0),2)[...,None];GND=LOT*(1-s)+K*s
gm=cv2.GaussianBlur(ero(comp,.5).astype('f4'),(0,0),14)
cv2.imwrite(OUT+'orto-tanah.jpg',GND[::1].astype('u1'),[1,88]);cv2.imwrite(OUT+'orto-bumbung.jpg',R.astype('u1'),[1,90])
# --- teduhan: pecahan langit yang nampak (16 arah)
q=2;h1=cv2.resize(hc,(W//q,H//q),interpolation=cv2.INTER_AREA);rr=r*q;hh,ww=h1.shape;yy,xx=np.mgrid[:hh,:ww].astype('f4')
def sky(z):
    v=np.zeros_like(z)
    for k in range(16):
        a=k*np.pi/8+.1;mx=np.zeros_like(z)
        for d in (.15,.3,.5,.8,1.2,1.7,2.4,3.3,4.5,6,8,11,15,20): mx=np.maximum(mx,(cv2.remap(h1,(xx+np.cos(a)*d/rr).astype('f4'),(yy+np.sin(a)*d/rr).astype('f4'),cv2.INTER_LINEAR,borderValue=0)-z)/d)
        v+=1-mx/np.sqrt(1+mx*mx) # 1-sin(h)
    return v/16
top=sky(h1);cov=(cv2.resize(hz,(W//q,H//q),interpolation=cv2.INTER_AREA)>1.9)|(cv2.resize(car.astype('f4'),(W//q,H//q))>.5)
op=1-cov.astype('f4');und=np.where(cov,.06+.5*cv2.GaussianBlur(op,(0,0),1.1/rr)+.3*cv2.GaussianBlur(op,(0,0),3/rr),top)
AO=np.stack([np.clip(h1/20,0,1),cv2.GaussianBlur(np.clip(und,0,1),(0,0),1),np.clip(top,0,1)],-1) # BGR
cv2.imwrite(OUT+'ao.png',(AO*255).astype('u1'));mk=np.stack([np.zeros_like(gm),gm,M],-1);cv2.imwrite(OUT+'orto-topeng.png',cv2.resize((mk*255).astype('u1'),(W//2,H//2),interpolation=cv2.INTER_AREA))
f=lambda x:cv2.resize(x.astype('u1'),(700,740),interpolation=cv2.INTER_AREA);cv2.imwrite('topo/o4.jpg',np.hstack([f(GND),f(R),f(cv2.resize(AO*255,(W,H)))]))
