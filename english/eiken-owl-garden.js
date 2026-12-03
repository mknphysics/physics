// 英検2級 単語の森（フクロウの巣）：ゲームと単語リストで使う共通の部品。準1級・1級の eiken-pre1-garden.js（花畑）と同じ使い方
//  ・1語 = 1マス。答えるたびに 卵 → ひび → ひな → フクロウ と育ちます（まちがえると ひび にもどる）
//  ・段階の決め方・記録の合わせ方（migrate）は eiken-pre1-garden.js とまったく同じ。ちがうのは絵と名前だけ
//  ・アイコンは CSS の背景（SVG）なので、<i class="g g3 c1"></i> のように書くだけで表示できます
(function () {
  "use strict";
  var OWL = ["#3b4a8f", "#8a5a2b", "#7d8496", "#e9edf5", "#c47a2c"];   // フクロウの色（単語ごとに決まる）。紺・茶・灰・白・こがね
  var PETAL = ["#ff6fa3", "#ffad33", "#9b7bff", "#4fa3ff", "#ff6262"];   // 全問正解のときに舞う紙ふぶきの色
  function svg(body) { return 'url("data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">' + body + "</svg>") + '")'; }
  var NEST = '<path d="M2.6 14.2q7.4 6.2 14.8 0l-.6 2.6q-6.8 4-13.6 0z" fill="#8a5a2b"/><path d="M3 15.4q7 3.6 14 0M3.6 16.6q6.4 2.6 12.8 0" stroke="#c08a52" stroke-width=".55" fill="none"/>';
  var EGG = '<ellipse cx="10" cy="10.6" rx="4.1" ry="5" fill="#f6ecd6"/><circle cx="8.6" cy="8.6" r=".55" fill="#c9b48a"/><circle cx="11.4" cy="11.2" r=".45" fill="#c9b48a"/><circle cx="9.4" cy="12.6" r=".4" fill="#c9b48a"/>';
  var ICON = {
    g0: NEST + EGG,
    g1: NEST + EGG + '<path d="M6.4 9.6l1.6 1.2 1.4-1.6 1.4 1.5 1.5-1.4 1.4 1.1" stroke="#5b4630" stroke-width=".8" fill="none" stroke-linejoin="round"/>',
    g2: NEST + '<path d="M5.4 12.4 6.6 10l1.2 1.6L9 9.8l1.2 1.8 1.2-1.8 1.2 1.6L13.6 10l1 2.4z" fill="#f6ecd6"/><circle cx="10" cy="8.2" r="4" fill="#d9cfb8"/><path d="M7.2 5.4q.6-1.4 1.6-.6M12.8 5.4q-.6-1.4-1.6-.6" stroke="#d9cfb8" stroke-width="1" fill="none"/><circle cx="8.4" cy="7.8" r="1.2" fill="#fff"/><circle cx="11.6" cy="7.8" r="1.2" fill="#fff"/><circle cx="8.5" cy="7.9" r=".65" fill="#1a1a2a"/><circle cx="11.5" cy="7.9" r=".65" fill="#1a1a2a"/><path d="M9.4 9.2h1.2L10 10.2z" fill="#f59e0b"/>'
  };
  var POO = '<path d="M4.2 17.4c-1.6 0-2.2-1.9-.8-2.7-.9-1.5.4-3 1.9-2.6-.3-1.6 1.1-2.6 2.5-2.2.1-1.3 1.2-2.3 2.6-2.8.6-.2.7.6.4 1-.4.5-.2 1 .4 1.1 1.6.2 2.6 1.3 2.5 2.6 1.5-.2 2.6 1 2.2 2.4 1.4.6 1.2 3.2-.9 3.2z" fill="#8a5a2b"/>' +
    '<path d="M5 14.6q5 1.3 10 0M5.8 12.2q4.2 1 8.4 0" stroke="#6b4220" stroke-width=".7" fill="none" stroke-linecap="round"/>' +
    '<circle cx="7.9" cy="14.9" r="1.05" fill="#fff"/><circle cx="12.1" cy="14.9" r="1.05" fill="#fff"/><circle cx="8.1" cy="15.05" r=".55" fill="#2a1a0c"/><circle cx="12.3" cy="15.05" r=".55" fill="#2a1a0c"/>' +
    '<path d="M9.1 16.4q.9.7 1.8 0" stroke="#2a1a0c" stroke-width=".6" fill="none" stroke-linecap="round"/><ellipse cx="7.6" cy="11.3" rx="1" ry=".45" fill="#b07a45" opacity=".8"/>';
  function owl(c) {
    var belly = c === "#e9edf5" ? "#ffffff" : "#f2dfb8";
    return NEST + '<path d="M5 6.2 4.6 2.8 7.6 4.6M15 6.2l.4-3.4-3 1.8" fill="' + c + '"/><ellipse cx="10" cy="9.6" rx="5.6" ry="6" fill="' + c + '"/><ellipse cx="10" cy="11.6" rx="3.4" ry="3.6" fill="' + belly + '"/>' +
      '<circle cx="7.7" cy="7.6" r="2.3" fill="#fff"/><circle cx="12.3" cy="7.6" r="2.3" fill="#fff"/><circle cx="7.8" cy="7.7" r="1.3" fill="#ffc21a"/><circle cx="12.2" cy="7.7" r="1.3" fill="#ffc21a"/><circle cx="7.8" cy="7.7" r=".7" fill="#1a1a2a"/><circle cx="12.2" cy="7.7" r=".7" fill="#1a1a2a"/>' +
      '<path d="M9.2 9.4h1.6L10 10.8z" fill="#f59e0b"/>';
  }
  var css = ".g{display:inline-block;width:1.25em;height:1.25em;background:no-repeat center/contain;vertical-align:-.25em;font-style:normal;flex:none}" +
    ".g0{background-image:" + svg(ICON.g0) + "}.g1{background-image:" + svg(ICON.g1) + "}.g2{background-image:" + svg(ICON.g2) + "}.g4{background-image:" + svg(POO) + "}" +
    // マス目の地面は森の色（明るい画面・暗い画面）
    ":root{--soil:#e3ecd9}@media (prefers-color-scheme:dark){:root{--soil:#1f2b1c}}";
  OWL.forEach(function (c, i) { css += ".g3.c" + i + "{background-image:" + svg(owl(c)) + "}"; });
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  function color(w) { var h = 0; for (var i = 0; i < w.length; i++) h = (h * 31 + w.charCodeAt(i)) >>> 0; return h % OWL.length; }
  // 0 = 卵（まだ出ていない）、1 = ひび、2 = ひな、3 = フクロウ（3回続けて正解＝覚えた）、4 = うんち（eiken-pre1-garden.js と同じ決まり）
  function stage(r) { if (!r) return 0; if (r[5] === 1) return 4; if (!r[2]) return 0; if (r[5] === 2) return 0; if (r[0] >= 3 && r[1] === 0) return 3; return r[0] >= 2 ? 2 : 1; }
  function migrate(store) {
    if (!store || store.g3) return false;
    ["w", "wc"].forEach(function (k) { var m = store[k]; if (!m) return; Object.keys(m).forEach(function (w) { var r = m[w]; if (!r || !r[0]) return; if (r[0] >= 2 && r[1] === 0) r[0] = Math.max(r[0], 3); else r[0] = Math.min(r[0] + 1, 9); }); });
    store.g3 = 1; return true;
  }
  var NAME = [["卵", "Egg"], ["ひび", "Cracked egg"], ["ひな", "Chick"], ["フクロウ", "Owl"], ["うんち", "Poop"]];
  // 答えたあとのカードの「〜した」（育ったとき・もどったとき）
  var GROW = [["卵にもどった", "Back to an egg"], ["卵にひびが入った", "The egg cracked"], ["ひなが生まれた", "A chick hatched"], ["フクロウになった！", "It became an owl!"]];
  function icon(w, s, extra) { return '<i class="g g' + s + (s === 3 ? " c" + color(w) : "") + (extra ? " " + extra : "") + '" aria-hidden="true"></i>'; }
  window.EikenGarden = {
    migrate: migrate, pooUrl: "data:image/svg+xml," + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">' + POO + "</svg>"),
    stage: stage, icon: icon, color: color, name: function (s, en) { return NAME[s][en ? 1 : 0]; }, PETAL: PETAL,
    grow: function (s, en) { return GROW[s][en ? 1 : 0]; },
    back: function (s, en) { return s === 0 ? GROW[0][en ? 1 : 0] : (en ? "Back to a " + NAME[s][1].toLowerCase() : NAME[s][0] + "にもどった"); }
  };
})();
