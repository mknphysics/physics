/* S2026 波動のアニメーションの部品。共通の土台（文字・矢印・設定・式パネル） */
const $=s=>document.querySelector(s);
const JF='"Noto Sans JP",sans-serif',VF='"Times New Roman",Tinos,Times,serif';
let CL={};
function colors(){const cs=getComputedStyle(document.documentElement);["bg","ink","mute","line","panel","acc","frc","grav","fic","fr","ok","ng","road","soft"].forEach(k=>CL[k]=cs.getPropertyValue("--"+k).trim())}
function txt(c2,t,x,y,c,o={}){if(typeof t==="string"&&(o.m||o.it))return mtxt(c2,t,x,y,c,o);if(typeof t==="string"&&t.includes("_"))return rtxt(c2,t,x,y,c,o);c2.fillStyle=c||CL.ink;c2.font=(o.it?"italic ":"")+(o.b?"700 ":"")+(o.s||15)+"px "+(o.it?VF:JF);c2.textAlign=o.al||"left";c2.textBaseline=o.bl||"middle";c2.fillText(t,x,y)}
/* TeX-like math text on canvas: letters = KaTeX_Math italic, digits/units/sin = KaTeX_Main, Japanese = JF. ‹A› = upright name, _x/_{..}/₀ = subscript, ²/′ = superscript */
const MF='KaTeX_Math,"Times New Roman",serif',MN='KaTeX_Main,"Times New Roman",serif';
const FNW=/^(sin|cos|tan|min|max|log|exp|ln)$/,UNW=/^(m|s|A|V|W|N|J|T|H|K|k|g|C|F|kg|km|nm|Hz|rad|mol|Pa|cm|mm|mA|mV|kV|ms|eV|kJ|min|mW|kHz|mJ|kPa|mN|pF|nC|mH|ns)$/;
const SUBM={"₀":"0","₁":"1","₂":"2","₃":"3","₄":"4","₅":"5","₆":"6","₇":"7","₈":"8","₉":"9","ₐ":"a","ₑ":"e","ₒ":"o","ₓ":"x","ₙ":"n","ₘ":"m","ₖ":"k","ₜ":"t","ₚ":"p","ₛ":"s","ₗ":"l","ₕ":"h","ᵢ":"i","ⱼ":"j","₊":"+","₋":"−"};
const SUPM={"²":"2","³":"3","¹":"1","⁰":"0","⁴":"4","⁵":"5","⁶":"6","⁷":"7","⁸":"8","⁹":"9","ⁿ":"n","ᵏ":"k","⁻":"−","′":"′"};
function mruns(s,pre=""){const R=[],push=(t,f,v)=>{const l=R[R.length-1];if(l&&l.f===f&&l.v===v)l.t+=t;else R.push({t,f,v})};
 const grp=(g,v)=>{let r=0;for(let k=0;k<g.length;){const ch=g[k];if(ch==="‹"){r=1;k++;continue}if(ch==="›"){r=0;k++;continue}
  if(/[A-Za-z]/.test(ch)){let j=k;while(j<g.length&&/[A-Za-z]/.test(g[j]))j++;const w=g.slice(k,j);if(r||w.length>1)push(w,"N",v);else push(w,"M",v);k=j;continue}
  push(ch,/[α-ωϕϑ]/.test(ch)&&!r?"M":"N",v);k++}};
 let i=0,rom=0,br=0,unit=0;
 while(i<s.length){const ch=s[i];
  if(ch==="‹"){rom=1;i++;continue}if(ch==="›"){rom=0;i++;continue}
  if(ch==="_"){let g;if(s[i+1]==="{"){const j=s.indexOf("}",i+2);g=s.slice(i+2,j);i=j+1}else if(s[i+1]==="‹"){const j=s.indexOf("›",i+2);g=s.slice(i+1,j+1);i=j+1}else{g=s[i+1]||"";i+=2}grp(g,1);continue}
  if(SUBM[ch]){let g="";while(i<s.length&&SUBM[s[i]]){g+=SUBM[s[i]];i++}grp(g,1);continue}
  if(SUPM[ch]){let g="";while(i<s.length&&SUPM[s[i]]){g+=SUPM[s[i]];i++}if(br||unit)push(g,"N",-1);else grp(g,-1);continue}
  if(/[A-Za-z]/.test(ch)){let j=i;while(j<s.length&&/[A-Za-z]/.test(s[j]))j++;const w=s.slice(i,j),nx=s[j]||"";
   const isU=UNW.test(w)&&!SUBM[nx]&&!/[A-Za-z]/.test(nx)&&(unit||/[\d.)°⁰¹²³⁴⁵⁶⁷⁸⁹]\s$/.test(pre+s.slice(0,i)));
   if(FNW.test(w)||rom||br||isU||(/^[IV]+$/.test(w)&&s[i-1]==="("&&nx===")"))push(w,"N",0);else for(const c of w)push(c,"M",0);unit=isU||(br&&1);i=j;continue}
  if(ch==="[")br=1;else if(ch==="]")br=0;
  if(!(ch==="/"||ch==="·"||(unit&&ch==="(")))unit=0;
  const cc=ch.charCodeAt(0);
  if(/[α-ωϕϑ]/.test(ch))push(ch,rom?"N":"M",0);
  else if(cc>=0x2E80||(cc>=0x2460&&cc<=0x24FF)||(cc>=0xFF00&&cc<=0xFFEF)||ch==="・")push(ch,"J",0);
  else push(ch==="-"&&/[\d.]/.test(s[i+1]||"")?"−":ch,"N",0);i++}
 return R}
function mfont(r,o){const sz=o.s||15,ms=sz*1.1,z=r.v?ms*0.7:ms;return r.f==="J"?`${o.b?"700 ":""}${sz}px ${JF}`:r.f==="M"?`italic ${o.b?"700 ":""}${z.toFixed(1)}px ${MF}`:`${o.b?"700 ":""}${z.toFixed(1)}px ${MN}`}
function mwid(c2,s,o={}){let w=0;mruns(s).forEach(r=>{c2.font=mfont(r,o);w+=c2.measureText(r.t).width+(r.f==="M"&&!r.v?0.06*(o.s||15):0)});return w}
function mtxt(c2,s,x,y,col,o={}){const sz=o.s||15,ms=sz*1.1,R=mruns(s),w=mwid(c2,s,o),bl=o.bl||"middle";
 const yb=bl==="top"?y+sz*0.82:bl==="bottom"?y-sz*0.22:bl==="alphabetic"?y:y+sz*0.36;
 let cx=o.al==="center"?x-w/2:o.al==="right"?x-w:x;c2.fillStyle=col||CL.ink;c2.textAlign="left";c2.textBaseline="alphabetic";
 R.forEach(r=>{c2.font=mfont(r,o);c2.fillText(r.t,cx,yb+(r.v===1?ms*0.2:r.v===-1?-ms*0.36:0));cx+=c2.measureText(r.t).width+(r.f==="M"&&!r.v?0.06*sz:0)})}
function mhtml(h){if(h==null)return h;let pre="";return String(h).split(/(<[^>]*>|&[#a-z0-9]+;)/i).map(seg=>{if(!seg||seg[0]==="<")return seg;if(/^&[#a-z0-9]+;$/i.test(seg)){pre+="&";return seg}
 const rr=mruns(seg,pre);pre+=seg;return rr.map(r=>{const t=r.t,cls=r.f==="J"?"":r.f==="M"?"mi":"mn";const inner=cls?`<span class="${cls}">${t}</span>`:t;return r.v===1?`<sub class="ms">${inner}</sub>`:r.v===-1?`<sup class="ms">${inner}</sup>`:inner}).join("")}).join("")}
if(document.fonts)["italic 16px KaTeX_Math","italic 700 16px KaTeX_Math","16px KaTeX_Main","700 16px KaTeX_Main"].forEach(f=>document.fonts.load(f).catch(()=>{}));
function rtxt(c2,s,x,y,col,o={}){const sz=o.s||15,parts=[],re=/_(\{[^}]*\}|.)/g;let last=0,m;while((m=re.exec(s))){if(m.index>last)parts.push([s.slice(last,m.index),0]);parts.push([m[1].replace(/[{}]/g,""),1]);last=re.lastIndex}if(last<s.length)parts.push([s.slice(last),0]);
 const f=sb=>sb?`${o.b?"700 ":""}${Math.round(sz*0.72)}px ${o.it?VF:JF}`:(o.it?"italic ":"")+(o.b?"700 ":"")+sz+"px "+(o.it?VF:JF);let w=0;parts.forEach(([t,sb])=>{c2.font=f(sb);w+=c2.measureText(t).width});
 let cx=o.al==="center"?x-w/2:o.al==="right"?x-w:x;c2.fillStyle=col||CL.ink;c2.textAlign="left";c2.textBaseline=o.bl||"middle";parts.forEach(([t,sb])=>{c2.font=f(sb);c2.fillText(t,cx,y+(sb?sz*0.32:0));cx+=c2.measureText(t).width})}
function arrow(c2,x1,y1,x2,y2,c,w=3,dash){const dx=x2-x1,dy=y2-y1,L=Math.hypot(dx,dy);if(L<2)return;const ux=dx/L,uy=dy/L,h=Math.min(12,L*.5);c2.strokeStyle=c;c2.fillStyle=c;c2.lineWidth=w;c2.setLineDash(dash||[]);c2.beginPath();c2.moveTo(x1,y1);c2.lineTo(x2-ux*h*.7,y2-uy*h*.7);c2.stroke();c2.setLineDash([]);c2.beginPath();c2.moveTo(x2,y2);c2.lineTo(x2-ux*h-uy*h*.45,y2-uy*h+ux*h*.45);c2.lineTo(x2-ux*h+uy*h*.45,y2-uy*h-ux*h*.45);c2.closePath();c2.fill()}
function line(c2,pts,c,w=2,dash){if(pts.length<2)return;c2.strokeStyle=c;c2.lineWidth=w;c2.setLineDash(dash||[]);c2.beginPath();pts.forEach((p,i)=>i?c2.lineTo(p[0],p[1]):c2.moveTo(p[0],p[1]));c2.stroke();c2.setLineDash([])}
function dot(c2,x,y,r,fill,stroke,w=1.5){c2.beginPath();c2.arc(x,y,r,0,Math.PI*2);if(fill){c2.fillStyle=fill;c2.fill()}if(stroke){c2.strokeStyle=stroke;c2.lineWidth=w;c2.stroke()}}
function rect(c2,x,y,w,h,fill,stroke,lw=1.5){if(fill){c2.fillStyle=fill;c2.fillRect(x,y,w,h)}if(stroke){c2.strokeStyle=stroke;c2.lineWidth=lw;c2.strokeRect(x,y,w,h)}}
function alpha(col,a){const c=col.trim();if(c.startsWith("#")&&c.length===7){const n=parseInt(c.slice(1),16);return `rgba(${n>>16},${(n>>8)&255},${n&255},${a})`}return c}
/* canvases */
function mkCv(el,dims){return{el,ctx:el.getContext("2d"),dims,W:1000,H:400,K:1,narrow:false,pw:0}}
function begin(cv){const w=cv.el.parentElement.clientWidth,n=w<680,dp=Math.min(devicePixelRatio||1,2);
 const[W,H]=cv.dims(n);
 if(w!==cv.pw||n!==cv.narrow||W!==cv.W||H!==cv.H){cv.narrow=n;cv.W=W;cv.H=H;cv.pw=w;cv.el.width=Math.round(w*dp);cv.el.height=Math.round(w*H/W*dp);cv.el.style.width="100%";cv.el.style.height=(w*H/W)+"px";cv.el.style.display="block";cv.K=cv.el.width/W}
 const c=cv.ctx;c.setTransform(cv.K,0,0,cv.K,0,0);c.fillStyle=CL.bg;c.fillRect(0,0,cv.W,cv.H);return c}
