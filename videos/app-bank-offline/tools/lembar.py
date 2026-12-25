import sys,glob
from PIL import Image,ImageDraw
d,out,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); F=sorted(glob.glob(d+'/*.jpg')); W=340; H=604; im=Image.new('RGB',(n*(W+2),-(-len(F)//n)*(H+2)))
for i,f in enumerate(F): q=Image.open(f).resize((W,H),Image.LANCZOS); ImageDraw.Draw(q).text((5,5),f[-9:-4],fill='white'); im.paste(q,(i%n*(W+2),i//n*(H+2)))
im.save(out,quality=90); print(len(F),im.size)
