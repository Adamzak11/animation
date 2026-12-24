# Bilik tidur: dinding tingkap di y=-2.3 (arah kiblat), katil di kiri, sejadah di bawah tingkap
from alat import *
WX0,WX1,WZ0,WZ1=-.10,1.50,.92,2.20; XL,XR,YB,YF,ZT=-1.9,1.95,-2.3,2.5,2.72
def tingkap():
    al=polos('aluminium',(.42,.40,.37),.38,.9); bs=polos('jeriji',(.62,.60,.56),.45,.2); kc=bpy.data.materials.new('kaca'); kc.use_nodes=True; b=bsdf(kc); b.inputs['Base Color'].default_value=(.86,.95,.93,1); b.inputs['Transmission Weight'].default_value=1; b.inputs['Roughness'].default_value=0; b.inputs['IOR'].default_value=1.45
    # bayang kaca lut sinar supaya cahaya bulan masuk
    N=kc.node_tree.nodes; L=kc.node_tree.links; lp=N.new('ShaderNodeLightPath'); tr=N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.90,.96,.95,1); mx=N.new('ShaderNodeMixShader'); o=next(n for n in N if n.type=='OUTPUT_MATERIAL'); L.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]); L.new(b.outputs[0],mx.inputs[1]); L.new(tr.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0])
    y=YB-.07; cx=(WX0+WX1)/2
    for x0,x1 in ((WX0,WX0+.035),(cx-.02,cx+.02),(WX1-.035,WX1)): kotak('bingkai',(x0,y-.03,WZ0),(x1,y+.03,WZ1),al,.003)
    for z0,z1 in ((WZ0,WZ0+.035),(WZ1-.035,WZ1)): kotak('bingkai',(WX0,y-.03,z0),(WX1,y+.03,z1),al,.003)
    n=9; h=(WZ1-WZ0-.07)/n
    for a,b_ in ((WX0+.035,cx-.02),(cx+.02,WX1-.035)):
        for i in range(n):
            g=kotak('naco',(a+.004,y-.003,0),(b_-.004,y+.003,h*1.12),kc,.001,1); g.location.z=WZ0+.035+h*(i+.5); g.rotation_euler.x=math.radians(52)
    yo=YB-.125   # jeriji besi
    for i in range(13): x=WX0+.05+i*(WX1-WX0-.1)/12; paip('jeriji',[(x,yo,WZ0),(x,yo,WZ1)],.0065,bs,2)
    for z in (WZ0+.22,WZ1-.22): paip('jeriji',[(WX0,yo,z),(WX1,yo,z)],.0065,bs,2)
def langsir(x0,x1,z0,z1,y,m,seed=1,lebar=1.0):
    random.seed(seed); nx,nz=170,50; ph=[random.uniform(0,6.28) for _ in range(4)]; v=[];f=[]
    for j in range(nz+1):
        t=j/nz; z=z1+(z0-z1)*t
        for i in range(nx+1):
            u=i/nx; g=.030*(.55+.5*t)*math.sin(u*52+ph[0]+.5*math.sin(t*2.2+ph[1]))+.013*t*math.sin(u*23+ph[2]+t*2)+.006*math.sin(u*97+ph[3]); x=x0+(x1-x0)*u*(1+.05*t)+.010*t*math.sin(u*40+ph[1]); v.append((x,y+g+.02*t*math.sin(u*5+ph[2]),z))
    for j in range(nz):
        for i in range(nx): a=j*(nx+1)+i; f.append((a,a+1,a+nx+2,a+nx+1))
    o=jar('langsir',v,f,m,True); return o
