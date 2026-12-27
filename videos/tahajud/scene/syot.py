# Semua syot. Guna: python syot.py <nombor> <lebar> <spp> <folder>
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from alat import *; import bilik as BL; from bilik import *; from orang import orang; import wuduk as WD; import taman as TM
n=int(sys.argv[1]); W=int(sys.argv[2]); SPP=int(sys.argv[3]); OUT=sys.argv[4]; s=mula(); ev=1.0; look='AgX - Medium High Contrast'
SJ=(.62,-1.18)
def kopiah(loc,rot=0):
    v=[];f=[];N_=72; rx,ry=.080,.100; prof=[(1.0,0),(1.015,.002),(1.02,.012),(1.015,.030),(1.0,.052),(.975,.068),(.93,.080),(.84,.089),(.68,.094),(.45,.096),(.2,.097),(.02,.097)]
    for k,h in prof:
        for i in range(N_): a=2*math.pi*i/N_; v.append((rx*k*math.cos(a),ry*k*math.sin(a),h))
    for j in range(len(prof)-1):
        for i in range(N_): i2=(i+1)%N_; f.append((j*N_+i,j*N_+i2,(j+1)*N_+i2,(j+1)*N_+i))
    f.append(tuple(range((len(prof)-1)*N_,len(prof)*N_)))
    m=polos('kopiah',(.80,.78,.72),.85,Sheen_Weight=.3); N=m.node_tree.nodes; L=m.node_tree.links; vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=620; tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],vo.inputs['Vector']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.4; bp.inputs['Distance'].default_value=.0015; L.new(vo.outputs['Distance'],bp.inputs['Height']); L.new(bp.outputs[0],bsdf(m).inputs['Normal'])
    o=jar('kopiah',v,f,m,True); o.modifiers.new('s','SOLIDIFY').thickness=.002; o.modifiers.new('ss','SUBSURF').render_levels=2; o.location=loc; o.rotation_euler=(math.radians(3),0,math.radians(rot)); return o
def tasbih(loc,rot=0,nb=33,seed=3):
    kb=polos('manik',(.11,.045,.018),.28,Coat_Weight=.5); P=[]; random.seed(seed)
    for i in range(400): t=i/400*2*math.pi; r=.052+.016*math.sin(2*t+.6)+.010*math.sin(3*t); P.append(V((r*1.35*math.cos(t),r*math.sin(t),.0045)))
    L=[0]; 
    for i in range(1,401): L.append(L[-1]+(P[i%400]-P[i-1]).length)
    I=bpy.data.objects.new('tasbih',None); link(I); bm=bmesh.new()
    for k in range(nb*2+1):
        d=L[-1]*k/(nb*2+1); i=next(j for j in range(401) if L[j]>=d); bmesh.ops.create_uvsphere(bm,u_segments=16,v_segments=10,radius=.0040,matrix=M.Translation(P[i%400]))
    a=P[0]
    for j,(dx,r) in enumerate(((.010,.0062),(.021,.0045),(.030,.0036))): bmesh.ops.create_uvsphere(bm,u_segments=16,v_segments=10,radius=r,matrix=M.Translation(a+V((dx,.001*j,.001))))
    random.seed(8)
    me=bpy.data.meshes.new('t'); bm.to_mesh(me); bm.free(); [setattr(p,'use_smooth',True) for p in me.polygons]; o=bpy.data.objects.new('t',me); link(o); me.materials.append(kb); o.parent=I
    for i in range(26): x=random.uniform(-.004,.004); z=a+V((.034,.002,.002)); r=paip('jumbai',[z,z+V((.018,x*.8,0)),z+V((.036+random.uniform(-.004,.004),x*2.2,-.003))],.0005,polos('jb',(.10,.22,.16),.8),3); r.parent=I
    I.location=loc; I.rotation_euler.z=math.radians(rot); return I
