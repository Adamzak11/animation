import numpy as np,cv2,json
W,H=2800,2960;X0,N1,r=-62,70,.05
ld=lambda c:np.fromfile(f'topo/topo{c}_2800x2960.f32','f4').reshape(H,W,2)[::-1]
A=ld(0);B=ld(1);hz=np.maximum(A[...,0],0);hc=np.maximum(B[...,0],0)
u=json.load(open('ukur2.json'));f=892.9
e=X0+(np.arange(W)+.5)*r;n=N1-(np.arange(H)+.5)*r;E,N=np.meshgrid(e,n)
E=E.astype('f4');N=N.astype('f4');slope=.027*np.maximum(0,N+20);Z=hz-slope
def R(yaw,pit,rol):
    cy,sy,cp,sp=np.cos(yaw),np.sin(yaw),np.cos(pit),np.sin(pit);F=np.array([sy*cp,cy*cp,sp]);q=np.array([cy,-sy,0]);U=np.cross(q,F);c,s=np.cos(rol),np.sin(rol);return np.array([c*q+s*U,s*q-c*U,F])
out=[]
for k,t in zip(u['kamera'],('30.0','32.0','36.0')):
    p=np.array(k['p']);M=R(*p[3:]).astype('f4');im=cv2.imread(f'tt/g/{t}.png');dx,dy,dz=E-p[0],N-p[1],Z-p[2]
    q=[M[i,0]*dx+M[i,1]*dy+M[i,2]*dz for i in range(3)];ok=q[2]>2;u_=640+f*q[0]/np.where(ok,q[2],1);v_=360+f*q[1]/np.where(ok,q[2],1)
    ok&=(u_>4)&(u_<1275)&(v_>4)&(v_<715)
    ok&=~((u_>595)&(u_<685)&(v_>660)&(v_<695)) # tera air
    img=cv2.remap(im,u_.astype('f4'),v_.astype('f4'),cv2.INTER_CUBIC)
    # halangan: susur sinar ke kamera, 0.25 m setiap langkah, sampai lebih tinggi daripada 19 m
    hs=hc.copy();hs[B[...,1]==9999]=0
    vis=ok.copy();D=np.sqrt(dx*dx+dy*dy);ux,uy=-dx/D,-dy/D;sl=-dz/D
    for s in np.concatenate([np.arange(.5,6,.25),np.arange(6,26,.6)]):
        x=(E+ux*s-X0)/r-.5;y=(N1-(N+uy*s))/r-.5
        ho=cv2.remap(hs,x.astype('f4'),y.astype('f4'),cv2.INTER_NEAREST,borderValue=0)
        vis&=~(ho>hz+sl*s+.12)
    dist=np.sqrt(D*D+dz*dz);w=np.where(vis,(np.abs(dz)/dist)/(dist**2)*1e4,0).astype('f4')
    out.append((img,w));cv2.imwrite(f'topo/o{t}.jpg',cv2.resize(img*(vis[...,None]),(933,987),interpolation=cv2.INTER_AREA))
np.savez('topo/o.npz',img=np.stack([o[0] for o in out]),w=np.stack([o[1] for o in out]))