/* graph axes helper: box {x,y,w,h}, ranges */
function axes(c,B,xr,yr,o={}){const X=v=>B.x+B.w*(v-xr[0])/(xr[1]-xr[0]),Y=v=>B.y+B.h-B.h*(v-yr[0])/(yr[1]-yr[0]);
 const y0=o.y0!=null?Y(o.y0):B.y+B.h,x0=o.x0!=null?X(o.x0):B.x;
 line(c,[[B.x,y0],[B.x+B.w+6,y0]],CL.mute,1.2);line(c,[[x0,B.y+B.h],[x0,B.y-6]],CL.mute,1.2);
 if(o.xl){if(o.xl.length>3)txt(c,o.xl,B.x+B.w+6,y0-14,CL.ink,{m:1,s:14,al:"right"});else txt(c,o.xl,B.x+B.w+10,y0,CL.ink,{m:1,s:15})}if(o.yl)txt(c,o.yl,x0+6,B.y-12,CL.ink,{m:1,s:15});
 if(o.title)txt(c,o.title,B.x+B.w,B.y-14,CL.ink,{m:1,s:13,al:"right"});
 (o.xt||[]).forEach(([v,l])=>{line(c,[[X(v),y0-4],[X(v),y0+4]],CL.mute,1.2);txt(c,l,X(v),y0+15,CL.mute,{m:1,s:12,al:"center"})});
 (o.yt||[]).forEach(([v,l])=>{line(c,[[x0-4,Y(v)],[x0+4,Y(v)]],CL.mute,1.2);txt(c,l,x0-7,Y(v),CL.mute,{m:1,s:12,al:"right"})});
 return{X,Y}}
/* framework */
let playing=!matchMedia("(prefers-reduced-motion: reduce)").matches;
const part=()=>(st.q.match(/^[IV]+/)||["I"])[0];
function showSL(k){const p=SL.find(s=>s[0]===k)[8].split(" ");return p.includes("all")||p.includes(part())||p.includes(st.q)}
function buildSL(){$("#sliders").innerHTML=SL.map(([k,sym,n,u,mn,mx,sp])=>`<div class="row" id="row_${k}"><label for="s_${k}">${sym?`${mhtml(sym)} `:""}${mhtml(n)}</label><div class="sl"><input type="range" id="s_${k}" min="${mn}" max="${mx}" step="${sp}"><output id="o_${k}"></output></div></div>`).join("");
 SL.forEach(([k])=>{const el=$("#s_"+k);el.addEventListener("input",()=>{st[k]=+el.value;if(k!=="spd")onParam(k);syncUI()})})}
function syncPlay(){$("#play").textContent=playing?"一時停止":"再生"}
function syncUI(){document.querySelectorAll("#qbar .qb").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.q===st.q)));
 SL.forEach(([k,,,u,,,,dp])=>{$("#row_"+k).hidden=!showSL(k);$("#s_"+k).value=st[k];$("#o_"+k).innerHTML=`${mhtml((+st[k]).toFixed(dp))} ${u==="倍"?u:`<span class="u">${mhtml(u)}</span>`}`});
 $("#snote").innerHTML=mhtml(note());showRead()}
function showRead(){renderEq();$("#read").innerHTML=readout().map(([x,y,s])=>[mhtml(x),mhtml(NZ(y)),mhtml(s)]).map(([x,y,s])=>`<div><span>${x}</span><b>${y}</b>${s?`<small>${s}</small>`:""}</div>`).join("")}
function setQ(q,open){st.q=q;restart();syncPlay();if(open)document.querySelectorAll("#kaisetsu details").forEach(dd=>dd.open=dd.id==="d-"+q);syncUI()}
function initUI(q0){buildSL();document.querySelectorAll("#qbar .qb").forEach(b=>{b.innerHTML=mhtml(b.innerHTML)});
 document.querySelectorAll("[data-q]").forEach(b=>b.addEventListener("click",()=>{playing=!matchMedia("(prefers-reduced-motion: reduce)").matches;setQ(b.dataset.q,false);if(b.classList.contains("goto"))$(".stage").scrollIntoView({behavior:"smooth",block:"start"})}));
 $("#play").onclick=()=>{playing=!playing;syncPlay()};$("#rst").onclick=()=>{restart();syncUI()};
 colors();matchMedia("(prefers-color-scheme: dark)").addEventListener("change",colors);new MutationObserver(colors).observe(document.documentElement,{attributes:true,attributeFilter:["data-theme"]});
 initEq();setQ(q0,false);let last=performance.now(),acc=0;
 function frame(now){const dt=Math.min(.05,(now-last)/1000);last=now;if(playing){step(dt*st.spd);acc+=dt;if(acc>0.2){acc=0;showRead()}}drawAll();requestAnimationFrame(frame)}
 requestAnimationFrame(frame)}
function view(B,xr,yr,al){const s=Math.min(B.w/(xr[1]-xr[0]),B.h/(yr[1]-yr[0]));const ox=B.x+(al==="left"?0:(B.w-s*(xr[1]-xr[0]))/2),oy=B.y+(B.h-s*(yr[1]-yr[0]))/2;return{s,X:x=>ox+s*(x-xr[0]),Y:y=>oy+s*(yr[1]-y),x1:ox+s*(xr[1]-xr[0])}}

/* ---- live equations linked to the animation ----
 eqs() returns {title, list:[{t:tex, n:html numbers}]}; terms wrapped with TK(key,color,tex).
 Hover / tap a term -> HLK=key, the canvas draws that element emphasized (HL(key)). */
let HLK=null,HLsticky=false,eqKey="";
const TK=(k,c,t)=>`\\htmlClass{tk t-${c} k-${k}}{${t}}`;
const HL=k=>HLK===k||(Array.isArray(k)&&k.includes(HLK));
const W_=(k,w)=>HL(k)?w*1.8+1:w;
function glow(c,k,col){if(HL(k)){c.shadowColor=col;c.shadowBlur=14}else{c.shadowBlur=0}}
function noglow(c){c.shadowBlur=0}
const NS=(v,col)=>`<span style="color:var(--${col})">${v}</span>`;
const NZ=s=>typeof s==="string"?s.replace(/(^|[^0-9.])-(0\.0+)(?![0-9])/g,"$1$2"):s;
function fx(v,d=3){if(!isFinite(v))return"—";const a=Math.abs(v);if(a!==0&&(a<1e-3||a>=1e5)){const e=Math.floor(Math.log10(a));return(v/10**e).toFixed(2)+"×10<sup>"+e+"</sup>"}return v.toFixed(d)}
function capUpd(){const c=$("#tkcap");if(!c)return;const N=(typeof NAMES==="object"&&NAMES)||{};const nm=HLK&&N[HLK];
 if(!HLK){c.className="tkcap";c.innerHTML="";return}
 const t=$("#eqlive .tk.k-"+HLK),col=t?getComputedStyle(t).color:"";c.className="tkcap on";
 c.innerHTML=`<span class="dot" style="background:${col}"></span><b style="color:${col}">${mhtml(nm)||"選んだ項"}</b><span>図とグラフの同じ色の部分が太く光っています${HLsticky?"（もう一度押すと解除）":""}</span>`}
function initEq(){const el=$("#eqlive");if(!el)return;
 const set=(k,st2)=>{HLK=k;HLsticky=st2;el.querySelectorAll(".tk").forEach(t=>t.classList.toggle("on",!!k&&t.classList.contains("k-"+k)));capUpd()};
 const keyOf=e=>{const t=e.target.closest&&e.target.closest(".tk");if(!t)return null;const m=[...t.classList].find(s=>s.startsWith("k-"));return m?m.slice(2):null};
 el.addEventListener("pointerover",e=>{if(e.pointerType==="touch"||HLsticky)return;set(keyOf(e),false)});
 el.addEventListener("pointerout",e=>{if(e.pointerType==="touch"||HLsticky)return;if(!e.relatedTarget||!el.contains(e.relatedTarget)||!e.relatedTarget.closest(".tk"))set(null,false)});
 el.addEventListener("click",e=>{const k=keyOf(e);if(!k||(HLsticky&&HLK===k))set(null,false);else set(k,true)});
 addEventListener("load",()=>{eqKey="";renderEq()})}
function renderEq(){const el=$("#eqlive");if(!el||typeof eqs!=="function")return;const E=eqs();const key=st.q+"|"+E.list.map(e=>e.t).join("|");
 if(key!==eqKey){if(!window.katex){el.innerHTML=`<div class="eh"><b>${mhtml(E.title)}</b></div><div class="note">数式を読み込み中…</div>`;return}
  eqKey=key;el.innerHTML=`<div class="eh"><b>${mhtml(E.title)}</b><span>下線つきの色の項に触れる（タップする）と、図の対応する部分が光ります</span></div><div class="tkcap" id="tkcap"></div>`+E.list.map((e,i)=>`<div class="el" id="el_${i}"></div><div class="num" id="en_${i}"></div>`).join("");
  E.list.forEach((e,i)=>{try{katex.render(e.t,$("#el_"+i),{displayMode:true,trust:true,strict:"ignore",throwOnError:false,macros:KMAC})}catch(err){$("#el_"+i).textContent=e.t}});
  if(HLK)el.querySelectorAll(".k-"+HLK).forEach(t=>t.classList.add("on"));capUpd()}
 E.list.forEach((e,i)=>{const n=$("#en_"+i),v=mhtml(NZ(e.n||""));if(n&&n.innerHTML!==v)n.innerHTML=v})}

