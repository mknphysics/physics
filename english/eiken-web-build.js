// 語源の蜘蛛の巣（eiken-web.html）のデータを作る：english で node eiken-web-build.js → eiken-web.json と eiken-web-words.js
global.window={};require(process.cwd()+"/eiken-1-data.js");require(process.cwd()+"/eiken-pre1-data.js");require(process.cwd()+"/eiken-2-data.js");require(process.cwd()+"/eiken-p2-data.js");
const fs=require("fs");const E={};for(const f of fs.readdirSync("etym"))Object.assign(E,JSON.parse(fs.readFileSync("etym/"+f)));
const OK=/^(動詞|形容詞|名詞|接頭辞|前置詞|副詞|語根|接尾辞|代名詞|数)$/;
const LG=l=>/印欧/.test(l)?"P":/ギリシャ/.test(l)?"G":/ラテン/.test(l)?"L":/古英語/.test(l)?"E":/フランス/.test(l)?"F":/ゲルマン|ノルド/.test(l)?"N":null;
const norm=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase().trim();
const M={};// id -> [form, kind, mean, lang]
function morphs(e){const out=[];if(!e||!e.flow)return out;
 const st=[e.flow[0]];if(e.flow[0].n.length===1&&/印欧/.test(e.flow[0].n[0][0])&&e.flow[1])st.push(e.flow[1]);
 for(const s of st)for(const n of s.n){const [lang,kind]=n[0].split("・");const g=LG(lang);if(!g||!OK.test(kind||""))continue;
  const pre=kind==="接頭辞"||kind==="接尾辞";const neg=pre&&/否定|ない|不/.test(n[2]);const id=g+":"+norm(n[1])+(neg?"~neg":"");
  if(!M[id])M[id]=[n[1],pre?"p":"r",n[2],lang];out.push(id);}
 return [...new Set(out)];}
const mean=r=>String(r[2]).split(/[；、,]/)[0];
const W={};
const add=(w,g,r)=>{const e=E[w];const ms=morphs(e);if(!ms.length)return;W[w]={g,m:mean(r),r:ms,p:e.parts||null,s:e.sum||null,f:e.flow.map(s=>s.n.map(n=>n[1]+"「"+n[2]+"」").join("＋")+(s.a?"〔"+s.a+"〕":""))}};
const d1=window.EIKEN_1,dp=window.EIKEN_PRE1;
d1.words.forEach((w,i)=>add(w,1,d1.data[i]));
const used=new Set(Object.values(W).flatMap(x=>x.r));
dp.words.forEach((w,i)=>{if(W[w])return;const ms=morphs(E[w]);if(ms.some(m=>used.has(m)))add(w,2,dp.data[i]);});
// 2級・準2級（と流れのない準1級）は、1行の語源から語根を拾ってつなぐ。g: 1=1級 2=準1級 3=2級 4=準2級
const rootIdx={};for(const id in M)if(M[id][1]==="r"){const f=id.split(":")[1];(rootIdx[f]=rootIdx[f]||[]).push(id);}
function fromText(t){const out=[];const re=/([A-Za-zāēīōūȳĀĒĪŌŪ*₁₂₃ʰʷ]+[a-zāēīōūȳ]*)（/g;let m;
 while((m=re.exec(t||""))){const f=norm(m[1]);if(f.length<3)continue;for(const id of rootIdx[f]||[])if(used.has(id))out.push(id);}return [...new Set(out)];}
const addText=(w,g,r)=>{if(W[w])return;const ms=fromText(r[6]);if(!ms.length)return;W[w]={g,m:mean(r),r:ms,p:null,s:null,f:[r[6]]};};
dp.words.forEach((w,i)=>addText(w,2,dp.data[i]));
const d2p=window.EIKEN_P2,d2=window.EIKEN_2;
d2p.words.forEach((w,i)=>addText(w,4,d2p.data[i]));
d2.words.forEach((w,i)=>addText(w,3,d2.data[i]));
// br の仲間（基本語など）
const B={};for(const w in W){const e=E[w];if(!e||!e.flow)continue;for(const s of e.flow)if(s.br){const lab=norm(s.br[0].replace(/\s*の.*$/,""));
 const id=Object.keys(M).find(k=>k.endsWith(":"+lab)||k.endsWith(":"+lab+"-"));if(!id)continue;
 for(const [bw,bm] of s.br.slice(1)){if(W[bw]||!/^[a-z][a-z -]*$/i.test(bw))continue;(B[id]=B[id]||{})[bw]=bm;}}}
// 1語しか持たない部品は残すが、件数を数える
const cnt={};for(const w in W)for(const m of W[w].r)cnt[m]=(cnt[m]||0)+1;
const out={M,W,B};
fs.writeFileSync("eiken-web.json",JSON.stringify(out));
fs.writeFileSync("eiken-web-words.js","// 語源の蜘蛛の巣にある語（eiken-web-build.js が作る）。単語カードのリンクに使う\nwindow.EikenWeb={w:new Set("+JSON.stringify(Object.keys(W).join(" "))+".split(\" \")),link:function(w){return this.w.has(w)?'<a class=\"ew-link\" href=\"eiken-web.html#'+encodeURIComponent(w)+'\">語源の蜘蛛の巣で見る →</a>':'';}};\n");
const gc=[0,0,0,0,0];for(const w in W)gc[W[w].g]++;console.log("grades",gc);console.log(Object.keys(W).length,Object.values(W).filter(x=>x.g===1).length,Object.keys(M).length,Object.keys(B).length,(fs.statSync("eiken-web.json").size/1024|0)+"KB");
const top=Object.entries(cnt).sort((a,b)=>b[1]-a[1]).slice(0,25).map(([k,v])=>M[k][0]+":"+v);console.log(top.join(" "));
