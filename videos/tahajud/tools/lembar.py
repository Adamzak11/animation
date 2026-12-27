import sys,glob,os
from PIL import Image,ImageDraw
F=sorted(glob.glob(sys.argv[1]+'/s*.png')); c=int(sys.argv[3]); w=int(sys.argv[4]); h=w*16//9; im=Image.new('RGB',(c*(w+4),-(-len(F)//c)*(h+4)))
for i,f in enumerate(F): im.paste(Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS),(i%c*(w+4),i//c*(h+4))); ImageDraw.Draw(im).text((i%c*(w+4)+6,i//c*(h+4)+4),os.path.basename(f)[1:3],fill='yellow')
im.save(sys.argv[2],quality=90)
