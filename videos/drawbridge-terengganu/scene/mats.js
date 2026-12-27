// Bahan: tekstur foto PBR (CC0) + warna sebenar daripada rakaman dron + imbasan biru.
import * as THREE from 'three';
import TP from './tapak.json' with { type: 'json' };
export { TP };
export const MIN = { x: TP.pusat[0], n: TP.pusat[1] }; // pusat gelombang warna
const PK = TP.petak, f4 = v => Number(v).toFixed(4);
const V = v => ({ value: v });
export const U = { kam: V(new THREE.Vector3()), wave: V(1e5), scanH: V(1e4), wet: V(0), sun: V(new THREE.Vector3(0, 1, 0)), sunC: V(new THREE.Color()), ao: V(null), og: V(null), or: V(null), om: V(null), hor: V(null), horG: V(1), horR: V(0), refl: V(null), reflM: V(new THREE.Matrix4()), reflOn: V(0), time: V(0), wind: V(0), rainA: V(0), neon: V(0), wn: V(null), lampR: V(0), lp: V(null), pal: V(Array.from({ length: 6 }, () => new THREE.Vector3())) };
export const NYALA = []; // bahan yang menyala waktu malam: {m, k (kuat), r (jejari dari jambatan)}
export const nyala = (m, warna, k, r = 0) => { m.emissive.set(warna); m.emissiveIntensity = 0; NYALA.push({ m, k, r }); return m; };
const TX = {}, AVG = {}, L = new THREE.TextureLoader();
const load = async (u, srgb, rep = true) => { const t = await L.loadAsync(u); if (srgb) t.colorSpace = THREE.SRGBColorSpace; if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t; };
export async function prep() {
  const N = ['asphalt_02', 'gravel_concrete_03', 'gravel_floor_02', 'leafy_grass', 'sparse_grass', 'aerial_grass_rock', 'roof_tiles_14', 'plastered_wall_04', 'brick_wall_10', 'concrete_floor_worn_001', 'palm_tree_bark', 'weathered_brown_planks'];
  await Promise.all(N.flatMap(n => ['diff', 'nor', 'arm'].map(async k => { const t = TX[n + '_' + k] = await load(`/assets/pbr/${n}_${k}.jpg`, k === 'diff'); if (k !== 'diff') return; const c = document.createElement('canvas'); c.width = c.height = 1; const g = c.getContext('2d'); g.imageSmoothingQuality = 'high'; const q = document.createElement('canvas'); q.width = q.height = 32; const h = q.getContext('2d'); h.imageSmoothingQuality = 'high'; h.drawImage(t.image, 0, 0, 32, 32); const d = h.getImageData(0, 0, 32, 32).data; let r = [0, 0, 0]; for (let i = 0; i < d.length; i += 4) for (let j = 0; j < 3; j++) r[j] += Math.pow(d[i + j] / 255, 2.2) / 1024; AVG[n] = new THREE.Vector3(...r); })));
  // peta petak (tools/orto.py). Projek baharu bermula dengan peta kosong 1x1: tiada teduhan bakar dan tiada warna rakaman
  U.ao.value = await load('/data/ao.png', 0, false); U.og.value = await load('/data/orto-tanah.jpg', 1, false); U.or.value = await load('/data/orto-bumbung.jpg', 1, false); U.om.value = await load('/data/orto-topeng.png', 0, false);
}
export const atlas = async n => { const [d, m] = await Promise.all([load(`/data/pokok-${n}.png`, 1, false), load(`/data/pokok-${n}-n.png`, 0, false)]); return { d, m }; };

