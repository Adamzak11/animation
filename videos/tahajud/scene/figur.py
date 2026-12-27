# Bina figura berjubah: rangka -> pose -> simulasi kain. Guna: python figur.py qiyam|sujud|doa
import bpy,sys,math,os,time
from mathutils import Vector as V,Quaternion as Q,Matrix as M
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A=D+'/aset/'
CEPAT=os.environ.get('CEPAT'); POSE=sys.argv[1]; TW=float(os.environ.get('TW') or {'doa':-65,'wuduk':-95}.get(POSE,0)); N1,N2=70,int(sys.argv[2]) if len(sys.argv)>2 else 130
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; C=s.collection
f=A+'mh/x/human-base-meshes-bundle-v1.4.1/human_base_meshes_bundle.blend'
with bpy.data.libraries.load(f) as (a,b): b.objects=['GEO-body_male_realistic']
o=b.objects[0]; C.objects.link(o); vl=bpy.context.view_layer
def akt(x):
    for y in s.objects: y.select_set(False)
    x.select_set(True); vl.objects.active=x
# bekukan multires tahap 1
o.modifiers[0].levels=1 if POSE=='wuduk' else 0; akt(o); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; o.location=(0,0,0)
xs=[v.co.x for v in me.vertices]; cx=(min(xs)+max(xs))/2; me.transform(M.Translation((-cx,0,0)))
S={'pelvis':((0,.0,.92),(0,.0,1.02),None),'spine':((0,.0,1.02),(0,.02,1.18),'pelvis'),'chest':((0,.02,1.18),(0,.03,1.40),'spine'),'neck':((0,.03,1.40),(0,-.01,1.50),'chest'),'head':((0,-.01,1.50),(0,-.03,1.69),'neck')}
for k,x in (('L',1),('R',-1)):
    S['clav'+k]=((x*.03,.0,1.38),(x*.17,.03,1.345),'chest'); S['ua'+k]=((x*.17,.03,1.345),(x*.305,.015,1.105),'clav'+k); S['fa'+k]=((x*.305,.015,1.105),(x*.385,-.055,.865),'ua'+k)
    S['ha'+k]=((x*.385,-.055,.865),(x*.412,-.10,.80),'fa'+k); S['fi'+k]=((x*.412,-.10,.80),(x*.432,-.13,.73),'ha'+k)
    S['th'+k]=((x*.09,.0,.90),(x*.135,-.02,.485),'pelvis'); S['sh'+k]=((x*.135,-.02,.485),(x*.18,.055,.085),'th'+k); S['fo'+k]=((x*.18,.055,.085),(x*.225,-.10,.02),'sh'+k)
ar=bpy.data.objects.new('rangka',bpy.data.armatures.new('rangka')); C.objects.link(ar); akt(ar); bpy.ops.object.mode_set(mode='EDIT')
for n,(h,t,p) in S.items():
    e=ar.data.edit_bones.new(n); e.head=h; e.tail=t
    if p: e.parent=ar.data.edit_bones[p]
bpy.ops.object.mode_set(mode='OBJECT')
for x in s.objects: x.select_set(False)
o.select_set(True); ar.select_set(True); vl.objects.active=ar; bpy.ops.object.parent_set(type='ARMATURE_AUTO')
print('BERAT',len(o.vertex_groups),sum(1 for v in o.data.vertices if not v.groups))
# --- pose: arah setiap tulang dalam ruang rangka + pusingan
def arah(P,lok,fr):
    s.frame_set(fr); R={}
    pb=ar.pose.bones
    for n in S:
        b=pb[n]; b.rotation_mode='QUATERNION'; r=b.bone.matrix_local.to_quaternion(); d0=(b.bone.tail_local-b.bone.head_local).normalized()
        par=S[n][2]
        if n in P: d=V(P[n][0]).normalized(); tw=math.radians(P[n][1]) if len(P[n])>1 else 0; base=R[par] if par and len(P[n])>2 and P[n][2]=='ikut' else Q(); q=Q(d,tw)@(base@d0).rotation_difference(d)@base
        else: q=R[par] if par else Q()
        R[n]=q
        # setempat: q_dunia = q_induk * r_rest * q_lokal * r_rest^-1
        ql=r.inverted()@((R[par] if par else Q()).inverted()@q)@r; b.rotation_quaternion=ql; b.keyframe_insert('rotation_quaternion',frame=fr)
    p=pb['pelvis']; p.location=p.bone.matrix_local.to_quaternion().inverted()@V(lok); p.keyframe_insert('location',frame=fr)
