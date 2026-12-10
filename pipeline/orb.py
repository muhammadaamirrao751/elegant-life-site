"""Gold "liquid glass" orb: a small WebGL effect shared by the home page and the calorie page.

No libraries and no downloads. Draws only while on screen; one still frame if the visitor asks for less motion.
Without WebGL the CSS ball underneath stays visible.
"""

CSS = """<style>
.orb{position:relative;width:min(100%,340px);aspect-ratio:1;margin:0 auto;display:grid;place-items:center}
.orb::before{content:"";position:absolute;inset:13%;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3c8,#d4a847 22%,#5a4010 55%,#140f08 100%);box-shadow:0 0 70px rgba(232,190,90,.35)}
.orb.gl::before{background:none}
.orb canvas{position:absolute;inset:0;width:100%;height:100%}
.orb .num{position:relative;text-align:center;color:#fff;text-shadow:0 2px 4px #000,0 0 18px #000;pointer-events:none;line-height:1.1}
.orb .num b{display:block;font:600 clamp(2.8rem,13vw,4rem)/1 "Cormorant Garamond",Georgia,serif;font-variant-numeric:lining-nums tabular-nums}
.orb .num span{display:block;font:600 .75rem Inter,system-ui,sans-serif;letter-spacing:.2em;text-transform:uppercase}
</style>"""

SCRIPT = r"""<script>
window.ELOrb=window.ELOrb||function(box){
  var c=box.querySelector("canvas"),gl=c.getContext("webgl",{premultipliedAlpha:true,preserveDrawingBuffer:true}),target=.5,level=.15,slosh=0,seen=true,raf=0,t0=Date.now();
  var still=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
  var api={canvas:c,set:function(v){v=Math.max(.12,Math.min(.88,v));slosh=Math.min(1,slosh+Math.abs(v-target)*4);target=v;if(still){level=v;slosh=0;frame()}}};
  if(!gl)return api;
  var FS=["precision mediump float;uniform vec2 r;uniform float t,lv,sl;",
  "float h(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5453);}",
  "float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}",
  "void main(){vec2 p=(gl_FragCoord.xy*2.-r)/r.x;float R=.74,d=length(p);vec3 col=vec3(0);float a=0.;",
  "float halo=exp(-max(d-R,0.)*9.)*.5;col=vec3(1.,.72,.28)*halo;a=halo*.8;",
  "float ang=atan(p.y,p.x);float ring=exp(-abs(length(p*vec2(1.,3.3)+vec2(0,.12))-.94)*55.);",
  "float sweep=.35+.65*pow(.5+.5*sin(ang*1.+t*1.4),4.);vec3 rc=vec3(1.,.85,.5)*ring*sweep;",
  "if(d<R){vec2 q=p/R;float z=sqrt(1.-dot(q,q));vec3 N=vec3(q,z);vec2 u=q/(.55+.75*z);",
  "float wave=sin(u.x*4.+t*2.2)*(.035+.09*sl)+sin(u.x*7.-t*3.1)*(.018+.05*sl);",
  "float surf=lv*2.-1.+wave;float liq=smoothstep(.015,-.015,q.y-surf);",
  "float sw=n(u*3.+vec2(t*.25,-t*.5))*.6+n(u*7.-vec2(t*.4,t*.7))*.4;",
  "vec3 gold=mix(vec3(.22,.11,.01),vec3(1.,.68,.16),clamp((q.y-surf)*.8+1.,0.,1.));",
  "gold+=vec3(1.,.85,.45)*pow(sw,4.)*1.6;",
  "for(int i=0;i<12;i++){float f=float(i);vec2 b=vec2(sin(f*7.3+t*.6)*.07+h(vec2(f,2.))*1.3-.65,mod(h(vec2(f,5.))*2.+t*(.12+.2*h(vec2(f,9.))),2.)-1.);",
  "float br=.012+.03*h(vec2(f,3.));float bd=length(u-b);gold+=vec3(1.,.92,.7)*smoothstep(br,br*.7,bd)*smoothstep(br*.35,br*.8,bd)*.9;}",
  "vec3 glass=vec3(.05,.045,.06)+vec3(.10,.09,.12)*(1.-z);",
  "vec3 body=mix(glass,gold,liq);",
  "body+=vec3(1.,.9,.6)*exp(-abs(q.y-surf)*38.)*(.55+.45*n(vec2(u.x*14.,t*2.)));",
  "float fr=pow(1.-z,2.6);body+=mix(vec3(1.,.74,.3),vec3(.55,.7,1.),smoothstep(-.2,.8,q.x))*fr*.95;",
  "vec3 L=normalize(vec3(-.55,.65,.55));body+=vec3(1.)*pow(max(dot(N,L),0.),60.)*.9;",
  "body+=vec3(1.)*smoothstep(.05,.0,abs(length(q-vec2(-.04,.02))-.84))*smoothstep(.1,.7,dot(normalize(q+1e-4),vec2(-.6,.8)))*.35;",
  "body+=vec3(.9,.7,.35)*pow(max(dot(N,normalize(vec3(.5,-.75,.35))),0.),14.)*.55;",
  "float edge=smoothstep(R,R-.012,d);col=mix(col,body,edge);a=mix(a,1.,edge);if(p.y>0.)rc*=0.;}",
  "col*=smoothstep(1.,.8,d);a*=smoothstep(1.,.8,d);col+=rc;a=max(a,max(rc.r,rc.g));",
  "for(int i=0;i<22;i++){float f=float(i);float an=h(vec2(f,11.))*6.283+t*(.08+.16*h(vec2(f,12.)));float rad=.78+.2*h(vec2(f,13.));",
  "vec2 s=vec2(cos(an),sin(an))*rad;float tw=.5+.5*sin(t*3.+f*2.);float g=.000045*tw/(dot(p-s,p-s)+.00008);col+=vec3(1.,.86,.55)*g;a=max(a,min(g,1.));}",
  "gl_FragColor=vec4(min(col,vec3(1.)),clamp(a,0.,1.));}"].join("\n");
  function sh(type,src){var s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);return s}
  var pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,"attribute vec2 v;void main(){gl_Position=vec4(v,0,1);}"));
  gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);
  if(!gl.getProgramParameter(pr,gl.LINK_STATUS))return api;
  gl.useProgram(pr);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
  var v=gl.getAttribLocation(pr,"v");gl.enableVertexAttribArray(v);gl.vertexAttribPointer(v,2,gl.FLOAT,false,0,0);
  var ur=gl.getUniformLocation(pr,"r"),ut=gl.getUniformLocation(pr,"t"),ul=gl.getUniformLocation(pr,"lv"),us=gl.getUniformLocation(pr,"sl");
  box.classList.add("gl");
  function frame(){
    var s=Math.min(window.devicePixelRatio||1,1.5),w=Math.round(c.clientWidth*s)||340;
    if(c.width!==w||c.height!==w){c.width=w;c.height=w}
    gl.viewport(0,0,w,w);gl.uniform2f(ur,w,w);gl.uniform1f(ut,still?2:(Date.now()-t0)/1000);gl.uniform1f(ul,level);gl.uniform1f(us,slosh);
    gl.drawArrays(gl.TRIANGLES,0,3)}
  function loop(){raf=0;if(!seen)return;level+=(target-level)*.05;slosh*=.975;frame();raf=requestAnimationFrame(loop)}
  api.draw=frame;
  if(still){frame();return api}
  if("IntersectionObserver" in window){seen=false;new IntersectionObserver(function(e){seen=e[0].isIntersecting;if(seen&&!raf)loop()}).observe(box)}else loop();
  return api};
</script>"""