const COMMON = `
varying vec3 vW; varying vec2 vU2; uniform float uWave,uScanH,uWet,uHorG,uHorR,uReflOn,uTime,uRainA; uniform vec3 uSun,uSunC; uniform sampler2D uAO,uOG,uOR,uOM,uHor,uRefl; uniform mat4 uReflM; uniform float uNeon,uWind,uLampR; uniform sampler2D uLP; uniform vec3 uPal[6]; uniform sampler2D uWN;
float ln(float v,float w){float f=abs(fract(v-.5)-.5)/max(fwidth(v),1e-4);return 1.-min(f/w,1.);}
float hs(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+1.),f.x),f.y);}
float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*vn(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.;a*=.5;}return s/.9375;}
`;
// Pilihan d: ground, pbr, s (meter setiap jubin), ns, amt, orto 'g'|'r', rib, pud, noao, dirt, bb (papan pokok)
export function dual(m, o = {}) {
  const T = o.pbr && { d: TX[o.pbr + '_diff'], n: TX[o.pbr + '_nor'], a: TX[o.pbr + '_arm'] }, T2 = o.pbr2 && TX[o.pbr2 + '_diff'], f = v => Number(v).toFixed(4);
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, { uWave: U.wave, uScanH: U.scanH, uWet: U.wet, uSun: U.sun, uSunC: U.sunC, uAO: U.ao, uOG: U.og, uOR: U.or, uOM: U.om, uHor: U.hor, uHorG: U.horG, uHorR: U.horR, uRefl: U.refl, uReflM: U.reflM, uReflOn: U.reflOn, uTime: U.time, uRainA: U.rainA, uWind: U.wind, uNeon: U.neon, uWN: U.wn, uLampR: U.lampR, uLP: U.lp, uPal: U.pal });
    if (T) Object.assign(s.uniforms, { tD: V(T.d), tN: V(T.n), tA: V(T.a), tAv: V(AVG[o.pbr]) }); if (T2) Object.assign(s.uniforms, { tD2: V(T2), tAv2: V(AVG[o.pbr2]) }); if (o.bb) Object.assign(s.uniforms, { bD: V(o.bb.d), bN: V(o.bb.m) });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vW; varying vec2 vU2;' + (o.tao ? 'attribute float aAO; varying float vAO;' : '') + (o.bb ? BBV(o.bb) : 'uniform float uTime,uWind;'));
    if (o.bb) s.vertexShader = s.vertexShader.replace('#include <project_vertex>', 'vec3 bp=bbPos(cameraPosition,false);vW=bp;vU2=vec2(0.);vec4 mvPosition=viewMatrix*vec4(bp,1.);gl_Position=projectionMatrix*mvPosition;').replace('#include <worldpos_vertex>', 'vec4 worldPosition=vec4(vW,1.);');
    else s.vertexShader = s.vertexShader.replace('#include <project_vertex>', `#include <project_vertex>
      vec4 wq=vec4(transformed,1.);
      #ifdef USE_INSTANCING
      wq=instanceMatrix*wq;
      #endif
      vW=(modelMatrix*wq).xyz; vU2=uv;${o.tao ? 'vAO=aAO;' : ''}${o.leaf ? `{float lh=length(transformed.xz); vW.xz+=uWind*lh*.045*vec2(sin(uTime*2.1+vW.x*.35+vW.z*.2),cos(uTime*1.7+vW.z*.4)); vW.y+=uWind*lh*.03*sin(uTime*3.3+vW.x*1.3+vW.z); mvPosition=viewMatrix*vec4(vW,1.); gl_Position=projectionMatrix*mvPosition;}` : ''}`);
    const F = s.fragmentShader.replace('#include <common>', '#include <common>' + COMMON + (o.tao ? 'varying float vAO;' : '') + (o.laut ? 'vec3 lautN; float lautS;' : '') + (T ? 'uniform sampler2D tD,tN,tA; uniform vec3 tAv;' : '') + (T2 ? 'uniform sampler2D tD2; uniform vec3 tAv2;' : '') + (o.bb ? 'uniform sampler2D bD,bN; varying vec2 vB; varying vec3 bR,bUp,bZ; varying float bH;' : ''))
      .replace('#include <color_fragment>', `#include <color_fragment>
      vec3 gN=${o.laut ? 'vec3(0.,1.,0.)' : 'normalize(cross(dFdx(vW),dFdy(vW)))'}; vec3 an=abs(gN); vec2 wuv=an.y>.5?vW.xz:(an.x>an.z?vW.zy:vW.xy); float upk=smoothstep(.45,.8,an.y);
      vec2 ou=vec2((vW.x-(${f4(PK.x0)}))/${f4(PK.x1 - PK.x0)},1.-((${f4(PK.n1)})+vW.z)/${f4(PK.n1 - PK.n0)}); bool inM=ou.x>0.&&ou.x<1.&&ou.y>0.&&ou.y<1.;
      float puddle=0.; vec3 det=vec3(1.); vec3 arm=vec3(1.,.8,0.);
      ${o.bb ? `vec4 bt=texture2D(bD,vB); diffuseColor.rgb*=bt.rgb/max(bt.a,.5);` : ''}
      ${T ? `vec2 pu=wuv/${f(o.s || 2)}; vec2 pu2=mat2(.8,.6,-.6,.8)*wuv/${f((o.s || 2) * 3.7)}+.37; arm=texture2D(tA,pu).rgb;
      det=mix(texture2D(tD,pu).rgb,texture2D(tD,pu2).rgb,.42)/tAv; ${T2 ? 'float bl2=smoothstep(.42,.6,fb(vW.xz*.045+3.)); det=mix(det,texture2D(tD2,pu*.8).rgb/tAv2*vec3(1.25,.95,.75),bl2);' : ''} det=mix(vec3(1.),clamp(det,0.,3.),${f(o.amt ?? 1)}); diffuseColor.rgb*=det;` : ''}
      ${o.bb || o.clean ? '' : o.halus ? `diffuseColor.rgb*=.93+.14*fb(wuv*.09+5.); diffuseColor.rgb*=.97+.06*fb(wuv*1.7); if(an.y<.5) diffuseColor.rgb*=1.-.16*smoothstep(.5,.85,fb(vec2(wuv.x*2.3,wuv.y*.07)))*smoothstep(.35,.7,fb(wuv*.05+9.));` : `diffuseColor.rgb*=.8+.4*fb(wuv*.11+5.); diffuseColor.rgb*=.92+.16*fb(wuv*1.7);`}
      ${o.keping ? `{ vec2 ki=floor(vU2/vec2(${o.keping.map(f4).join(',')})+.5); float h=hs(ki+7.); diffuseColor.rgb*=.88+.24*h; if(h>.93) diffuseColor.rgb*=1.35; }` : ''}
      ${o.pasang ? `if(vW.y<3.4){float py=vW.y+.7*fb(wuv*vec2(1.3,.5)); diffuseColor.rgb*=mix(vec3(.2,.17,.12),vec3(1.),smoothstep(.45,1.7,py)); diffuseColor.rgb*=mix(vec3(1.),vec3(.86,.66,.44),smoothstep(3.1,1.6,py)*smoothstep(.7,1.6,py)*.6); if(an.y<.5) diffuseColor.rgb*=1.-.55*smoothstep(.52,.74,fb(vec2(wuv.x*1.7,vW.y*.16+3.)))*smoothstep(3.3,2.4,vW.y);}` : ''}
      ${o.laut ? `{ vec2 q=vW.xz; float dst=distance(cameraPosition,vW); vec2 w1=vec2(uTime*.9,uTime*.45); vec2 sl=(texture2D(uWN,(q+w1*1.6)/13.).xy-.5)*.55+(texture2D(uWN,(mat2(.8,.6,-.6,.8)*q-w1*2.4)/37.).xy-.5)*.75+(texture2D(uWN,(mat2(.6,-.8,.8,.6)*q+w1*4.)/121.).xy-.5)*.4+(texture2D(uWN,(q-w1*.8)/4.7).xy-.5)*.95+(texture2D(uWN,(mat2(.28,.96,-.96,.28)*q+w1*.6)/1.9).xy-.5)*.55*exp(-dst/70.); float laju=.45+.55*fb(q*.008+uTime*.01); sl*=(.26+uWind*.52)*laju*mix(1.,1.8,smoothstep(150.,900.,vW.x-vW.z*.3)); lautN=normalize(vec3(sl.x,1.,sl.y)); lautS=(.02+.065*(1.-exp(-dst/110.)))*(.7+uWind*.35); if(uRainA>.02){ for(int k=0;k<3;k++){ float fk=float(k),sk=k==0?1.9:(k==1?3.1:5.2); vec2 rp=mat2(.8,.6,-.6,.8)*q*sk+fk*7.3,ci=floor(rp); float q0=uTime*(2.4+fk*.8)+hs(ci+fk*13.)*9.,ph=fract(q0),n0=floor(q0); vec2 ct=vec2(hs(ci+n0*1.3+fk),hs(ci.yx+n0*2.1+4.))*.44-.22,cf=fract(rp)-.5-ct; float d_=length(cf),R_=ph*.3; lautN.xz+=cf/max(d_,.02)*sin((d_-R_)*58.)*.42*uRainA*smoothstep(.085,.0,abs(d_-R_))*(1.-ph)*(1.-ph)*smoothstep(130./sk,26./sk,dst); } float bt=hs(floor(q*7.)+floor(uTime*14.)*3.7)-.5; lautN.xz+=vec2(bt,hs(floor(q.yx*7.)+floor(uTime*14.)*5.1)-.5)*.16*uRainA*smoothstep(95.,18.,dst); lautS+=.075*uRainA; }
        float lt=smoothstep(170.,620.,vW.x-vW.z*.35+130.*(fb(q*.004)-.5)); diffuseColor.rgb=mix(mix(vec3(.082,.142,.1),vec3(.118,.148,.094),fb(q*.006+2.)),vec3(.02,.105,.13),lt); diffuseColor.rgb*=1.+clamp(dot(lautN.xz,normalize(uSun.xz+1e-4))*1.5,-.22,.32)*exp(-distance(cameraPosition,vW)/520.)*mix(1.,.6,lt); }` : ''}
      ${o.dirt ? `if(an.y<.5){float st=fb(vec2((vW.x+vW.z)*3.1,vW.y*.22)); diffuseColor.rgb*=mix(vec3(1.),vec3(.7,.68,.63),smoothstep(.45,.85,st)*${f(o.dirt)}); ${o.tao ? '' : 'diffuseColor.rgb*=mix(vec3(.62,.55,.46),vec3(1.),smoothstep(0.,.9,vW.y+.5*fb(wuv*2.)));'}}` : ''}
      ${o.orto === 'g' ? `if(inM){float k=texture2D(uOM,ou).g; vec3 og=texture2D(uOG,ou).rgb; float cs=clamp((max(og.r,max(og.g,og.b))-min(og.r,min(og.g,og.b)))*5.,0.,1.); diffuseColor.rgb=mix(diffuseColor.rgb,og*.82*mix(det,vec3(1.),cs*.35),k);}` : ''}
      ${o.orto === 'r' ? `if(inM&&an.y>.5){float k=smoothstep(.4,.8,texture2D(uOM,ou).r); vec3 oc=texture2D(uOR,ou).rgb; float lu=dot(oc,vec3(.3,.6,.1)); oc=max(mix(vec3(lu),oc,1.05),0.); diffuseColor.rgb=mix(diffuseColor.rgb,oc*.78*mix(vec3(1.),det,.5),k);}` : ''}
      ${o.pud ? `puddle=smoothstep(.56,.62,fb(vW.xz*.16+11.)+.05*vn(vW.xz*3.))*step(.02,uWet)*uWet*upk;` : ''}
      float wk=uWet*mix(.35,1.,upk); diffuseColor.rgb*=1.-${f(o.ground ? .45 : .2)}*wk; diffuseColor.rgb*=1.-.35*puddle;
      float ribK=0.; vec3 ribN=vec3(0.);
      ${o.rib ? `{float p=${f(o.rib)}; float fw=fwidth(vU2.x)/p; ribK=1.-smoothstep(.16,.5,fw); float ph=fract(vU2.x/p); float sl=smoothstep(.0,.08,ph)*(1.-smoothstep(.16,.24,ph))-smoothstep(.34,.42,ph)*(1.-smoothstep(.5,.58,ph)); float hi=smoothstep(.08,.2,ph)*(1.-smoothstep(.38,.5,ph));
        vec3 px_=dFdx(vW),py_=dFdy(vW); float du=dFdx(vU2.x),dv=dFdy(vU2.x); vec3 r1=cross(py_,gN),r2=cross(gN,px_); vec3 gu=(du*r1+dv*r2)*sign(dot(px_,r1)); ribN=-gu/max(length(gu),1e-9)*sl*.55*ribK; diffuseColor.rgb*=1.-(1.-hi)*.16*ribK;
        float seam=1.-smoothstep(0.,.03,abs(fract(vU2.y/1.1+hs(vec2(floor(vU2.x/1.),3.))*.12)-.5)); diffuseColor.rgb*=1.-seam*.1*ribK;}` : ''}`)
      .replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>
      roughnessFactor*=${T ? 'mix(1.,arm.g/.8,.7)' : '1.'}; roughnessFactor=clamp(roughnessFactor+(.5-fb(wuv*.7+9.))*${o.rib ? '.08' : '.22'},.03,1.); roughnessFactor=mix(roughnessFactor,min(roughnessFactor,${o.pud ? '.42' : o.ground ? '.8' : '.24'}),wk*.85); roughnessFactor=mix(roughnessFactor,.035,puddle);`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
      { vec3 wn=inverseTransformDirection(normal,viewMatrix);
      ${T ? `vec3 tn=texture2D(tN,pu).xyz*2.-1.; tn.xy*=${f(o.ns ?? 1)}*(1.-puddle); wn+=an.y>.5?vec3(tn.x,0.,-tn.y)*sign(wn.y):(an.x>an.z?vec3(0.,tn.y,tn.x):vec3(tn.x,tn.y,0.));` : ''}
      ${o.keping ? `{ vec2 kc=vU2/vec2(${o.keping.map(f4).join(',')})+.5; vec2 ki=floor(kc),kf=fract(kc)-.5; float h1=hs(ki+3.),h2=hs(ki*1.7+31.); vec3 tg=normalize(cross(vec3(0.,1.,0.),wn)+1e-5); wn=normalize(wn+tg*((h1-.5)*.075+kf.x*.05)+vec3(0.,1.,0.)*((h2-.5)*.075+kf.y*.05)); }` : ''}${o.laut ? 'wn=lautN;' : ''} wn+=ribN*(1.-wk*.2); ${o.pud ? 'if(uRainA>.02){vec2 rp=vW.xz*2.3; vec2 ci=floor(rp); float q0=uTime*2.1+hs(ci)*9.,ph=fract(q0); float q=hs(ci+floor(q0)*3.1); vec2 cf=fract(rp)-.5; float d_=length(cf); wn.xz+=normalize(cf+1e-4)*sin((d_-ph*.45)*46.)*.09*uRainA*puddle*smoothstep(.14,.0,abs(d_-ph*.45))*(1.-ph)*step(.35,q);}' : ''}
      ${o.bb ? `vec3 bn=texture2D(bN,vB).xyz*2.-1.; vec3 sph=vec3((vBq.xy)*1.1,.55); bn=normalize(mix(normalize(bn),normalize(sph),.62)); wn=normalize(bR*bn.x+bUp*bn.y+bZ*bn.z); wn=normalize(wn+vec3(0.,.35,0.));` : ''}
      normal=normalize((viewMatrix*vec4(normalize(wn),0.)).xyz); }`)
      .replace('#include <aomap_fragment>', `#include <aomap_fragment>
      float a_=1.; { float a=1.; ${o.bb ? 'a=mix(.3,1.,smoothstep(-.55,.75,vBq.y+.25*length(vBq)))*bH;' : o.tao ? 'a=vAO;' : o.noao || o.laut ? 'a=smoothstep(-.25,.75,vW.y);' + (o.laut ? 'a=1.;' : '') : `if(inM){vec3 q=texture2D(uAO,ou).rgb; float hh=q.b*${f4(PK.tinggiMaks)}; a=mix(q.g,q.r,smoothstep(hh-.55,hh-.3,vW.y)); if(an.y<.5) a=mix(a,max(a,.85),smoothstep(.6,6.,vW.y));}`} ${T ? 'a*=mix(1.,arm.r,.8);' : ''} a_=a;
        reflectedLight.indirectDiffuse*=a*(1.+.35*(1.-a)*diffuseColor.rgb); reflectedLight.indirectSpecular*=mix(a*a,1.,${o.noao ? '.6' : o.clean ? '.4' : '.12'})${o.bb ? '*.35' : ''}; ${o.air ? 'reflectedLight.directSpecular*=.12; reflectedLight.indirectSpecular*=.45;' : o.bb ? 'reflectedLight.directSpecular*=.3;' : o.rib ? 'reflectedLight.directSpecular*=mix(.3,.8,uWet); reflectedLight.indirectSpecular*=mix(.45,1.,uWet);' : o.pbr2 ? 'reflectedLight.directSpecular*=.12; reflectedLight.indirectSpecular*=.3;' : o.ground ? 'reflectedLight.directSpecular*=mix(.14,.55,uWet);' : ''} reflectedLight.directDiffuse*=mix(1.,smoothstep(0.,.35,a),.7);
        ${o.bb || o.leaf ? `vec3 vv=normalize(cameraPosition-vW); float tr=pow(max(dot(-vv,uSun),0.),2.5); reflectedLight.directDiffuse+=diffuseColor.rgb*vec3(1.,1.2,.4)*uSunC*(.02+tr*.24)*a;` : ''} }`)
      .replace('#include <opaque_fragment>', `
      { float lq=dot(outgoingLight,vec3(1.)); if(!(lq>=0.&&lq<1e4)) outgoingLight=vec3(.06,.075,.07); }
      ${o.laut ? `if(uReflOn>0.){ vec3 vd=normalize(cameraPosition-vW); vec4 rc=uReflM*vec4(vW,1.); vec2 ru=rc.xy/rc.w; vec2 dn=lautN.xz; vec3 fw=normalize(vec3(vd.x,0.,vd.z)+1e-4); float along=dot(dn,fw.xz), side=dot(dn,vec2(-fw.z,fw.x)); ru+=vec2(side*.16,along*.34); float jt=hs(gl_FragCoord.xy*.71)-.5; vec3 rf=vec3(0.); float mlm=smoothstep(1.,60.,uLampR),ls=lautS*(1.+3.2*mlm); for(int i=0;i<13;i++){ float q=(float(i)-6.+jt)*.17; rf+=min(texture2D(uRefl,clamp(ru+vec2(q*ls*.18*fract(float(i)*.37),q*ls),vec2(.002),vec2(.998))).rgb,vec3(mix(6.,1.7,mlm))); } rf*=(1.+.8*mlm)/13.; if(!(dot(rf,vec3(1.))<1e4)) rf=outgoingLight; float nv=min(1.,max(dot(vd,normalize(vec3(dn.x*.7,1.,dn.y*.7))),0.02)); float Fr=.02+.98*pow(1.-nv,5.); Fr*=mix(1.,.72,smoothstep(80.,1500.,length(vViewPosition))); outgoingLight=outgoingLight*(1.-Fr)+rf*Fr; }` : ''}
      ${o.laut ? '' : `if(uLampR>0.){ vec4 lm=texture2D(uLP,clamp(vW.xz/1520.+.5,vec2(0.),vec2(1.))); float ld=length(vW.xz),lb=lm.a*32.; outgoingLight+=diffuseColor.rgb*lm.rgb*1.15*smoothstep(ld,ld+40.,uLampR)*smoothstep(lb-3.,lb-1.,vW.y)*exp(-max(0.,vW.y-lb-6.)/4.)*(${o.bb ? '.55' : '.3+.7*smoothstep(.2,.9,an.y)'})*(.5+.5*a_); }`}
      ${o.neon ? `if(uNeon>0.){ float h=vW.y,dz=abs(abs(vW.z)-38.85),xx=abs(vW.x-.8); bool ut=vW.z<0.; vec3 cA=ut?uPal[3]:uPal[0],cB=ut?uPal[4]:uPal[1],cC=ut?uPal[5]:uPal[2],e=vec3(0.); float mn=smoothstep(15.,8.,dz)*smoothstep(9.,13.,xx);
        ${o.neon === 1 ? 'e=(cA*(2.7*exp(-max(h-3.,0.)/8.)+.42*exp(-max(h-3.,0.)/26.))+vec3(.95,.8,.72)*.075)*mn*smoothstep(2.6,5.,h); e+=cB*.34*exp(-abs(h-15.)/12.)*smoothstep(36.,30.,abs(vW.z));' : ''}
        ${o.neon === 2 ? 'e=cB*mix(vec3(1.),vec3(.72,1.05,1.12),smoothstep(18.,58.,h))*(h<57.4?1.8*exp(-max(h-15.,0.)/11.)+.34*exp(-max(h-15.,0.)/40.):.3+.75*pow(xx/17.4,2.));' : ''}
        ${o.neon === 3 ? 'e=vec3(4.2,4.4,4.7)*(.75+.5*exp(-max(h-3.,0.)/30.));' : ''}
        ${o.neon === 5 ? 'e=(vec3(.85,.9,1.)*(.13+.2*exp(-max(h-3.,0.)/28.))+cA*(1.5*exp(-max(h-3.,0.)/9.)+.25*exp(-max(h-3.,0.)/28.)))*mn;' : ''}
        ${o.neon === 6 ? 'e=cC*.8*exp(-max(h-91.,0.)/4.6);' : ''}
        ${o.neon === 7 ? 'float yb=abs(vW.z); e=vec3(1.,.76,.3)*1.7*exp(-abs(h-11.)/3.4)*smoothstep(41.,45.,yb)*exp(-max(yb-58.,0.)/9.)*smoothstep(14.,7.,xx)+cA*.7*exp(-max(h-3.,0.)/8.)*smoothstep(10.,15.,xx)*step(yb,60.)+cB*.26*exp(-abs(h-15.)/16.)*smoothstep(36.,30.,yb);' : ''}
        outgoingLight+=${o.neon === 6 ? 'mix(diffuseColor.rgb,vec3(dot(diffuseColor.rgb,vec3(1.25))+.008),.85)' : 'diffuseColor.rgb'}*e*uNeon*(an.y>.6?.25:1.)*(.35+.65*a_); }` : ''}
      ${o.neonK ? `if(uNeon>0.) outgoingLight+=mix(vec3(1.,.86,.62),vec3(.7,.9,1.),hs(floor(vW.xz*.31)))*uNeon*(vW.y>50.?.17:.3)*(.35+.65*hs(floor(vW.xz*.8)+floor(vW.y)));` : ''}
      ${o.jendela ? `if(uLampR>0.){ float ld=length(vW.xz); vec3 ci=floor(vW/vec3(2.7,3.3,2.7)); float r=hs(ci.xz+ci.y*7.3); outgoingLight+=smoothstep(ld,ld+40.,uLampR)*step(${f(o.jendela)},r)*mix(vec3(1.,.7,.36),vec3(.8,.9,1.),step(.87,r))*(.5+1.1*fract(r*37.)); }` : ''}
      ${o.pud ? `if(uReflOn>0.){vec4 rc=uReflM*vec4(vW,1.); vec2 ru=rc.xy/rc.w+inverseTransformDirection(normal,viewMatrix).xz*.06; vec3 rf=texture2D(uRefl,ru).rgb; float nv=max(dot(normalize(cameraPosition-vW),vec3(0.,1.,0.)),0.); float Fr=.03+.97*pow(1.-nv,5.); outgoingLight=mix(outgoingLight,rf,clamp(Fr*(puddle*1.15+wk*.3),0.,1.)*uReflOn);}` : ''}
      #include <opaque_fragment>
      float dd=distance(vW.xz,vec2(${MIN.x.toFixed(1)},${(-MIN.n).toFixed(1)}));
      #ifdef IMBAS
      if(vW.y>uScanH && dd<${f(TP.imbasJauh || 400)}) discard;
      #endif
      float k=smoothstep(uWave-3.,uWave+1.,dd);
      if(k>0.){
        float far=exp(-length(vViewPosition)/260.);
        float g=${o.ground ? '(ln(vW.x/10.,1.2)+ln(vW.z/10.,1.2))*.32*far' : o.bb ? '.0' : '(ln(vW.y/' + f(TP.garis || .9) + ',1.)*.55+ln((vW.x+vW.z)/' + f((TP.garis || .9) * 1.45) + ',1.)*.35)*far'};
        float fr=pow(1.-abs(dot(normalize(vViewPosition),normal)),2.);
        float sp=step(${o.bb ? '.72' : '.86'},fract(sin(dot(floor(vW*5.),vec3(12.9,78.2,37.7)))*43758.5))*far;
        vec3 sc=vec3(.05,.32,1.)*(${o.ground ? '.018' : '.07+fr*.55+sp*.5'}+g);
        sc+=vec3(.3,.75,1.)*smoothstep(.7,0.,abs(vW.y-uScanH))*${o.ground ? '.06' : '1.1'};
        gl_FragColor.rgb=mix(gl_FragColor.rgb,sc,k);
      }
      gl_FragColor.rgb+=vec3(.25,.7,1.)*exp(-abs(dd-uWave)*.55)*(uWave>1.&&uWave<9e3?1.3:0.);`)
      .replace('#include <fog_fragment>', `
      #ifdef USE_FOG
      { vec3 fv=vW-cameraPosition; float fl=length(fv); vec3 fc=texture2D(uHor,vec2(fract((atan(fv.z,fv.x)-uHorR)/6.2831853+.5),.5)).rgb*uHorG; float fk=1.-exp(-pow(fl*fogDensity,1.35)); float kk=1.-smoothstep(uWave-3.,uWave+1.,distance(vW.xz,vec2(${MIN.x.toFixed(1)},${(-MIN.n).toFixed(1)}))); gl_FragColor.rgb=mix(gl_FragColor.rgb,mix(fogColor,fc,kk),fk); }
      #endif`);
    s.fragmentShader = o.bb ? F.replaceAll('vBq', 'vBQ').replace('varying vec2 vB;', 'varying vec2 vB; varying vec2 vBQ;') : F;
  };
  m.customProgramCacheKey = () => 'd2' + JSON.stringify({ ...o, bb: o.bb ? [o.bb.r, o.bb.cy] : 0 });
  return m;
}
// papan pokok: sentiasa menghadap kamera, memilih imej ikut ketinggian pandangan
const BBV = b => `
varying vec2 vB; varying vec2 vBQ; varying vec3 bR,bUp,bZ; varying float bH; uniform float uTime,uWind;
vec3 bbPos(vec3 eye,bool sh){ mat4 im=modelMatrix*instanceMatrix; vec3 c=im[3].xyz; float s=length(im[1].xyz); c.y+=s*${b.cy.toFixed(4)};
 vec3 z=sh?normalize(eye):normalize(eye-c); float el=asin(clamp(z.y,-1.,1.)); if(z.y>.97){z=normalize(vec3(z.x+.001,.97,z.z));}
 vec3 r=normalize(cross(vec3(0.,1.,0.),z)); vec3 u=cross(z,r); bR=r;bUp=u;bZ=z; float h=fract(sin(dot(im[3].xz,vec2(12.9898,78.233)))*43758.5); float row=el<.28?0.:(el<.75?1.:2.); float col=floor(h*4.);
 vBQ=position.xy; float fl=fract(h*7.)>.5?-1.:1.; bR*=1.; vB=vec2((col+.5+position.x*fl*.5*.995)/4.,(row+.5+position.y*.5*.995)/3.); bH=.75+.25*fract(h*31.);
 if(!sh) c+=r*(position.y+.6)*s*uWind*.035*(sin(uTime*1.6+h*40.)+.5*sin(uTime*3.7+h*90.));
 return c+(r*position.x+u*position.y)*s*${b.r.toFixed(4)}; }`;
