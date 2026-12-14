// 英単語ゲームのホーム：うんちのマスから、茶色いくねくね線（におい）が立ちのぼり、ハエが飛ぶ
//  ・花畑のカード（.set）の .plot の中のうんち（.g4）を見て、においの印（.stk）を足すだけ。文字は出さない
//  ・うんちが多くても、においを出すのは数か所（10個以上なら4か所、それより少なければ最大3か所）。スマホが重くならないように
//  ・画面が描きかわったら自動で付けなおす（MutationObserver）。どの級・どのテーマでも、このファイルを読みこむだけでよい
(function () {
  "use strict";
  var BR = "#c98f55";
  function svg(b, vb) { return 'url("data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="' + vb + '">' + b + "</svg>") + '")'; }
  var WAVE = svg('<path d="M5 29C1 25 9 21 5 16S1 7 5 2" stroke="' + BR + '" stroke-width="2.6" fill="none" stroke-linecap="round"/>', "0 0 10 31");
  var FLY = svg('<ellipse cx="6" cy="4" rx="3.2" ry="2.2" fill="#cfe3ff" opacity=".75"/><ellipse cx="11" cy="4" rx="3.2" ry="2.2" fill="#cfe3ff" opacity=".75"/><ellipse cx="8.5" cy="8.5" rx="3.6" ry="3" fill="#1b1410"/><circle cx="11.2" cy="7.6" r="1" fill="#e24"/>', "0 0 17 12");
  var css =
    ".plot{position:relative}" +
    ".stk{position:absolute;pointer-events:none;width:0;height:0;z-index:2}" +
    ".stk .w{position:absolute;left:-6px;bottom:0;width:11px;height:32px;filter:drop-shadow(0 0 2px rgba(201,143,85,.45));background:" + WAVE + " no-repeat center/contain;opacity:0;transform-origin:50% 100%;animation:stkW 2.4s ease-out infinite}" +
    "@keyframes stkW{0%{opacity:0;transform:translate(0,4px) scale(.5,.4)}25%{opacity:.95}60%{transform:translate(2px,-14px) scale(1,1) skewX(8deg)}100%{opacity:0;transform:translate(-2px,-36px) scale(1.15,1.1) skewX(-10deg)}}" +
    ".stk .f{position:absolute;left:-8px;top:-24px;width:15px;height:11px;background:" + FLY + " no-repeat center/contain;animation:stkF 3.2s linear infinite}" +
    "@keyframes stkF{0%{transform:translate(0,0) rotate(0)}12%{transform:translate(14px,-6px) rotate(12deg)}25%{transform:translate(22px,4px) rotate(-8deg)}37%{transform:translate(10px,10px) rotate(-20deg)}50%{transform:translate(-4px,2px) rotate(6deg)}62%{transform:translate(-16px,-8px) rotate(-14deg)}75%{transform:translate(-22px,4px) rotate(10deg)}87%{transform:translate(-8px,-10px) rotate(-6deg)}100%{transform:translate(0,0) rotate(0)}}" +
    ".stk .f.s{animation-duration:2.6s;animation-direction:reverse}" +
    "@media (prefers-reduced-motion:reduce){.stk *{animation:none!important;opacity:.7!important}}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  function pick(list, n) { if (list.length <= n) return list; var out = []; for (var i = 0; i < n; i++) out.push(list[Math.floor((i + .5) * list.length / n)]); return out; }
  // マスの位置は .plot の決まり（5列・10px・すきま1px・内側3px）から計算する（閉じた Level の中でも正しい位置になる）
  function apply() {
    [].forEach.call(document.querySelectorAll(".set .plot"), function (plot) {
      var icons = [].slice.call(plot.children).filter(function (x) { return x.classList.contains("g"); });
      var poo = [], i;
      for (i = 0; i < icons.length; i++) if (icons[i].classList.contains("g4")) poo.push(i);
      var sig = poo.join(",");
      if (plot.getAttribute("data-stk") === sig) return;   // 変わっていなければそのまま（アニメが止まらないように）
      plot.setAttribute("data-stk", sig);
      [].forEach.call(plot.querySelectorAll(".stk"), function (x) { x.parentNode.removeChild(x); });
      if (!poo.length) return;
      pick(poo, poo.length >= 10 ? 4 : 3).forEach(function (idx, k) {
        var s = document.createElement("i"); s.className = "stk"; s.setAttribute("aria-hidden", "true");
        s.style.left = (3 + (idx % 5) * 11 + 5) + "px"; s.style.top = (3 + Math.floor(idx / 5) * 11 + 2) + "px";
        var d0 = (k * 0.55) % 2.4;
        var h = '<i class="w" style="left:-11px;animation-delay:-' + d0.toFixed(2) + 's"></i><i class="w" style="left:-1px;animation-delay:-' + (d0 + .8).toFixed(2) + 's"></i>';
        if (poo.length === 1 || k % 2) h += '<i class="w" style="left:9px;animation-delay:-' + (d0 + 1.6).toFixed(2) + 's"></i>';
        if (k === 0) h += '<i class="f"></i>' + (poo.length >= 10 ? '<i class="f s" style="top:-10px"></i>' : "");
        s.innerHTML = h;
        plot.appendChild(s);
      });
    });
  }
  var queued = false;
  function later() { if (queued) return; queued = true; (window.requestAnimationFrame || setTimeout)(function () { queued = false; apply(); }); }
  function start() {
    apply();
    if (window.MutationObserver) new MutationObserver(function (ms) {
      for (var i = 0; i < ms.length; i++) { var t = ms[i].target; if (!(t.classList && (t.classList.contains("stk") || t.classList.contains("plot")))) { later(); return; } }
    }).observe(document.body, { childList: true, subtree: true });
  }
  if (document.body) start(); else document.addEventListener("DOMContentLoaded", start);
  window.EikenStink = { apply: apply };
})();
