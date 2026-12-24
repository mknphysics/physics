// =============================================
//  「その他 → 大学の物理」の問題ページ（Ex 1, Ex 2, …）で共通に使うしくみ
//  ・数式（KaTeX）を表示する
//  ・「解答」ボタンを押すと、解答解説（id="kaisetsu"）を開く／閉じる
//  ・アドレスの最後に #kaisetsu をつけて開くと、はじめから解答が開いた状態になる
//  解答が開いたときは、ページに "ex:open" という合図を送ります（シミュレーションの大きさ合わせ用）
// =============================================
(function () {
  var MACROS = {
    "\\cacc": "\\htmlClass{t-acc}{#1}", "\\cfrc": "\\htmlClass{t-frc}{#1}", "\\cgrav": "\\htmlClass{t-grav}{#1}",
    "\\cfic": "\\htmlClass{t-fic}{#1}", "\\cfr": "\\htmlClass{t-fr}{#1}"
  };
  function renderMath() {
    if (!window.renderMathInElement) return;
    renderMathInElement(document.body, {
      delimiters: [{ left: "$$", right: "$$", display: true }, { left: "\\(", right: "\\)", display: false }],
      throwOnError: false, trust: true, strict: "ignore", macros: MACROS
    });
  }

  function setup() {
    renderMath();
    var btn = document.getElementById("ans-btn"), sec = document.getElementById("kaisetsu");
    if (!btn || !sec) return;
    var openText = btn.textContent, closeText = btn.getAttribute("data-close") || "解答をとじる";
    function setOpen(open, scroll) {
      sec.hidden = !open;
      btn.setAttribute("aria-expanded", String(open));
      btn.textContent = open ? closeText : openText;
      if (open) {
        document.dispatchEvent(new CustomEvent("ex:open"));
        if (scroll) sec.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    }
    btn.addEventListener("click", function () { setOpen(sec.hidden, true); });
    // 解答のいちばん下の「解答をとじる」ボタン：とじて、問題のところへ戻る
    Array.prototype.forEach.call(document.querySelectorAll("[data-ans-close]"), function (b) {
      b.addEventListener("click", function () {
        setOpen(false);
        var top = document.getElementById("mondai") || document.body;
        top.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    });
    function fromHash() { if (location.hash === "#kaisetsu") setOpen(true, true); }
    window.addEventListener("hashchange", fromHash);
    fromHash();
    // 英語・日本語の切りかえ：解答が開いていれば開いたまま、だいたい同じ位置に移る
    var KEY = "ex-lang-pos";
    Array.prototype.forEach.call(document.querySelectorAll("[data-lang-go]"), function (a) {
      a.addEventListener("click", function () {
        // サイトの「大学の物理」の一覧も同じ言語で出すために覚えておく（app.js の UNIV_LANG_KEY と同じ名前）
        try { localStorage.setItem("physics-hp-univ-lang2", /-ja\.html$/.test(a.getAttribute("href")) ? "ja" : "en"); } catch (e) {}
        try { sessionStorage.setItem(KEY, JSON.stringify({ open: !sec.hidden, y: scrollY / Math.max(1, document.documentElement.scrollHeight) })); } catch (e) {}
      });
    });
    // 切りかえのリンク（.langsw）は見せない（2026-12-24 光さん「英語だけでいい、日本語は隠し要素に」）。
    // 見出し（h1）を続けて5回タップ（間が0.7秒以内）すると、もう一方の言語のページへ移る
    var other = document.querySelector("[data-lang-go]"), h1 = document.querySelector("h1");
    if (other && h1) {
      h1.style.touchAction = "manipulation";
      var n = 0, last = 0;
      h1.addEventListener("click", function () {
        var now = Date.now();
        n = now - last < 700 ? n + 1 : 1;
        last = now;
        if (n >= 5) { n = 0; other.click(); }
      });
    }
    try {
      var pos = JSON.parse(sessionStorage.getItem(KEY) || "null");
      sessionStorage.removeItem(KEY);
      if (pos) {
        if (pos.open) setOpen(true);
        var go = function () { setTimeout(function () { scrollTo(0, pos.y * document.documentElement.scrollHeight); }, 30); };
        if (document.readyState === "complete") go(); else window.addEventListener("load", go);
      }
    } catch (e) {}
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", setup); else setup();
})();
