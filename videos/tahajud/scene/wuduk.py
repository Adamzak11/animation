# Tempat wuduk: jubin putih, paip krom, air mengalir ke tapak tangan
from alat import *
def bahan_air():
    m=bpy.data.materials.new('air'); m.use_nodes=True; b=bsdf(m); b.inputs['Base Color'].default_value=(.93,.98,1,1); b.inputs['Transmission Weight'].default_value=1; b.inputs['Roughness'].default_value=.015; b.inputs['IOR'].default_value=1.333
    N=m.node_tree.nodes; L=m.node_tree.links; lp=N.new('ShaderNodeLightPath'); tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); o=next(n for n in N if n.type=='OUTPUT_MATERIAL'); L.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]); L.new(b.outputs[0],mx.inputs[1]); L.new(tr.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0]); return m
def paip_krom(x,y,z):
    k=polos('krom',(.78,.79,.80),.09,1); kotak('plat',(x-.0,y-.0,z),(x+.0001,y+.0001,z+.0001)); 
    f=putar('flans',[(0,0),(.034,0),(.034,.004),(.028,.010),(.016,.014),(.016,.03)],k,48,(x,y,z)); f.rotation_euler.x=-math.pi/2
    paip('batang',[(x,y,z),(x,y+.09,z),(x,y+.135,z-.004),(x,y+.158,z-.028),(x,y+.160,z-.055)],.0115,k,16); putar('muncung',[(.0115,0),(.0145,0),(.0145,.018),(.0115,.020)],k,40,(x,y+.160,z-.066))
    putar('badanpaip',[(.018,-.02),(.020,-.015),(.020,.028),(.012,.034),(.009,.055),(.009,.062)],k,40,(x,y+.055,z)); 
    for a in range(4): t=a*math.pi/2+.35; paip('pemulas',[(x,y+.055,z+.066),(x+.033*math.cos(t),y+.055+.033*math.sin(t),z+.068)],.0062,k,4); putar('hujung',[(0,-.007),(.0075,-.004),(.0085,0),(.0075,.004),(0,.007)],k,24,(x+.035*math.cos(t),y+.055+.035*math.sin(t),z+.068))
    putar('tukup',[(.012,0),(.012,.008),(.007,.012),(0,.013)],k,32,(x,y+.055,z+.062)); return (x,y+.160,z-.066)
def aliran(p,zb,m,r0=.0085,seed=2):
    random.seed(seed); n=90; seg=28; v=[];f=[]; x,y,z=p; ph=[random.uniform(0,6.28) for _ in range(6)]
    for j in range(n+1):
        t=j/n; h=z-(z-zb)*t; r=r0*(.62+.38*math.exp(-t*3.2)); wx=.0016*t*math.sin(t*16+ph[0]); wy=.0014*t*math.sin(t*13+ph[1])
        for i in range(seg): a=2*math.pi*i/seg; q=r*(1+.10*math.sin(2*a+t*22+ph[2])+.07*math.sin(3*a-t*31+ph[3])*t+.05*math.sin(t*70+a)); v.append((x+wx+q*math.cos(a),y+wy+q*math.sin(a),h))
    for j in range(n):
        for i in range(seg): i2=(i+1)%seg; f.append((j*seg+i,j*seg+i2,(j+1)*seg+i2,(j+1)*seg+i))
    f+= [tuple(range(seg)),tuple(reversed(range(n*seg,(n+1)*seg)))]; return jar('aliran',v,f,m,True)
def titis(n,fn,m,seed=5):
    random.seed(seed); bm=bmesh.new()
    for i in range(n):
        (x,y,z),r,(sx,sy,sz)=fn(random); ma=M.Translation((x,y,z))@M.Rotation(random.uniform(0,3),4,'Z')@M.Diagonal((sx,sy,sz,1)); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r,matrix=ma)
    me=bpy.data.meshes.new('titis'); bm.to_mesh(me); bm.free(); [setattr(p,'use_smooth',True) for p in me.polygons]; o=bpy.data.objects.new('titis',me); link(o); me.materials.append(m); return o