function dimV(c,x,y1,y2,lab,col,k,side=1){const w=W_(k,1.6);glow(c,k,col);line(c,[[x,y1],[x,y2]],col,w);[y1,y2].forEach(y=>line(c,[[x-6,y],[x+6,y]],col,w));noglow(c);if(Math.abs(y2-y1)>14){arrow(c,x,(y1+y2)/2,x,y1+1,col,w);arrow(c,x,(y1+y2)/2,x,y2-1,col,w)}txt(c,lab,x+side*9,(y1+y2)/2,col,{s:HL(k)?16:14,it:1,b:HL(k),al:side>0?"left":"right"})}
function dimH(c,x1,x2,y,lab,col,k){const w=W_(k,1.6);glow(c,k,col);line(c,[[x1,y],[x2,y]],col,w);[x1,x2].forEach(x=>line(c,[[x,y-6],[x,y+6]],col,w));noglow(c);txt(c,lab,(x1+x2)/2,y+16,col,{s:HL(k)?16:14,it:1,b:HL(k),al:"center"})}
function karrow(c,k,x1,y1,x2,y2,col,w=3){glow(c,k,col);arrow(c,x1,y1,x2,y2,col,W_(k,w));noglow(c)}
/* label that becomes a highlighted pill when its key is active */
function ktag(c,k,lab,x,y,col,o={}){const on=HL(k),s=on?(o.s||14)+2:(o.s||14);if(on||o.bg){c.font=`700 ${s}px ${o.it?VF:JF}`;const w=(o.m||o.it?mwid(c,lab,{...o,s,b:1}):c.measureText(lab.replace(/_/g,"")).width)+12,al=o.al||"left",x0=al==="center"?x-w/2:al==="right"?x-w+6:x-6;c.fillStyle=CL.bg;c.strokeStyle=on?col:alpha(col,0.35);c.lineWidth=on?2:1;c.beginPath();if(c.roundRect)c.roundRect(x0,y-s*0.75,w,s*1.5,6);else c.rect(x0,y-s*0.75,w,s*1.5);c.fill();c.stroke()}txt(c,lab,x,y,col,{...o,s,b:on||o.b})}

/* ---- shared helpers (2008 kit) ---- */
const PI=Math.PI,r=String.raw;
const nf=(v,d=2)=>{if(!isFinite(v))return"—";let s=(+v).toFixed(d);if(+s===0)s=(0).toFixed(d);return s.replace(/^-/,"−")};
const cl=(u,a=0,b=1)=>Math.max(a,Math.min(b,u));
const ttl=(c,B,t,s)=>{txt(c,t,B.x+12,B.y+16,CL.ink,{s:13,b:1,m:1});if(s)txt(c,s,B.x+12,B.y+34,CL.mute,{s:11,m:1})};
function gbox(B,l=58,rr=24,t=62,b=34){return{x:B.x+l,y:B.y+t,w:B.w-l-rr,h:B.h-t-b}}
/* panels: [[wideBox],[narrowBox],fn] with box=[x,y,w,h] */
function panels(c,defs){const n=cv.narrow;defs.forEach(([bw,bn,f])=>{const b=n?bn:bw;if(!b)return;const B={x:b[0],y:b[1],w:b[2],h:b[3]};c.save();c.beginPath();c.rect(B.x,B.y,B.w,B.h);c.clip();f(c,B);c.restore();c.strokeStyle=CL.line;c.lineWidth=1;c.strokeRect(B.x+.5,B.y+.5,B.w-1,B.h-1)})}
function plot(c,A,fn,x0,x1,col,w=2.2,n=160,dash){const p=[];for(let i=0;i<=n;i++){const x=x0+(x1-x0)*i/n,y=fn(x);if(isFinite(y))p.push([A.X(x),A.Y(y)])}line(c,p,col,w,dash)}
function clipG(c,g,f){c.save();c.beginPath();c.rect(g.x-1,g.y-3,g.w+2,g.h+6);c.clip();f();c.restore()}
function drawSpring(c,x1,y1,x2,y2,n=9,amp=7,col,w=1.8){const dx=x2-x1,dy=y2-y1,L=Math.hypot(dx,dy)||1,ux=dx/L,uy=dy/L,px=-uy,py=ux,ld=Math.min(8,L*0.12),p=[[x1,y1],[x1+ux*ld,y1+uy*ld]],sg=(L-2*ld)/(2*n);for(let i=0;i<2*n;i++){const s=ld+sg*(i+.5),a=i%2?-amp:amp;p.push([x1+ux*s+px*a,y1+uy*s+py*a])}p.push([x2-ux*ld,y2-uy*ld],[x2,y2]);line(c,p,col||CL.mute,w)}
function resBox(c,x,y,w,h,k,col){glow(c,k,col||CL.ink);rect(c,x-w/2,y-h/2,w,h,CL.bg,col||CL.ink,W_(k,2));noglow(c)}
function batt(c,x,y,vert,plusFirst=true,g=5){/* vert: plates horizontal on a vertical wire; plusFirst: long plate on top/left */
 const a=plusFirst?-g:g;if(vert){line(c,[[x-13,y+a],[x+13,y+a]],CL.ink,2);line(c,[[x-7,y-a],[x+7,y-a]],CL.ink,5)}else{line(c,[[x+a,y-13],[x+a,y+13]],CL.ink,2);line(c,[[x-a,y-7],[x-a,y+7]],CL.ink,5)}}
function capSym(c,x,y,vert,g=5,pw=30,col){col=col||CL.ink;if(vert){line(c,[[x-pw/2,y-g],[x+pw/2,y-g]],col,3.2);line(c,[[x-pw/2,y+g],[x+pw/2,y+g]],col,3.2)}else{line(c,[[x-g,y-pw/2],[x-g,y+pw/2]],col,3.2);line(c,[[x+g,y-pw/2],[x+g,y+pw/2]],col,3.2)}}
function coilSym(c,x,y1,y2,n=4,col){const rr=(y2-y1)/(2*n);c.strokeStyle=col||CL.ink;c.lineWidth=2;c.beginPath();for(let i=0;i<n;i++)c.arc(x,y1+rr*(2*i+1),rr,-PI/2,PI/2);c.stroke()}
function flowDots(c,path,off,col,sp=30){let L=0;const seg=[];for(let i=1;i<path.length;i++){const d=Math.hypot(path[i][0]-path[i-1][0],path[i][1]-path[i-1][1]);seg.push([L,d]);L+=d}
 const o=((off%sp)+sp)%sp;for(let s=o;s<L;s+=sp){let i=0;while(i<seg.length-1&&seg[i][0]+seg[i][1]<s)i++;const u=(s-seg[i][0])/(seg[i][1]||1),a=path[i],b=path[i+1];if(u<0||u>1)continue;dot(c,a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,3,col)}}
function hatch(c,x0,x1,y,dn=1,col){line(c,[[x0,y],[x1,y]],col||CL.ink,2);for(let x=x0+6;x<x1;x+=12)line(c,[[x,y],[x-7,y+8*dn]],col||CL.mute,1)}
function narrowEq(E){if(cv.narrow)E.list.forEach(e=>{e.t=e.t.replace(/\\quad\\Rightarrow\\quad ?/g,"\\\\[6pt]\\Rightarrow ").replace(/,\\quad ?/g,"\\\\[6pt]").replace(/\\qquad ?/g,"\\\\[6pt]");if(e.t.includes("\\\\")&&!e.t.includes("\\begin"))e.t="\\begin{gathered}"+e.t+"\\end{gathered}"});return E}
function bar(c,x,y,w,h,segs,tot,k){rect(c,x,y,w,h,null,CL.line,1);let xx=x;segs.forEach(([v,col,key])=>{const ww=w*Math.max(0,v)/tot;glow(c,key,col);c.fillStyle=alpha(col,HL(key)?.9:.6);c.fillRect(xx,y,ww,h);noglow(c);xx+=ww})}
function arc(c,x,y,rad,a0,a1,col,w=1.4,ccw=false,dash){c.strokeStyle=col;c.lineWidth=w;c.setLineDash(dash||[]);c.beginPath();c.arc(x,y,rad,a0,a1,ccw);c.stroke();c.setLineDash([])}

/* ===== S2026 用の部品（common.js のあとに読む） =====
   PAGE({sl, names, sc:{a:{d,dn,rate,end,stops,hold,draw,eq,read,note}}, q0}) */
let st={q:"a",spd:1},SL=[],NAMES={},S={t:0,T:0,hold:0,fin:0},DEF={sc:{},d:[1000,420],dn:[480,600]};
const sc=()=>DEF.sc[st.q],val=(v,...a)=>typeof v==="function"?v(...a):v;
const cv=mkCv($("#cv"),n=>{const s=sc();return n?(val(s.dn)||DEF.dn):(val(s.d)||DEF.d)});
function restart(){S={t:0,T:0,hold:0,fin:0};const s=sc();if(s.init)s.init()}
function onParam(k){const s=sc();if(s.on)s.on(k);if(S.fin||s.re){const T=S.T;restart();S.T=T}}
function nextQ(){const Q=Object.keys(DEF.sc);st.q=Q[(Q.indexOf(st.q)+1)%Q.length];restart();syncUI()}
function step(dt){const s=sc();S.T+=dt;if(S.hold>0){S.hold-=dt;return}if(S.fin){if(PMODE.c())nextQ();else{restart();syncUI()}return}
 if(s.tick&&s.tick(dt))return;const t0=S.t,R=val(s.rate)||1,X=val(s.stops)||[];
 /* 止まる直前はゆっくり、動きだしもなめらかに（再生の速さだけを変える） */
 let q=1;if(PMODE.on())for(const x of X)if(x>t0+1e-9)q=Math.min(q,Math.max(0.12,Math.sqrt((x-t0)/R/0.5)));S.v=Math.min(q,(S.v==null?0.1:S.v)+dt*2.5);S.t+=dt*R*S.v;
 for(const x of X)if(t0<x-1e-9&&S.t>=x){S.t=x;S.hold=PMODE.h(s.sh||1.1);if(S.hold)S.v=0.1;break}
 const e=val(s.end);if(e&&S.t>=e){S.t=e;S.fin=1;S.hold=s.hold==null?1.8:s.hold}}
function drawAll(){const c=begin(cv);sc().draw(c,S.t,cv.narrow)}
function eqs(){const e=sc().eq?sc().eq(S.t):null;return e?narrowEq(e):{title:"",list:[]}}
function note(){return val(sc().note)||""}
function readout(){$("#rnote").textContent="";return sc().read?sc().read(S.t):[]}
function PAGE(d){DEF={d:[1000,420],dn:[480,600],...d};NAMES=d.names||{};SL=[...(d.sl||[]),["spd","","再生速度","倍",0.25,2,0.05,2,"all"]];SL.forEach(s=>{if(st[s[0]]==null)st[s[0]]=(d.v||{})[s[0]]});
 PMODE.onChange(()=>syncUI());initUI(d.q0||Object.keys(d.sc)[0])}
