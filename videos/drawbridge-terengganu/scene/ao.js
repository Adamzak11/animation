// Bayang sentuh (ambient occlusion) daripada kedalaman gambar: celah tingkap, bawah kereta, pagar, birai.
import * as THREE from 'three';
import { Pass, FullScreenQuad } from 'three/addons/postprocessing/Pass.js';
const VS = 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
export class AO extends Pass {
  constructor(cam, W, H, kuat = 1) {
    super(); this.cam = cam; const w = Math.round(W * .6), h = Math.round(H * .6); this.rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, depthBuffer: false }); this.rt.texture.minFilter = this.rt.texture.magFilter = THREE.NearestFilter;
    this.a = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { tZ: { value: null }, iP: { value: new THREE.Matrix4() }, k: { value: 1 }, px: { value: new THREE.Vector2(1 / W, 1 / H) }, asp: { value: H / W } }, vertexShader: VS, fragmentShader: `varying vec2 u;uniform sampler2D tZ;uniform mat4 iP;uniform vec2 px;uniform float asp,k;
      vec3 P(vec2 q){vec4 p=iP*vec4(q*2.-1.,min(texture2D(tZ,q).x,.99999)*2.-1.,1.);return p.xyz/p.w;}
      float jumlah(vec3 p,vec3 n,float R,float phi){float rp=min(R*k*.5/-p.z,.14),s=0.;for(int i=0;i<10;i++){float a=(float(i)+.5)/10.,g=phi+float(i)*2.39996;vec2 o=vec2(cos(g)*asp,sin(g))*a*sqrt(a)*rp;vec3 v=P(u+o)-p;float d=length(v)+1e-4;s+=max(0.,dot(v,n)/d-.06-.0006*-p.z)*pow(max(0.,1.-d*d/(R*R)),1.5);}return s/10.;}
      void main(){float z=texture2D(tZ,u).x;if(z>.999999){gl_FragColor=vec4(1.,3e4,0.,1.);return;}vec3 p=P(u),r=P(u+vec2(px.x,0.))-p,l=p-P(u-vec2(px.x,0.)),t=P(u+vec2(0.,px.y))-p,b=p-P(u-vec2(0.,px.y));vec3 n=normalize(cross(abs(r.z)<abs(l.z)?r:l,abs(t.z)<abs(b.z)?t:b));
       vec2 c=mod(floor(gl_FragCoord.xy),4.);float phi=(c.x*4.+mod(c.y*7.+c.x*2.,4.)+c.y)/16.*6.2831853*1.7;float o=jumlah(p,n,1.1,phi)*1.5+jumlah(p,n,6.,phi+1.3)*1.7;gl_FragColor=vec4(clamp(1.-o,0.,1.),min(-p.z,2e4),0.,1.);}` });
    this.b = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { tD: { value: null }, tA: { value: this.rt.texture }, tZ: { value: null }, iP: this.a.uniforms.iP, ap: { value: new THREE.Vector2(1 / w, 1 / h) }, kuat: { value: kuat } }, vertexShader: VS, fragmentShader: `varying vec2 u;uniform sampler2D tD,tA,tZ;uniform mat4 iP;uniform vec2 ap;uniform float kuat;
      void main(){vec4 c=texture2D(tD,u);float z=texture2D(tZ,u).x;if(z<.999999){vec4 q=iP*vec4(u*2.-1.,z*2.-1.,1.);float d=-q.z/q.w,s=0.,w=0.;for(int i=0;i<16;i++){vec2 o=vec2(float(i%4)-1.5,float(i/4)-1.5);vec2 t=texture2D(tA,u+o*ap).xy;float k=exp(-min(abs(t.y-d)/(.012*d+.06),30.))+1e-4;s+=t.x*k;w+=k;}float a=mix(1.,s/w,kuat*(1.-smoothstep(260.,700.,d)));float L=dot(c.rgb,vec3(.3,.59,.11));a=mix(a,1.,smoothstep(.9,2.4,L));vec3 al=c.rgb/(max(max(c.r,c.g),max(c.b,1e-3)));c.rgb*=mix(vec3(a),pow(vec3(a),vec3(1.15)-al*.3),.6);}gl_FragColor=c;}` });
    this.f = new FullScreenQuad(this.a); this.g = new FullScreenQuad(this.b);
  }
  render(R, tulis, baca) {
    this.a.uniforms.tZ.value = this.b.uniforms.tZ.value = baca.depthTexture; this.a.uniforms.iP.value.copy(this.cam.projectionMatrixInverse); this.a.uniforms.k.value = this.cam.projectionMatrix.elements[5];
    R.setRenderTarget(this.rt); this.f.render(R); this.b.uniforms.tD.value = baca.texture; R.setRenderTarget(this.renderToScreen ? null : tulis); this.g.render(R);
  }
}