// laluan kedalaman: hanya potongan daun, supaya bahan penuh dikira untuk daun yang nampak sahaja
export function bbPre(b) { const m = new THREE.MeshBasicMaterial({ side: THREE.DoubleSide, alphaToCoverage: true, fog: false }); m.colorWrite = false; m.onBeforeCompile = s => { Object.assign(s.uniforms, { bD: V(b.d), uTime: U.time, uWind: U.wind, uScanH: U.scanH }); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vW;' + BBV(b)).replace('#include <project_vertex>', 'vec3 bp=bbPos(cameraPosition,false);vW=bp;vec4 mvPosition=viewMatrix*vec4(bp,1.);gl_Position=projectionMatrix*mvPosition;').replace('#include <worldpos_vertex>', ''); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D bD; uniform float uScanH; varying vec2 vB; varying vec3 vW;').replace('#include <map_fragment>', `float ba=texture2D(bD,vB).a; float bA=clamp((ba-.5)/max(fwidth(ba),1e-3)+.5,0.,1.); if(ba<.35) discard;
      #ifdef IMBAS
      if(vW.y>uScanH && distance(vW.xz,vec2(${MIN.x.toFixed(1)},${(-MIN.n).toFixed(1)}))<${f4(TP.imbasJauh || 400)}) discard;
      #endif`).replace('#include <opaque_fragment>', 'gl_FragColor=vec4(0.,0.,0.,bA);'); }; m.customProgramCacheKey = () => 'bbp' + b.r; return m; }
export function bbDepth(b) { const m = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide }); m.onBeforeCompile = s => { s.uniforms.bD = V(b.d); s.uniforms.uSunS = U.sun; s.uniforms.uTime = U.time; s.uniforms.uWind = U.wind; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform vec3 uSunS;' + BBV(b)).replace('#include <project_vertex>', 'vec3 bp=bbPos(uSunS,true);vec4 mvPosition=viewMatrix*vec4(bp,1.);gl_Position=projectionMatrix*mvPosition;'); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D bD; varying vec2 vB;').replace('#include <map_fragment>', 'if(texture2D(bD,vB).a<.45) discard;'); }; m.customProgramCacheKey = () => 'bbd' + b.r; return m; }
export const std = (c, o = {}, d) => dual(new THREE.MeshStandardMaterial({ color: c, roughness: .8, ...o }), d);
