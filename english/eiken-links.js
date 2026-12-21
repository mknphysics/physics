// 英検 単語リスト・ゲーム（2級・準1級・1級・Grade YSHK）：例文・英語での説明・類義語などの中に、2級・準1級・1級の単語リストにある単語があれば、押せるようにする
//   しるしは2級・準1級・1級の語。色は変えず、うすい点線の下線だけ。押すと意味が吹き出しでぽよっと出て、となりの「リストに飛ぶ」で全部の級の単語リスト（eiken-all-list.html#級/単語）のその単語に飛ぶ（ゲームの画面からは別のタブで開く）
//   どの語がどの級のどの単語か（変化形 -s・-ed・-ing などもふくむ）は eiken-<級>-xref.js（make_xref.py・YSHK は eiken-yshk-src/build.py が作る）
(function () {
"use strict";
var X = null;   // その時点の window.EIKEN_XREF を使う（全部の級の単語リストはタブで級が変わる）
var SEL = "p.ex, p.en, p.sen, p.edef";
var inQuiz = /quiz\.html/.test(location.pathname);
var css = document.createElement("style");
css.textContent = ".xw{cursor:pointer;text-decoration:underline dotted;text-decoration-color:rgba(128,128,128,.55);text-underline-offset:3px;text-decoration-thickness:1.5px}" +
  ".xw:hover{text-decoration-color:currentColor}" +
  ".xpop{position:absolute;z-index:60;display:flex;align-items:center;gap:10px;max-width:calc(100vw - 16px);padding:8px 8px 8px 12px;border-radius:14px;background:#1b2140;color:#eef1fa;font:14px/1.45 Inter,\"Noto Sans JP\",sans-serif;box-shadow:0 8px 22px rgba(0,0,0,.3);transform-origin:var(--ox,20px) 0;animation:xpoyo .42s cubic-bezier(.3,1.6,.5,1)}" +
  ".xpop::before{content:\"\";position:absolute;top:-6px;left:var(--ox,20px);width:12px;height:12px;margin-left:-6px;background:#1b2140;transform:rotate(45deg);border-radius:2px}" +
  ".xpop .m{position:relative}.xpop .m b{margin-right:6px;font-size:13px;color:#aab4dd;font-weight:600}" +
  ".xpop a{position:relative;flex:none;padding:6px 10px;border-radius:10px;background:#4f6bff;color:#fff;font-weight:700;font-size:13px;text-decoration:none;white-space:nowrap}" +
  "@keyframes xpoyo{0%{opacity:0;transform:scale(.4)}60%{opacity:1;transform:scale(1.08)}80%{transform:scale(.97)}100%{transform:scale(1)}}" +
  "@media (prefers-reduced-motion:reduce){.xpop{animation:none}}";
document.head.appendChild(css);
var RE = /[A-Za-z][A-Za-z'’-]*/g;
function mark(el) {
  X = window.EIKEN_XREF; if (!X) return;
  if (el.closest("details:not([open])")) return;   // 閉じている単語のカードは、開いたときにしるしをつける（全部に一度につけると重いので）
  if (el.dataset.xw) return;
  el.dataset.xw = "1";
  var walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null), nodes = [], n;
  while ((n = walker.nextNode())) { if (!n.parentNode.closest("b, a, i, .xw")) nodes.push(n); }
  nodes.forEach(function (t) {
    var s = t.nodeValue, out = [], last = 0, m, hit = false;
    RE.lastIndex = 0;
    while ((m = RE.exec(s))) {
      var k = m[0].toLowerCase().replace(/’/g, "'").replace(/'s$/, "");
      if (X.f[k] === undefined) continue;
      hit = true;
      out.push(document.createTextNode(s.slice(last, m.index)));
      var sp = document.createElement("x-w"); sp.className = "xw"; sp.dataset.x = k; sp.textContent = m[0]; out.push(sp);
      last = m.index + m[0].length;
    }
    if (!hit) return;
    out.push(document.createTextNode(s.slice(last)));
    // 1つにまとめて入れる。タグは span ではなく x-w（ページの「.syn span{display:block}」などがかからず、文の中で改行されないように）
    var fr = document.createElement("x-w"); fr.className = "xwr"; out.forEach(function (x) { fr.appendChild(x); });
    t.parentNode.replaceChild(fr, t);
  });
}
// 類義語の見出し（<li><b lang="en">単語</b>…）は、その語ごと押せるようにする
function markB(b) { X = window.EIKEN_XREF; if (!X || b.dataset.xw || b.closest("details:not([open])") || b.closest(".rlist li[data-w]")) return;   // テスト結果の単語は、押すとくわしい情報が出るので吹き出しにしない
  b.dataset.xw = "1"; var k = b.textContent.trim().toLowerCase(); if (X.f[k] !== undefined) { b.classList.add("xw"); b.dataset.x = k; } }
function scan(root) { if (root.querySelectorAll) [].forEach.call(root.querySelectorAll('li > b[lang="en"]'), markB);
  (root.querySelectorAll ? [].slice.call(root.querySelectorAll(SEL)) : []).concat(root.matches && root.matches(SEL) ? [root] : []).forEach(mark); }
var pop = null;
function close() { if (pop) { pop.remove(); pop = null; } }
var GR = { p2: ["準2級", "Pre-2"], g2: ["2級", "Grade 2"], pre1: ["準1級", "Pre-1"], g1: ["1級", "Grade 1"] };
document.addEventListener("click", function (ev) {
  var sp = ev.target.closest && ev.target.closest(".xw");
  if (!sp) { if (pop && !pop.contains(ev.target)) close(); return; }
  ev.preventDefault(); ev.stopPropagation();
  var same = pop && pop.dataset.x === sp.dataset.x; close(); if (same) return;   // 同じ語をもう一度押したら閉じる
  X = window.EIKEN_XREF; if (!X) return;
  var h = X.w[X.f[sp.dataset.x]], E = false;   // h = [単語, 級, 意味]
  try { E = localStorage.getItem("physics-hp-lang") === "en"; } catch (e) {}
  pop = document.createElement("div"); pop.className = "xpop"; pop.dataset.x = sp.dataset.x;
  pop.innerHTML = '<span class="m"><b></b><span></span></span><a></a>';
  pop.querySelector(".m b").textContent = GR[h[1]][E ? 1 : 0];
  pop.querySelector(".m span").textContent = h[2];
  var a = pop.querySelector("a"); a.href = "eiken-all-list.html#" + h[1] + "/" + encodeURIComponent(h[0]); a.textContent = E ? "Open list" : "リストに飛ぶ";
  if (inQuiz) a.target = "_blank";
  a.addEventListener("click", function (e) { var gid = h[1], w = h[0]; if (window.EikenJump) { e.preventDefault(); close(); window.EikenJump(gid, w); } else setTimeout(close, 0); });   // 単語リストのページの中では、そのまま飛ぶ
  document.body.appendChild(pop);
  var r = sp.getBoundingClientRect(), w = pop.offsetWidth, vw = document.documentElement.clientWidth;
  var left = Math.max(8, Math.min(r.left + r.width / 2 - 24, vw - w - 8));
  pop.style.left = (window.scrollX + left) + "px";
  pop.style.top = (window.scrollY + r.bottom + 9) + "px";
  pop.style.setProperty("--ox", Math.max(14, Math.min(w - 14, r.left + r.width / 2 - left)) + "px");
}, true);
document.addEventListener("toggle", function (ev) { if (ev.target.open) scan(ev.target); }, true);
new MutationObserver(function (ms) { ms.forEach(function (m) { [].forEach.call(m.addedNodes, function (x) { if (x.nodeType === 1) scan(x); }); }); }).observe(document.body, { childList: true, subtree: true });
scan(document.body);
})();
