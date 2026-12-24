# Taman perumahan teres dua tingkat, jalan, lampu jalan, masjid di hujung
from alat import *
WAJA='../../drawbridge-terengganu/assets/'
def langsirnyala():
    # tingkap menyala: cahaya hangat di sebalik lipatan langsir
    m=cahayamuka('nyala',(1,.56,.22),1); N=m.node_tree.nodes; L=m.node_tree.links; tc=N.new('ShaderNodeTexCoord'); w=N.new('ShaderNodeTexWave'); w.bands_direction='X'; w.inputs['Scale'].default_value=2.6; w.inputs['Distortion'].default_value=1.4; L.new(tc.outputs['Object'],w.inputs['Vector']); r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=2.2; r.inputs[4].default_value=7.5; L.new(w.outputs['Fac'],r.inputs[0]); L.new(r.outputs[0],bsdf(m).inputs['Emission Strength']); return m
def bahan():
    B={}; B['bumbung']=[foto('clay_roof_tiles_02',.55,(.62,.50,.46),.25,1,1,val=.7),foto('clay_roof_tiles_02',.55,(.50,.40,.36),.35,1,1,val=.55)]
    B['dinding']=[foto('beige_wall_001',.5,c,.65,1,.6) for c in ((.72,.70,.64),(.66,.62,.52),(.60,.66,.66),(.74,.68,.60))]
    B['putih']=polos('putih',(.70,.69,.66),.55); B['gelap']=polos('besi',(.05,.05,.055),.4,.6); B['kaca']=polos('kacagelap',(.012,.016,.022),.06,0,Specular_IOR_Level=.7); B['simen']=foto('concrete_wall_008',.4,(.55,.55,.53),.3,1,.5); B['bingkai']=polos('bk',(.30,.29,.27),.4,.6)
    B['nyala']=langsirnyala(); B['samar']=cahayamuka('samar',(1,.62,.30),.25); return B
def rumah(B,x,y,arah,seed,nyala=False,serambi=False):
    # hadapan rumah menghala -y (tempatan); lebar 6.4, dalam 10
    r=random.Random(seed); I=bpy.data.objects.new('rumah',None); link(I); L=[]; W=6.4; dd=r.choice(B['dinding']); bb=r.choice(B['bumbung'])
    def k(lo,hi,m,bev=0): o=kotak('r',lo,hi,m,bev,2); o.parent=I; L.append(o); return o
    k((-W/2,0,0),(W/2,10,6.0),dd); P=[(-.62,5.5),(-.62,6.02),(5,8.46),(10.62,6.02),(10.62,5.5)]; o=jar('pemisah',[(-W/2+dx,a,b) for dx in (-.08,.08) for a,b in P],[(0,1,2,3,4),(9,8,7,6,5)]+[(j,j+5,(j+1)%5+5,(j+1)%5) for j in range(5)],B['simen']); o.parent=I; k((-W/2-.08,-.12,0),(-W/2+.08,0,5.6),B['simen']); k((-W/2,-.05,2.85),(W/2,.0,3.05),B['putih'])
    # bumbung pelana, rabung selari jalan
    e=.55; v=[(-W/2,-e,5.75),(W/2,-e,5.75),(W/2,5,8.15),(-W/2,5,8.15),(-W/2,10+e,5.75),(W/2,10+e,5.75)]; o=jar('bumbung',v,[(0,1,2,3),(3,2,5,4)],bb); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.14; o.parent=I; k((-W/2,-e-.03,5.60),(W/2,-e+.05,5.80),B['putih'])
    # anjung kereta
    k((-W/2+.1,-5.0,2.72),(W/2-.1,0,2.88),B['putih']); v=[(-W/2,-5.4,2.86),(W/2,-5.4,2.86),(W/2,-.0,3.75),(-W/2,-.0,3.75)]; o=jar('bumbunganjung',v,[(0,1,2,3)],bb); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.12; o.parent=I
    for sx in (-1,1): k((sx*(W/2-.35)-.15,-4.9,0),(sx*(W/2-.35)+.15,-4.6,2.75),B['putih'])
    k((-W/2,-6.4,.0),(W/2,0,.06),B['simen'])
    def tingkap(x0,x1,z0,z1,m,y=-.0):
        k((x0,y-.03,z0),(x1,y+.05,z1),m); 
        for a,b in ((x0-.06,x0),(x1,x1+.06),((x0+x1)/2-.03,(x0+x1)/2+.03)): k((a,y-.09,z0-.06),(b,y-.02,z1+.06),B['bingkai'])
        for a,b in ((z0-.06,z0),(z1,z1+.06)): k((x0-.06,y-.09,a),(x1+.06,y-.02,b),B['bingkai'])
        n=int((x1-x0)/.16)
        for i in range(1,n): xx=x0+(x1-x0)*i/n; k((xx-.008,y-.13,z0),(xx+.008,y-.115,z1),B['gelap'])
        k((x0-.15,y-.55,z1+.12),(x1+.15,y+.0,z1+.18),B['putih'])
    tingkap(-2.55,-.75,3.95,5.15,B['nyala'] if nyala else B['kaca']); tingkap(.75,2.55,3.95,5.15,B['kaca']); k((-2.4,-.05,.1),(-.1,.05,2.3),B['kaca']); k((.55,-.05,.1),(1.55,.05,2.25),foto('wood_planks',.8,(.4,.3,.22),0,1,.5) if 0 else B['bingkai']); tingkap(1.95,2.75,1.0,2.2,B['kaca'])
    # tembok dan pagar
    k((-W/2,-6.6,0),(-W/2+.9,-6.45,1.25),dd); 
    for i in range(34): xx=-W/2+.95+i*(W-1.05)/33; k((xx-.012,-6.55,.10),(xx+.012,-6.52,1.55),B['gelap'])
    for z in (.12,.8,1.5): k((-W/2+.9,-6.56,z),(W/2,-6.51,z+.04),B['gelap'])
    k((-W/2-.05,-6.6,0),(-W/2+.10,0,1.35),dd)
    if r.random()<.55: k((1.6,-.42,3.25),(2.45,-.08,3.80),B['putih'],.02)   # penyaman udara
    I.location=(x,y,0); I.rotation_euler.z=arah; return I
