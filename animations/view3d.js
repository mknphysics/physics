/* 3D 表示（共通）— 2D の図はそのまま残し、「3D」「2D」ボタンで切りかえる。3D が先（はじめから 3D）。
   ページ側の使い方（ページの <script> の { … } の中、initUI の前で）:
     const V3=View3D({cv,CL,q:()=>st.q,qs:{"4":{views:{ob:["ななめから",-0.6,0.4],top:["上から",0,1.5]},def:"ob"}}});
     V3.wrap(sc4,f3) → 3D のときは f3(c,B,cm)…ではなく、ページ側で:
       const sc4_2=sc4;sc4=(c,B)=>V3.act()?draw3(c,B):sc4_2(c,B);
     const syncUI0=syncUI;syncUI=function(){syncUI0();V3.sync()};
   draw3 の中で: const cm=V3.cam(c,B,{c:[x,y,z],r:半径});  cm.P(p)→[x,y,奥行き]
   座標：y が上。正面（yaw 0, pitch 0）は +z から見る（＝ 2D の紙面を表から見た図）。 */
(function(){
"use strict";
function sub(a,b){return[a[0]-b[0],a[1]-b[1],a[2]-b[2]]}
function add(a,b){return[a[0]+b[0],a[1]+b[1],a[2]+b[2]]}
function mul(a,k){return[a[0]*k,a[1]*k,a[2]*k]}
function dotp(a,b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]}
function cross(a,b){return[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]}
function norm(a){const l=Math.hypot(a[0],a[1],a[2])||1;return[a[0]/l,a[1]/l,a[2]/l]}
function basis(n){n=norm(n);const t=Math.abs(n[1])<0.9?[0,1,0]:[1,0,0],u=norm(cross(t,n)),v=cross(n,u);return[u,v,n]}
function rgba(col,a){const c=(col||"").trim();if(c.startsWith("#")&&c.length===7){const n=parseInt(c.slice(1),16);return"rgba("+(n>>16)+","+((n>>8)&255)+","+(n&255)+","+a+")"}
 if(c.startsWith("#")&&c.length===4){const r=parseInt(c[1]+c[1],16),g=parseInt(c[2]+c[2],16),b=parseInt(c[3]+c[3],16);return"rgba("+r+","+g+","+b+","+a+")"}
 const m=c.match(/rgba?\(([^)]+)\)/);if(m){const p=m[1].split(",");return"rgba("+p[0]+","+p[1]+","+p[2]+","+a+")"}return c}
function rgb(col){const c=(col||"").trim();if(c.startsWith("#")){const h=c.length===4?c.slice(1).split("").map(x=>x+x).join(""):c.slice(1,7);const n=parseInt(h,16);return[n>>16,(n>>8)&255,n&255]}const m=c.match(/rgba?\(([^)]+)\)/);if(m){const p=m[1].split(",").map(Number);return[p[0],p[1],p[2]]}return[128,128,128]}
const RM=()=>matchMedia("(prefers-reduced-motion: reduce)").matches;
let cssDone=false;
function css(){if(cssDone)return;cssDone=true;const s=document.createElement("style");
 s.textContent="#dim3[hidden],#v3bar[hidden]{display:none}#dim3{display:flex;gap:0}#dim3 button:first-child{border-radius:8px 0 0 8px}#dim3 button:last-child{border-radius:0 8px 8px 0;margin-left:-1px}#v3bar{border-top:1px solid var(--line)}";
 document.head.appendChild(s)}

