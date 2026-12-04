// Grade YSHK：例文・英語での説明などの中に、2級・準1級・1級の単語リストにある単語があれば、押せるようにする（ためし。YSHK だけ）
//   しるしは準1級・1級の語だけ（2級は多すぎるので出さない）。色は変えず、うすい点線の下線だけ。押すと全部の級の単語リスト（eiken-all-list.html#級/単語）のその単語に飛ぶ（ゲームの画面からは別のタブで開く）
//   どの語がどの級のどの単語か（変化形 -s・-ed・-ing などもふくむ）は eiken-yshk-xref.js（eiken-yshk-src/build.py が作る）
(function () {
"use strict";
var X = window.EIKEN_YSHK_XREF;
if (!X) return;
var SEL = "p.ex, p.en, p.sen, p.edef";
var inQuiz = /quiz\.html/.test(location.pathname);
var css = document.createElement("style");
css.textContent = ".xw{cursor:pointer;text-decoration:underline dotted;text-decoration-color:rgba(128,128,128,.55);text-underline-offset:3px;text-decoration-thickness:1.5px}" +
  ".xw:hover{text-decoration-color:currentColor}";
document.head.appendChild(css);
var RE = /[A-Za-z][A-Za-z'’-]*/g;
function mark(el) {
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
      var sp = document.createElement("span"); sp.className = "xw"; sp.dataset.x = k; sp.textContent = m[0]; out.push(sp);
      last = m.index + m[0].length;
    }
    if (!hit) return;
    out.push(document.createTextNode(s.slice(last)));
    var fr = document.createDocumentFragment(); out.forEach(function (x) { fr.appendChild(x); });
    t.parentNode.replaceChild(fr, t);
  });
}
// 類義語の見出し（<li><b lang="en">単語</b>…）は、その語ごと押せるようにする
function markB(b) { if (b.dataset.xw) return; b.dataset.xw = "1"; var k = b.textContent.trim().toLowerCase(); if (X.f[k] !== undefined) { b.classList.add("xw"); b.dataset.x = k; } }
function scan(root) { if (root.querySelectorAll) [].forEach.call(root.querySelectorAll('li > b[lang="en"]'), markB);
  (root.querySelectorAll ? [].slice.call(root.querySelectorAll(SEL)) : []).concat(root.matches && root.matches(SEL) ? [root] : []).forEach(mark); }
document.addEventListener("click", function (ev) {
  var sp = ev.target.closest && ev.target.closest(".xw");
  if (!sp) return;
  ev.preventDefault(); ev.stopPropagation();
  var h = X.w[X.f[sp.dataset.x]], url = "eiken-all-list.html#" + h[1] + "/" + encodeURIComponent(h[0]);   // h = [単語, 級, 意味]
  if (inQuiz) window.open(url, "_blank"); else location.href = url;
}, true);
new MutationObserver(function (ms) { ms.forEach(function (m) { [].forEach.call(m.addedNodes, function (x) { if (x.nodeType === 1) scan(x); }); }); }).observe(document.body, { childList: true, subtree: true });
scan(document.body);
})();