def mushaf(loc,rot=0):
    # rehal kayu cengal dan mushaf tertutup: kulit hijau gelap, hiasan geometri emas, tanpa tulisan
    R,Me=model('obj/48657389.glb',loc,rot,.0022); h=R['ukur'][2]
    kl=polos('kulit mushaf',(.012,.055,.038),.38,Coat_Weight=.35,Coat_Roughness=.25); em=polos('emas',(.80,.56,.20),.28,1); kt=polos('kertas',(.72,.66,.52),.8); I=bpy.data.objects.new('mushaf',None); link(I)
    def a(o): o.parent=I; return o
    w,d,t=.150,.215,.036; a(kotak('isi',(-w/2+.004,-d/2+.005,.004),(w/2-.005,d/2-.005,t-.004),kt,.001)); 
    for z in (0,t-.004): a(kotak('k',(-w/2,-d/2,z),(w/2,d/2,z+.004),kl,.0018))
    a(kotak('tulang',(-w/2-.004,-d/2,0),(-w/2+.004,d/2,t),kl,.004)); z=t+.0002
    def garis(x0,y0,x1,y1): a(kotak('g',(min(x0,x1)-.0008,min(y0,y1)-.0008,z-.0003),(max(x0,x1)+.0008,max(y0,y1)+.0008,z+.0006),em,.0002,1))
    for m in (.010,.016): x,y=w/2-m,d/2-m; garis(-x,-y,x,-y); garis(-x,y,x,y); garis(-x,-y,-x,y); garis(x,-y,x,y)
    def bintang(cx,cy,r,tb=.0009):
        for k in range(2):
            p=[(cx+r*math.cos(k*math.pi/4+i*math.pi/2+math.pi/4),cy+r*math.sin(k*math.pi/4+i*math.pi/2+math.pi/4)) for i in range(4)]
            c=paip('b',[(p[i][0],p[i][1],z) for i in range(4)],tb,em,1,True); [setattr(b,'handle_left_type','VECTOR') or setattr(b,'handle_right_type','VECTOR') for b in c.data.splines[0].bezier_points]; a(c)
        a(putar('bl',[(r*.40,z-.0003),(r*.40,z+.0005),(r*.34,z+.0007),(r*.34,z-.0003)],em,40,(cx,cy,0)))
    bintang(0,0,.040); bintang(0,0,.026)
    for sx in(-1,1):
        for sy in(-1,1): bintang(sx*(w/2-.030),sy*(d/2-.030),.0095,.0006)
    return R,I,h
def malam_luar(bulan=1): BL.luar(.30,40); BL.jiran()
if n in (1,2,13):
    fj=n==13; B=TM.taman(n=9,rumah_nyala=3,lampu_on=not fj); TM.masjid(B,-15,172,1.0,nyala=.24 if n!=13 else .8); random.seed(6)
    for x,y,t,r in ((4.75,3.4,4.2,20),(-4.75,9.6,3.8,130),(4.8,16.5,4.6,250),(-4.8,28.5,4.4,70),(4.8,30,4.8,160),(-4.8,41,4.6,10),(4.8,47,4.4,90)): TM.pokok(x,y,t,r)
    for x,y,r in ((-9.3,6.4*1-1.2,90),(-9.3,6.4*3+1.1,90),(9.3,6.4*2+.9,-90),(9.3,6.4*4-1,-90),(-9.2,6.4*5-1,90)):
        wj,Mw=model(D+'/../drawbridge-terengganu/assets/kenderaan/waja.glb',(0,0,0),0,1); L_=max(wj['ukur'][:2]); wj.scale=(4.465/L_,)*3; wj.location=(x,y,.06); wj.rotation_euler.z=math.radians(r+(90 if wj['ukur'][1]>wj['ukur'][0] else 0)-90)
    if not fj:
        langit('qwantani_night_puresky',.075 if n==1 else .05,120,tint=(.42,.60,1.0)); lampu('bulan','SUN',(0,0,50),.20,(.50,.66,1.0),V((.55,.45,-.75)).to_track_quat('-Z','Y').to_euler(),.01)
    else:
        langit(os.environ.get('HDR','syferfontein_1d_clear_puresky'),float(os.environ.get('KU','.35')),float(os.environ.get('ROT','290')),tint=(1,1,1))
    yr=6.4*3; T=(-12.2,yr-1.65,4.5)
    if n==1: kamera((1.2,1.5,6.9),(-7.2,24,4.9),25); ev=2.2
    if n==2: kamera((3.0,yr-7.2,2.3),(-12.2,yr-1.2,4.15),40); ev=2.1; l=lampu('kesan','AREA',(-11.9,yr-1.65,4.5),16,(1,.55,.22),(0,math.radians(-90),0),1.2)
    if n==13: kamera((2.0,2.0,7.6),(-3.4,40,8.6),25); ev=.9
elif n==5:
    B,T=WD.wuduk(); langit(warna=(.04,.07,.13),kuat=.45); lampu('siling','AREA',(.55,-.2,2.5),7.5,(1,.72,.42),(0,0,0),.25); lampu('tepi','AREA',(-1.15,-.70,1.6),4.5,(.42,.62,1),(0,math.radians(-80),0),.4)
    kamera((.40,-.47,1.33),(-.01,-.835,1.115),42,3.2,T); ev=1.0