def wuduk():
    # kepala paip di x=0; dinding y=-1.0; orang di sebelah +y menghadap dinding
    jb=foto('long_white_tiles',1.15,(.80,.86,.86),0,.55,.8,val=.82); ln=foto('granite_tile',.8,(.8,.8,.82),0,.45,.7,val=.9); kotak('dinding',(-1.4,-1.12,0),(1.4,-1.0,2.6),jb); kotak('dindingtepi',(-1.52,-1.12,0),(-1.4,1.6,2.6),jb); kotak('lantai',(-1.6,-1.2,-.1),(1.6,1.8,0),ln)
    kotak('palung',(-1.4,-1.0,0),(1.4,-.45,.16),ln,.02); 
    p=paip_krom(0,-1.0+.0,1.24); air=bahan_air()
    with bpy.data.libraries.load(K+'cepat_wuduk.blend') as (a,b): b.objects=['badan']
    B=b.objects[0]; link(B); B.data.materials.clear(); sk=polos('kulit',(.36,.225,.155),.36,Subsurface_Weight=.14,Subsurface_Scale=.012,Coat_Weight=.22,Coat_Roughness=.18); B.data.materials.append(sk); N=sk.node_tree.nodes; L=sk.node_tree.links; tc=N.new('ShaderNodeTexCoord'); vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=420; nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=95; nz.inputs['Detail'].default_value=6; ad=N.new('ShaderNodeMath'); ad.operation='ADD'; [L.new(tc.outputs['Object'],q.inputs['Vector']) for q in (vo,nz)]; L.new(vo.outputs['Distance'],ad.inputs[0]); L.new(nz.outputs[0],ad.inputs[1]); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.16; bp.inputs['Distance'].default_value=.0012; L.new(ad.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],bsdf(sk).inputs['Normal']); B.modifiers.new('ss','SUBSURF').render_levels=1
    P=[v.co for v in B.data.vertices]; ym=min(q.y for q in P); F=[q for q in P if q.y<ym+.13]; c=sum(F,V())/len(F); print('TAPAK',[round(q,3) for q in c],round(min(q.y for q in F),3)); B.location=(p[0]-0,p[1]-c.y-.035,1.050-c.z); bpy.context.view_layer.update()
    # lengan jubah dilipat hingga siku
    from mathutils import noise as NZ; yc=-.285; me=B.data.copy(); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y<yc+.012*NZ.noise(v.co*14)],context='VERTS'); bm.normal_update()
    for v in bm.verts: e=v.co.y-yc; v.co+=v.normal*(.010+.007*math.exp(-((e-.018)/.016)**2)+.010*min(1,e/.10)+.006*NZ.noise(v.co*26)+.004*NZ.noise(V((v.co.x*9,v.co.y*60,v.co.z*9))))
    bm.to_mesh(me); bm.free(); me.materials.clear(); J=bpy.data.objects.new('lengan',me); link(J); J.location=B.location; jm=foto('cotton_jersey',2.6,(1,1,1),0,1,.35,sheen=.25); jm.name='jubah'; bj=bsdf(jm); [jm.node_tree.links.remove(l) for l in list(jm.node_tree.links) if l.to_socket==bj.inputs['Base Color']]; bj.inputs['Base Color'].default_value=(.74,.72,.66,1); me.materials.append(jm); [setattr(q,'use_smooth',True) for q in me.polygons]; q=J.modifiers.new('s','SOLIDIFY'); q.thickness=.003; q.offset=-1; J.modifiers.new('ss','SUBSURF').render_levels=1
    T=(p[0],p[1],1.062); aliran(p,T[2]-.006,air)
    # percikan: gelang air di titik jatuh, titisan melantun dan jatuh dari celah jari
    def lantun(r): a=r.uniform(0,6.28); d=abs(r.gauss(.012,.026)); h=r.uniform(0,1)**2*.055+.004; q=r.uniform(.0006,.0022); return (T[0]+d*math.cos(a),T[1]+d*math.sin(a)*.9,T[2]+h),q,(1,1,r.uniform(.9,1.5))
    titis(130,lantun,air,5)
    def jatuh(r): x=r.gauss(0,.045); return (T[0]+x,T[1]+r.uniform(-.05,.06),T[2]-.05-r.uniform(0,1)*.75),r.uniform(.0011,.0030),(.85,.85,r.uniform(1.2,2.6))
    titis(120,jatuh,air,6)
    for i,(dx,dy) in enumerate(((-.028,-.012),(.018,.020),(.034,-.018))): aliran((T[0]+dx,T[1]+dy,T[2]-.022),.2,air,.0026+.0006*i,seed=9+i)
    kl=[]
    return B,T