def lampu_jalan(B,x,y,sx,on=True,kuasa=260):
    paip('tiang',[(x,y,0),(x,y,6.2)],.055,B['gelap'],2); paip('lengan',[(x,y,6.15),(x+sx*.5,y,6.55),(x+sx*1.5,y,6.7)],.035,B['gelap'],8); kotak('kepala',(x+sx*1.6-.35,y-.12,6.62),(x+sx*1.6+.35,y+.12,6.74),B['gelap'],.02)
    if on:
        kotak('mata',(x+sx*1.6-.28,y-.08,6.60),(x+sx*1.6+.28,y+.08,6.62),cahayamuka('mj',(1,.70,.40),60)); l=lampu('lj','SPOT',(x+sx*1.6,y,6.55),kuasa,(1,.66,.36),(0,0,0),.12); l.data.spot_size=2.5; l.data.spot_blend=.8
def pokok(x,y,t,rot,seed=0):
    # satu model, disalin sebagai rujukan supaya jimat memori
    if 'POKOK' not in bpy.data.collections:
        k=bpy.data.collections.new('POKOK'); I,Me=model('ph/pachira_aquatica_01/pachira_aquatica_01.gltf'); Me.sort(key=lambda o:-o.dimensions.z)
        for o in Me[1:]: bpy.data.objects.remove(o,do_unlink=True)
        o=Me[0]; o.parent=None; bpy.context.view_layer.update(); w=o.matrix_world.copy(); P=[w@V(c) for c in o.bound_box]; g=V((sum(p.x for p in P)/8,sum(p.y for p in P)/8,min(p.z for p in P))); o.matrix_world=M.Translation(-g)@w; o['t']=max(p.z for p in P)-g.z
        for c in list(o.users_collection): c.objects.unlink(o)
        k.objects.link(o)
    k=bpy.data.collections['POKOK']; e=bpy.data.objects.new('pokok',None); link(e); e.instance_type='COLLECTION'; e.instance_collection=k; q=t/k.objects[0]['t']; e.scale=(q*1.15,q*1.15,q); e.location=(x,y,0); e.rotation_euler.z=math.radians(rot); return e
