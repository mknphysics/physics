// 英検準2級 にわとり小屋：ゲームと単語リストで使う共通の部品。2級の eiken-owl-garden.js（フクロウの巣）と同じ使い方
//  ・1語 = 1マス。答えるたびに 卵 → ひよこ → にわとり と育ちます（まちがえると 卵 にもどる）。3段階（ひびは使わない）
//  ・段階の決め方・記録の合わせ方（migrate）は eiken-pre1-garden.js とまったく同じ。ちがうのは絵と名前だけ
//  ・アイコンは CSS の背景（SVG）なので、<i class="g g3 c1"></i> のように書くだけで表示できます
(function () {
  "use strict";
  var HEN = ["#ffffff", "#c8743a", "#3d3a3a", "#e8b04a", "#f1dfc0"];   // にわとりの色（単語ごとに決まる）。白・茶・黒・こがね・クリーム
  var PETAL = ["#ffd23f", "#ff8a3d", "#7fd6ff", "#ff6f91", "#9be36d"];   // 全問正解のときに舞う紙ふぶきの色
  function svg(body) { return 'url("data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">' + body + "</svg>") + '")'; }
  var NEST = '<path d="M2.4 14.4q7.6 5.8 15.2 0l-.5 2.4q-7.1 4-14.2 0z" fill="#e2b85c"/><path d="M3 15.2l2 .9M5.6 16.6l1.8-.4M9 17.2l2-.6M12.4 16.8l1.9.3M14.8 15.6l2-.7M4 16.3q6 2.4 12 0" stroke="#b8862f" stroke-width=".5" fill="none" stroke-linecap="round"/>';
  var EGG = '<ellipse cx="10" cy="10.4" rx="4" ry="5.1" fill="#fffaf0" stroke="#e6dcc6" stroke-width=".4"/><ellipse cx="8.6" cy="8.4" rx=".9" ry="1.4" fill="#ffffff"/>';
  var CHICK = '<circle cx="10" cy="9.6" r="4.4" fill="#ffd93b"/><path d="M8.6 5.4q.8-1.6 1.6-.2.8-1.2 1.2.4" stroke="#ffd93b" stroke-width=".9" fill="none" stroke-linecap="round"/><circle cx="8.4" cy="8.8" r=".7" fill="#2a1a0c"/><circle cx="11.6" cy="8.8" r=".7" fill="#2a1a0c"/><path d="M9.2 10h1.6L10 11.2z" fill="#ff8a1f"/><ellipse cx="7.3" cy="10.6" rx=".8" ry=".45" fill="#ffa3a3" opacity=".7"/><ellipse cx="12.7" cy="10.6" rx=".8" ry=".45" fill="#ffa3a3" opacity=".7"/>';
  var ICON = {
    g0: NEST + EGG,
    g1: NEST + EGG + '<path d="M6.2 9.8l1.5 1.1 1.4-1.5 1.4 1.4 1.4-1.3 1.5 1.1" stroke="#8a6a3c" stroke-width=".75" fill="none" stroke-linejoin="round"/>',
    g2: NEST + CHICK + '<path d="M5.4 12.6 6.5 10.6l1.2 1.4L9 10.2l1 1.6 1.1-1.6 1.3 1.8 1.2-1.4 1 2z" fill="#fffaf0" stroke="#e6dcc6" stroke-width=".35"/>'
  };
  var POO = '<path d="M4.2 17.4c-1.6 0-2.2-1.9-.8-2.7-.9-1.5.4-3 1.9-2.6-.3-1.6 1.1-2.6 2.5-2.2.1-1.3 1.2-2.3 2.6-2.8.6-.2.7.6.4 1-.4.5-.2 1 .4 1.1 1.6.2 2.6 1.3 2.5 2.6 1.5-.2 2.6 1 2.2 2.4 1.4.6 1.2 3.2-.9 3.2z" fill="#8a5a2b"/>' +
    '<path d="M5 14.6q5 1.3 10 0M5.8 12.2q4.2 1 8.4 0" stroke="#6b4220" stroke-width=".7" fill="none" stroke-linecap="round"/>' +
    '<circle cx="7.9" cy="14.9" r="1.05" fill="#fff"/><circle cx="12.1" cy="14.9" r="1.05" fill="#fff"/><circle cx="8.1" cy="15.05" r=".55" fill="#2a1a0c"/><circle cx="12.3" cy="15.05" r=".55" fill="#2a1a0c"/>' +
    '<path d="M9.1 16.4q.9.7 1.8 0" stroke="#2a1a0c" stroke-width=".6" fill="none" stroke-linecap="round"/><ellipse cx="7.6" cy="11.3" rx="1" ry=".45" fill="#b07a45" opacity=".8"/>';
  // つばさは別の絵（::after）にして、小屋のマス目では ぱたぱた 動かす（光さん 2026-12-05）
  function wingOf(c) { return c === "#3d3a3a" ? "#55504e" : c === "#ffffff" ? "#efe9dc" : "rgba(0,0,0,.14)"; }
  function wing(c) { return '<path d="M8.6 11q2.6-1.6 5 .4-1.6 2.6-4.6 1.4z" fill="' + wingOf(c) + '"/>'; }
  function hen(c) {
    var line = c === "#ffffff" || c === "#f1dfc0" ? "#d9cdb4" : "none";
    return NEST + '<path d="M13.8 9.6l3.4-3.2.4 1.6 1-.6-.6 3.6-2.6 2.6z" fill="' + c + '" stroke="' + line + '" stroke-width=".4"/>' +
      '<ellipse cx="10.4" cy="11.2" rx="5.2" ry="4.2" fill="' + c + '" stroke="' + line + '" stroke-width=".4"/><circle cx="7.4" cy="6.8" r="2.9" fill="' + c + '" stroke="' + line + '" stroke-width=".4"/>' +
      '<path d="M5.6 4.6q.2-1.8 1.4-1 .6-1.4 1.6-.4 1.2-.8 1.2.9-.2 1-1 1.2z" fill="#e8322b"/><path d="M6.4 9.2q-.2 1.6.7 1.6t.5-1.6z" fill="#e8322b"/>' +
      '<path d="M4.6 6.8 3 7.5l1.6.6z" fill="#ffaa1f"/><circle cx="6.6" cy="6.3" r=".6" fill="#1a1a1a"/><path d="M9 15.3v1.6M11.8 15.3v1.6" stroke="#ffaa1f" stroke-width=".7" stroke-linecap="round"/>';
  }
  var css = ".g{display:inline-block;width:1.25em;height:1.25em;background:no-repeat center/contain;vertical-align:-.25em;font-style:normal;flex:none}" +
    ".g0{background-image:" + svg(ICON.g0) + "}.g1{background-image:" + svg(ICON.g1) + "}.g2{background-image:" + svg(ICON.g2) + "}.g4{background-image:" + svg(POO) + "}" +
    // マス目の地面はわらの色（明るい画面・暗い画面）
    ":root{--soil:#f6ebc9}@media (prefers-color-scheme:dark){:root{--soil:#2e2816}}";
  HEN.forEach(function (c, i) { css += ".g3.c" + i + "{background-image:" + svg(hen(c)) + "}.g3.c" + i + "::after{background-image:" + svg(wing(c)) + "}"; });
  css += ".g3{position:relative}.g3::after{content:'';position:absolute;inset:0;background:no-repeat center/contain;transform-origin:67% 56%}" +
    // 小屋のマス目のにわとりだけ、ときどき ぱたぱた（つばさを2回ふって、ちょっとはねる）。色とマスで速さ・タイミングをずらす
    "@media (prefers-reduced-motion:no-preference){" +
    ".plot .g3{animation:henHop 3.4s ease-in-out infinite;transform-origin:50% 90%}.plot .g3::after{animation:henFlap 3.4s ease-in-out infinite;animation-delay:inherit;animation-duration:inherit}" +
    "@keyframes henFlap{0%,20%,100%{transform:none}3%,11%{transform:rotate(-38deg)}7%,15%{transform:rotate(4deg)}}" +
    "@keyframes henHop{0%,20%,100%{transform:none}5%,13%{transform:translateY(-6%) rotate(-3deg)}9%,17%{transform:translateY(0) rotate(1deg)}}" +
    ".plot .g3.c1{animation-duration:3.9s}.plot .g3.c2{animation-duration:4.5s}.plot .g3.c3{animation-duration:3s}.plot .g3.c4{animation-duration:5.1s}" +
    [0, 1, 2, 3, 4, 5, 6].map(function (k) { return ".plot .g3:nth-child(7n+" + (k + 1) + "){animation-delay:-" + (k * 1.37 % 5).toFixed(2) + "s}"; }).join("") + "}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  function color(w) { var h = 0; for (var i = 0; i < w.length; i++) h = (h * 31 + w.charCodeAt(i)) >>> 0; return h % HEN.length; }
  // 0 = 卵（まだ出ていない）、1 = ひび、2 = ひよこ、3 = にわとり（3回続けて正解＝覚えた）、4 = うんち（eiken-pre1-garden.js と同じ決まり）
  function stage(r) { if (!r) return 0; if (r[5] === 1) return 4; if (!r[2]) return 0; if (r[5] === 2) return 0; if (r[0] >= 2 && r[1] === 0) return 3; return r[0] >= 1 ? 2 : 0; }
  // ↑ 準2級は3段階（光さん 2026-12-05）：卵（まだ・まちがえた）→ ひよこ（1回正解）→ にわとり（2回続けて正解＝覚えた）。1（ひび）は使わない
  function migrate(store) {
    if (!store || store.g3) return false;
    ["w", "wc"].forEach(function (k) { var m = store[k]; if (!m) return; Object.keys(m).forEach(function (w) { var r = m[w]; if (!r || !r[0]) return; if (r[0] >= 2 && r[1] === 0) r[0] = Math.max(r[0], 3); else r[0] = Math.min(r[0] + 1, 9); }); });
    store.g3 = 1; return true;
  }
  var NAME = [["卵", "Egg"], ["ひび", "Cracked egg"], ["ひよこ", "Chick"], ["にわとり", "Chicken"], ["うんち", "Poop"]];
  // 答えたあとのカードの「〜した」（育ったとき・もどったとき）
  var GROW = [["卵にもどった", "Back to an egg"], ["卵にひびが入った", "The egg cracked"], ["ひよこが生まれた", "A chick hatched"], ["にわとりになった！", "It became a chicken!"]];
  function icon(w, s, extra) { return '<i class="g g' + s + (s === 3 ? " c" + color(w) : "") + (extra ? " " + extra : "") + '" aria-hidden="true"></i>'; }
  window.EikenGarden = {
    migrate: migrate, pooUrl: "data:image/svg+xml," + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">' + POO + "</svg>"),
    stage: stage, icon: icon, color: color, name: function (s, en) { return NAME[s][en ? 1 : 0]; }, PETAL: PETAL,
    grow: function (s, en) { return GROW[s][en ? 1 : 0]; },
    back: function (s, en) { return s <= 1 ? GROW[0][en ? 1 : 0] : (en ? "Back to a " + NAME[s][1].toLowerCase() : NAME[s][0] + "にもどった"); }
  };
})();