const EQ=(title,...L)=>({title,list:L.map(([t,n])=>({t,n:n||""}))});
/* ---- グラフの枠 ---- */
function wp(c,B,o){const n=cv.narrow;if(o.ti)ttl(c,B,o.ti,o.sub);const P=o.pad||(n?[48,42,o.sub?66:52,26]:[60,54,o.sub?66:52,30]),up=P[2]<44?5:n?12:14,g=gbox(B,...P),xr=o.xr,yr=o.yr;
 const X=v=>g.x+g.w*(v-xr[0])/(xr[1]-xr[0]),Y=v=>g.y+g.h-g.h*(v-yr[0])/(yr[1]-yr[0]);
 const y0=yr[0]<=0&&yr[1]>=0?Y(0):g.y+g.h,x0=xr[0]<=0&&xr[1]>=0?X(0):g.x,s=n?11:12.5;
 (o.xt||[]).forEach(([v,l,no])=>{if(!no)line(c,[[X(v),g.y],[X(v),g.y+g.h]],alpha(CL.mute,0.3),1,[3,3]);if(l)txt(c,l,X(v),g.y+g.h+(n?12:14),CL.mute,{m:1,s,al:"center"})});
 (o.yt||[]).forEach(([v,l])=>{line(c,[[g.x,Y(v)],[g.x+g.w,Y(v)]],alpha(CL.mute,0.3),1,[3,3]);if(l)txt(c,l,g.x-7,Y(v),CL.mute,{m:1,s,al:"right"})});
 arrow(c,g.x,y0,g.x+g.w+(n?12:16),y0,CL.mute,1.3);arrow(c,x0,g.y+g.h,x0,g.y-up,CL.mute,1.3);
 txt(c,o.xl||"x",g.x+g.w+5,y0-(n?12:14),CL.ink,{m:1,s:n?12:14});if(o.yl!==0)txt(c,o.yl||"y",x0+8,g.y-(n?9:10),CL.ink,{m:1,s:n?12:14});
 const G={X,Y,g,B,y0,x0v:xr[0],xw:xr[1]-xr[0]};
 clipG(c,g,()=>(o.cv||[]).forEach(q=>{if(q.fill)wfill(c,G,q);const a=q.x0==null?xr[0]:Math.max(q.x0,xr[0]),b=q.x1==null?xr[1]:Math.min(q.x1,xr[1]);if(b<=a)return;if(q.k)glow(c,q.k,q.c);plot(c,G,q.f,a,b,q.a?alpha(q.c,q.a):q.c,q.k?W_(q.k,q.w||2.8):(q.w||2.8),q.n||220,q.d);noglow(c)}));
 if(o.cur!=null)line(c,[[X(o.cur),g.y],[X(o.cur),g.y+g.h]],alpha(CL.ink,0.4),1.3);
 return G}
/* 波の下をうすくぬる（上は濃く、軸に近いほどうすく） */
function wfill(c,G,q){const g=G.g,a=q.x0==null?-1e9:G.X(q.x0),b=q.x1==null?1e9:G.X(q.x1),l=Math.max(g.x,a),r=Math.min(g.x+g.w,b);if(r<=l)return;const xv=X=>G.x0v+(X-g.x)/g.w*G.xw,p=[];for(let i=0;i<=200;i++){const X=l+(r-l)*i/200;p.push([X,G.Y(q.f(xv(X)))])}
 const h=c.createLinearGradient(0,g.y,0,g.y+g.h),m=(G.y0-g.y)/g.h;h.addColorStop(0,alpha(q.c,0.34));h.addColorStop(cl(m),alpha(q.c,0.03));h.addColorStop(1,alpha(q.c,0.34));c.fillStyle=h;c.beginPath();c.moveTo(l,G.y0);p.forEach(z=>c.lineTo(z[0],z[1]));c.lineTo(r,G.y0);c.closePath();c.fill()}
/* 媒質の点を等間隔に並べる */
function beads(c,G,f,o={}){const g=G.g,n=o.n||(cv.narrow?25:41),a=o.x0==null?G.x0v:o.x0,b=o.x1==null?G.x0v+G.xw:o.x1;for(let i=0;i<=n;i++){const x=a+(b-a)*i/n;dot(c,G.X(x),G.Y(f(x)),o.r||(cv.narrow?2.2:3),o.c||CL.acc)}}
/* 変位と時刻のグラフ：うすい全体＋今までの分を濃く＋今の点 */
function tp(c,B,o){const t=Math.min(o.t,o.tr[1]);const L=o.s||[{f:o.f,c:o.c,k:o.k}];
 const G=wp(c,B,{...o,xr:o.tr,xt:o.tt,xl:o.xl||"t",cur:t,cv:[...(o.cv||[]),...L.flatMap(q=>[{...q,a:0.28,w:2,k:null},{...q,x1:t}])]});
 L.forEach(q=>dot(c,G.X(t),G.Y(q.f(t)),5,q.c,CL.bg,1.4));return G}
/* 媒質の点。v：速度（px）、l：名前 */
function pt(c,G,x,y,o={}){const X=G.X(x),Y=G.Y(y),n=cv.narrow;if(o.v&&Math.abs(o.v)>3)karrow(c,o.vk||"v",X,Y,X,Y-o.v,o.vc||CL.frc,3);if(o.k)glow(c,o.k,o.c||CL.ink);dot(c,X,Y,o.r||(n?5:6),o.c||CL.ink,CL.bg,1.4);noglow(c);
 if(o.l)hal(c,o.l,X+(o.dx==null?9:o.dx),Y+(o.dy==null?-14:o.dy),o.lc||o.c||CL.ink,{m:1,s:n?13:15,b:1,al:o.al})}
/* 下の線が見えないように、うすい地を敷いた文字 */
function hal(c,t,x,y,col,o={}){const s=o.s||(cv.narrow?12:14),W=mwid(c,t,{...o,s}),x0=o.al==="center"?x-W/2:o.al==="right"?x-W:x;c.fillStyle=alpha(CL.bg,.82);c.beginPath();c.roundRect(x0-2,y-s*.62,W+4,s*1.24,4);c.fill();txt(c,t,x,y,col,{m:1,...o,s})}
/* 横向きの矢印（進む向き） */
function adv(c,x,y,L,l,col,k){col=col||CL.mute;karrow(c,k||"_",x,y,x+L,y,col,2.4);if(l)txt(c,l,L>0?x-7:x+7,y,col,{m:1,s:cv.narrow?11:13,al:L>0?"right":"left"})}
function span(c,x1,x2,y,l,col,k,up){const w=W_(k,1.7);glow(c,k,col);line(c,[[x1,y],[x2,y]],col,w);[x1,x2].forEach(x=>line(c,[[x,y-6],[x,y+6]],col,w));noglow(c);if(l){const s=cv.narrow?12:14,W=mwid(c,l,{s,b:1});rect(c,(x1+x2)/2-W/2-4,y+(up?-22:7),W+8,17,alpha(CL.bg,0.85));txt(c,l,(x1+x2)/2,y+(up?-13:16),col,{m:1,s,b:1,al:"center"})}}
function pill(c,x,y,t,col,o={}){const s=o.s||(cv.narrow?12:14),W=mwid(c,t,{s,b:1})+16,x0=o.al==="center"?x-W/2:o.al==="right"?x-W:x;c.fillStyle=CL.bg;c.strokeStyle=col;c.lineWidth=1.6;c.beginPath();c.roundRect(x0,y-s*0.85,W,s*1.7,7);c.fill();c.stroke();txt(c,t,x0+8,y,col,{m:1,s,b:1})}
/* ---- 水面（変位を計算して色にする。山＝明るい、谷＝濃い）---- */
const _hc=document.createElement("canvas"),WR=[[12,52,104],[34,102,170],[104,170,222],[196,228,248],[250,254,255]];
const WL=(()=>{const L=new Uint8Array(3*513);for(let i=0;i<=512;i++){const u=i/512*4,k=Math.min(3,Math.floor(u)),f=u-k,s=f*f*(3-2*f);for(let j=0;j<3;j++)L[3*i+j]=WR[k][j]+(WR[k+1][j]-WR[k][j])*s}return L})();
/* fn(x,y) → 変位、NaN はぬらない。m：いちばん明るい変位 */
function water(c,V,xr,yr,fn,m=1,N){N=N||(cv.narrow?200:300);const nx=N,ny=Math.max(8,Math.round(N*(yr[1]-yr[0])/(xr[1]-xr[0])));if(_hc.width!==nx||_hc.height!==ny){_hc.width=nx;_hc.height=ny}const k=_hc.getContext("2d"),I=k.createImageData(nx,ny),d=I.data;
 for(let j=0,o=0;j<ny;j++){const y=yr[1]-(j+.5)/ny*(yr[1]-yr[0]);for(let i=0;i<nx;i++,o+=4){const v=fn(xr[0]+(i+.5)/nx*(xr[1]-xr[0]),y);if(v!==v)continue;const q=3*Math.round(512*Math.max(0,Math.min(1,0.5+0.5*v/m)));d[o]=WL[q];d[o+1]=WL[q+1];d[o+2]=WL[q+2];d[o+3]=255}}
 k.putImageData(I,0,0);c.imageSmoothingEnabled=true;c.imageSmoothingQuality="high";c.drawImage(_hc,V.X(xr[0]),V.Y(yr[1]),V.X(xr[1])-V.X(xr[0]),V.Y(yr[0])-V.Y(yr[1]))}
const WHT="#ffffff",DEEP="#0b2f5c";
/* 水面の上の文字（どちらのテーマでも読める札） */
function wtag(c,x,y,t,o={}){const s=o.s||(cv.narrow?13:15),W=mwid(c,t,{s,b:1})+12,x0=o.al==="center"?x-W/2:o.al==="right"?x-W:x;c.fillStyle="rgba(255,255,255,.88)";c.beginPath();c.roundRect(x0,y-s*0.8,W,s*1.6,6);c.fill();txt(c,t,x0+6,y,o.c||"#12263d",{m:1,s,b:1})}
function rings(c,V,x,y,lam,ph,rm,col,o={}){let p=((ph%1)+1)%1;for(let r=p*lam;r<rm;r+=lam){if(r<=0.001)continue;c.strokeStyle=col;c.lineWidth=o.w||1.8;c.setLineDash(o.d||[]);c.beginPath();c.arc(V.X(x),V.Y(y),r*V.s,o.a0==null?0:o.a0,o.a1==null?2*PI:o.a1);c.stroke()}c.setLineDash([])}
function clipV(c,V,xr,yr,f){c.save();c.beginPath();c.rect(V.X(xr[0]),V.Y(yr[1]),V.s*(xr[1]-xr[0]),V.s*(yr[1]-yr[0]));c.clip();f();c.restore()}
const lgd=(c,B,y,L)=>{let x=B.x+12;const n=cv.narrow,s=n?11:12.5;L.forEach(([col,t,d])=>{const w=24+mwid(c,t,{s})+14;if(x+w>B.x+B.w-4&&x>B.x+20){x=B.x+12;y+=16}line(c,[[x,y],[x+18,y]],col,3,d);txt(c,t,x+23,y,CL.ink,{m:1,s});x+=w})};
const sn=Math.sin,cs=Math.cos,W2=2*PI;
/* ---- よく使う組み合わせ ---- */

