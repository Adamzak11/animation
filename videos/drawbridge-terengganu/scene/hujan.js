// Hujan 3D: titisan yang jatuh dalam dunia sebenar (terlindung oleh menara dan bot), kabur gerakan ikut laju
// titisan berbanding kamera, tirai hujan yang jauh, dan percikan di muka air. Semuanya dikira daripada masa.
import * as THREE from 'three';
const JATUH = [2.6, -9.2, 1.4], DEDAH = 1 / 62; // m/s (hujan lebat bersama angin) dan masa dedahan kamera
// kotak (m), bilangan, bahagian laju kamera yang dirasai, jejari titisan (m), kuat
const LAPIS = [[8, 520, .07, .0021, .62], [26, 9000, .08, .0032, .95], [72, 26000, .12, .0062, .95]];
const rng = s => () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
const mod = (a, b) => ((a % b) + b) % b;
export function hujan(H) {
  const G = new THREE.Group(), warna = { value: new THREE.Color(.3, .33, .36) }, px = { value: .001 }, kuat = { value: 0 }, T = { value: 0 }, L = [];
  const segi = new THREE.BufferGeometry(); segi.setAttribute('position', new THREE.Float32BufferAttribute([-1, 0, 0, 1, 0, 0, 1, 1, 0, -1, 1, 0], 3)); segi.setIndex([0, 1, 2, 0, 2, 3]);
  const inst = (N, sd) => { const g = new THREE.InstancedBufferGeometry(); g.index = segi.index; g.setAttribute('position', segi.attributes.position); const r = rng(sd), a = new Float32Array(N * 4); for (let i = 0; i < a.length; i++) a[i] = r(); g.setAttribute('aS', new THREE.InstancedBufferAttribute(a, 4)); g.instanceCount = N; return g; };
  const tambah = (g, m, ro) => { const o = new THREE.Mesh(g, m); o.frustumCulled = false; o.renderOrder = ro; o.castShadow = o.receiveShadow = false; G.add(o); return o; };
  const am = { transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: false, toneMapped: false };
  LAPIS.forEach(([K, N, f, jr, k], i) => {
    const u = { uK: { value: K }, uO: { value: new THREE.Vector3() }, uC: { value: new THREE.Vector3() }, uS: { value: new THREE.Vector3() }, uJ: { value: jr }, uA: { value: k }, px, warna, kuat };
    const m = new THREE.ShaderMaterial({ ...am, uniforms: u, vertexShader: `attribute vec4 aS;uniform float uK,uJ,uA,px,kuat;uniform vec3 uO,uC,uS;varying vec2 q;varying float a;
      void main(){vec3 p=mod(aS.xyz*uK+uO-uC,uK)+uC-uK*.5;float pj=.75+.6*aS.w;vec3 A=(viewMatrix*vec4(p,0.)).xyz,B=(viewMatrix*vec4(p-uS*pj,0.)).xyz;q=position.xy;a=0.;
       if(max(A.z,B.z)>-.45){gl_Position=vec4(2.,2.,2.,1.);return;}
       vec3 c=mix(A,B,position.y);float z=-c.z,r=uJ*(.55+.9*aS.w*aS.w),lb=abs(1./z-1./16.)*.0052*z,w=max(r+lb,px*z*.72);vec3 s=normalize(cross(B-A,c)+1e-6);
       a=uA*min(1.,r/w*1.55)*smoothstep(uK*.5,uK*.36,length(p-uC))*(.55+.45*kuat);gl_Position=projectionMatrix*vec4(c+s*w*position.x,1.);}`,
      fragmentShader: `varying vec2 q;varying float a;uniform vec3 warna;void main(){float x=1.-q.x*q.x,e=smoothstep(0.,.22,q.y)*smoothstep(1.,.6,q.y);float k=a*x*x*e;if(k<.003)discard;gl_FragColor=vec4(warna*(1.75+.55*x),k);}` });
    L.push({ o: tambah(inst(N, 91 + i * 7), m, 20 + i), K, N, f, u });
  });
  // tirai: hujan jauh yang tidak lagi kelihatan sebagai titisan tunggal, berkelompok dan bergerak ikut angin
  const TR = [[58, .085, 1.5, .3], [120, .17, 3.2, .34], [250, .34, 7, .4]].map(([r, kx, ky, k], i) => { const g = new THREE.CylinderGeometry(r, r, r * 3.2, 64, 1, true); const m = new THREE.ShaderMaterial({ ...am, uniforms: { r: { value: r }, s: { value: new THREE.Vector2(kx, ky) }, k: { value: k }, sd: { value: i * 17.3 }, T, warna, kuat, geser: { value: 0 } }, vertexShader: 'varying vec3 v;void main(){v=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: `varying vec3 v;uniform float r,k,sd,T,kuat,geser;uniform vec2 s;uniform vec3 warna;
      float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
      float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
      float jalur(vec2 p,float g){float c=floor(p.x);p.y+=h(vec2(c,g))*13.;float d=h(vec2(c,floor(p.y))+g),f=fract(p.y);return smoothstep(.52,1.,d)*smoothstep(0.,.35,f)*smoothstep(1.,.5,f)*(1.-pow(abs(fract(p.x)-.5)*2.,2.));}
      void main(){float a=atan(v.z,v.x)*r,y=v.y+T*9.2;vec2 p=vec2(a+v.y*.26+geser,y);float g=n(vec2(a*2.6/r+T*.32+sd,(v.y*.9+T*2.2)/r*1.7+sd)),g2=n(vec2(a*7./r-T*.2+sd,(v.y+T*7.)/r*3.1));
       float st=jalur(p/s,sd)+.8*jalur(vec2(p.x*1.37+v.y*.05,p.y)/s+7.7,sd+3.);float kb=smoothstep(.2,.85,g*.7+g2*.3);float al=k*kuat*(.05+.42*kb*kb+(.12+.5*kb)*st)*smoothstep(1.55*r,.7*r,abs(v.y));gl_FragColor=vec4(warna*(.95+.75*min(st,1.)),clamp(al,0.,.55));}` }); const o = tambah(g, m, 19 - i); return { o, r }; });
  // percikan di muka air: tegak, kecil, hidup kira-kira 0.2 saat
  const PK = 64, uP = { uC: { value: new THREE.Vector2() }, uK: { value: PK }, T, px, warna, kuat, uY: { value: .1 } }, pm = new THREE.ShaderMaterial({ ...am, uniforms: uP, vertexShader: `attribute vec4 aS;uniform vec2 uC;uniform float uK,T,px,kuat,uY;varying vec2 q;varying float a,ph,sd;
      float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
      void main(){float c=T*(4.2+1.6*aS.z)+aS.w*9.,n=floor(c),f=fract(c);vec2 w=vec2(h(aS.xy*91.+n*1.7),h(aS.yx*73.+n*2.3+5.))*uK;vec2 r=mod(w-uC,uK)-uK*.5+uC;vec3 p=vec3(r.x,uY,r.y);vec4 m=viewMatrix*vec4(p,1.);q=position.xy;a=0.;ph=f;sd=h(aS.zw*37.+n);if(m.z>-1.){gl_Position=vec4(2.,2.,2.,1.);return;}
       float t=.05+.13*aS.z*aS.z,z=-m.z,tg=max(t,px*z*1.6),lb=max(t*.62,px*z*1.1);vec4 u=viewMatrix*vec4(0.,1.,0.,0.);m.xyz+=u.xyz*tg*position.y;m.x+=position.x*lb;
       a=min(1.,t/(px*z*2.2))*smoothstep(uK*.5,uK*.3,distance(r,uC))*kuat;gl_Position=projectionMatrix*m;}`, fragmentShader: `varying vec2 q;varying float a,ph,sd;uniform vec3 warna;
      float ttk(vec2 c,float r){vec2 d=(q-c)*vec2(.62,1.);return exp(-dot(d,d)/(r*r));}
      void main(){float n=4.*ph*(1.-ph),k=.75*exp(-q.x*q.x*30.)*smoothstep(n*.8+.02,0.,q.y)*(1.-ph);
       k+=.5*exp(-q.y*q.y*90.)*smoothstep(ph*.9+.12,ph*.5,abs(q.x))*(1.-ph);
       for(int i=0;i<4;i++){float s=fract(sd*7.31+float(i)*.413),v=(float(i)-1.5)*.42+s*.3-.15;k+=.7*ttk(vec2(v*(.2+1.2*ph),(.5+.5*s)*n),.055)*(1.-ph*.7);}
       k*=a*.8*(1.-pow(abs(q.x),4.));if(k<.006)discard;gl_FragColor=vec4(warna*2.,min(k,.85));}` });
  const perc = tambah(inst(15000, 401), pm, 18); G.visible = false;
  const d = new THREE.Vector3(), vk = new THREE.Vector3();
  // cam = kamera bingkai ini; laju = laju kamera (m/s, vektor dunia); w = warna cahaya langit
  G.userData.kemas = (cam, t, r, laju, w) => { G.visible = r > .004; if (!G.visible) return; kuat.value = r; T.value = t; px.value = 2 * Math.tan(cam.fov * Math.PI / 360) / H; warna.value.copy(w); cam.getWorldDirection(d); const C = cam.position;
    for (const q of L) { const K = q.K, O = q.u.uO.value, S = q.u.uS.value; ['x', 'y', 'z'].forEach((s, i) => { O[s] = mod(JATUH[i] * t - q.f * C[s], K); S[s] = (JATUH[i] - q.f * laju[s]) * DEDAH; }); q.u.uC.value.copy(d).multiplyScalar(K * .4); q.o.geometry.instanceCount = Math.round(q.N * Math.min(1, .12 + .88 * r)); q.o.position.set(0, 0, 0); }
    TR.forEach((q, i) => { q.o.position.copy(C); q.o.material.uniforms.geser.value = JATUH[0] * t * .6; }); uP.uC.value.set(C.x + d.x * PK * .42, C.z + d.z * PK * .42); };
  return G;
}