T={}
for k,x in (('L',1),('R',-1)):
    T['ua'+k]=((x,.0,.0),); T['fa'+k]=((x,-.03,0),0,'ikut'); T['ha'+k]=((x,-.03,0),0,'ikut'); T['fi'+k]=((x,-.05,-.05),0,'ikut'); T['th'+k]=((x*.03,-.03,-1),); T['sh'+k]=((x*.03,.10,-1),0,'ikut'); T['fo'+k]=((x*.25,-1,-.45),0,'ikut')
P={}
if POSE=='qiyam':
    lok=(0,0,.0); P.update(T); P['neck']=((0,-.45,1),); P['head']=((0,-.42,1),); P['chest']=((0,-.02,1),)
    for k,x in (('L',1),('R',-1)):
        P['ua'+k]=((x*.30,-.12 if x>0 else -.16,-1),); 
    P['faL']=((-.86,-.62,.30),0,'ikut'); P['faR']=((.80,-.72,.36),0,'ikut'); P['haL']=((-.95,-.15,.05),0,'ikut'); P['haR']=((.95,-.12,.0),0,'ikut'); P['fiL']=((-.95,.05,-.1),0,'ikut'); P['fiR']=((.95,.1,-.25),0,'ikut')
elif POSE=='sujud':
    lok=(0,.0,-.44); P.update(T)
    P['pelvis']=((0,-1,-.02),); P['spine']=((0,-1,-.50),0,'ikut'); P['chest']=((0,-1,-.86),0,'ikut'); P['neck']=((0,-.75,-.70),0,'ikut'); P['head']=((0,-1,-.36),0,'ikut')
    for k,x in (('L',1),('R',-1)):
        P['th'+k]=((x*.10,-.10,-1),); P['sh'+k]=((x*-.06,1,.24),0,'ikut'); P['fo'+k]=((0,.42,-.80),0,'ikut')
        P['clav'+k]=((x*1,-.25,-.1),0,'ikut'); P['ua'+k]=((x*.80,.36,-.26),); P['fa'+k]=((x*-.36,-.90,-.27),0,'ikut'); P['ha'+k]=((x*-.12,-1,-.09),0,'ikut'); P['fi'+k]=((x*-.06,-1,-.06),0,'ikut')
else:
    lok=(0,.0,-.70); P.update(T); P['pelvis']=((0,-.05,1),); P['spine']=((0,-.14,1),0,'ikut'); P['chest']=((0,-.16,1),0,'ikut'); P['neck']=((0,-.55,1),0,'ikut'); P['head']=((0,-.42,1),0,'ikut')
    for k,x in (('L',1),('R',-1)):
        P['th'+k]=((x*.16,-1,-.30),); P['sh'+k]=((x*-.10,1,-.02),0,'ikut'); P['fo'+k]=((x*-.05,1,-.12),0,'ikut')
        P['ua'+k]=((x*.22,-.42,-1),); P['fa'+k]=((x*-.62,-.86,.50),x*TW*.5,'ikut'); P['ha'+k]=((x*-.12,-.72,.70),x*TW*.5,'ikut'); P['fi'+k]=((x*-.04,-.50,.95),0,'ikut')
if POSE=='wuduk':
    P=dict(T); lok=(0,0,0); P['spine']=((0,-.28,1),); P['chest']=((0,-.34,1),0,'ikut'); P['neck']=((0,-.7,1),0,'ikut'); P['head']=((0,-.6,1),0,'ikut')
    for k,x in (('L',1),('R',-1)): P['ua'+k]=((x*.10,-.55,-.85),); P['fa'+k]=((x*-.60,-1,-.02),x*TW*.5,'ikut'); P['ha'+k]=((x*-.42,-1,-.02),x*TW*.5,'ikut'); P['fi'+k]=((x*-.16,-1,.42),0,'ikut')
arah(T,(0,0,0),1); arah(T,(0,0,0),12)
if POSE in('sujud','doa'):   # langkah tengah supaya kain tidak tersepit
    M1=dict(T); 
    for k,x in (('L',1),('R',-1)): M1['ua'+k]=((x*.8,-.6,-.35),); M1['fa'+k]=((x*.35,-1,-.1),0,'ikut'); M1['ha'+k]=((x*.2,-1,0),0,'ikut'); M1['fi'+k]=((x*.2,-1,0),0,'ikut'); M1['th'+k]=((x*.12,-.85,-.75),); M1['sh'+k]=((x*0,.75,-.75),0,'ikut')
    M1['spine']=((0,-.35,1),); M1['chest']=((0,-.4,1),0,'ikut'); arah(M1,(0,.05,-.30),42)
