# Alat bersama: bahan foto, bentuk asas, import model, kamera, render
import bpy,bmesh,math,os,random,sys
from mathutils import Vector as V,Matrix as M,Euler as E
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A=D+'/aset/'; K=D+'/kerja/'
def mula():
    bpy.ops.wm.read_factory_settings(use_empty=True); return bpy.context.scene
def link(o,koleksi=None): (koleksi or bpy.context.scene.collection).objects.link(o); return o
def bsdf(m): return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
def img(p,data=False):
    i=bpy.data.images.load(p,check_existing=True)
    if data: i.colorspace_settings.name='Non-Color'
    return i
def polos(n,rgb,rough=.5,metal=0,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=bsdf(m); b.inputs['Base Color'].default_value=(*rgb,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
def foto(n,skala=1,tint=(1,1,1),campur=0,rough=1,bump=1,kotak=True,sheen=0,sat=1,val=1,coord='Object',disp=0):
    # bahan daripada tekstur Poly Haven, dipeta ikut ruang (meter)
    m=bpy.data.materials.new(n); m.use_nodes=True; T=m.node_tree; N=T.nodes; L=T.links; b=bsdf(m); d=A+f'tex/{n}/'
    tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(skala,)*3 if not isinstance(skala,tuple) else skala; L.new(tc.outputs[coord],mp.inputs[0])
    def t(f,data):
        x=N.new('ShaderNodeTexImage'); p=next((d+f+e for e in ('.jpg','.png') if os.path.exists(d+f+e)),None); x.image=img(p,data); 
        if kotak: x.projection='BOX'; x.projection_blend=.15
        L.new(mp.outputs[0],x.inputs[0]); return x
    c=t('Diffuse',False); hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=sat; hs.inputs['Value'].default_value=val; L.new(c.outputs[0],hs.inputs['Color']); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L.new(hs.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*tint,1); out=mx.outputs[2]
    if campur: m2=N.new('ShaderNodeMix'); m2.data_type='RGBA'; m2.inputs[0].default_value=campur; L.new(out,m2.inputs[6]); m2.inputs[7].default_value=(*tint,1); out=m2.outputs[2]
    L.new(out,b.inputs['Base Color']); r=t('Rough',True); mr=N.new('ShaderNodeMath'); mr.operation='MULTIPLY'; mr.inputs[1].default_value=rough; mr.use_clamp=True; L.new(r.outputs[0],mr.inputs[0]); L.new(mr.outputs[0],b.inputs['Roughness'])
    nm=N.new('ShaderNodeNormalMap'); nm.inputs[0].default_value=bump; q=t('nor_gl',True)
    if kotak:   # normal map tidak sesuai dengan peta kotak: guna ketinggian
        N.remove(nm); h=t('Displacement',True); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=min(1,.55*bump); bp.inputs['Distance'].default_value=.012/(skala if not isinstance(skala,tuple) else skala[0]); L.new(h.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); N.remove(q)
    else: L.new(q.outputs[0],nm.inputs[1]); L.new(nm.outputs[0],b.inputs['Normal'])
    if sheen: b.inputs['Sheen Weight'].default_value=sheen; b.inputs['Sheen Roughness'].default_value=.4
    return m
def jar(n,v,f,m=None,licin=False,uv=None):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(p) for p in v],[],f); me.update(); o=bpy.data.objects.new(n,me); link(o)
    if m: me.materials.append(m)
    if licin: 
        for p in me.polygons: p.use_smooth=True
    return o
def kotak(n,lo,hi,m=None,bev=0,seg=3):
    x0,y0,z0=lo; x1,y1,z1=hi; c=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2); a,b,d=(x1-x0)/2,(y1-y0)/2,(z1-z0)/2
    v=[(sx*a,sy*b,sz*d) for sz in (-1,1) for sy in (-1,1) for sx in (-1,1)]; f=[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]; o=jar(n,v,f,m); o.location=c
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=seg; q.limit_method='NONE'; o.modifiers.new('n','WEIGHTED_NORMAL'); [setattr(p,'use_smooth',True) for p in o.data.polygons]
    return o
def putar(n,prof,m=None,seg=64,loc=(0,0,0)):
    # bentuk pusingan daripada profil (jejari, tinggi)
    v=[];f=[]
    for r,z in prof:
        for i in range(seg): a=2*math.pi*i/seg; v.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(seg): i2=(i+1)%seg; f.append((j*seg+i,j*seg+i2,(j+1)*seg+i2,(j+1)*seg+i))
    o=jar(n,v,f,m,True); o.location=loc; return o
