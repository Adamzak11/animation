# Laluan dron 46 s pada 60 fps, dikunci pada rentak muzik -> data/laluan.json (satu baris setiap bingkai)
import json, numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.ndimage import gaussian_filter1d
FPS=60; N=46*FPS; t=np.arange(N)/FPS; dram=np.array(json.load(open('data/rentak.json'))['dram'])[:N]
MIN=(-35.9,-9.0)
# masa, kamera (timur, utara, tinggi), sasaran pandang, fov
K=[(0,(-69,-32,1.7),(-36,-11,7),60),(2.5,(-64,-29.5,1.9),(-36,-10.5,8),62),(4,(-61.5,-29.5,4.2),(-36,-10,9),64),(5.2,(-64,-36,13),(-31,-9,6),64),(6.4,(-72,-48.5,25),(-26,-7,3),62),(7.3,(-75.5,-53.5,29.6),(-24,-5,3),60),(8,(-76,-54.6,30.2),(-24,-5,3),59),
(8.8,(-68,-53.5,25.5),(-26,-7,4),68),(9.8,(-45,-54,15.5),(-27,-8,5),76),(10.8,(-17,-59,19),(-24,-7,4),72),(11.8,(9,-61,30),(-20,-6,2),64),(12.8,(24,-57.5,36.5),(-19,-5,2),60),(13.6,(25,-53,34),(-22,-10,1),62),
(14.4,(9,-46,21),(-30,-25,2),72),(15.2,(-14,-36.5,8),(-44.5,-23,2.2),80),(15.75,(-31,-27.8,4),(-60,-18,2.5),82),(16.2,(-44.4,-22.6,2.7),(-75,-20,5),80),(16.7,(-55.5,-20.5,3.6),(-80,-46,8),77),(17.2,(-63,-25.5,3.6),(-52,-60,9),73),(17.7,(-65.5,-31.5,2.9),(-40,-20,6.5),66),(18.4,(-64.6,-33,2.5),(-38,-16.5,7.5),62),(20,(-61.3,-33.2,2.3),(-37.5,-15,8),60),
(21.2,(-60,-34,5.2),(-36.5,-12,9),60),(22.6,(-55.5,-31,12.5),(-35.9,-9,11.5),60),(24,(-47.5,-26.5,18.2),(-35.9,-9,14.5),57),(25.4,(-37,-24.5,19.2),(-35.9,-9,16),51),(26.7,(-27.6,-17.5,18.1),(-35.9,-9,16.9),46),(28,(-24.6,-8,17.3),(-35.9,-9,17.2),44),
(28.5,(-23.6,-6.4,16.4),(-19.5,-19,12),66),(29.2,(-15.5,-7.5,11.4),(2,-22,4),80),(30,(-3.5,-15.2,8),(14,-33,2.6),82),(30.8,(8,-26.2,6),(24,-41,2),80),(31.4,(16.6,-34.4,5.7),(34,-53,3),78),(32,(26,-43.5,6.6),(47,-66,5),74),(32.7,(37,-54.5,11.5),(32,-85,6),70),(33.3,(44.5,-61.5,16),(-5,-52,2),64),(34,(47.5,-64.5,18),(2,-20,2),60),
(34.7,(43,-61,14.8),(-2,-20,2.5),70),(35.6,(26.5,-49.5,8),(-22,-16,4),80),(36.5,(5,-40.5,4.6),(-34,-11,7),80),(37.3,(-10,-33.5,3.6),(-35.5,-9.5,9),74),(38,(-16.5,-29.5,4.2),(-35.9,-9,10.5),68),
(38.8,(-14,-28,8.5),(-35.9,-9,11),68),(39.4,(-3.5,-21,15.5),(-35.9,-9,10.5),64),(40.2,(9,-9.5,21),(-35.5,-9,10),60),(42,(23,6.5,26),(-34,-9,9.6),56),(44,(31.5,16.5,28.5),(-33,-9,9.4),54),(46,(34.5,20,29.3),(-33,-9,9.3),53.5)]
kt=np.array([k[0] for k in K],float); P=np.array([k[1] for k in K],float); L=np.array([k[2] for k in K],float)
S=CubicSpline(kt,P,bc_type=((1,[1.6,.8,0]),(1,[.8,.9,.1]))); p=S(t)
d=L-P; yaw=np.unwrap(np.arctan2(d[:,0],d[:,1])); pit=np.arctan2(d[:,2],np.hypot(d[:,0],d[:,1]))
y=PchipInterpolator(kt,yaw)(t); q=PchipInterpolator(kt,pit)(t); y=gaussian_filter1d(y,7,mode='nearest'); q=gaussian_filter1d(q,7,mode='nearest'); f=gaussian_filter1d(PchipInterpolator(kt,[k[3] for k in K])(t),6,mode='nearest')
# semasa mengelilingi kubah dan di penghujung, pandangan dikira terus dari kamera ke sasaran supaya menara kekal di tengah
T=PchipInterpolator(kt,L)(t)-p; w=np.clip(np.minimum((t-20)/1.5,(28.1-t)/.35),0,1)+np.clip((t-38)/1.2,0,1); w=gaussian_filter1d(w,5)
y2=np.arctan2(T[:,0],T[:,1]); y2=y+(y2-y+np.pi)%(2*np.pi)-np.pi; y=y*(1-w)+y2*w; q=q*(1-w)+np.arctan2(T[:,2],np.hypot(T[:,0],T[:,1]))*w
v=np.gradient(p,1/FPS,axis=0); a=np.gradient(v,1/FPS,axis=0); right=np.stack([np.cos(y),-np.sin(y)],1); al=(a[:,:2]*right).sum(1); sp=np.linalg.norm(v,axis=1)
roll=-np.degrees(np.arctan(gaussian_filter1d(al,14)/32))*.9 - np.degrees(np.gradient(y,1/FPS))*.045; roll=gaussian_filter1d(np.clip(roll,-21,21),8)
# hentakan dram: tolakan fov kecil dan gegaran halus pada titik besar
big=np.zeros(N)
for tt,g in ((8,1),(18,.8),(20,.5),(28,1),(34,.8),(38,.7),(40,1)): big+=g*np.where(t>=tt,np.exp(-(t-tt)*4.5),0)
act=np.interp(t,[0,7.9,8,20,20.5,27.9,28,40,41,46],[.15,.2,1,1,.15,.2,1,1,.2,0]); f=f+dram*act*.9+big*2.6
nz=lambda s:sum(np.sin(2*np.pi*fr*t+s*7.3*i+s)*w for i,(fr,w) in enumerate(((5.3,.5),(8.9,.3),(13.7,.2)),1)); sh=.05*np.clip(sp/30,0,1)+.55*big+.06*dram*act
y+=np.radians(nz(1)*sh*.55); q+=np.radians(nz(2)*sh*.7); roll+=nz(3)*sh*.9
# suasana
I=lambda xs,ys:np.interp(t,xs,ys); sm=lambda x:x*x*(3-2*x)
M=['petang','ribut','reda','senja']; mx=I([13,15],[0,1]); mx=np.where(t>=20,1+sm(I([20,22.6],[0,1])),sm(mx)); mx=np.where(t>=28,2+sm(I([28,30.6],[0,1])),mx)
tau=np.maximum(t-8,0); wave=30*tau+45*tau**2+14*tau**3+900*np.maximum(tau-1.7,0)**3; wave=np.where(wave>6000,1e5,wave)
scanH=np.where(t<5,.2+19.5*sm(np.clip((t-.2)/4.8,0,1)),19.7+(t-5)*60); scanH=np.where(t>7,1e4,scanH)
def kilat(tt):
    u=t-tt; return np.where(u<0,0,np.where(u<.06,1,np.exp(-(u-.06)/.2)))*(u<1.2)