const two=(c,f1,f2,w=620,h1=300,H=420,Hn=600)=>panels(c,[[[0,0,w,H],[0,0,480,h1],(c,B)=>f1(B)],[[w,0,1000-w,H],[0,h1,480,Hn-h1],(c,B)=>f2(B)]]);
const one=(c,f)=>panels(c,[[[0,0,cv.W,cv.H],[0,0,cv.W,cv.H],(c,B)=>f(B)]]);
const tk=(a,b,d,p=0)=>{const L=[];for(let v=a;v<=b+1e-9;v+=d)L.push([v,Math.abs(v)<1e-9?"0":nf(v,p)]);return L};
const vel=(f,x,t,k)=>(f(x,t+1e-4)-f(x,t-1e-4))/2e-4*k;
/* 進む波の「山から山」：いちばん右の山 xc に合わせて波長の目印を付ける */
function lamMark(c,G,xc,lam,y,l,k){const b=G.x0v+G.xw;while(xc>b)xc-=lam;if(xc-lam<G.x0v-1e-9)return;const n=cv.narrow;[xc-lam,xc].forEach(x=>line(c,[[G.X(x),G.Y(0)],[G.X(x),G.Y(y)+4]],alpha(CL.frc,0.5),1.2,[3,3]));span(c,G.X(xc-lam),G.X(xc),G.Y(y)-(n?4:6),l||"λ",CL.frc,k||"lam",1)}
/* 位相の円：反時計まわり。a：角、名前、色 */
function phasor(c,B,L,o={}){const n=cv.narrow;if(o.ti)ttl(c,B,o.ti,o.sub);const top=o.ti?40:14,R=Math.min(B.w*0.36,(B.h-top-24)*0.42),x=B.x+B.w*(o.cx||0.5),y=B.y+top+(B.h-top)/2;arc(c,x,y,R,0,2*PI,CL.line,1.6);line(c,[[x-R-12,y],[x+R+12,y]],CL.line,1.2);line(c,[[x,y-R-12],[x,y+R+12]],CL.line,1.2);
 L.forEach(q=>{const X=x+R*cs(q.a),Y=y-R*sn(q.a);karrow(c,q.k||"_",x,y,X,Y,q.c,3.2);line(c,[[X,Y],[x+R+12,Y]],alpha(q.c,0.5),1.2,[3,3]);if(q.l){const C=cs(q.a),W=mwid(c,q.l,{s:n?13:15,b:1})/2;hal(c,q.l,x+(R+12+W)*C,y-(R+14)*sn(q.a),q.c,{s:n?13:15,b:1,al:"center"})}});return{x,y,R}}

/* 再生に合わせてつまみも動かす。動かした後はその値から続ける */
function autoV(k,v){if(playing&&!S.fin&&!S.man){st[k]=v;const e=$("#s_"+k);if(e){e.value=v;const L=SL.find(q=>q[0]===k);$("#o_"+k).innerHTML=mhtml(v.toFixed(L[7]))+(L[3]==="倍"?" 倍":L[3]?` <span class="u">${mhtml(L[3])}</span>`:"")}}}
const auto=(k,f=1)=>autoV(k,S.t*f);
/* つまみを動かした後は、その回の終わりまで自動で動かさない */
const manual=()=>{S.man=1;S.hold=0;if(S.fin){S.fin=0;S.t=0}};
const onAuto=(k,f=1)=>()=>{S.t=st[k]/f;S.fin=0;S.hold=0};
/* 平面波の波面：法線 (nx,ny)、r·n＝s の直線（clipV の中で使う） */
function pw(c,V,nx,ny,s,col,w=2,d){const L=60;line(c,[[V.X(nx*s-ny*L),V.Y(ny*s+nx*L)],[V.X(nx*s+ny*L),V.Y(ny*s-nx*L)]],col,w,d)}
/* 固い壁・媒質の端：y＝Y（px）の下に斜線 */
function wall(c,x0,x1,Y,h=14,up){rect(c,x0,up?Y-h:Y,x1-x0,h,alpha(CL.mute,.18));line(c,[[x0,Y],[x1,Y]],CL.ink,2.4)}

/* 式がはみ出すときは、その行だけ字を小さくする */
function fitEq(){document.querySelectorAll("#eqlive .el").forEach(e=>{const k=e.querySelector(".katex");if(!k)return;k.style.fontSize="";const b=[...e.querySelectorAll(".katex-html .base")];if(!b.length)return;const R=e.getBoundingClientRect(),l=Math.min(...b.map(q=>q.getBoundingClientRect().left)),r=Math.max(...b.map(q=>q.getBoundingClientRect().right)),w=r-l;if(w>R.width-4)k.style.fontSize=(parseFloat(getComputedStyle(k).fontSize)*(R.width-8)/w).toFixed(2)+"px"})}
{const f=renderEq;let o="";renderEq=function(){f();if(o!==eqKey){o=eqKey;fitEq();setTimeout(fitEq,250)}};addEventListener("resize",()=>setTimeout(fitEq,60))}
const ICO={"man":[["c",0,0.9,0.088,0],["l",0.19,[[0,0.72],[0,0.5]],0],["l",0.055,[[-0.1,0.76],[-0.145,0.6],[-0.13,0.44]],0],["l",0.055,[[0.1,0.76],[0.145,0.6],[0.13,0.44]],0],["l",0.08,[[-0.05,0.5],[-0.06,0.04]],0],["l",0.08,[[0.05,0.5],[0.06,0.04]],0]],"run":[["c",0.13,0.9,0.085,0],["l",0.16,[[0.09,0.73],[0,0.5]],0],["l",0.055,[[0.1,0.76],[0.2,0.6],[0.33,0.68]],0],["l",0.055,[[0.06,0.76],[-0.1,0.66],[-0.16,0.5]],0],["l",0.08,[[0.01,0.48],[0.2,0.38],[0.13,0.16],[0.2,0.13]],0],["l",0.08,[[-0.01,0.48],[-0.09,0.26],[-0.29,0.2]],0]],"car":[["p",[[0,0.1],[0,0.24],[0.05,0.3],[0.2,0.32],[0.31,0.45],[0.62,0.45],[0.77,0.31],[0.95,0.27],[1,0.2],[1,0.1]],0],["p",[[0.26,0.32],[0.335,0.41],[0.45,0.41],[0.45,0.32]],1],["p",[[0.48,0.32],[0.48,0.41],[0.6,0.41],[0.7,0.32]],1],["c",0.21,0.1,0.1,0],["c",0.21,0.1,0.05,1],["c",0.8,0.1,0.1,0],["c",0.8,0.1,0.05,1]],"van":[["p",[[0,0.1],[0,0.56],[0.7,0.56],[0.83,0.36],[0.98,0.32],[1,0.26],[1,0.1]],0],["p",[[0.62,0.36],[0.62,0.5],[0.68,0.5],[0.77,0.36]],1],["p",[[0.4,0.36],[0.4,0.5],[0.57,0.5],[0.57,0.36]],1],["l",0.05,[[0.14,0.43],[0.26,0.43]],1],["l",0.05,[[0.2,0.37],[0.2,0.49]],1],["p",[[0.5,0.57],[0.52,0.64],[0.6,0.64],[0.62,0.57]],0],["c",0.21,0.1,0.1,0],["c",0.21,0.1,0.05,1],["c",0.8,0.1,0.1,0],["c",0.8,0.1,0.05,1]],"horn":[["l",0.06,[[0,0.7],[0,0.02]],0],["l",0.06,[[-0.14,0.02],[0.14,0.02]],0],["p",[[-0.05,0.72],[-0.05,0.82],[-0.32,0.95],[-0.32,0.59]],0],["p",[[0.05,0.72],[0.05,0.82],[0.32,0.95],[0.32,0.59]],0],["p",[[-0.07,0.69],[-0.07,0.85],[0.07,0.85],[0.07,0.69]],0]],"spk":[["p",[[-0.34,0.32],[-0.34,0.68],[-0.08,0.68],[-0.08,0.32]],0],["p",[[-0.04,0.36],[-0.04,0.64],[0.26,0.96],[0.26,0.04]],0]]};
/* ===== 音波の部品 ===== */
/* 絵（人・車・音源）。(x,y)：足もと、h：高さ、ol：ふちどりの色 */
function ico(c,k,x,y,h,o={}){const s=o.flip?-h:h,C=[o.c||CL.ink,o.bg||CL.bg];const go=(e,gr)=>ICO[k].forEach(q=>{const a=q[q.length-1];if(e&&a)return;const K=e||C[a];c.lineCap="round";c.lineJoin="round";c.beginPath();
 if(q[0]==="c"){c.arc(x+s*q[1],y-h*q[2],h*q[3]+gr,0,2*PI);c.fillStyle=K;c.fill();return}const P=q[0]==="p"?q[1]:q[2];P.forEach((p,i)=>i?c.lineTo(x+s*p[0],y-h*p[1]):c.moveTo(x+s*p[0],y-h*p[1]));
 if(q[0]==="p"){c.closePath();c.fillStyle=K;c.fill();c.strokeStyle=K;c.lineWidth=1+2*gr;c.stroke()}else{c.strokeStyle=K;c.lineWidth=q[1]*h+2*gr;c.stroke()}});
 if(o.ol)go(o.ol,o.ow||2);go(null,0);c.lineCap="butt";c.lineJoin="miter"}
