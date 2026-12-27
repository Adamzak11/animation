# Pasang figura siap: kulit, rambut pendek, kopiah, jubah
from alat import *
def orang(pose,loc=(0,0,0),rot=0,warna=(.74,.72,.66),rambut=True,halus=2):
    with bpy.data.libraries.load(K+f'figur_{pose}.blend') as (a,b): b.objects=['badan','jubah_siap']
    B,J=b.objects; I=bpy.data.objects.new('orang',None); link(I)
    for o in (B,J): link(o); o.parent=I
    H=M([list(B['kepala'])[i*4:i*4+4] for i in range(4)]); at=[d.value for d in B.data.attributes['bhg'].data]; rs=[V(d.vector) for d in B.data.attributes['rehat'].data]
    TG=bpy.data.objects.new('badan_penuh',B.data.copy()); link(TG); TG.parent=I; TG.hide_render=True   # sasaran: kain mesti di luar badan
    # elips kepala pada paras jalur kopiah
    z0=1.603; Rg=[r for r in rs if abs(r.z-z0)<.02 and abs(r.x)<.12]; rx=max(abs(r.x) for r in Rg if r.y<.0 or True)*.985+.003; y0,y1=min(r.y for r in Rg),max(r.y for r in Rg); ry=(y1-y0)/2+.005; cy=(y0+y1)/2; rx=min(rx,.082)
    v=[];f=[];n=72; prof=[(1.0,0),(1.015,.002),(1.02,.012),(1.015,.030),(1.0,.052),(.975,.068),(.93,.080),(.84,.089),(.68,.094),(.45,.096),(.2,.097),(.02,.097)]
    for k,h in prof:
        for i in range(n): a=2*math.pi*i/n; q=V((rx*k*math.cos(a),cy+ry*k*math.sin(a),z0-.010+h+.018*(-math.sin(a)*.5+.0)*(1-h/.1))); v.append(H@q)
    for j in range(len(prof)-1):
        for i in range(n): i2=(i+1)%n; f.append((j*n+i,j*n+i2,(j+1)*n+i2,(j+1)*n+i))
    f.append(tuple(range((len(prof)-1)*n,len(prof)*n)))
    kp=jar('kopiah',v,f,None,True); kp.parent=I; so=kp.modifiers.new('s','SOLIDIFY'); so.thickness=.002; kp.modifiers.new('ss','SUBSURF').render_levels=2
    m=polos('kopiah',(.80,.78,.72),.85,Sheen_Weight=.3); N=m.node_tree.nodes; L=m.node_tree.links; vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=330; tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],vo.inputs['Vector']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.6; bp.inputs['Distance'].default_value=.0015; L.new(vo.outputs['Distance'],bp.inputs['Height']); L.new(bp.outputs[0],bsdf(m).inputs['Normal']); kp.data.materials.append(m)
    # kulit dan rambut
    sk=polos('kulit',(.35,.225,.155),.5,Subsurface_Weight=.12,Subsurface_Scale=.02); sk.node_tree.nodes; B.data.materials.clear(); B.data.materials.append(sk)
    rb=polos('kulitkepala',(.045,.032,.026),.7); B.data.materials.append(rb); rm=bpy.data.materials.new('rambut'); rm.use_nodes=True; T=rm.node_tree; T.nodes.clear(); hb=T.nodes.new('ShaderNodeBsdfHairPrincipled'); hb.parametrization='MELANIN'; hb.inputs['Melanin'].default_value=.93; hb.inputs['Roughness'].default_value=.35; ou=T.nodes.new('ShaderNodeOutputMaterial'); T.links.new(hb.outputs[0],ou.inputs[0]); B.data.materials.append(rm)
    def bulu(r):   # kawasan rambut: belakang dan sisi, bawah kopiah hingga tengkuk
        if r.z<1.515 or r.z>1.69: return 0
        if abs(r.x)>.078 and r.y<.0 and r.z<1.60: return 0    # telinga
        had=1.522+max(0,(.0-r.y))*1.35
        return 1 if r.y>-.045 and had<r.z<1.594 else 0
    vg=B.vertex_groups.new(name='rambut'); hid=[bulu(r) if at[i] in(1,2) else 0 for i,r in enumerate(rs)]; [vg.add([i],1,'REPLACE') for i,h in enumerate(hid) if h]
    bm=bmesh.new(); bm.from_mesh(B.data); bm.verts.ensure_lookup_table(); buang=[p for p in bm.faces if not all(at[q.index] in (1,2,3,4) or (at[q.index]==5 and abs(rs[q.index].x)>.355) or (at[q.index]==0 and rs[q.index].z>1.29 and abs(rs[q.index].x)<.15) for q in p.verts)]
    for p in bm.faces:
        if all(hid[q.index] for q in p.verts): p.material_index=1
        if all(rs[q.index].z<1.420+.35*max(0,rs[q.index].y-.02) for q in p.verts) and any(at[q.index]==0 for q in p.verts): p.material_index=3   # dada: warna kain, supaya tiada celah kulit di kolar
    bmesh.ops.delete(bm,geom=buang,context='FACES'); bm.to_mesh(B.data); bm.free(); ss=B.modifiers.new('ss','SUBSURF'); ss.render_levels=halus; ss.levels=1
    if rambut:
        ps=B.modifiers.new('rambut','PARTICLE_SYSTEM').particle_system; q=ps.settings; ps.vertex_group_density='rambut'; q.type='HAIR'; q.count=9000; q.hair_length=.011; q.use_advanced_hair=True; q.brownian_factor=.004; q.hair_step=3; q.material=3; q.root_radius=.10; q.tip_radius=.03; q.radius_scale=.004; q.use_modifier_stack=False
    LH=M([list(B['leher'])[i*4:i*4+4] for i in range(4)])
    for q in J.data.vertices: q.co.z=max(q.co.z,.004)
    J.data.materials.clear(); jm=foto('cotton_jersey',2.6,(1,1,1),0,1,.35,sheen=.25); jm.name='jubah'; b=bsdf(jm)
    for l in list(jm.node_tree.links):
        if l.to_socket==b.inputs['Base Color']: jm.node_tree.links.remove(l)
    b.inputs['Base Color'].default_value=(*warna,1); J.data.materials.append(jm); B.data.materials.append(jm)
    c=J.modifiers.new('l','CORRECTIVE_SMOOTH'); c.use_only_smooth=True; c.iterations=6; c.factor=.5; w=J.modifiers.new('luar','SHRINKWRAP'); w.target=TG; w.wrap_method='NEAREST_SURFACEPOINT'; w.wrap_mode='OUTSIDE'; w.offset=.005
    # kolar tegak: bermula dari tepi leher jubah, naik rapat ke leher
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(J.evaluated_get(dg)); bm=bmesh.new(); bm.from_mesh(me); tp={v for e in bm.edges if e.is_boundary for v in e.verts}; G=[]; sudah=set()
    for v0 in tp:
        if v0 in sudah: continue
        g=[v0]; sudah.add(v0)
        while True:
            n=[e.other_vert(g[-1]) for e in g[-1].link_edges if e.is_boundary and e.other_vert(g[-1]) not in sudah]
            if not n: break
            g.append(n[0]); sudah.add(n[0])
        G.append([v.co.copy() for v in g])
    ps=LH@V((0,.015,1.40)); g=min((q for q in G if len(q)>14),key=lambda q:(sum(q,V())/len(q)-ps).length); Li=LH.inverted(); v=[];f=[]; n=len(g); print('KOLAR',n,round((sum(g,V())/n-ps).length,3))
    for t,r,h in ((0,0,0),(.0,.0,.002),(.5,.074,1.412),(.88,.069,1.428),(1,.0675,1.443)):
        for q in g: l=Li@q; a=math.atan2(l.y-.015,l.x); k=LH@V((r*math.cos(a),.015+r*1.04*math.sin(a),h+.014*math.sin(a))) if r else q+V((0,0,h)); v.append(q.lerp(k,t) if r else k)
    for j in range(4):
        for i in range(n): i2=(i+1)%n; f.append((j*n+i,j*n+i2,(j+1)*n+i2,(j+1)*n+i))
    bm.free(); KO=jar('kolar',v,f,None,True); KO.parent=I; KO.data.materials.append(jm); c2=KO.modifiers.new('l','CORRECTIVE_SMOOTH'); c2.use_only_smooth=True; c2.iterations=3; c2.factor=.4; w2=KO.modifiers.new('luar','SHRINKWRAP'); w2.target=TG; w2.wrap_method='NEAREST_SURFACEPOINT'; w2.wrap_mode='OUTSIDE'; w2.offset=.004; KO.modifiers.new('ss','SUBSURF').render_levels=2; q=KO.modifiers.new('s','SOLIDIFY'); q.thickness=.0025
    J.modifiers.new('ss','SUBSURF').render_levels=2; so=J.modifiers.new('so','SOLIDIFY'); so.thickness=.0016
    I.location=loc; I.rotation_euler=(0,0,math.radians(rot)); return I
def kepala_tidur(loc,miring=62):
    # kepala dan leher sahaja, baring atas bantal; muka menghala ke dinding
    o=orang('qiyam',rambut=True); B=[x for x in o.children if x.name.startswith('badan')][0]; H=M([list(B['kepala'])[i*4:i*4+4] for i in range(4)])
    for x in list(o.children):
        if x!=B: bpy.data.objects.remove(x,do_unlink=True)
    at=[d.value for d in B.data.attributes['bhg'].data]; bm=bmesh.new(); bm.from_mesh(B.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[v for v in bm.verts if at[v.index] not in(1,2)],context='VERTS'); bm.to_mesh(B.data); bm.free()
    q=M.Translation((loc[0]-.02,loc[1]-.76,.66))@M.Rotation(math.radians(miring),4,'Y')@M.Rotation(math.radians(90),4,'X')@M.Translation((0,.045,-1.60))@H.inverted(); o.matrix_world=q; return o