def kain_nipis(n,rgb,lut=.45,halus=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; T=m.node_tree; N=T.nodes; L=T.links; N.clear(); d=N.new('ShaderNodeBsdfDiffuse'); t=N.new('ShaderNodeBsdfTranslucent'); d.inputs[0].default_value=t.inputs[0].default_value=(*rgb,1); a=N.new('ShaderNodeMixShader'); a.inputs[0].default_value=.55; L.new(d.outputs[0],a.inputs[1]); L.new(t.outputs[0],a.inputs[2]); q=N.new('ShaderNodeBsdfTransparent'); b=N.new('ShaderNodeMixShader'); b.inputs[0].default_value=lut; L.new(a.outputs[0],b.inputs[1]); L.new(q.outputs[0],b.inputs[2]); o=N.new('ShaderNodeOutputMaterial'); L.new(b.outputs[0],o.inputs[0]); return m
def sejadah(loc=(.62,-1.18),w=.70,h=1.15,rot=0,tebal=.010):
    m=bpy.data.materials.new('sejadah'); m.use_nodes=True; T=m.node_tree; N=T.nodes; L=T.links; b=bsdf(m); uv=N.new('ShaderNodeUVMap'); x=N.new('ShaderNodeTexImage'); x.image=img(D+'/gambar/sejadah.png'); L.new(uv.outputs[0],x.inputs[0]); hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Value'].default_value=1.35; hs.inputs['Saturation'].default_value=1.05; L.new(x.outputs[0],hs.inputs['Color']); L.new(hs.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.92; b.inputs['Sheen Weight'].default_value=.55; b.inputs['Sheen Roughness'].default_value=.35
    nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=520; tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],nz.inputs['Vector']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.75; bp.inputs['Distance'].default_value=.003; L.new(nz.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
    nx,ny=70,115; v=[];f=[]
    def z(u,w_): return tebal+.0018*math.sin(u*9+w_*3)+.0022*math.sin(w_*14+u*2)+(.010*max(0,1-u/.05)**2*(1 if w_>.75 else .2))
    for j in range(ny+1):
        for i in range(nx+1): u,k=i/nx,j/ny; v.append(((u-.5)*w,(k-.5)*h,z(u,k)))
    for j in range(ny):
        for i in range(nx): a=j*(nx+1)+i; f.append((a,a+1,a+nx+2,a+nx+1))
    o=jar('sejadah',v,f,m,True); ul=o.data.uv_layers.new(name='UVMap')
    for p in o.data.polygons:
        for li in p.loop_indices: c=v[o.data.loops[li].vertex_index]; ul.data[li].uv=(.5-c[0]/w,.5-c[1]/h)   # gerbang ke arah -y
    q=o.modifiers.new('s','SOLIDIFY'); q.thickness=tebal; q.offset=-1
    rm=polos('rumbai',(.62,.50,.32),.9); random.seed(2); V_=[];F_=[]
    for e in (-1,1):
        for i in range(150):
            x=(i/149-.5)*w*.985; dx=random.uniform(-.006,.006); l=random.uniform(.028,.040); r=.0011; k=len(V_); y0=e*h/2; V_+=[(x-r,y0,.007),(x+r,y0,.007),(x+dx+r,y0+e*l*.6,.004),(x+dx-r,y0+e*l*.6,.004),(x+dx*1.8+r*.4,y0+e*l,.0015),(x+dx*1.8-r*.4,y0+e*l,.0015)]; F_+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4,k+5)]
    rb=jar('rumbai',V_,F_,rm); rb.parent=o; o.location=(*loc,0); o.rotation_euler.z=math.radians(rot); return o