arah(P,lok,N1); arah(P,lok,N2)
for fc in (ar.animation_data.action.layers[0].strips[0].channelbags[0].fcurves if hasattr(ar.animation_data.action,'layers') else ar.animation_data.action.fcurves):
    for kp in fc.keyframe_points: kp.interpolation='SINE'; kp.easing='EASE_IN_OUT'
if CEPAT:
    s.frame_set(N2); dg=bpy.context.evaluated_depsgraph_get(); m=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); [setattr(p,'use_smooth',True) for p in m.polygons]; y=bpy.data.objects.new('badan',m); C.objects.link(y)
    gi={g.index:g.name for g in o.vertex_groups}; hd=[i for i,v in enumerate(o.data.vertices) if gi[max(v.groups,key=lambda q:q.weight).group]=='head']; print('KEPALA minz',round(min(m.vertices[i].co.z for i in hd),3),'KAKI',round(min(v.co.z for i,v in enumerate(m.vertices) if gi[max(o.data.vertices[i].groups,key=lambda q:q.weight).group][:2]=='fo'),3),'TANGAN',round(min(v.co.z for i,v in enumerate(m.vertices) if gi[max(o.data.vertices[i].groups,key=lambda q:q.weight).group][:2]in('ha','fi')),3),{n:[round(q,2) for q in ar.pose.bones[n].tail] for n in ('faL','fiL','chest','head')})
    for x in list(s.objects):
        if x!=y: bpy.data.objects.remove(x,do_unlink=True)
    bpy.ops.wm.save_as_mainfile(filepath=D+f'/kerja/cepat_{POSE}{os.environ.get("TW","")}.blend'); sys.exit()
# --- jubah
bpy.ops.import_scene.gltf(filepath=A+'obj/c477d77f.glb'); r=[x for x in s.objects if x.type=='MESH' and x!=o][0]; vl.update(); r.data.transform(r.matrix_world); r.parent=None; r.matrix_world.identity(); r.name='jubah'
akt(r); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.05); bpy.ops.object.mode_set(mode='OBJECT')
P0=[v.co for v in r.data.vertices]; yc=sum(p.y for p in P0)/len(P0); xm=(min(p.x for p in P0)+max(p.x for p in P0))/2
for v in r.data.vertices:
    x=(v.co.x-xm)*.01; y=(v.co.y-yc)*.01; z=v.co.z*.01; ax=abs(x); t=min(ax,.2)*1.22+max(ax-.2,0)*.95; w=max(0,min(1,(ax-.2)/.1)); lab=max(0,(1.25-z)/1.2)
    v.co=(math.copysign(t*(1+.16*lab*(1-w)),x),(y*(1.30+.25*lab)*(1-w)+y*1.12*w)+.015,1.362+(z-1.49)*.955)
for v in r.data.vertices:   # rapatkan leher baju
    x,y,z=v.co; q=max(0,min(1,(z-1.365)/.05)); R_=math.hypot(x,y-.022)
    if q and R_<.17 and R_>1e-4: n_=R_+(max(.074,R_*.55)-R_)*q*.9; v.co.x=x*n_/R_; v.co.y=.022+(y-.022)*n_/R_
dm=r.modifiers.new('d','DECIMATE'); dm.ratio=min(1,13000/len(r.data.polygons)); bpy.ops.object.modifier_apply(modifier='d'); print('JUBAH',len(r.data.vertices),len(r.data.polygons),[round(min(v.co[i] for v in r.data.vertices),2) for i in range(3)],[round(max(v.co[i] for v in r.data.vertices),2) for i in range(3)])
# lengan baju dan bahu ikut tulang (separa), bahagian lain jatuh bebas
for g in o.vertex_groups: r.vertex_groups.new(name=g.name)
dt=r.modifiers.new('dt','DATA_TRANSFER'); dt.object=o; dt.use_vert_data=True; dt.data_types_verts={'VGROUP_WEIGHTS'}; dt.vert_mapping='POLYINTERP_NEAREST'; s.frame_set(1); akt(r); bpy.ops.object.modifier_apply(modifier='dt')
g=r.vertex_groups.new(name='pin')
for v in r.data.vertices:
    ax=abs(v.co.x); w=0
    if v.co.z>1.18 and ax>.17: w=.10+.16*min(1,(ax-.17)/.2)
    elif v.co.z>1.30: w=.15+.60*max(0,min(1,(v.co.z-1.37)/.04))
    if w: g.add([v.index],w,'REPLACE')