window.View3D=function(o){
 css();
 const cv=o.cv,CL=o.CL||{};
 const V={on:o.on!==false,yaw:0,pitch:0,zoom:1,goal:null,drag:false,box:null,lastQ:null,vt:0};
 const cfg=()=>o.qs[o.q()]||null;
 V.act=()=>V.on&&!!cfg();
 V.vec={sub,add,mul,dot:dotp,cross,norm,basis};
 V.rgba=rgba;
 function setGoal(k,now){const C=cfg();if(!C)return;const v=C.views[k];if(!v)return;V.goal=k;if(now||RM()){V.yaw=v[1];V.pitch=v[2];V.zoom=v[3]||1}}
 /* ---- buttons ---- */
 const qbar=document.getElementById("qbar"),play=document.getElementById("play");
 const seg=document.createElement("span");seg.className="seg";seg.id="dim3";seg.setAttribute("role","group");seg.setAttribute("aria-label","表示");
 seg.innerHTML='<button id="b3d" type="button">3D</button><button id="b2d" type="button">2D</button>';
 if(qbar&&play&&play.parentNode===qbar)qbar.insertBefore(seg,play);else if(qbar)qbar.appendChild(seg);
 const bar=document.createElement("div");bar.className="bar";bar.id="v3bar";bar.hidden=true;cv.el.after(bar);
 bar.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;setGoal(b.dataset.v);V.sync()});
 seg.querySelector("#b3d").onclick=()=>{V.on=true;const C=cfg();if(C)setGoal(C.def||Object.keys(C.views)[0],true);V.sync()};
 seg.querySelector("#b2d").onclick=()=>{V.on=false;V.sync()};
 V.sync=function(){const C=cfg(),q=o.q();seg.hidden=!C;
  seg.querySelector("#b3d").setAttribute("aria-pressed",String(V.on));seg.querySelector("#b2d").setAttribute("aria-pressed",String(!V.on));
  if(C&&q!==V.lastQ){V.lastQ=q;bar.innerHTML=Object.entries(C.views).map(([k,v])=>'<button type="button" data-v="'+k+'">'+v[0]+"</button>").join("");setGoal(C.def||Object.keys(C.views)[0],true)}
  bar.hidden=!V.act();bar.querySelectorAll("button").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.v===V.goal)));
  cv.el.style.cursor=V.act()?(V.drag?"grabbing":"grab"):""};
 /* ---- drag to rotate (only inside the 3D panel) ---- */
 function inBox(x,y){const r=cv.el.getBoundingClientRect(),B=V.box;if(!B||!V.act()||!r.width)return false;const k=cv.W/r.width,X=(x-r.left)*k,Y=(y-r.top)*k;return X>=B.x&&X<=B.x+B.w&&Y>=B.y&&Y<=B.y+B.h}
 const pts=new Map();
 cv.el.addEventListener("pointerdown",e=>{if(!inBox(e.clientX,e.clientY))return;pts.set(e.pointerId,[e.clientX,e.clientY]);try{cv.el.setPointerCapture(e.pointerId)}catch(_){}V.drag=true;V.goal=null;V.sync()});
 cv.el.addEventListener("pointermove",e=>{if(!pts.has(e.pointerId))return;const p=pts.get(e.pointerId);pts.set(e.pointerId,[e.clientX,e.clientY]);if(pts.size>1)return;
  V.yaw-=(e.clientX-p[0])*0.009;V.pitch=Math.max(-1.52,Math.min(1.52,V.pitch+(e.clientY-p[1])*0.009))});
 const up=e=>{if(!pts.has(e.pointerId))return;pts.delete(e.pointerId);if(!pts.size){V.drag=false;V.sync()}};
 cv.el.addEventListener("pointerup",up);cv.el.addEventListener("pointercancel",up);
 const tch=e=>{if(e.touches.length===1&&inBox(e.touches[0].clientX,e.touches[0].clientY))e.preventDefault()};
 cv.el.addEventListener("touchstart",tch,{passive:false});cv.el.addEventListener("touchmove",e=>{if(pts.size)e.preventDefault()},{passive:false});
 /* ---- camera ---- */
 V.cam=function(c,B,g){V.box=B;const C=cfg(),gv=C&&V.goal?C.views[V.goal]:null;
  if(gv&&!V.drag){const k=RM()?1:0.16;let dy=gv[1]-V.yaw;dy=Math.atan2(Math.sin(dy),Math.cos(dy));V.yaw+=dy*k;V.pitch+=(gv[2]-V.pitch)*k;V.zoom+=((gv[3]||1)-V.zoom)*k}
  const ctr=g.c||[0,0,0],R=g.r||1,W=B.w,H=B.h,D=R*(g.d||5),fit=Math.min(W*(g.fw||0.46),H*(g.fh||0.42))*V.zoom,F=fit*(D-R*0.3)/R;
  const cy=Math.cos(V.yaw),sy=Math.sin(V.yaw),cp=Math.cos(V.pitch),sp=Math.sin(V.pitch);
  const d=[cp*sy,sp,cp*cy],Rv=[cy,0,-sy],U=cross(d,Rv),E=add(ctr,mul(d,D));
  const ox=B.x+W*(g.cx!=null?g.cx:0.5),oy=B.y+H*(g.cy!=null?g.cy:0.54);
  const cm={c,B,F,D,d,R:Rv,U,eye:E,
   P(p){const v=sub(p,E),dep=-dotp(v,d);const z=Math.max(dep,1e-6*D);return[ox+F*dotp(v,Rv)/z,oy-F*dotp(v,U)/z,dep]},
   dep(p){return-dotp(sub(p,E),d)},
   /* screen pixels per world unit at point p */
   k(p){return F/Math.max(cm.dep(p),1e-6)},
   /* is the side with outward normal n (at point p) facing the camera? */
   facing(p,n){return dotp(sub(E,p),n)>0},
   pl(pts,stroke,w,fill,close,dash){const q=pts.map(cm.P);if(q.some(p=>p[2]<D*0.02))return;c.beginPath();q.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));if(close)c.closePath();
    if(fill){c.fillStyle=fill;c.fill()}if(stroke){c.strokeStyle=stroke;c.lineWidth=w||1.5;c.lineJoin="round";c.lineCap="round";c.setLineDash(dash||[]);c.stroke();c.setLineDash([])}},
   ln(a,b,col,w,dash){cm.pl([a,b],col,w,null,false,dash)},
   dot(p,r,fill,stroke){const q=cm.P(p);if(q[2]<D*0.02)return;c.beginPath();c.arc(q[0],q[1],r,0,Math.PI*2);if(fill){c.fillStyle=fill;c.fill()}if(stroke){c.strokeStyle=stroke;c.lineWidth=1.5;c.stroke()}},
   /* sphere of world radius r (shaded disc) */
   ball(p,r,col,lw){const q=cm.P(p);if(q[2]<D*0.02)return;const s=Math.max(2,r*cm.k(p));const gr=c.createRadialGradient(q[0]-s*0.35,q[1]-s*0.35,s*0.1,q[0],q[1],s);gr.addColorStop(0,rgba("#ffffff",0.85));gr.addColorStop(0.35,col);gr.addColorStop(1,col);
    c.beginPath();c.arc(q[0],q[1],s,0,Math.PI*2);c.fillStyle=gr;c.fill();c.strokeStyle=rgba(CL.ink||"#000",0.5);c.lineWidth=lw||1;c.stroke()},
   /* 3D arrow from a to b; head size in px */
   ar(a,b,col,w,h,dash){const p=cm.P(a),q=cm.P(b);if(p[2]<D*0.02||q[2]<D*0.02)return;const dx=q[0]-p[0],dy=q[1]-p[1],L=Math.hypot(dx,dy);
    c.strokeStyle=col;c.fillStyle=col;c.lineWidth=w||2.5;c.lineCap="round";
    if(L<3){c.beginPath();c.arc(q[0],q[1],(w||2.5)*1.3,0,Math.PI*2);c.fill();return}
    const ux=dx/L,uy=dy/L,hh=Math.min(h||12,L*0.55);c.setLineDash(dash||[]);c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(q[0]-ux*hh*0.7,q[1]-uy*hh*0.7);c.stroke();c.setLineDash([]);
    c.beginPath();c.moveTo(q[0],q[1]);c.lineTo(q[0]-ux*hh-uy*hh*0.45,q[1]-uy*hh+ux*hh*0.45);c.lineTo(q[0]-ux*hh+uy*hh*0.45,q[1]-uy*hh-ux*hh*0.45);c.closePath();c.fill()},
   /* circle points: center, normal, radius, n segments, optional start/end angle */
   circ(cn,n,r,N,a0,a1){const[u,v]=basis(n),out=[];N=N||48;a0=a0||0;a1=a1==null?Math.PI*2:a1;for(let i=0;i<=N;i++){const a=a0+(a1-a0)*i/N;out.push(add(cn,add(mul(u,r*Math.cos(a)),mul(v,r*Math.sin(a)))))}return out},
   /* circle with explicit in-plane axes u, v */
   circUV(cn,u,v,r,N,a0,a1){const out=[];N=N||48;a0=a0||0;a1=a1==null?Math.PI*2:a1;for(let i=0;i<=N;i++){const a=a0+(a1-a0)*i/N;out.push(add(cn,add(mul(u,r*Math.cos(a)),mul(v,r*Math.sin(a)))))}return out},
   /* flat quad / polygon with simple shading by its normal */
   face(pts,col,a,stroke,w){const n=norm(cross(sub(pts[1],pts[0]),sub(pts[2],pts[0])));const l=Math.abs(dotp(n,norm([-0.4,0.8,0.5])));cm.pl(pts,stroke,w,rgba(col,(a==null?0.35:a)*(0.65+0.35*l)),true)},
   /* box: center, half sizes [hx,hy,hz], fill colour, alpha, stroke. Faces drawn far → near, back faces skipped */
   box(cn,h,col,a,stroke,w,faceCols){const[x,y,z]=cn,[X,Y,Z]=h,v=(i,j,k)=>[x+i*X,y+j*Y,z+k*Z];
    const F6=[[[1,0,0],[v(1,-1,-1),v(1,1,-1),v(1,1,1),v(1,-1,1)]],[[-1,0,0],[v(-1,-1,1),v(-1,1,1),v(-1,1,-1),v(-1,-1,-1)]],[[0,1,0],[v(-1,1,-1),v(-1,1,1),v(1,1,1),v(1,1,-1)]],[[0,-1,0],[v(-1,-1,1),v(-1,-1,-1),v(1,-1,-1),v(1,-1,1)]],[[0,0,1],[v(-1,-1,1),v(1,-1,1),v(1,1,1),v(-1,1,1)]],[[0,0,-1],[v(1,-1,-1),v(-1,-1,-1),v(-1,1,-1),v(1,1,-1)]]];
    F6.forEach(([n,P],i)=>{const m=[x+n[0]*X,y+n[1]*Y,z+n[2]*Z];if(!cm.facing(m,n))return;const sh=0.55+0.45*Math.max(0,dotp(n,norm([-0.35,0.85,0.45])));
     cm.pl(P,stroke||null,w||1,rgba(faceCols&&faceCols[i]||col,(a==null?0.9:a)*sh+(1-sh)*0.15),true)})},
   /* height field: f(x,z) → h in about [-1,1]; drawn as shaded quads (far → near). o={hs:height scale,pos,neg,bg,N,M} */
   surf(f,x0,x1,z0,z1,o){const N=o.N||40,M=o.M||40,hs=o.hs||0.3,P=[],Hh=[],pc=rgb(o.pos),nc=rgb(o.neg),bg=rgb(o.bg),Lt=norm([-0.3,1,0.4]);
    for(let i=0;i<=N;i++){P.push([]);Hh.push([]);for(let j=0;j<=M;j++){const x=x0+(x1-x0)*i/N,z=z0+(z1-z0)*j/M,h=f(x,z);Hh[i].push(h);P[i].push([x,h*hs,z])}}
    const Q=[];for(let i=0;i<N;i++)for(let j=0;j<M;j++){const a=P[i][j],b=P[i+1][j],cc=P[i+1][j+1],d=P[i][j+1],m=[(a[0]+cc[0])/2,(a[1]+cc[1])/2,(a[2]+cc[2])/2];Q.push([cm.dep(m),i,j])}
    Q.sort((A,Bq)=>Bq[0]-A[0]);const S=P.map(r=>r.map(cm.P));
    for(const[,i,j]of Q){const a=P[i][j],b=P[i+1][j],d=P[i][j+1],nn=norm(cross(sub(d,a),sub(b,a))),sh=Math.abs(dotp(nn,Lt)),h=(Hh[i][j]+Hh[i+1][j]+Hh[i+1][j+1]+Hh[i][j+1])/4,t=Math.min(1,0.12+0.62*Math.abs(h)),bc=h>0?pc:nc,k=0.62+0.38*sh;
     const col="rgb("+[0,1,2].map(u=>Math.round((bg[u]*(1-t)+bc[u]*t)*k)).join(",")+")",A=S[i][j],B2=S[i+1][j],C2=S[i+1][j+1],D2=S[i][j+1];if(A[2]<=0||C2[2]<=0)continue;
     c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B2[0],B2[1]);c.lineTo(C2[0],C2[1]);c.lineTo(D2[0],D2[1]);c.closePath();c.fillStyle=col;c.fill();c.strokeStyle=col;c.lineWidth=0.7;c.stroke()}},
   /* draw an existing 2D drawing (panel coords u,v) lying in a plane: toW(u,v) → world point. Use a large g.d (nearly no perspective) so the affine map fits */
   flat(fn,toW,u0,v0){const k=40,O=cm.P(toW(u0,v0)),A=cm.P(toW(u0+k,v0)),Bq=cm.P(toW(u0,v0+k));const a=(A[0]-O[0])/k,b=(A[1]-O[1])/k,cc=(Bq[0]-O[0])/k,d=(Bq[1]-O[1])/k;
    c.save();c.transform(a,b,cc,d,O[0]-a*u0-cc*v0,O[1]-b*u0-d*v0);try{fn()}finally{c.restore()}},
   /* painter's algorithm: items = [[point, fn], …] drawn far → near */
   sort(items){items.map(it=>[cm.dep(it[0]),it[1]]).sort((A,Bq)=>Bq[0]-A[0]).forEach(it=>it[1]())},
   lab(p,t,col,txt,opt){const q=cm.P(p);if(q[2]<D*0.02)return;opt=opt||{};txt(c,t,q[0]+(opt.dx||0),q[1]+(opt.dy||0),col,opt)}
  };
  return cm};
 V.sync();
 return V};
})();