/* 空気の粒：X は座標→px、fn(x) は x にいた空気の変位 */
const _ar=(()=>{let s=11;const R=()=>(s=(s*16807)%2147483647)/2147483647;return Array.from({length:2400},()=>[R(),R()])})();
function air(c,X,xr,y0,y1,fn,o={}){const n=o.n||(cv.narrow?560:1150),r=o.r||(cv.narrow?1.25:1.7),w=xr[1]-xr[0];c.fillStyle=o.c||alpha(CL.acc,.75);c.beginPath();for(let i=0;i<n;i++){const x=xr[0]+w*(i+_ar[i][0])/n,px=X(x+fn(x)),py=y0+3+(y1-y0-6)*_ar[i][1];c.moveTo(px+r,py);c.arc(px,py,r,0,2*PI)}c.fill()}
/* 密度の色：p(x) は −1〜1（密が濃い） */
function dens(c,X,xr,y0,y1,p,col){col=col||CL.acc;const a=X(xr[0]),b=X(xr[1]),g=c.createLinearGradient(a,0,b,0),N=64;for(let i=0;i<=N;i++)g.addColorStop(i/N,alpha(col,cl(.17+.17*p(xr[0]+(xr[1]-xr[0])*i/N),0,.5)));c.fillStyle=g;c.fillRect(a,y0,b-a,y1-y0)}
/* 管：l, r は "o"（開）か "c"（閉） */
function pipe(c,x0,x1,y0,y1,l,r,t=6){const K=alpha(CL.mute,.75);rect(c,x0,y0-t,x1-x0,t,K);rect(c,x0,y1,x1-x0,t,K);if(l==="c")rect(c,x0-t,y0-t,t,y1-y0+2*t,K);if(r==="c")rect(c,x1,y0-t,t,y1-y0+2*t,K)}
/* 弦：fn(x) を高さ A（px）で。env があれば包絡線も */
function strg(c,X,xr,y,A,fn,o={}){const p=s=>{const L=[];for(let i=0;i<=160;i++){const x=xr[0]+(xr[1]-xr[0])*i/160;L.push([X(x),y-A*s(x)])}return L};if(o.env){line(c,p(o.env),alpha(CL.mute,.75),1.3,[4,4]);line(c,p(x=>-o.env(x)),alpha(CL.mute,.75),1.3,[4,4])}glow(c,o.k||"_",o.c||CL.acc);line(c,p(fn),o.c||CL.acc,W_(o.k||"_",o.w||3));noglow(c)}
function pulley(c,x,y,r,L,W,l){line(c,[[x+r,y],[x+r,y+L]],CL.ink,1.8);dot(c,x,y,r,CL.bg,CL.ink,2.2);dot(c,x,y,2,CL.ink);dot(c,x+r,y+L+W,W,CL.mute);if(l)txt(c,l,x+r,y+L+W,CL.bg,{m:1,s:W,al:"center",b:1})}
/* おんさ：弦をつなぐ枝の先が (x,y)。op：枝の開き（px）。v=1 で柄が下 */
function forkC(c,x,y,L,g,op,v,col){const T=(a,b)=>v?[x+b,y-a]:[x+a,y+b],q=[];for(let i=0;i<=12;i++){const u=1-i/12;q.push(T(-L*(1-u),0-op*u*u))}q.push(T(-L-g*.7,g*.35),T(-L-g,g),T(-L-g*.7,g*1.65));for(let i=0;i<=12;i++){const u=i/12;q.push(T(-L*(1-u),2*g+op*u*u))}c.lineJoin="round";line(c,q,col||CL.ink,g>7?5:3.6);line(c,[T(-L-g,g),T(-L-g-L*.55,g)],col||CL.ink,g>7?6:4.4);c.lineJoin="miter"}
/* 動く音源の音：X＝(位置)−(今の音源の位置)、v：音源の速さ（音速＝1）。戻り値は、音が出てからの時間 */
const ret=(X,y,v)=>{const a=1-v*v,q=X*v;return(q+Math.sqrt(q*q+a*(X*X+y*y)))/a};
/* 音の面。L：[{x:今の音源の位置, v, a:強さ, te0}]、t：時刻。te0 より前には音が出ていない */
const sfield=(L,t)=>(x,y)=>{let s=0;for(const q of L){const T=ret(x-q.x,y-(q.y||0),q.v||0),e=t-T;if(e>0)s+=(q.a||1)*sn(W2*e)*Math.min(1,e*3)*Math.min(1,.25+T*1.2)/(1+.05*T)}return s};
/* 波面（1 周期ごとに出た音）。xs(te)：出たときの位置、w：風 */
function fronts(c,V,t,xs,o={}){for(let e=o.e0||0;e<t;e+=1){const R=t-e;if(R<.02||R>(o.rm||30))continue;c.strokeStyle=o.c||"rgba(255,255,255,.75)";c.lineWidth=o.lw||1.4;c.setLineDash(o.d||[]);c.beginPath();c.arc(V.X(xs(e)+(o.w||0)*R),V.Y(o.y||0),R*V.s,0,2*PI);c.stroke()}c.setLineDash([])}
/* 聞こえる音のグラフ：L=[{f:時刻→位相（回）、c, l}]。下に並べる */
function heard(c,B,t,te,L,o={}){const n=cv.narrow;if(o.ti)ttl(c,B,o.ti,o.sub);const top=o.sub?48:o.ti?32:10,l=n?66:112,h=(B.h-top-8)/L.length,x0=B.x+l,x1=B.x+B.w-(n?12:24),X=v=>x0+(x1-x0)*v/te;L.forEach((q,i)=>{const y=B.y+top+h*(i+.5),A=h*.36;txt(c,q.l,x0-10,y,q.c,{m:1,s:n?11.5:14,b:1,al:"right"});line(c,[[x0,y],[x1,y]],alpha(CL.mute,.5),1.2);const g=(v)=>{const p=q.f(v);return p>0?(q.am?q.am(v):sn(W2*p)):0};const P=(a,b)=>{const L=[];for(let j=0;j<=360;j++){const v=a+(b-a)*j/360;L.push([X(v),y-A*g(v)])}return L};line(c,P(0,te),alpha(q.c,.22),1.6);const tt=Math.min(t,te);if(tt>.01)line(c,P(0,tt),q.c,W_(q.k||"_",2.4));dot(c,X(tt),y-A*g(tt),n?4:5,q.c,CL.bg,1.4)});line(c,[[X(Math.min(t,te)),B.y+top],[X(Math.min(t,te)),B.y+B.h-6]],alpha(CL.ink,.35),1.2);return X}
const OLB="rgba(9,38,77,.9)";
/* 音の面の上の人・音源 */
const whoW=(c,k,x,y,h,o={})=>ico(c,k,x,y,h,{c:"#fff",bg:"#0b2f5c",ol:OLB,...o});
/* 共鳴の強さ：k(l) が 0 に近いほど大きい */
const reso=(z,d=.09)=>d/Math.sqrt(z*z+d*d);
/* 地の色とまぜた、すけない色 */
const mix=(col,a)=>{const h=s=>{s=s.trim();return[1,3,5].map(i=>parseInt(s.slice(i,i+2),16))},A=h(col),B=h(CL.bg.length===7?CL.bg:"#ffffff");return`rgb(${A.map((v,i)=>Math.round(B[i]+(v-B[i])*a)).join(",")})`};
/* ドップラー効果の場面。長さは音源の波長、時間は音源の周期、速さは音速を 1 とする */
function dopp(c,B,o){const n=cv.narrow,t=o.t,xr=n?o.xn||o.xr:o.xr,h=B.h/B.w*(xr[1]-xr[0])/2,yr=[-h,h],V=view(B,xr,yr),w=o.w||0,X=o.x(t);
 const L=[{x:X,v:(o.v||0)-w},...(o.img?[o.img(t)]:[])],F=sfield(L,t+60);water(c,V,xr,yr,o.wall!=null?(x,y)=>x>o.wall?NaN:F(x,y):F,o.m||1.05);
 clipV(c,V,xr,yr,()=>{if(o.wall!=null){const x=V.X(o.wall);c.fillStyle=CL.bg;c.fillRect(x,B.y,B.w,B.h);rect(c,x,B.y,n?10:16,B.h,"#8a7f6d");line(c,[[x,B.y],[x,B.y+B.h]],"#4d4638",2.5)}
  line(c,[[V.X(xr[0]),V.Y(0)],[V.X(o.wall!=null?o.wall:xr[1]),V.Y(0)]],"rgba(255,255,255,.35)",1.2);
  if(o.rings!==0){c.save();if(o.wall!=null){c.beginPath();c.rect(B.x,B.y,V.X(o.wall)-B.x,B.h);c.clip()}fronts(c,V,t,o.x,{e0:Math.floor(t)-26.75,w,c:"rgba(255,255,255,.55)",lw:1.3});c.restore()}if(o.on)o.on(V,yr)});return V}
/* 波長の目印：点 a から右（s=1）または左（s=−1）にある、となり合う波面の間 */
function wlen(c,V,o,s,near,l,k,col,y){const w=o.w||0,t=o.t;let e=Math.floor(t-near)+.25;const P=q=>o.x(q)+(w+s)*(t-q);let a=P(e),b=P(e-1);const Y=V.Y(y||0);[a,b].forEach(x=>line(c,[[V.X(x),Y-9],[V.X(x),Y+9]],col,W_(k,2.6)));line(c,[[V.X(a),Y],[V.X(b),Y]],col,W_(k,2.6));wtag(c,V.X((a+b)/2),Y+(cv.narrow?20:24),l,{al:"center",s:cv.narrow?12:14,c:"#12263d"})}
const rnd=v=>v;
/* 横に置いた管の定在波。座標は長さそのまま。a, b：管の左端・右端、p：ピストンの位置（null ならなし）、D：開口端補正、K：波数、am：0〜1、q：いまの振動 cos、clo：左も閉じる */
function hpipe(c,B,o){const n=cv.narrow,X=v=>B.x+o.pl+(B.w-o.pl-o.pr)*(v-o.a)/(o.b-o.a),y0=o.y,y1=o.y+o.h,e=o.p==null?o.b:o.p,U=o.U,am=o.am,q=o.q,xa=o.clo?o.a:o.a-(o.D||0),xb=o.p==null&&!o.rc?e+(o.D||0):e,ym=(y0+y1)/2;
 c.save();c.beginPath();c.rect(X(o.a)-(o.clo?0:12),y0,X(e)-X(o.a)+(o.clo?0:12)+(o.p==null&&!o.rc?12:0),y1-y0);c.clip();const g0=o.clo?0:o.dA,g1=o.p==null&&!o.rc?o.dA:0;air(c,X,[o.a-g0,e+g1],y0,y1,x=>o.dA*am*U(cl(x,xa,xb))*q,{n:Math.round((n?520:1000)*(e+g1-o.a+g0)/(o.b-o.a)),c:alpha(CL.acc,.5)});c.restore();
 if(o.curve!==0){const E=s=>{const L=[];for(let i=0;i<=140;i++){const x=xa+(xb-xa)*i/140;L.push([X(x),ym-s*(o.h/2-5)*am*U(x)])}return L};line(c,E(1),alpha(CL.frc,.5),1.3,[4,4]);line(c,E(-1),alpha(CL.frc,.5),1.3,[4,4]);glow(c,"s",CL.frc);line(c,E(q),CL.frc,W_("s",2.6));noglow(c)}
 pipe(c,X(o.a),X(o.b),y0,y1,o.clo?"c":"o",o.rc?"c":"o");if(o.p!=null){rect(c,X(e),y0+1,n?8:11,y1-y0-2,CL.mute);rect(c,X(e)+(n?8:11),ym-4,X(o.b)-X(e)+(n?14:34),8,CL.mute)}return X}
/* 1 本の直線上の目印 */
const tick=(c,x,y,l,col,o={})=>{line(c,[[x,y],[x,y+10]],col,o.w||2);txt(c,l,x,y+(cv.narrow?20:22),col,{m:1,s:cv.narrow?11.5:14,b:1,al:"center"})};


