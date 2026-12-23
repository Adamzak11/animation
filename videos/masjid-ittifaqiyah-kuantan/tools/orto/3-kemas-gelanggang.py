# Buang sisa pondok lama daripada tekstur gelanggang (data/orto-tanah.jpg). Jalankan sekali selepas 2-gabung.py, dari folder projek.
import cv2, numpy as np
p='data/orto-tanah.jpg'; im=cv2.imread(p); X,Y=1613-160,2108-160   # penjuru kiri atas petak kerja
c=im[Y:Y+320,X:X+400].copy()
def klon(dst,src,r):
    q=c[src[1]-r[1]:src[1]+r[1],src[0]-r[0]:src[0]+r[0]].copy(); m=np.zeros(q.shape[:2],'u1'); cv2.ellipse(m,(r[0],r[1]),(r[0]-3,r[1]-3),0,0,360,255,-1); return cv2.seamlessClone(q,c,m,dst,cv2.NORMAL_CLONE)
c=klon((222,237),(262,287),(30,32)); c=klon((300,188),(330,235),(16,12))
L=c.copy(); cv2.line(L,(255,212),(288,122),(150,190,150),3,cv2.LINE_AA); c=cv2.addWeighted(cv2.GaussianBlur(L,(3,3),0),.75,c,.25,0)
im[Y:Y+320,X:X+400]=c; cv2.imwrite(p,im,[1,90])