b1,b2=kilat(18),kilat(19.5)*.75; far=kilat(15)*.45
R=dict(cam=p,yaw=y,pitch=q,roll=roll,fov=f,mx=mx,wave=wave,scanH=scanH,langit=I([8.2,11.2],[0,2]),rain=sm(I([14.1,15.2],[0,1]))*(1-sm(I([20,21.3],[0,1]))),drops=.85*sm(I([14.7,15.6],[0,1]))*(1-sm(I([21,24],[0,1]))),
 wet=sm(I([13.9,15.4],[0,1]))*np.interp(t,[0,20,28,30,33.5,46],[1,1,.6,.5,0,0]),b1=b1,b2=b2,far=far,cerah=gaussian_filter1d(I([0,27.8,28.6,32.6,34,46],[1,1,1.13,1.13,1.04,1.04]),12),naik=sm(I([0,.5],[0,1])),wind=I([0,13,15,20,23,46],[.5,.6,2,2,.7,.5]))
row=[[round(float(z),5) for z in np.concatenate([np.atleast_1d(R[k][i]) for k in R])] for i in range(N)]
json.dump({'fps':FPS,'kunci':['e','n','z']+list(R)[1:],'mood':M,'data':row},open('data/laluan.json','w'),separators=(',',':'))
# semakan: halaju, putaran, jarak dari bangunan (peta tinggi) dan halangan
import cv2; hm=cv2.imread('data/ao.png')[:,:,0]/255*20; H,W=hm.shape; bad=[]
OB=[(-35.9,-9,3.0,18.4)]+[(x,n,2.6,8.6) for x,n in ((-34,-45.9),(-24.4,-42.2),(-6.7,-46.6),(28.1,-57.7),(47.4,-22.2),(-65.1,-48.8),(-71,-60.7),(37,-68.1),(1.5,-59.2))]+[(-42.2,-18.5,1.6,4.4),(41.4,-4.4,8,9.8),(-32.6,27.4,4,5),(-53.3,13.3,.6,8.6),(-57,-16.3,.6,8.6),(-65.1,-45.9,.6,8.6),(-45.8,-27.2,2.2,2.6),(-42.2,-36.9,2.8,4)]
mn=9
for i in range(N):
    e,n,z=p[i]; u,vv=int((e+62)/140*W),int((70-n)/148*H)
    if 3<u<W-3 and 3<vv<H-3:
        r=int(1.2/140*W); g=hm[max(0,vv-r):vv+r,max(0,u-r):u+r].max(); c=z-g; mn=min(mn,c); 
        if c<1.3: bad.append((round(t[i],2),'permukaan',round(c,2)))
    for o in OB:
        if np.hypot(e-o[0],n-o[1])<o[2]+.5 and z<o[3]+.4: bad.append((round(t[i],2),'halangan',o[:2]))
    if z<1.2: bad.append((round(t[i],2),'rendah',z))
print('jarak minimum',round(mn,2),'halaju maks',sp.max().round(1),'pada',t[sp.argmax()].round(2),'pusingan maks deg/s',np.degrees(abs(np.gradient(y,1/FPS))).max().round(),'roll',roll.min().round(),roll.max().round()); print('langgar',len(bad),bad[::6][:20]); print('halaju',' '.join(f'{int(s)}:{sp[int(s*60)]:.0f}' for s in range(46)))