/* ===== 光波の部品 ===== */
/* 暗い地（光を見やすくする）の上の色。明るいテーマでも暗いテーマでも同じ */
const LC={acc:"#8db4ff",frc:"#ff8a72",grav:"#6fe0a8",fic:"#d6a8fa",fr:"#ffc95c",ink:"#eef3fb",mute:"#93a4be",line:"#33425c",sun:"#ffe08a"};
function night(c,B){const g=c.createLinearGradient(0,B.y,0,B.y+B.h);g.addColorStop(0,"#101d38");g.addColorStop(1,"#080f1e");c.fillStyle=g;c.fillRect(B.x,B.y,B.w,B.h)}
/* 暗い地の上の文字（うしろをうすく暗くする） */
function nt(c,t,x,y,col,o={}){const s=o.s||(cv.narrow?12.5:15),W=mwid(c,t,{...o,s}),x0=o.al==="center"?x-W/2:o.al==="right"?x-W:x;if(!o.nb){c.fillStyle="rgba(9,16,32,.62)";c.beginPath();c.roundRect(x0-4,y-s*.75,W+8,s*1.5,5);c.fill()}txt(c,t,x,y,col||LC.ink,{m:1,...o,s})}
const nti=(c,B,t,s)=>{nt(c,t,B.x+12,B.y+(cv.narrow?16:19),LC.ink,{b:1,s:cv.narrow?12.5:14.5,nb:1});if(s)nt(c,s,B.x+12,B.y+(cv.narrow?34:41),LC.mute,{s:cv.narrow?11:12.5,nb:1})};
/* 媒質：屈折率が大きいほど濃い */
function medi(c,P,n,o={}){c.beginPath();P.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();c.fillStyle=o.f||`rgba(${o.rgb||"120,178,240"},${(o.a0==null?.06:o.a0)+.36*Math.max(0,n-1)})`;c.fill();if(o.e!==0){c.strokeStyle=o.e||"rgba(200,224,255,.75)";c.lineWidth=o.lw||1.6;c.stroke()}}
const medR=(c,x0,y0,x1,y1,n,o)=>medi(c,[[x0,y0],[x1,y0],[x1,y1],[x0,y1]],n,o);
/* 光線。pts：折れ線（px）、v：区間ごとの速さ（1 が真空）、t：時刻（px 単位の光路）、to：先端の時刻（省くと全部） */
function beamL(c,pts,o={}){const col=o.c||LC.sun,w=o.w||(cv.narrow?2.4:3),k=o.k,seg=[];let T=0;for(let i=1;i<pts.length;i++){const d=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]),v=(o.v&&o.v[i-1])||1;seg.push([T,d/v,pts[i-1],pts[i]]);T+=d/v}
 const at=q=>{if(q<=0)return pts[0];for(const s of seg)if(q<=s[0]+s[1]){const u=s[1]?(q-s[0])/s[1]:1;return[s[2][0]+(s[3][0]-s[2][0])*u,s[2][1]+(s[3][1]-s[2][1])*u]}return pts[pts.length-1]};
 const cut=(a,b)=>{a=Math.max(0,a);b=Math.min(T,b);if(b<=a)return[];const L=[at(a)];seg.forEach(s=>{if(s[0]>a&&s[0]<b)L.push(s[2])});L.push(at(b));return L};
 const E=o.to==null?T:Math.min(T,o.to),A=o.a==null?1:o.a,F=cut(0,E),hl=k&&HL(k);if(F.length<2)return T;c.save();c.lineCap="round";c.lineJoin="round";c.globalCompositeOperation="lighter";
 if(o.d){line(c,F,alpha(col,.75*A),w*.62,[7,6]);c.restore();return T}
 line(c,F,alpha(col,(hl?.3:.13)*A),w*(hl?5.5:4));line(c,F,alpha(col,.28*A),w*2);line(c,F,alpha(col,.62*A),w*(hl?1.3:.85));
 if(o.t!=null){const sp=o.sp||(cv.narrow?46:64),l=o.l||sp*.36;for(let q=((o.t%sp)+sp)%sp-sp;q<E;q+=sp){const Q=cut(q,Math.min(E,q+l));if(Q.length>1){line(c,Q,alpha(col,.3*A),w*3);line(c,Q,alpha("#ffffff",.5*A),w*.95)}}}
 c.restore();return T}
/* 光の通り道の途中に、向きの矢じり */
function chev(c,p,q,u,col,s){s=s||(cv.narrow?7:9);const dx=q[0]-p[0],dy=q[1]-p[1],L=Math.hypot(dx,dy)||1,ux=dx/L,uy=dy/L,x=p[0]+dx*u+ux*s*.6,y=p[1]+dy*u+uy*s*.6;c.fillStyle=col||LC.sun;c.beginPath();c.moveTo(x,y);c.lineTo(x-ux*s*1.5-uy*s*.75,y-uy*s*1.5+ux*s*.75);c.lineTo(x-ux*s*1.05,y-uy*s*1.05);c.lineTo(x-ux*s*1.5+uy*s*.75,y-uy*s*1.5-ux*s*.75);c.closePath();c.fill()}
/* 角の弧と名前。a0,a1：上向きが正の角（rad） */
function angN(c,x,y,R,a0,a1,col,l,k,dr){const w=W_(k,2);glow(c,k,col);c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.arc(x,y,R,-Math.max(a0,a1),-Math.min(a0,a1));c.stroke();noglow(c);if(l){const m=(a0+a1)/2,q=R+(dr||(cv.narrow?13:17));nt(c,l,x+q*Math.cos(m),y-q*Math.sin(m),col,{al:"center",b:1,nb:1,s:cv.narrow?13:16})}}
/* 色：波長（nm）→ [r,g,b] */
function wlc(l){let r=0,g=0,b=0;if(l<440){r=(440-l)/60;b=1}else if(l<490){g=(l-440)/50;b=1}else if(l<510){g=1;b=(510-l)/20}else if(l<580){r=(l-510)/70;g=1}else if(l<645){r=1;g=(645-l)/65}else r=1;const f=l<420?.35+.65*(l-380)/40:l>680?.35+.65*(740-l)/60:1;return[r,g,b].map(v=>Math.round(255*Math.pow(Math.max(0,v*f),.8)))}
const rgbS=(a,k=1)=>`rgba(${a[0]},${a[1]},${a[2]},${k})`,hexC=a=>"#"+a.map(v=>v.toString(16).padStart(2,"0")).join("");
/* 光の波の面：山が明るい */
const _lc=document.createElement("canvas");
function lfield(c,X0,Y0,W,H,xr,yr,fn,rgb,m=1,N){N=N||(cv.narrow?210:330);const nx=N,ny=Math.max(8,Math.round(N*H/W));if(_lc.width!==nx||_lc.height!==ny){_lc.width=nx;_lc.height=ny}const k=_lc.getContext("2d"),I=k.createImageData(nx,ny),d=I.data;for(let j=0,o=0;j<ny;j++){const y=yr[1]-(j+.5)/ny*(yr[1]-yr[0]);for(let i=0;i<nx;i++,o+=4){const v=fn(xr[0]+(i+.5)/nx*(xr[1]-xr[0]),y);if(v!==v)continue;const u=Math.max(0,Math.min(1,.5+.5*v/m)),s=u*u*(3-2*u),q=Math.max(0,s-.72)*1.6;d[o]=9+(rgb[0]-9)*s*.92+(255-rgb[0])*q*.5;d[o+1]=16+(rgb[1]-16)*s*.92+(255-rgb[1])*q*.5;d[o+2]=32+(rgb[2]-32)*s*.92+(255-rgb[2])*q*.5;d[o+3]=255}}k.putImageData(I,0,0);c.imageSmoothingEnabled=true;c.imageSmoothingQuality="high";c.drawImage(_lc,X0,Y0,W,H)}
/* 干渉縞：I(u)（0〜1）を長さの向き（u：0〜1、v=1 で上→下）に並べる。rgb は配列か、u → [r,g,b] */
const _fc=document.createElement("canvas");
function fringe(c,x,y,w,h,I,rgb,vert){const N=512;_fc.width=vert?1:N;_fc.height=vert?N:1;const k=_fc.getContext("2d"),D=k.createImageData(_fc.width,_fc.height),d=D.data,f=typeof rgb==="function";for(let i=0;i<N;i++){const u=(i+.5)/N,q=f?rgb(u):null,v=f?1:Math.max(0,Math.min(1,I(u))),z=f?q:rgb,hot=f?0:Math.max(0,v-.8)*.9;for(let j=0;j<3;j++)d[4*i+j]=6+(z[j]-6)*v+(255-z[j])*hot;d[4*i+3]=255}k.putImageData(D,0,0);c.imageSmoothingEnabled=true;c.drawImage(_fc,x,y,w,h)}
/* 白色光：波長ごとの強さ I(l,u) を足して色にする */
const whiteRGB=(()=>{const L=[];for(let l=400;l<=700;l+=10)L.push([l,wlc(l)]);const S=[0,1,2].map(j=>L.reduce((s,q)=>s+q[1][j],0));return f=>{const o=[0,0,0];L.forEach(([l,q])=>{const v=f(l);for(let j=0;j<3;j++)o[j]+=q[j]*v});return o.map((v,j)=>Math.min(255,255*Math.pow(v/S[j],.8)))}})();
/* 直線にそった正弦波：P から向き u（単位）へ長さ L。ph：P での位相（回） */
function wline(c,P,u,L,lam,ph,A,col,o={}){const N=Math.max(24,Math.round(L/2.5)),p=[],s0=o.s0||0;for(let i=0;i<=N;i++){const s=s0+(L-s0)*i/N,v=A*Math.sin(W2*(ph-s/lam))*(o.env?o.env(s):1);p.push([P[0]+u[0]*s-u[1]*v,P[1]+u[1]*s+u[0]*v])}c.save();c.lineJoin="round";c.globalCompositeOperation="lighter";const w=W_(o.k,o.w||2.4);line(c,p,alpha(col,.22),w*2.8);line(c,p,col,w,o.d);c.restore()}
/* 平行な光の束：しま模様（波面）を、媒質の範囲 clip（多角形）の中に描く。P を通り向き u（単位、px）、半幅 hw、ph：P での位相 */
const _st=(()=>{const e=document.createElement("canvas");e.width=64;e.height=1;return e})();
function lstrip(c,clip,P,u,hw,lam,ph,rgb,a,s0,s1){const k=_st.getContext("2d"),I=k.createImageData(64,1);for(let i=0;i<64;i++){const v=.5+.5*Math.cos(W2*(i+.5)/64),h=Math.max(0,v-.75)*1.2;for(let j=0;j<3;j++)I.data[4*i+j]=rgb[j]+(255-rgb[j])*h;I.data[4*i+3]=255*(.10+.9*v*v)}k.putImageData(I,0,0);c.save();if(clip){c.beginPath();clip.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();c.clip()}c.globalAlpha=a==null?1:a;c.globalCompositeOperation="lighter";c.transform(u[0],u[1],-u[1],u[0],P[0],P[1]);const f=((ph%1)+1)%1;c.imageSmoothingEnabled=true;c.beginPath();c.rect(s0,-hw,s1-s0,2*hw);c.clip();for(let s=(Math.floor(s0/lam-f)-1+f)*lam;s<s1+lam;s+=lam)c.drawImage(_st,s,-hw,lam+.6,2*hw);c.restore()}
/* ---- レンズと鏡（x と y の縮尺は別） ---- */
const LV=(B,xr,yr,p=[14,14,14,14])=>{const X=v=>B.x+p[3]+(B.w-p[1]-p[3])*(v-xr[0])/(xr[1]-xr[0]),Y=v=>B.y+p[0]+(B.h-p[0]-p[2])*(yr[1]-v)/(yr[1]-yr[0]);return{X,Y,xr,yr}};
function lensC(c,x,y0,y1,kind,w){w=w||(cv.narrow?11:16);const m=(y0+y1)/2;c.beginPath();if(kind>0){c.moveTo(x,y0);c.quadraticCurveTo(x+2*w,m,x,y1);c.quadraticCurveTo(x-2*w,m,x,y0)}else{const g=w*1.05;c.moveTo(x-g,y0);c.lineTo(x+g,y0);c.quadraticCurveTo(x-g*.6,m,x+g,y1);c.lineTo(x-g,y1);c.quadraticCurveTo(x+g*.6,m,x-g,y0)}c.closePath();const G=c.createLinearGradient(x-w,0,x+w,0);G.addColorStop(0,"rgba(150,205,255,.42)");G.addColorStop(.5,"rgba(190,225,255,.16)");G.addColorStop(1,"rgba(150,205,255,.42)");c.fillStyle=G;c.fill();c.strokeStyle="rgba(205,228,255,.85)";c.lineWidth=1.5;c.stroke()}
const axisL=(c,V,x0,x1)=>{line(c,[[V.X(x0==null?V.xr[0]:x0),V.Y(0)],[V.X(x1==null?V.xr[1]:x1),V.Y(0)]],"rgba(170,190,220,.5)",1.3)};
function mkA(c,V,x,l,o={}){dot(c,V.X(x),V.Y(0),cv.narrow?3.2:4,o.c||LC.mute);if(l)nt(c,l,V.X(x)+(o.dx||0),V.Y(0)+(o.dy||(cv.narrow?15:19)),o.c||LC.mute,{al:"center",s:cv.narrow?12:14.5,nb:1})}
/* 物体・像の矢印：(x,0) から (x,h) */
function objA(c,V,x,h,col,l,o={}){const X=V.X(x),Y0=V.Y(o.y0||0),Y1=V.Y((o.y0||0)+h),w=W_(o.k,cv.narrow?4:5.5),s=Y1<Y0?-1:1,hd=Math.min(cv.narrow?11:15,Math.abs(Y1-Y0)*.55);glow(c,o.k||"_",col);c.save();c.globalAlpha=o.a==null?1:o.a;line(c,[[X,Y0],[X,Y1-s*hd*.8]],col,w,o.v?[6,4]:null);c.fillStyle=col;c.beginPath();c.moveTo(X,Y1);c.lineTo(X-hd*.62,Y1-s*hd);c.lineTo(X+hd*.62,Y1-s*hd);c.closePath();if(o.v){c.fillStyle="rgba(10,18,36,.9)";c.fill();c.strokeStyle=col;c.lineWidth=2;c.stroke()}else c.fill();c.restore();noglow(c);if(l)nt(c,l,X+(o.dx||0),Y1+s*(o.dy||(cv.narrow?12:16)),col,{al:o.al||"center",s:cv.narrow?12:14.5,b:1,nb:1})}
/* 物体の先 (−a,h) から出てレンズ（鏡）の高さ y に当たる光。mir：鏡（光は左へもどる）、f：焦点距離（符号つき）。戻り値は像の位置 */
const imgB=(a,f)=>Math.abs(1/f-1/a)<1e-9?Infinity:1/(1/f-1/a);
function lray(c,V,o){const {a,h,f,y,t}=o,s1=(y-h)/a,s2=s1-y/f,b=imgB(a,f),D=o.mir?-1:1,x1=D>0?V.xr[1]:V.xr[0],L=D*x1,xm=o.mir?(o.sag||0)*y*y/(4*f):0;
 const xe=o.xe!=null?Math.min(L,o.xe):L,A=[V.X(-a),V.Y(h)],M=[V.X(-xm),V.Y(y)];const E=[V.X(D*xe),V.Y(y+s2*xe)],vx=[Math.hypot(M[0]-A[0],M[1]-A[1])/Math.abs(M[0]-A[0]),Math.hypot(E[0]-M[0],E[1]-M[1])/Math.max(1,Math.abs(E[0]-M[0]))];
 beamL(c,[A,M,E],{c:o.c,k:o.k,w:o.w,a:o.al,v:vx,t});if(o.bk!==0&&b<0)beamL(c,[M,[V.X(D*b),V.Y(y+s2*b)]],{c:o.c,d:1,a:o.al,w:o.w});return b}