def masjid(B,x,y,skala=1,nyala=1.0):
    p=polos('masjid',(.72,.72,.70),.5); km=polos('kubah',(.10,.30,.36),.28,.35); I=bpy.data.objects.new('masjid',None); link(I); e=polos('emas',(.7,.5,.18),.3,1)
    def a(o): o.parent=I; return o
    a(kotak('m',(-14,-9,0),(14,9,7.5),p,.1)); a(kotak('m',(-15,-10,7.3),(15,10,7.9),p,.05)); a(putar('leher',[(6.6,7.8),(6.6,10.4),(6.9,10.5)],p,48))
    a(putar('kubah',[(6.7,10.4),(7.25,11.8),(7.2,13.4),(6.5,15.2),(5.2,16.8),(3.3,18.2),(1.5,19.2),(.35,20.1),(.08,20.8),(.05,22.2)],km,64)); g=a(putar('puncak',[(0,20.7),(.28,21.0),(0,21.3)],e,24))
    mn=[(1.7,0),(1.7,17),(2.5,17.3),(2.5,18.3),(1.45,18.4),(1.45,23),(2.1,23.3),(2.1,24.1),(1.15,24.2),(1.15,27.5),(1.5,27.7),(1.45,28.6),(1.0,30.0),(.4,31.2),(.06,32.2),(.05,33.6)]
    a(putar('menara',mn,p,32,(-19,0,0))); a(putar('kmenara',[(1.55,27.7),(1.5,28.6),(1.05,30.0),(.42,31.2),(.07,32.2)],km,32,(-19,0,0)))
    w=cahayamuka('tkm',(1,.80,.52),3.2*nyala)
    for i in range(9): xx=-12+i*3; a(kotak('t',(xx-.7,-9.06,1.2),(xx+.7,-9.0,5.6),w))
    for i in range(12): t=i/12*2*math.pi; o=a(kotak('t2',(-.45,-6.68,8.4),(.45,-6.62,10.0),w)); o.location=(6.66*math.sin(t),-6.66*math.cos(t),9.2); o.rotation_euler.z=t
    if nyala:
        for q,c in (((0,-13,1),(1,.9,.72)),((-19,-6,1),(.75,1,.85))): l=lampu('lm','SPOT',q,2600*nyala*skala**2,c,(math.radians(150 if q[0]==0 else 162),0,0),.4); l.data.spot_size=1.5; l.parent=I
    I.location=(x,y,0); I.scale=(skala,)*3; return I
def taman(malam=True,lampu_on=True,rumah_nyala=2,n=9,masjid_nyala=1.0,fajar=False):
    # jalan sepanjang +y; kiri menghadap +x, kanan menghadap -x
    B=bahan(); jl=foto('asphalt_floor',.35,(.40,.40,.42),0,1,.8,val=.55); rp=polos('rumput',(.045,.075,.025),.95); s=bpy.context.scene
    kotak('tanah',(-160,-40,-.3),(160,400,-.05),rp); kotak('jalan',(-3.6,-40,-.06),(3.6,150,0),jl); 
    for sx in (-1,1): kotak('kerb',(sx*3.6-.12,-40,-.05),(sx*3.6+.12,150,.12),B['simen']); kotak('bahu',(min(sx*3.7,sx*5.6),-40,-.05),(max(sx*3.7,sx*5.6),150,.04),rp)
    for i in range(0): kotak('garis',(-.06,-12+i*7,0.001),(.06,-9+i*7,.004),polos('cat',(.5,.5,.47),.7))
    for i in range(n):
        y=i*6.4
        rumah(B,-12.2,y,math.pi/2,i*3+1,nyala=(i==rumah_nyala)); rumah(B,12.2,y,-math.pi/2,i*5+2)
    for i,y in enumerate((2,21,40,58)): lampu_jalan(B,-4.5 if i%2 else 4.5,y,1 if i%2 else -1,lampu_on and i in (1,3))
    return B