elif n in (3,12):
    tidur=n==3; zt=bilik('A' if tidur else 'B',lampu_on=not tidur,kuasa=5,bulan=6 if tidur else 3,sejadah_ada=True); malam_luar()
    if tidur:
        from orang import kepala_tidur; kepala_tidur((-1.29,-1.20,0)); jam((-.30,-1.90,zt),78,3,12); lampu('isi','AREA',(.9,-.7,1.6),3.2,(.45,.62,1),(math.radians(-50),math.radians(35),0),.8)
        kamera((.10,-1.70,zt+.17),(-.52,-1.96,zt+.075),40,3.2,(-.28,-1.90,zt+.08)); ev=2.0
    else:
        jam((-.255,-1.985,zt),134,10,45); kopiah((-.515,-1.90,zt),30); kamera((.16,-1.42,zt+.30),(-.42,-2.02,zt+.11),40,4,(-.31,-1.92,zt+.08)); tasbih((-.345,-1.842,zt),150); lampu('isi2','AREA',(.55,-1.1,1.5),2.6,(1,.74,.50),V((-.8,-.85,-.75)).to_track_quat('-Z','Y').to_euler(),.5); ev=.15
else:
    tj={4:5,6:3.5,7:4,8:4,9:3.5,10:3,11:3.5}[n]; bl={4:3,6:7,7:7,8:7,9:6,10:7,11:7}[n]
    bilik('B',True,tj,bl); malam_luar(); lampu('isi','AREA',(.6,1.6,2.3),{4:6,6:4,7:5,8:9,9:4,10:6,11:6}[n],(.50,.64,1),(math.radians(25),0,0),1.4)
    if n in (7,8,9,10,11): R,I,h=mushaf((1.42,-1.72,0),200) if n!=9 else mushaf((1.12,-1.70,0),195)
    if n==4: kamera((.95,.55,1.30),(-1.05,-1.75,.52),26); ev=1.5
    if n==6: kopiah((.52,-1.10,.012),25); tasbih((.80,-1.02,.012),40); kamera((1.02,-.12,.42),(.58,-1.34,.03),32,2.8,(.55,-1.05,.05)); ev=1.3
    if n==7: orang('qiyam',(.62,-.66,.012)); kamera((.30,2.25,1.05),(.36,-2.3,1.16),25); ev=1.9
    if n==8: orang('qiyam',(.62,-.66,.012)); kamera((1.05,.36,1.50),(.44,-1.6,1.42),42,2.2,(.62,-.62,1.55)); ev=1.9; lampu('rim','AREA',(-.5,-1.35,1.75),4.5,(1,.62,.30),V((1.1,.75,-.3)).to_track_quat('-Z','Y').to_euler(),.35)
    if n==9:
        I.location=(1.12,-1.70,h*.93); I.rotation_euler=(0,0,math.radians(15)); kamera((.80,-.92,.50),(1.10,-1.72,.17),38,2.6,(1.12,-1.66,h)); ev=1.25; lampu('kitab','AREA',(1.55,-1.95,1.5),3.4,(.62,.76,1),V((-.43,.28,-1.4)).to_track_quat('-Z','Y').to_euler(),.22); lampu('kitab2','AREA',(.2,-1.75,.7),1.5,(1,.62,.32),V((.9,0,-.5)).to_track_quat('-Z','Y').to_euler(),.2)
    if n==10: orang('sujud',(.62,-.72,-.004)); [setattr(o,'visible_camera',False) for o in s.objects if o.name.startswith(('dindingkanan','kaki dinding'))]; kotak('lantai2',(XR+.01,-2.8,-.05),(4.5,YF+.5,.003),polos('gelap',(0,0,0),1,Specular_IOR_Level=0),0); kamera((3.35,-.66,.66),(.60,-1.02,.60),36); ev=1.8
    if n==11: orang('doa',(.62,-.72,.012)); kamera((1.62,-.02,.98),(.42,-1.22,.66),32,3.2,(.62,-.95,.75)); ev=1.9
    if n in (7,8,10,11): I.location=(1.42,-1.72,h*.93); I.rotation_euler=(0,0,math.radians(20))
render(f"{OUT}/s{n:02d}{os.environ.get('TAG','')}.png",W,W*16//9,SPP,ev=ev,look=look)