/* 鏡の曲面。f>0：凹面鏡 */
function mirC(c,V,f,H,sag=1){const P=[],n=24,w=cv.narrow?10:15;for(let i=0;i<=n;i++){const y=-H+2*H*i/n;P.push([V.X(-sag*y*y/(4*f)),V.Y(y)])}c.beginPath();P.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));P.slice().reverse().forEach(p=>c.lineTo(p[0]+w,p[1]));c.closePath();c.fillStyle="rgba(150,170,200,.32)";c.fill();line(c,P,"#e6eefb",cv.narrow?2.6:3.4)}
/* 目（向きは左が -1） */
function eyeL(c,x,y,s,dir=1,rot=0){c.save();c.translate(x,y);c.rotate(rot);c.scale(dir,1);c.strokeStyle=LC.ink;c.fillStyle=LC.ink;c.lineWidth=s*.09;c.lineCap="round";c.beginPath();c.moveTo(-s*.55,0);c.quadraticCurveTo(0,-s*.55,s*.45,-s*.02);c.moveTo(-s*.55,0);c.quadraticCurveTo(0,s*.45,s*.4,s*.12);c.stroke();c.beginPath();c.ellipse(s*.2,-s*.02,s*.13,s*.21,0,0,2*PI);c.fill();c.restore()}
/* 寸法線（暗い地） */
function dimN(c,x1,y1,x2,y2,l,col,k,o={}){col=col||LC.mute;const w=W_(k,1.7),L=Math.hypot(x2-x1,y2-y1)||1,ux=(x2-x1)/L,uy=(y2-y1)/L;glow(c,k||"_",col);line(c,[[x1,y1],[x2,y2]],col,w);[[x1,y1],[x2,y2]].forEach(p=>line(c,[[p[0]-uy*6,p[1]+ux*6],[p[0]+uy*6,p[1]-ux*6]],col,w));noglow(c);if(l){const s=o.s||(cv.narrow?12.5:15),d=o.d==null?(Math.abs(ux)>.5?s*1.05:mwid(c,l,{s,b:1})/2+9):o.d;nt(c,l,(x1+x2)/2-uy*d*(o.side||1),(y1+y2)/2+ux*d*(o.side||1),col,{al:"center",b:1,s})}}
const deg=v=>v*PI/180,rad2=v=>v*180/PI;
/* 平行な層を通る光。o：{ys:境界の y（光が当たる順）, n:層の屈折率（1 つ多い）, th:最初の角, x0:最初の境界に当たる x, dn:1 で下向き, V, t, c, names:角の名前, ks:強調のかぎ} */
function strat(c,V,o){const d=o.dn?-1:1,P=[],A=[],v=[];let x=o.x0,s=Math.sin(o.th)*o.n[0],tir=-1;const y0=o.ys[0],Lp=o.L0||3;P.push([x-Lp*Math.tan(o.th),y0-d*Lp]);let th=o.th;v.push(1/o.n[0]);
 for(let i=0;i<o.ys.length;i++){P.push([x,o.ys[i]]);const q=s/o.n[i+1];if(q>=1){tir=i;A.push([th,null]);const h=i?Math.abs(o.ys[i]-o.ys[i-1]):Lp;P.push([x+h*Math.tan(th),o.ys[i]-d*h]);v.push(1/o.n[i]);break}const t2=Math.asin(q);A.push([th,t2]);th=t2;const h=i+1<o.ys.length?Math.abs(o.ys[i+1]-o.ys[i]):(o.L1||3);v.push(1/o.n[i+1]);x+=h*Math.tan(t2);if(i+1===o.ys.length)P.push([x,o.ys[i]+d*h])}
 const Q=P.map(p=>[V.X(p[0]),V.Y(p[1])]);(o.nr===0?[]:P.slice(1,1+A.length)).forEach(p=>line(c,[[V.X(p[0]),V.Y(p[1])-(cv.narrow?48:64)],[V.X(p[0]),V.Y(p[1])+(cv.narrow?48:64)]],"rgba(210,225,250,.55)",1.2,[5,5]));
 beamL(c,Q,{c:o.c,v,t:o.t,to:o.to,k:o.k});return{P,Q,A,tir}}
/* レンズ・球面鏡の作図の場面。o：{f,a,h,t,xr,yr,H,mir,rays:[1 平行,2 中心,3 焦点,4 球面の中心],fn:焦点の名前,lo,li:物体と像の名前,cb} */
function lensSc(c,B,o){const n=cv.narrow,D=o.mir?-1:1,f=o.f,a=o.a,h=o.h,sag=o.mir?(o.sag==null?.5:o.sag):0;if(!o.nobg)night(c,B);const V=LV(B,o.xr,o.yr,[0,0,0,0]),b=imgB(a,f),hi=-h*b/a;axisL(c,V);
 if(o.pre)o.pre(V);
 const K={1:[h,LC.fr],2:[0,LC.grav],3:[h*f/(f-a),LC.fic],4:[h*2*f/(2*f-a),LC.acc]};
 (o.rays||[1,2,3]).forEach(q=>{const [y,col]=K[q];if(!isFinite(y)||Math.abs(y)>o.H*.97)return;if((q===3&&Math.abs(a-f)<Math.abs(f)*.02)||(q===4&&Math.abs(a-2*f)<Math.abs(f)*.02))return;lray(c,V,{a,h,f,y,t:o.t,c:col,mir:o.mir,sag,k:"r"+q});if(o.aux!==0&&q===3&&f>0&&a<f)beamL(c,[[V.X(-f),V.Y(0)],[V.X(-a),V.Y(h)]],{c:col,d:1,a:.6});if(o.aux!==0&&q===3&&f<0){const e=o.mir?-1:1;beamL(c,[[V.X(0),V.Y(y)],[V.X(-f),V.Y(0)]],{c:col,d:1,a:.6})}if(q===4&&o.mir&&(f<0||a<2*f)&&f<0)beamL(c,[[V.X(0),V.Y(y)],[V.X(-2*f),V.Y(0)]],{c:col,d:1,a:.6})});
 if(o.mir)mirC(c,V,f,o.H,sag);else lensC(c,V.X(0),V.Y(o.H),V.Y(-o.H),f>0?1:-1,o.lw);
 (o.fn||[[Math.abs(f),"‹F›"],[-Math.abs(f),"‹F›′"]]).forEach(q=>mkA(c,V,q[0],q[1],q[2]||{}));
 objA(c,V,-a,h,LC.ink,o.lo==null?"物体":o.lo,{k:"o",...(o.oo||{})});
 const xi=D*b,vis=isFinite(b)&&xi>o.xr[0]&&xi<o.xr[1];if(vis&&o.im!==0)objA(c,V,xi,hi,LC.frc,o.li==null?"像":o.li,{k:"i",v:b<0,...(o.oi||{})});
 if(!vis&&o.im!==0)nt(c,isFinite(b)&&Math.abs(b)<1e4?"像は図の外":"光が平行になり、像はできない",B.x+B.w-12,B.y+(n?16:20),LC.frc,{al:"right",b:1});
 return{V,b,hi}}
const kindT=b=>!isFinite(b)||Math.abs(b)>1e4?"できない":b>0?"実像・倒立":"虚像・正立";
const mixH=(a,b,u)=>{const h=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16)),A=h(a),B=h(b);return hexC(A.map((v,i)=>Math.round(v+(B[i]-v)*cl(u))))};
/* 太い矢印 */
function fatA(c,x,y,dx,dy,w,col,k){const L=Math.hypot(dx,dy);if(L<2)return;const u=dx/L,v=dy/L,h=Math.min(L*.5,w*2),W=W_(k||"_",w)/2;glow(c,k||"_",col);c.fillStyle=col;c.beginPath();[[0,W],[L-h,W],[L-h,W*2.1],[L,0],[L-h,-W*2.1],[L-h,-W],[0,-W]].forEach(([a,b],i)=>{const p=[x+a*u-b*v,y+a*v+b*u];i?c.lineTo(...p):c.moveTo(...p)});c.closePath();c.fill();noglow(c)}