# kain dimodel dalam pose tangan terbuka: tukar ke ruang rehat dulu supaya rangka tidak memusingnya dua kali
MB={b.name:b.matrix@b.bone.matrix_local.inverted() for b in ar.pose.bones}; GN={g.index:g.name for g in r.vertex_groups}
for v in r.data.vertices:
    W=[(q.weight,MB[GN[q.group]]) for q in v.groups if GN[q.group] in MB and q.weight>.001]; t=sum(w for w,_ in W)
    if not t: continue
    K=M([[sum(w*m[i][j] for w,m in W)/t for j in range(4)] for i in range(4)]); v.co=K.inverted()@v.co
am=r.modifiers.new('arm','ARMATURE'); am.object=ar
co=r.modifiers.new('c','CLOTH'); cs=co.settings; cs.quality=5; cs.mass=.22; cs.tension_stiffness=cs.compression_stiffness=22; cs.shear_stiffness=8; cs.bending_stiffness=.35; cs.tension_damping=8; cs.air_damping=1.4; cs.vertex_group_mass='pin'; cs.pin_stiffness=6
k=co.collision_settings; k.collision_quality=2; k.distance_min=.006; k.use_self_collision=True; k.self_distance_min=.004; co.point_cache.frame_start=1; co.point_cache.frame_end=N2
c=o.modifiers.new('col','COLLISION'); o.collision.thickness_outer=.008; o.collision.cloth_friction=14; o.collision.damping=.6
fl=bpy.data.objects.new('lantai',bpy.data.meshes.new('l')); fl.data.from_pydata([(-3,-3,0),(3,-3,0),(3,3,0),(-3,3,0)],[],[(0,1,2,3)]); C.objects.link(fl); fl.modifiers.new('col','COLLISION'); fl.collision.thickness_outer=.006; fl.collision.cloth_friction=40
s.frame_end=N2; t=time.time()
for i in range(1,N2+1):
    s.frame_set(i)
    if i%20==0: print('BINGKAI',i,round(time.time()-t,1),flush=True)
# --- bekukan hasil
dg=bpy.context.evaluated_depsgraph_get()
def beku(x,n):
    m=bpy.data.meshes.new_from_object(x.evaluated_get(dg)); m.transform(x.matrix_world); y=bpy.data.objects.new(n,m); C.objects.link(y); return y
B=beku(o,'badan'); J=beku(r,'jubah_siap')
pb=ar.pose.bones; hm=pb['head'].matrix@pb['head'].bone.matrix_local.inverted(); B['kepala']=[x for row in hm for x in row]; cm=pb['chest'].matrix@pb['chest'].bone.matrix_local.inverted(); B['dada']=[x for row in cm for x in row]; nm=pb['neck'].matrix@pb['neck'].bone.matrix_local.inverted(); B['leher']=[x for row in nm for x in row]; print('SENDI',{n:[round(q,2) for q in pb[n].tail] for n in ('pelvis','chest','head','haL','shL','foL','thL')})
# tanda bahagian badan daripada berat tulang
gi={g.index:g.name for g in o.vertex_groups}; at=B.data.attributes.new('bhg','INT','POINT'); rest=B.data.attributes.new('rehat','FLOAT_VECTOR','POINT')
for i,v in enumerate(o.data.vertices):
    b=max(v.groups,key=lambda q:q.weight,default=None); n=gi[b.group] if b else ''; at.data[i].value={'he':1,'ne':2,'ha':3,'fi':3,'fo':4,'fa':5}.get(n[:2],0); rest.data[i].vector=v.co
for x in list(s.objects):
    if x not in (B,J): bpy.data.objects.remove(x,do_unlink=True)
for p in B.data.polygons: p.use_smooth=True
for p in J.data.polygons: p.use_smooth=True
bpy.ops.wm.save_as_mainfile(filepath=D+f'/kerja/figur_{POSE}.blend'); print('SIAP',POSE,round(time.time()-t,1))
