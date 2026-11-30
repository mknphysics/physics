/* 通し再生モード（共通）
   アニメーションが「動きが変わる瞬間」で少し止まる場面がある。
   「通し再生」ボタンを押すと、その一時停止をとばして続けて再生する。
   設定は端末ごとに保存され、ほかのページにも引きつがれる。

   ページ側の使い方（<head> で config.js / gate.js のあとに読みこむ）:
     <script src="playmode.js"></script>
   ・途中で止める秒数 d を PMODE.h(d) に置きかえる（通し再生中は 0 になる）
       例: S.hold=PMODE.h(0.8)   /   if(S.hold<PMODE.h(1.2))return
   ・止める場面そのものを使うかどうかは PMODE.on()（止める）/ PMODE.c()（通し）で分ける
   ・ループの最後（はじめにもどる前）の待ち時間はそのままでよい
   ボタンは「一時停止」「はじめから」のとなり（右）に自動で入る。 */
(function(){
  var KEY="physics-hp-playmode",cont=false;
  try{cont=localStorage.getItem(KEY)==="cont"}catch(e){}
  var subs=[];
  var PMODE=window.PMODE={
    on:function(){return!cont},          /* 場面で止める（ふつう） */
    c:function(){return cont},           /* 通し再生 */
    h:function(d){return cont?0:d},      /* 止める秒数 */
    set:function(v){cont=!!v;try{localStorage.setItem(KEY,cont?"cont":"pause")}catch(e){}sync();subs.forEach(function(f){try{f(cont)}catch(e){}})},
    onChange:function(f){subs.push(f)}
  };
  var TIP_OFF="いまは「動きが変わる瞬間」で少し止まります。押すと止まらずに通して再生します。",
      TIP_ON="通し再生中です。もう一度押すと、動きが変わる瞬間で少し止まる再生にもどります。";
  function sync(){var b=document.getElementById("pmode");if(!b)return;
    b.setAttribute("aria-pressed",cont?"true":"false");b.title=cont?TIP_ON:TIP_OFF;
    b.textContent=cont?"通し再生：オン":"通し再生：オフ"}
  function mount(){if(document.getElementById("pmode"))return;var play=document.getElementById("play");if(!play)return;
    var b=document.createElement("button");b.id="pmode";b.type="button";
    b.addEventListener("click",function(){PMODE.set(!cont)});
    var rst=document.getElementById("rst"),after=rst&&rst.parentNode===play.parentNode?rst:play;
    after.parentNode.insertBefore(b,after.nextSibling);sync()}
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",mount);else mount();
})();