def lampu_meja(loc,nyala=True,kuasa=7.5):
    ser=polos('seramik',(.52,.50,.45),.22,Coat_Weight=.6); x,y,z=loc; putar('tapak',[(0,0),(.052,0),(.056,.006),(.054,.014),(.040,.022),(.050,.05),(.062,.085),(.060,.115),(.042,.150),(.020,.170),(.012,.180),(.012,.205),(0,.205)],ser,64,loc)
    lk=bpy.data.materials.new('teduhlampu'); lk.use_nodes=True; T=lk.node_tree; N=T.nodes; N.clear(); d=N.new('ShaderNodeBsdfDiffuse'); t=N.new('ShaderNodeBsdfTranslucent'); d.inputs[0].default_value=(.80,.70,.54,1); t.inputs[0].default_value=(.92,.72,.46,1); a=N.new('ShaderNodeMixShader'); a.inputs[0].default_value=.5; T.links.new(d.outputs[0],a.inputs[1]); T.links.new(t.outputs[0],a.inputs[2]); w=N.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=90; w.bands_direction='Z'; o=N.new('ShaderNodeOutputMaterial'); T.links.new(a.outputs[0],o.inputs[0])
    sh=putar('teduh',[(.118,.185),(.082,.355)],lk,72,loc); q=sh.modifiers.new('s','SOLIDIFY'); q.thickness=.0015
    if nyala:
        mb=putar('mentol',[(0,.225),(.014,.230),(.024,.25),(.026,.268),(.018,.288),(0,.296)],cahayamuka('mentol',(1,.60,.27),38),32,loc); mb.visible_shadow=False
        lampu('lampu','POINT',(x,y,z+.262),kuasa,(1,.58,.25),saiz=.028)
    return sh
def jam(loc,rot=0,j=3,mnt=12,skala=1):
    I,Me=model('ph/alarm_clock_01/alarm_clock_01.gltf',(0,0,0),0,1); bpy.context.view_layer.update()
    kc=polos('kacajam',(1,1,1),.04,0,Alpha=.07); 
    for o in Me:
        for i,m in enumerate(o.data.materials):
            if 'Glass' in m.name: o.data.materials[i]=kc
        k=o.name.lower(); t=None
        if 'houd' in k or 'hour' in k: t=(j%12+mnt/60)*30
        elif 'minute' in k: t=mnt*6
        elif 'second' in k: t=205
        if t is None: continue
        w=o.matrix_world.copy(); P=w.translation.copy(); c=sum((w@v.co for v in o.data.vertices),V())/len(o.data.vertices)-P; c.y=0; q=c.normalized().rotation_difference(V((math.sin(math.radians(t)),0,math.cos(math.radians(t))))); o.matrix_world=M.Translation(P)@q.to_matrix().to_4x4()@M.Translation(-P)@w
        o.data.materials.clear(); o.data.materials.append(polos('jarum',(.02,.02,.02) if 'second' not in k else (.5,.05,.03),.4))
    I.location=loc; I.rotation_euler.z=math.radians(rot); I.scale=(skala,)*3; return I,Me
def katil(selimut='B'):
    kayu=foto('wood_planks',1.4,(.85,.62,.46),0,.8,.5,val=.75); cad=foto('cotton_jersey',2,(.80,.79,.76),.72,1,.35); sel=foto('rough_linen',1.6,(.30,.36,.42),.55,1,.8,sheen=.3); bt=foto('cotton_jersey',2,(.84,.82,.78),.8,1,.3)
    x,y=-1.29,-1.20; kotak('rangka',(x-.62,y-1.05,.16),(x+.62,y+1.05,.30),kayu,.012); kotak('kepala',(x-.64,y-1.10,0),(x+.64,y-1.045,.98),kayu,.015); kotak('kaki',(x-.62,y+1.03,0),(x+.62,y+1.075,.42),kayu,.012)
    t=kotak('tilam',(x-.575,y-1.0,.28),(x+.575,y+1.0,.50),cad,.055,5)
    with bpy.data.libraries.load(K+'kain.blend') as (a,b): b.objects=['selimut_'+selimut,'bantal']
    S,P=b.objects
    for o,m in ((S,sel),(P,bt)): link(o); o.data.materials.clear(); o.data.materials.append(m); o.location=(x,y,0); o.scale=(1,-1,1); o.modifiers.new('ss','SUBSURF').render_levels=2
    q=S.modifiers.new('so','SOLIDIFY'); q.thickness=.012; return S,P