def paip(n,pts,r,m=None,res=12,kitar=False):
    c=bpy.data.curves.new(n,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=8; c.resolution_u=res; c.use_fill_caps=True; sp=c.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1); sp.use_cyclic_u=kitar
    for b,p in zip(sp.bezier_points,pts): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
    o=bpy.data.objects.new(n,c); link(o)
    if m: c.materials.append(m)
    return o
def model(p,loc=(0,0,0),rot=0,skala=1,dasar=True,nama=None):
    # import glTF, satukan bawah satu induk, letak dasar di z=loc.z
    s=bpy.context.scene; b4=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=p if p[0]=='/' else A+p); N=[o for o in bpy.data.objects if o not in b4]; bpy.context.view_layer.update()
    I=bpy.data.objects.new(nama or os.path.basename(p),None); link(I); Me=[o for o in N if o.type=='MESH']
    for o in Me: w=o.matrix_world.copy(); o.parent=None; o.matrix_world=w
    for o in N:
        if o.type!='MESH': bpy.data.objects.remove(o,do_unlink=True)
    bpy.context.view_layer.update(); P=[o.matrix_world@V(c) for o in Me for c in o.bound_box]; lo=V(map(min,zip(*P))); hi=V(map(max,zip(*P))); g=V(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z if dasar else (lo.z+hi.z)/2))
    for o in Me: o.matrix_world=M.Translation(-g)@o.matrix_world; o.parent=I
    I.scale=(skala,)*3; I.rotation_euler=(0,0,math.radians(rot)) if not isinstance(rot,tuple) else tuple(map(math.radians,rot)); I.location=loc; I['ukur']=list((hi-lo)*skala); return I,Me
def lampu(n,jenis,loc,kuasa,warna=(1,1,1),rot=(0,0,0),saiz=.1,**k):
    l=bpy.data.lights.new(n,jenis); l.energy=kuasa; l.color=warna; o=bpy.data.objects.new(n,l); o.location=loc; o.rotation_euler=rot; link(o)
    if jenis in('POINT','SPOT'): l.shadow_soft_size=saiz
    if jenis=='SUN': l.angle=saiz
    if jenis=='AREA': l.size=saiz
    for a,v in k.items(): setattr(l,a,v)
    return o
def langit(hdr=None,kuat=1,rot=0,warna=None,tint=(1,1,1)):
    s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links; b=N['Background']; b.inputs[1].default_value=kuat
    if hdr:
        t=N.new('ShaderNodeTexEnvironment'); t.image=img(A+f'hdr/{hdr}.hdr'); c=N.new('ShaderNodeTexCoord'); m=N.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value[2]=math.radians(rot); L.new(c.outputs['Generated'],m.inputs[0]); L.new(m.outputs[0],t.inputs[0]); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[7].default_value=(*tint,1); L.new(t.outputs[0],x.inputs[6]); L.new(x.outputs[2],b.inputs[0])
    elif warna: b.inputs[0].default_value=(*warna,1)
    return w
def kamera(loc,tuju,lens=35,fstop=None,fokus=None,roll=0):
    s=bpy.context.scene; c=bpy.data.objects.new('kam',bpy.data.cameras.new('kam')); link(c); s.camera=c; c.data.sensor_fit='HORIZONTAL'; c.data.sensor_width=24; c.data.lens=lens; c.data.clip_start=.01; c.data.clip_end=2000; c.location=loc; c.rotation_euler=(V(tuju)-V(loc)).to_track_quat('-Z','Y').to_euler(); c.rotation_euler.rotate_axis('Z',math.radians(roll))
    if fstop: c.data.dof.use_dof=True; c.data.dof.aperture_fstop=fstop; c.data.dof.focus_distance=(V(fokus or tuju)-V(loc)).length
    return c
def cahayamuka(n,rgb,kuat):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=bsdf(m); b.inputs['Emission Color'].default_value=(*rgb,1); b.inputs['Emission Strength'].default_value=kuat; b.inputs['Base Color'].default_value=(*[c*.3 for c in rgb],1); return m
def render(f,w=540,h=960,spp=64,ev=0,look='AgX - Medium High Contrast',pantul=8,gamma=1):
    import time; s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=pantul; c.diffuse_bounces=5; c.glossy_bounces=4; c.transmission_bounces=8; c.transparent_max_bounces=16; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4; c.blur_glossy=.5
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.view_settings.view_transform='AgX'
    try: s.view_settings.look=look
    except Exception as e: print('look',e)
    s.view_settings.exposure=ev; s.view_settings.gamma=gamma; s.render.filepath=f; s.render.image_settings.file_format='PNG'; t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',os.path.basename(f),w,h,spp,round(time.time()-t,1),'s',flush=True)
