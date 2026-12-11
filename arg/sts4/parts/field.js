/* THE FIELD: one artistic layer behind every screen (RESEARCH.md 11).
   Only on the countdown: it fades out at Enter so it never sits behind reading text (CT, 2026-12-11).
   An ordered-dither (Bayer 8x8) glow rising from the bottom like a horizon, drawn at 3 CSS px a dot so it reads as print.
   Slow noise moves through it; a finger brightens it; key moments send one ring up from the bottom.
   Our own shader, no library. Low resolution, 30 fps, paused when hidden, still under reduced motion. */
window.FIELD=(()=>{
const c=document.getElementById('field');if(!c)return null;
const gl=c.getContext('webgl',{antialias:false,alpha:false,powerPreference:'low-power'});if(!gl){c.remove();return null}
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches,PX=3;
const vs='attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
const fs=`precision mediump float;
uniform vec2 r;uniform float t,k,p;uniform vec3 tp;
float h(vec2 q){return fract(sin(dot(q,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1.,0.)),f.x),mix(h(i+vec2(0.,1.)),h(i+1.),f.x),f.y);}
float fbm(vec2 q){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*n(q);q*=2.03;a*=.5;}return s;}
float b2(vec2 a){a=floor(a);return fract(dot(a,vec2(.5,a.y*.75)));}
float b8(vec2 a){return (b2(.25*a)*.25+b2(.5*a))*.25+b2(a);}
void main(){
  vec2 px=gl_FragCoord.xy,uv=px/r;float as=r.x/r.y;vec2 q=vec2(uv.x*as,uv.y);
  float f=fbm(q*2.2+vec2(t*.02,-t*.035));
  float g=fbm(q*4.5+f*1.6+vec2(-t*.012,t*.024));
  float hz=smoothstep(.45,0.,uv.y);
  float v=hz*hz*(.42+1.9*(g-.45))*hz;
  vec2 d=(uv-tp.xy)*vec2(as,1.);v+=tp.z*.42*exp(-dot(d,d)*22.);
  if(p>0.){float rr=length((uv-vec2(.5,-.05))*vec2(as,1.));v+=.5*(1.-p)*exp(-pow((rr-p*1.7)*8.,2.));}
  float on=step(b8(px)+.004,v*k);
  gl_FragColor=vec4(vec3(.961,.643,0.)*on,1.);
}`;
const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o};
const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,vs));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);
if(!gl.getProgramParameter(pr,gl.LINK_STATUS)){c.remove();return null}
gl.useProgram(pr);
gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
const al=gl.getAttribLocation(pr,'a');gl.enableVertexAttribArray(al);gl.vertexAttribPointer(al,2,gl.FLOAT,false,0,0);
const U={};for(const u of ['r','t','k','p','tp'])U[u]=gl.getUniformLocation(pr,u);
let W=0,H=0;
const size=()=>{W=Math.max(1,Math.ceil(innerWidth/PX));H=Math.max(1,Math.ceil(innerHeight/PX));c.width=W;c.height=H;gl.viewport(0,0,W,H)};
size();addEventListener('resize',()=>{size();if(RM)draw(0)});
let k=0,kTo=1,pulse=-1,tx=.5,ty=.5,ts=0,last=0,t0=performance.now();
const draw=now=>{
  const t=RM?40:(now-t0)/1000;
  k+=(kTo-k)*(RM?1:.06);
  if(pulse>=0){pulse+=RM?2:.016;if(pulse>1)pulse=-1}
  ts*=.94;
  gl.uniform2f(U.r,W,H);gl.uniform1f(U.t,t);gl.uniform1f(U.k,k);gl.uniform1f(U.p,pulse);gl.uniform3f(U.tp,tx,ty,ts);
  gl.drawArrays(gl.TRIANGLES,0,3);
};
let raf=0;
const loop=now=>{raf=requestAnimationFrame(loop);if(now-last<33)return;last=now;draw(now)};
if(RM){k=kTo;draw(0)}else raf=requestAnimationFrame(loop);
document.addEventListener('visibilitychange',()=>{if(RM||gone)return;cancelAnimationFrame(raf);if(!document.hidden)raf=requestAnimationFrame(loop)});
if(!RM)addEventListener('pointermove',e=>{tx=e.clientX/innerWidth;ty=1-e.clientY/innerHeight;ts=Math.min(1,ts+.12)},{passive:true});
if(!RM)addEventListener('pointerdown',e=>{tx=e.clientX/innerWidth;ty=1-e.clientY/innerHeight;ts=1},{passive:true});
let gone=false;
const off=()=>{if(gone)return;gone=true;c.style.opacity='0';setTimeout(()=>{cancelAnimationFrame(raf);c.remove()},RM?0:450)};
return{level(v){kTo=v;if(RM){k=v;draw(0)}},pulse(){if(!RM&&!gone)pulse=0},off};
})();
