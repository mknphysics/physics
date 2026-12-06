// 「覚えておくべき単語」の級・品詞（window.KT_W）を各ページに書きこむ：node english/kyotest/make_words.js（単語データを足したら、また動かす）
const fs=require('fs'); const window={}; const base='/home/user/physics/english/';
const G=[['p2','p2','EIKEN_P2','準2級'],['g2','2','EIKEN_2','2級'],['pre1','pre1','EIKEN_PRE1','準1級'],['g1','1','EIKEN_1','1級'],['yshk','yshk','EIKEN_YSHK','YSHK']];
const idx={}; // word -> [gid, grade, pos, head]
for (const [gid,f,v,ja] of G){ eval(fs.readFileSync(base+`eiken-${f}-data.js`,'utf8')); const D=window[v];
  for (const r of D.data){ const w=r[0].toLowerCase(); if(!idx[w]) idx[w]=[gid,ja,r[1],r[0]]; } }
// 変化形（xref の f：形 → 見出しの番号）
const forms={};
for (const [gid,f] of G){ const p=base+`eiken-${f}-xref.js`; if(!fs.existsSync(p)) continue; const before=window.EIKEN_XREF; eval(fs.readFileSync(p,'utf8')); const X=window.EIKEN_XREF; if(!X||X===before) continue;
  for (const k in X.f){ const h=X.w[X.f[k]]; if(h && !forms[k]) forms[k]=h[0].toLowerCase(); } }
for (const n of [1,2,3,4,5,6]){
  const fn=base+`kyotest/2021-${n}.html`; let h=fs.readFileSync(fn,'utf8');
  const js=h.split('<script>\n')[1].split('</script>')[0]; const w2={}; (new Function('window',js))(w2);
  const out={}; let miss=[];
  for (const p of w2.KT.parts) for (const q of p.qs) for (const [w] of (q.words||[])){ const k=w.toLowerCase(); const hit=idx[k]||(forms[k]&&idx[forms[k]]); if(hit) out[w]=hit; else miss.push(w); }
  h=h.replace(/<script>\nwindow\.KT_W = .*?<\/script>\n/s,'');
  h=h.replace('<script>\nwindow.KT_EN','<script>\nwindow.KT_W = '+JSON.stringify(out)+';\n</script>\n<script>\nwindow.KT_EN');
  fs.writeFileSync(fn,h); console.log(n, Object.keys(out).length, 'miss:', miss.join(', '));
}
