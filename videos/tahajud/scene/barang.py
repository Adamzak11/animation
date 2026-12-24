# Simulasi kain: bantal, selimut menutup badan (A), selimut terselak (B). Simpan ke kerja/kain.blend
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from alat import *
s=mula(); t0=time.time()
def grid(n,w,h,nx,ny,z,f=lambda x,y:(x,y,0)):
    v=[];q=[]
    for j in range(ny+1):
        for i in range(nx+1): x,y,dz=f((i/nx-.5)*w,(j/ny-.5)*h); v.append((x,y,z+dz))
    for j in range(ny):
        for i in range(nx): a=j*(nx+1)+i; q.append((a,a+1,a+nx+2,a+nx+1))
    o=jar(n,v,q,None,True); return o
def kain(o,mass=.35,bend=.6,ten=14,tekan=0,akhir=70,self_=True,kual=5):
    c=o.modifiers.new('c','CLOTH'); q=c.settings; q.quality=kual; q.mass=mass; q.bending_stiffness=bend; q.tension_stiffness=q.compression_stiffness=ten; q.shear_stiffness=ten/3; q.air_damping=1.2
    if tekan: q.use_pressure=True; q.uniform_pressure_force=tekan
    c.collision_settings.use_self_collision=self_; c.collision_settings.self_distance_min=.006; c.collision_settings.distance_min=.008; c.collision_settings.collision_quality=3; c.point_cache.frame_end=akhir; return c
def lawan(o,geser=20): o.modifiers.new('k','COLLISION'); o.collision.thickness_outer=.01; o.collision.cloth_friction=geser
def beku(o,n):
    dg=bpy.context.evaluated_depsgraph_get(); m=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); m.transform(o.matrix_world); y=bpy.data.objects.new(n,m); link(y); [setattr(p,'use_smooth',True) for p in m.polygons]; return y
SIAP=[]
# tilam (permukaan z=.50, 1.15 x 2.0, asal di tengah)
T=kotak('tilam',(-.575,-1,.28),(.575,1,.50),None,.05,4); lawan(T)
lt=kotak('lantai',(-3,-3,-.05),(3,3,0)); lawan(lt,40)
# badan baring di bawah selimut
bpy.ops.wm.append if 0 else None
f=A+'mh/x/human-base-meshes-bundle-v1.4.1/human_base_meshes_bundle.blend'
with bpy.data.libraries.load(f) as (a,b): b.objects=['GEO-body_male_realistic']
bd=b.objects[0]; link(bd); bd.modifiers.clear(); xs=[v.co.x for v in bd.data.vertices]; bd.data.transform(M.Translation((-(min(xs)+max(xs))/2,0,0))); 
bd.rotation_euler=(-math.pi/2,0,0); bd.location=(.0,-.72,.50+.105); lawan(bd,15)   # kepala ke arah +y
for v in bd.data.vertices:
    if abs(v.co.x)>.2 and v.co.z<1.35: v.co.x*=.72
random.seed(3)
A1=grid('sA',1.75,1.95,88,98,.92,lambda x,y:(x,y-.22,.012*math.sin(x*9+y*4)+.01*math.sin(y*13))); kain(A1,akhir=60)
# selimut terselak: helaian dikecutkan supaya berkedut, sebahagian jatuh ke tepi
def fB(x,y):
    k=.60; X=x*k; Y=y*.80; return (X*math.cos(.35)-Y*math.sin(.35)*.55-.02+.34, X*math.sin(.35)+Y*.92-.32, .055*math.sin(x*17+1.3*math.sin(y*5))+.04*math.sin(y*11+x*6)+.03*math.sin(x*31+y*7)+(.0 if x>0 else .06))
B1=grid('sB',1.75,1.95,88,98,.66,fB); 
s.frame_end=60
def bantal(n,z):
    v=grid(n,.66,.42,34,22,z); v2=grid(n+'b',.66,.42,34,22,z-.03)
    for x in (v,v2): x.select_set(False)
    # satukan dua helai menjadi sarung tertutup
    bm=bmesh.new(); bm.from_mesh(v.data); k=len(bm.verts); bm2=bmesh.new(); bm2.from_mesh(v2.data); [f_.normal_flip() for f_ in bm2.faces]; tm=bpy.data.meshes.new('tm'); bm2.to_mesh(tm); bm.from_mesh(tm); bm.verts.ensure_lookup_table()
    def tepi(b): i,j=b%35,b//35; return i in(0,34) or j in(0,22)
    bmesh.ops.weld_verts(bm,targetmap={bm.verts[k+b]:bm.verts[b] for b in range(k) if tepi(b)}); bm.normal_update(); bm.to_mesh(v.data); bm.free(); bpy.data.objects.remove(v2,do_unlink=True); [setattr(p,'use_smooth',True) for p in v.data.polygons]; return v
def jalan(obj,n,akhir,buang=()):
    for i in range(1,akhir+1): s.frame_set(i)
    y=beku(obj,n); SIAP.append(y); bpy.data.objects.remove(obj,do_unlink=True); print(n,round(time.time()-t0,1),[round(v,2) for v in y.dimensions],flush=True); return y
B1.hide_viewport=True; jalan(A1,'selimut_A',60); bpy.data.objects.remove(bd,do_unlink=True)
for y in SIAP: y.hide_viewport=True
B1.hide_viewport=False; kain(B1,mass=.4,bend=.9,akhir=60); jalan(B1,'selimut_B',60)
for y in SIAP: y.hide_viewport=True
p=bantal('p1',.60); p.location=(0,.72,0); kain(p,mass=.3,bend=.5,ten=20,tekan=2.6,akhir=45,self_=False); jalan(p,'bantal',45)
for x in list(s.objects):
    if x not in SIAP: bpy.data.objects.remove(x,do_unlink=True)
for y in SIAP: y.hide_viewport=False
bpy.ops.wm.save_as_mainfile(filepath=K+'kain.blend'); print('SIAP',round(time.time()-t0,1))
