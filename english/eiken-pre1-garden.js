// 英検準1級 単語の花畑（ゲームと単語リストで使う共通の部品）
//  ・1語 = 1マス。答えるたびに 種 → 芽 → つぼみ → 花 と育ちます（まちがえると芽にもどる）
//  ・段階は記録 rec = [連続正解, 苦手ポイント, 出題回数, 時刻] から決めます（新しい記録は増やしていません）
//  ・アイコンは CSS の背景（SVG）なので、<i class="g g3 c1"></i> のように書くだけで表示できます
(function () {
  "use strict";
  var LEAF = "#43b866", STEM = "#3a9d57";
  var PETAL = ["#ff6fa3", "#ffad33", "#9b7bff", "#4fa3ff", "#ff6262"];   // 花の色（単語ごとに決まる）
  function svg(body) { return 'url("data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">' + body + "</svg>") + '")'; }
  var leaves = '<path d="M10 14c0-3.6-3-5.2-5.8-4.8 0 3 2.4 4.9 5.8 4.8z" fill="' + LEAF + '"/><path d="M10 12.6c0-3.2 2.8-4.7 5.6-4.3 0 2.8-2.3 4.5-5.6 4.3z" fill="' + LEAF + '"/>';
  var ICON = {
    g0: '<ellipse cx="10" cy="13.6" rx="3.4" ry="2.5" fill="#a8734a"/><path d="M8.4 12.8q1.4-.9 3 0" stroke="#d6a77d" stroke-width=".9" fill="none" stroke-linecap="round"/>',
    g1: '<path d="M10 18v-7" stroke="' + STEM + '" stroke-width="1.8" stroke-linecap="round"/><path d="M10 11.5C10 7.6 6.6 5.9 3.8 6.4c0 3.2 2.6 5.3 6.2 5.1z" fill="' + LEAF + '"/><path d="M10 10.6c0-3.6 3.1-5.3 6.2-4.8 0 3.1-2.6 5-6.2 4.8z" fill="' + LEAF + '"/>',
    g2: '<path d="M10 18V7.5" stroke="' + STEM + '" stroke-width="1.6" stroke-linecap="round"/>' + leaves + '<ellipse cx="10" cy="5.6" rx="2.9" ry="3.8" fill="#ff8fb4"/><path d="M7 7.2q3 2.6 6 0l-.4 1.6q-2.6 1.6-5.2 0z" fill="' + LEAF + '"/>',
  };
  var POO = '<path d="M4.2 17.4c-1.6 0-2.2-1.9-.8-2.7-.9-1.5.4-3 1.9-2.6-.3-1.6 1.1-2.6 2.5-2.2.1-1.3 1.2-2.3 2.6-2.8.6-.2.7.6.4 1-.4.5-.2 1 .4 1.1 1.6.2 2.6 1.3 2.5 2.6 1.5-.2 2.6 1 2.2 2.4 1.4.6 1.2 3.2-.9 3.2z" fill="#8a5a2b"/>' +
    '<path d="M5 14.6q5 1.3 10 0M5.8 12.2q4.2 1 8.4 0" stroke="#6b4220" stroke-width=".7" fill="none" stroke-linecap="round"/>' +
    '<circle cx="7.9" cy="14.9" r="1.05" fill="#fff"/><circle cx="12.1" cy="14.9" r="1.05" fill="#fff"/><circle cx="8.1" cy="15.05" r=".55" fill="#2a1a0c"/><circle cx="12.3" cy="15.05" r=".55" fill="#2a1a0c"/>' +
    '<path d="M9.1 16.4q.9.7 1.8 0" stroke="#2a1a0c" stroke-width=".6" fill="none" stroke-linecap="round"/><ellipse cx="7.6" cy="11.3" rx="1" ry=".45" fill="#b07a45" opacity=".8"/>';
  function flower(c) {
    var p = "", i, a;
    for (i = 0; i < 5; i++) { a = (i * 72 - 90) * Math.PI / 180; p += '<circle cx="' + (10 + 3.5 * Math.cos(a)).toFixed(2) + '" cy="' + (7 + 3.5 * Math.sin(a)).toFixed(2) + '" r="3.1" fill="' + c + '"/>'; }
    return '<path d="M10 18v-8" stroke="' + STEM + '" stroke-width="1.6" stroke-linecap="round"/>' + leaves + p + '<circle cx="10" cy="7" r="2.1" fill="#ffd54a"/>';
  }
  var css = ".g{display:inline-block;width:1.25em;height:1.25em;background:no-repeat center/contain;vertical-align:-.25em;font-style:normal;flex:none}" +
    ".g0{background-image:" + svg(ICON.g0) + "}.g1{background-image:" + svg(ICON.g1) + "}.g2{background-image:" + svg(ICON.g2) + "}.g4{background-image:" + svg(POO) + "}";
  PETAL.forEach(function (c, i) { css += ".g3.c" + i + "{background-image:" + svg(flower(c)) + "}"; });
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  // 単語ごとに花の色を決める（いつも同じ色になる）
  function color(w) { var h = 0; for (var i = 0; i < w.length; i++) h = (h * 31 + w.charCodeAt(i)) >>> 0; return h % PETAL.length; }
  // 0 = 種（まだ出ていない）、1 = 芽、2 = つぼみ（1回正解）、3 = 花（2回続けて正解＝覚えた）
  // （r[5] = 1 のときは 4、r[5] = 2 のときは 0 として表示）
  // 花は3回続けて正解（r[0] >= 3、苦手でない）。つぼみは2回、芽は1回（またはまちがえた）。2026-12-03 に「2回で花」から変更（migrate で前の記録を合わせる）
  function stage(r) { if (!r) return 0; if (r[5] === 1) return 4; if (!r[2]) return 0; if (r[5] === 2) return 0; if (r[0] >= 3 && r[1] === 0) return 3; return r[0] >= 2 ? 2 : 1; }
  // 前の決まり（2回で花・1回でつぼみ）の記録を、見た目が下がらないように1回ぶん進める。1回だけ（store.g3）
  function migrate(store) {
    if (!store || store.g3) return false;
    ["w", "wc"].forEach(function (k) { var m = store[k]; if (!m) return; Object.keys(m).forEach(function (w) { var r = m[w]; if (!r || !r[0]) return; if (r[0] >= 2 && r[1] === 0) r[0] = Math.max(r[0], 3); else r[0] = Math.min(r[0] + 1, 9); }); });
    store.g3 = 1; return true;
  }
  var NAME = [["種", "Seed"], ["芽", "Sprout"], ["つぼみ", "Bud"], ["花", "Flower"], ["うんち", "Poop"]];
  function icon(w, s, extra) { return '<i class="g g' + s + (s === 3 ? " c" + color(w) : "") + (extra ? " " + extra : "") + '" aria-hidden="true"></i>'; }
  window.EikenGarden = { migrate: migrate, pooUrl: "data:image/svg+xml," + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">' + POO + "</svg>"), stage: stage, icon: icon, color: color, name: function (s, en) { return NAME[s][en ? 1 : 0]; }, PETAL: PETAL };
})();