def bilik(selimut='B',lampu_on=True,kuasa=7.5,bulan=5.0,sejadah_ada=True,langsir_buka=.62):
    dd=foto('beige_wall_001',.8,(.78,.80,.80),.55,1,.5); ln=foto('laminate_floor_02',.62,(.80,.66,.54),0,.62,.35,val=.72); sl=polos('siling',(.62,.61,.58),.9); pt=polos('kayuputih',(.66,.64,.60),.45)
    kotak('lantai',(XL-.2,YB-.2,-.05),(XR+.2,YF+.2,0),ln); kotak('siling',(XL-.2,YB-.2,ZT),(XR+.2,YF+.2,ZT+.05),sl)
    kotak('dindingkiri',(XL-.12,YB-.14,0),(XL,YF,ZT),dd); kotak('dindingkanan',(XR,YB-.14,0),(XR+.12,YF,ZT),dd); kotak('dindingbelakang',(XL,YF,0),(XR,YF+.12,ZT),dd)
    for lo,hi in (((XL,YB-.14,0),(WX0,YB,ZT)),((WX1,YB-.14,0),(XR,YB,ZT)),((WX0,YB-.14,0),(WX1,YB,WZ0)),((WX0,YB-.14,WZ1),(WX1,YB,ZT))): kotak('dinding',lo,hi,dd)
    kotak('ambang',(WX0-.03,YB-.02,WZ0-.03),(WX1+.03,YB+.035,WZ0),pt,.004)
    for lo,hi in (((XL,YB,0),(XR,YB+.014,.085)),((XL,YB,0),(XL+.014,YF,.085)),((XR-.014,YB,0),(XR,YF,.085))): kotak('kaki dinding',lo,hi,pt,.003)
    tingkap(); lg=kain_nipis('langsir',(.74,.72,.66),.22); w=(WX1-WX0)*(1-langsir_buka)/2+.16; langsir(WX0-.20,WX0-.20+w,.10,2.36,YB+.10,lg,1); langsir(WX1+.20-w,WX1+.20,.10,2.36,YB+.10,lg,5); paip('rod',[(WX0-.32,YB+.10,2.375),(WX1+.32,YB+.10,2.375)],.011,polos('rod',(.20,.13,.08),.4),2)
    katil(selimut); mj,_=model('ph/painted_wooden_nightstand/painted_wooden_nightstand.gltf',(-.40,-2.02,0),0,.92); zt=mj['ukur'][2]; lampu_meja((-.47,-2.08,zt),lampu_on,kuasa)
    model('ph/ceiling_fan/ceiling_fan.gltf',(.15,-.10,ZT-.22),20,.82,False)
    model('ph/modern_wooden_cabinet/modern_wooden_cabinet.gltf',(XR-.24,.9,0),90,.8)
    model('ph/potted_plant_04/potted_plant_04.gltf',(XR-.24,.35,.545),30,1.1)
    if sejadah_ada: sejadah()
    if bulan:
        d=V((-.10,1.0,-1.30)); r=d.to_track_quat('-Z','Y').to_euler(); lampu('bulan','SUN',(1.5,-6,4),bulan,(.55,.70,1.0),r,.012)
    return zt
def jiran():
    # bayang rumah jiran di luar tingkap
    g=polos('luar',(.035,.04,.05),.9); kotak('jr',(-9,-22,-4),(4,-15,2.2),g); v=[(-9.6,-14.4,2.0),(4.6,-14.4,2.0),(4.6,-18.5,4.3),(-9.6,-18.5,4.3)]; jar('jb',v,[(0,1,2,3)],g); kotak('jr2',(6,-26,-4),(16,-18,1.0),g); paip('tiang',[(2.6,-9,-4),(2.6,-9,5.2)],.05,g,2); [paip('wayar',[(-14,-9.5,z),(2.6,-9,z-.15),(16,-9.5,z+.1)],.008,g,20) for z in (4.6,4.9)]
def luar(kuat=.35,rot=0,hdr='qwantani_night_puresky',tint=(.55,.72,1.0)):
    langit(hdr,kuat,rot,tint=tint)
