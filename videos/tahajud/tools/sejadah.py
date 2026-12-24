# Corak sejadah: gerbang mihrab, bingkai geometri dan bunga. Tiada gambar tempat suci, tiada tulisan.
from PIL import Image,ImageDraw,ImageFilter
import math,random
W,H=1400,2300; S=2
MER=(74,14,22); GEL=(38,8,14); EMAS=(196,150,72); KRIM=(222,200,160); HIJ=(24,58,46)
im=Image.new('RGB',(W*S,H*S),GEL); d=ImageDraw.Draw(im); q=lambda *a:[v*S for v in a]
def kot(m,c,w=0,col=None): d.rectangle(q(m,m,W-m,H-m),fill=col,outline=c,width=w*S)
kot(20,EMAS,6,GEL); kot(44,KRIM,3,MER)
# bingkai bintang lapan
def bintang(x,y,r,c1,c2):
    for k,c in ((0,c1),(math.pi/4,c1)): d.polygon([((x+r*math.cos(k+math.pi/4+i*math.pi/2))*S,(y+r*math.sin(k+math.pi/4+i*math.pi/2))*S) for i in range(4)],fill=c)
    d.ellipse(q(x-r*.42,y-r*.42,x+r*.42,y+r*.42),fill=c2)
n=13; dx=(W-220)/n; m=int((H-220)/dx); dy=(H-220)/m
for i in range(n+1):
    for y in (110,H-110): bintang(110+i*dx,y,34,EMAS if i%2 else KRIM,HIJ)
for j in range(m+1):
    for x in (110,W-110): bintang(x,110+j*dy,34,EMAS if j%2 else KRIM,HIJ)
kot(172,EMAS,5,HIJ); kot(196,KRIM,3,MER)
# gerbang
def gerbang(m,atas,col,garis=None,w=0):
    x0,x1=m,W-m; cx=W/2; ys=atas+520; P=[(x0,H-m),(x0,ys)]
    for i in range(61):
        t=i/60; x=x0+(cx-x0)*(1-math.cos(t*math.pi/2))**1.0; y=ys-(ys-atas)*(math.sin(t*math.pi/2))**1.15; P.append((x,y))
    P+=[(W-x,y) for x,y in reversed(P)]; Q=[(x*S,y*S) for x,y in P]; d.polygon(Q,fill=col)
    if garis: d.line(Q+[Q[0]],fill=garis,width=w*S,joint='curve')
for y in range(230,900,74):
    for x in range(230,W-200,74): d.ellipse(q(x-7,y-7,x+7,y+7),fill=EMAS); d.ellipse(q(x+30,y+30,x+44,y+44),fill=(120,40,40))
gerbang(262,300,EMAS); gerbang(276,322,MER,KRIM,3); gerbang(312,380,(58,11,18),EMAS,4)
# lampu gantung dan sulur
cx=W/2; d.line(q(cx,380,cx,640),fill=EMAS,width=5*S); d.polygon([(a*S,b*S) for a,b in ((cx-60,640),(cx+60,640),(cx+34,690),(cx+86,790),(cx+50,880),(cx-50,880),(cx-86,790),(cx-34,690))],fill=EMAS); d.ellipse(q(cx-34,740,cx+34,830),fill=KRIM); d.polygon([(a*S,b*S) for a,b in ((cx-30,880),(cx+30,880),(cx,940))],fill=EMAS)
def daun(x,y,a,r,c): d.polygon([((x+r*u*math.cos(a)-r*v*math.sin(a))*S,(y+r*u*math.sin(a)+r*v*math.cos(a))*S) for u,v in ((0,0),(.35,.22),(.7,.2),(1,0),(.7,-.2),(.35,-.22))],fill=c)
def bunga(x,y,r):
    for i in range(8): daun(x,y,i*math.pi/4,r,EMAS if i%2 else KRIM)
    d.ellipse(q(x-r*.25,y-r*.25,x+r*.25,y+r*.25),fill=MER)
for sx in (-1,1):
    P=[]
    for i in range(120): t=i/119; P.append(((cx+sx*(250+70*math.sin(t*9)))*S,(H-370-t*1250)*S))
    d.line(P,fill=EMAS,width=5*S,joint='curve')
    for i in range(6,119,9): x,y=P[i][0]/S,P[i][1]/S; daun(x,y,-math.pi/2+(.9 if i%2 else -.9),52,KRIM if i%2 else EMAS)
bunga(cx,H-620,120); bunga(cx,H-960,80); bunga(cx,H-330,70)
im=im.resize((W,H),Image.LANCZOS)
# tenunan: hingar halus ikut benang
random.seed(4); nz=Image.effect_noise((W,H),26).convert('L'); im=Image.blend(im,Image.composite(im,Image.new('RGB',(W,H),(20,8,10)),nz),.35).filter(ImageFilter.GaussianBlur(.7)); im.save('gambar/sejadah.png')
im.resize((350,575)).save('kerja/sej.jpg')
