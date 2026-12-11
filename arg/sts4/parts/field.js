/* THE FIELD: the one artistic layer, on the countdown only (RESEARCH.md 11; CT, 2026-12-11: it must never sit
   behind reading text). An ordered-dither (Bayer 8x8) glow rising from the bottom like a horizon, 3 CSS px a dot.
   Slow noise moves through it and a finger brightens it. Pressing Enter sends a ripple out from the button: the
   wavefront pushes the dots outward, they flare as it passes, and behind it they are gone. Then the canvas is removed.
   Our own shader, no library. Low resolution, 30 fps (60 during the ripple), paused when hidden, still under
   reduced motion (no ripple there: the field is simply removed). */
window.FIELD=(()=>{
const c=document.getElementById('field');if(!c)return null;
const gl=c.getContext('webgl',{antialias:false,alpha:false,powerPreference:'low-power'});if(!gl){c.remove();return null}
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches,PX=3;
const SPEED=.85; /* wavefront speed, in screen heights a second */
const vs='attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
const fs=`precision mediump float;
uniform vec2 r;uniform float t,k;uniform vec3 tp,rp;
float h(vec2 q){return fract(sin(dot(q,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1.,0.)),f.x),mix(h(i+vec2(0.,1.)),h(i+1.),f.x),f.y);}
float fbm(vec2 q){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*n(q);q*=2.03;a*=.5;}return s;}
float b2(vec2 a){a=floor(a);return fract(dot(a,vec2(.5,a.y*.75)));}
float b8(vec2 a){return (b2(.25*a)*.25+b2(.5*a))*.25+b2(a);}
void main(){
  vec2 px=gl_FragCoord.xy;float keep=1.,flare=0.;
  if(rp.z>=0.){
    vec2 dp=px-rp.xy*r;float d=length(dp)/r.y,R=rp.z*${SPEED.toFixed(2)};
    float ring=exp(-pow((d-R)/.045,2.));
    float wake=exp(-pow((d-R+.07)/.035,2.))*.45;
    px-=normalize(dp+.001)*(ring-wake)*9.;
    keep=smoothstep(R-.05,R-.005,d);
    flare=ring;
  }
  vec2 uv=px/r;float as=r.x/r.y;vec2 q=vec2(uv.x*as,uv.y);
  float f=fbm(q*2.2+vec2(t*.02,-t*.035));
  float g=fbm(q*4.5+f*1.6+vec2(-t*.012,t*.024));
  float hz=smoothstep(.45,0.,uv.y);
  float v=hz*hz*(.42+1.9*(g-.45))*hz;
  vec2 d2=(uv-tp.xy)*vec2(as,1.);v+=tp.z*.42*exp(-dot(d2,d2)*22.);
  v=v*(1.+flare*1.4)*keep;
  float on=step(b8(px)+.004,v*k);
  gl_FragColor=vec4(vec3(.961,.643,0.)*on,1.);
}`;
const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o};
const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,vs));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);
if(!gl.getProgramParameter(pr,gl.LINK_STATUS)){c.remove();return null}
gl.useProgram(pr);
gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
const al=gl.getAttribLocation(pr,'a');gl.enableVertexAttribArray(al);gl.vertexAttribPointer(al,2,gl.FLOAT,false,0,0);
const U={};for(const u of ['r','t','k','tp','rp'])U[u]=gl.getUniformLocation(pr,u);
let W=0,H=0;
const size=()=>{W=Math.max(1,Math.ceil(innerWidth/PX));H=Math.max(1,Math.ceil(innerHeight/PX));c.width=W;c.height=H;gl.viewport(0,0,W,H)};
size();addEventListener('resize',()=>{size();if(RM)draw(0)});
let k=0,tx=.5,ty=.5,ts=0,last=0,t0=performance.now(),rx=.5,ry=.2,r0=-1,gone=false,raf=0,rEnd=1.3;
const draw=now=>{
  const t=RM?40:(now-t0)/1000;
  k+=(1-k)*(RM?1:.06);ts*=.94;
  const rt=r0<0?-1:(now-r0)/1000;
  gl.uniform2f(U.r,W,H);gl.uniform1f(U.t,t);gl.uniform1f(U.k,k);gl.uniform3f(U.tp,tx,ty,ts);gl.uniform3f(U.rp,rx,ry,rt);
  gl.drawArrays(gl.TRIANGLES,0,3);
  if(rt>rEnd)off();
};
const loop=now=>{if(gone)return;raf=requestAnimationFrame(loop);if(r0<0&&now-last<33)return;last=now;draw(now)};
if(RM)draw(0);else raf=requestAnimationFrame(loop);
document.addEventListener('visibilitychange',()=>{if(RM||gone)return;cancelAnimationFrame(raf);if(!document.hidden)raf=requestAnimationFrame(loop)});
if(!RM)addEventListener('pointermove',e=>{if(r0<0){tx=e.clientX/innerWidth;ty=1-e.clientY/innerHeight;ts=Math.min(1,ts+.12)}},{passive:true});
function off(){if(gone)return;gone=true;cancelAnimationFrame(raf);c.remove()}
/* ripple from a point in CSS px; returns ms until the field is clear, when the screen can change */
const ripple=(x,y)=>{
  if(RM||gone||document.hidden){off();return 0}
  rx=x/innerWidth;ry=1-y/innerHeight;ts=0;r0=performance.now();
  const far=Math.max(Math.hypot(x,innerHeight-y),Math.hypot(innerWidth-x,innerHeight-y),Math.hypot(x,innerHeight*.47-y),Math.hypot(innerWidth-x,innerHeight*.47-y))/innerHeight;
  rEnd=far/SPEED+.12;
  return Math.round(far/SPEED*1000);
};
return{ripple,off};
})();
