// 英検1級 単語の夜空（星空のテーマ）：ゲームと単語リストで使う共通の部品。準1級の eiken-pre1-garden.js（花畑）と同じ使い方
//  ・1語 = 1つの光。答えるたびに ちり → 小さな星 → 明るい星 → 一等星 と光っていく（20語ぜんぶ一等星になると星座）
//  ・段階の決め方・記録の合わせ方（migrate）は eiken-pre1-garden.js とまったく同じ。ちがうのは絵・名前・エフェクト
//  ・G.home(...)：ホームに動く「単語の夜空」（canvas）を出す。G.fx(...)：答えのカードで一等星になった瞬間の演出
//    どちらもゲームのページ（eiken-pre1-quiz.html から作る）が「あれば呼ぶ」ようにしてある。花畑・フクロウには無いので何もしない
//  ・スマホで重くならないように：星の絵は先に1回だけ作って置くだけ、動かすのは一部の星だけ、1秒30コマ、見えていないときは止める
//  ・うんち（.g4）はそのまま .set .plot の中に置く（eiken-stink.js がにおいとハエをつける）
(function () {
  "use strict";
  var TINT = ["#a9c4ff", "#ffffff", "#fff0c2", "#ffc9a0", "#c6d8ff"];   // 一等星の色（単語ごとに決まる）。青白・白・クリーム・だいだい・うす青
  var PETAL = ["#ffffff", "#cfe0ff", "#fff0c2", "#ffd9a8", "#a9c4ff"];  // 全問正解のときに舞う紙ふぶきの色
  function svg(body, defs) { return 'url("data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">' + (defs ? "<defs>" + defs + "</defs>" : "") + body + "</svg>") + '")'; }
  function glow(id, c, a) { return '<radialGradient id="' + id + '"><stop offset="0" stop-color="' + c + '" stop-opacity="' + a + '"/><stop offset=".35" stop-color="' + c + '" stop-opacity=".28"/><stop offset="1" stop-color="' + c + '" stop-opacity="0"/></radialGradient>'; }
  var POO = '<path d="M10.5 11 1 2.5l2.4 4.2L.6 6.6z" fill="#ffb877" opacity=".55"/><path d="M11 10 3.4 1.4l3 4.8z" fill="#ffd9a8" opacity=".5"/>' +
    '<path d="M4.2 17.4c-1.6 0-2.2-1.9-.8-2.7-.9-1.5.4-3 1.9-2.6-.3-1.6 1.1-2.6 2.5-2.2.1-1.3 1.2-2.3 2.6-2.8.6-.2.7.6.4 1-.4.5-.2 1 .4 1.1 1.6.2 2.6 1.3 2.5 2.6 1.5-.2 2.6 1 2.2 2.4 1.4.6 1.2 3.2-.9 3.2z" fill="#8a5a2b"/><path d="M5 14.6q5 1.3 10 0M5.8 12.2q4.2 1 8.4 0" stroke="#6b4220" stroke-width=".7" fill="none" stroke-linecap="round"/><circle cx="7.9" cy="14.9" r="1.05" fill="#fff"/><circle cx="12.1" cy="14.9" r="1.05" fill="#fff"/><circle cx="8.1" cy="15.05" r=".55" fill="#2a1a0c"/><circle cx="12.3" cy="15.05" r=".55" fill="#2a1a0c"/><path d="M9.1 16.4q.9.7 1.8 0" stroke="#2a1a0c" stroke-width=".6" fill="none" stroke-linecap="round"/>';
  var ICON = [
    ['<circle cx="6" cy="8" r=".55" fill="#6d7ba3"/><circle cx="13" cy="6" r=".45" fill="#6d7ba3"/><circle cx="10" cy="13" r=".6" fill="#6d7ba3"/><circle cx="15" cy="14" r=".4" fill="#6d7ba3"/>'],
    ['<circle cx="10" cy="10" r="5" fill="url(#q)"/><circle cx="10" cy="10" r="1.1" fill="#e8eeff"/>', glow("q", "#bcd0ff", .8)],
    ['<circle cx="10" cy="10" r="8" fill="url(#q)"/><path d="M10 3.5v13M3.5 10h13" stroke="#fff" stroke-width=".35" opacity=".8"/><circle cx="10" cy="10" r="1.7" fill="#fff"/>', glow("q", "#dfe8ff", .9)]
  ];
  function first(c) { return '<circle cx="10" cy="10" r="10" fill="url(#g)"/><path d="M10 0v20M0 10h20" stroke="' + c + '" stroke-width=".45"/><path d="M10 2.5v15M2.5 10h15" stroke="#fff" stroke-width=".8" opacity=".9"/><path d="M5.6 5.6l8.8 8.8M14.4 5.6l-8.8 8.8" stroke="' + c + '" stroke-width=".3" opacity=".6"/><circle cx="10" cy="10" r="2.4" fill="#fff"/>'; }

  var css = ".g{display:inline-block;width:1.25em;height:1.25em;background:no-repeat center/contain;vertical-align:-.25em;font-style:normal;flex:none}" +
    ".g0{background-image:" + svg(ICON[0][0]) + "}.g1{background-image:" + svg(ICON[1][0], ICON[1][1]) + "}.g2{background-image:" + svg(ICON[2][0], ICON[2][1]) + "}.g4{background-image:" + svg(POO) + "}";
  TINT.forEach(function (c, i) { css += ".g3.c" + i + "{background-image:" + svg(first(c), glow("g", c, 1)) + "}"; });
  css +=
    // 夜空のマス目（明るい画面でも夜空は暗いまま）
    ":root{--soil:#0b1230}" +
    ".set{background:linear-gradient(180deg,#0b1024,#070a18)!important;border-color:#1f2850!important;color:#e9edf7}.set span{color:#9aa5bf}" +
    ".plot{position:relative;background:radial-gradient(ellipse at 30% 20%,#101a3c,#03050d 75%)!important}" +
    ".set.done{background:linear-gradient(180deg,#0f1a3e,#080c1e)!important;border-color:#a9c4ff!important;box-shadow:0 0 0 1px rgba(169,196,255,.6),0 0 16px rgba(120,160,255,.38)!important}.set.done span.cp{color:#dbe6ff!important}" +
    ".set.last{border-color:var(--accent)!important}" +
    ".lvmini i.d{background:#dbe6ff!important;box-shadow:0 0 5px #8fb4ff}" +
    ".glegend .g,.gsum .g,.rlist .g,.crown .g,.g.gi{background-color:#0b1230;border-radius:50%}" +
    ".res .grow,.result .gsum{background:#0b1230!important;color:#e9edf7!important;box-shadow:inset 0 0 0 1px rgba(169,196,255,.25)}.result .gsum small{color:#9aa5bf!important}" +
    // 完成した夜空の星座の線
    ".plot .cst{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible}.plot .cst path{stroke:#dce6ff;stroke-width:.7;stroke-opacity:.55;fill:none;stroke-linejoin:round;filter:drop-shadow(0 0 1.5px #8fb4ff)}" +
    // マス目の星：またたき（opacity と transform だけなので軽い）
    "@keyframes skTw{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.5;transform:scale(.8)}}@keyframes skTw2{0%,100%{opacity:.95}50%{opacity:.55}}" +
    ".plot .g3{animation:skTw 2.6s ease-in-out infinite}.plot .g2{animation:skTw2 3.3s ease-in-out infinite}" +
    ".plot .g:nth-child(3n){animation-duration:3.4s;animation-delay:-1.1s}.plot .g:nth-child(3n+1){animation-duration:2.2s;animation-delay:-.4s}.plot .g:nth-child(4n){animation-delay:-1.9s}.plot .g:nth-child(7n){animation-duration:4.1s}" +
    ".set.skflash{animation:skFlash 1.4s ease-out}@keyframes skFlash{0%{box-shadow:0 0 0 2px #fff,0 0 34px 10px #9fc0ff}100%{}}" +
    ".plot .cst.draw path{stroke-dasharray:300;animation:skDraw 1.4s ease-out both}@keyframes skDraw{from{stroke-dashoffset:300}to{stroke-dashoffset:0}}" +
    // ホームの「単語の夜空」
    ".skyc{position:relative;border-radius:16px;overflow:hidden;margin:4px 0 14px;border:1px solid #1f2850;background:#03050d;box-shadow:0 10px 30px rgba(0,0,0,.25)}" +
    ".skyc canvas{display:block;width:100%;height:230px}" +
    ".skyc .cap{position:absolute;left:12px;bottom:8px;font-size:.78rem;color:rgba(230,236,255,.85);font-weight:700;text-shadow:0 1px 4px #000;pointer-events:none}" +
    ".skyc .cap b{font-family:Inter,sans-serif;font-size:1.08rem;margin:0 3px;display:inline-block}.skyc .cap b.bump{animation:skBump .5s cubic-bezier(.2,1.6,.4,1)}@keyframes skBump{50%{transform:scale(1.5);color:#fff6c8}}" +
    ".skyc .msg{position:absolute;left:0;right:0;top:40%;text-align:center;font-weight:900;font-size:1.3rem;letter-spacing:.14em;color:#fff;opacity:0;text-shadow:0 0 12px #9fc0ff,0 0 30px #6f9cff;pointer-events:none}" +
    ".skyc .msg.on{animation:skMsg 2.6s ease-out both}@keyframes skMsg{0%{opacity:0;transform:scale(.6);letter-spacing:.5em}18%{opacity:1;transform:scale(1.06);letter-spacing:.14em}28%{transform:scale(1)}75%{opacity:1}100%{opacity:0;transform:translateY(-14px)}}" +
    // 答えのカード：一等星になった瞬間（流れ星・光の粒・光るふち）
    ".skyfx{position:absolute;inset:0;overflow:hidden;pointer-events:none;border-radius:inherit;z-index:1}" +
    ".skyfx .sh{position:absolute;left:-45%;top:14px;width:48%;height:2px;border-radius:2px;background:linear-gradient(90deg,transparent,var(--sc));filter:drop-shadow(0 0 4px var(--sc));opacity:0}" +
    ".skyfx .sh::after{content:\"\";position:absolute;right:-3px;top:-3px;width:8px;height:8px;border-radius:50%;background:#fff;box-shadow:0 0 10px 3px var(--sc)}" +
    ".skyfx.go .sh{animation:skShoot 1.25s cubic-bezier(.2,.6,.3,1) both}.skyfx.go .sh.s2{top:44px;animation-delay:.35s;width:30%}" +
    "@keyframes skShoot{0%{transform:translate(0,0) rotate(-13deg);opacity:0}12%{opacity:1}100%{transform:translate(340%,72px) rotate(-13deg);opacity:0}}" +
    ".res .grow{position:relative}.res .grow .bst{position:absolute;left:15px;top:50%;width:0;height:0;pointer-events:none}" +
    ".res .grow .bst b{position:absolute;width:4px;height:4px;margin:-2px;border-radius:50%;background:#fff;box-shadow:0 0 6px 2px var(--sc);opacity:0}" +
    ".res .grow.go .bst b{animation:skBst .9s ease-out both}@keyframes skBst{0%{transform:translate(0,0) scale(1.5);opacity:1}100%{transform:translate(var(--x),var(--y)) scale(.2);opacity:0}}" +
    ".res .grow.go .g{animation:skPop .7s cubic-bezier(.2,1.6,.4,1) both}@keyframes skPop{0%{transform:scale(.2) rotate(-40deg);opacity:0}60%{transform:scale(1.9)}100%{transform:none;opacity:1}}" +
    ".res .grow.go.top{animation:skPill 1.8s ease-out both}@keyframes skPill{0%{box-shadow:inset 0 0 0 1px var(--sc),0 0 0 0 var(--sc)}30%{box-shadow:inset 0 0 0 1px var(--sc),0 0 22px 5px var(--sc)}100%{box-shadow:inset 0 0 0 1px var(--sc),0 0 10px 0 var(--sc)}}" +
    "@media (prefers-reduced-motion:reduce){.plot .g,.skyfx *,.res .grow *,.res .grow{animation:none!important}.skyc .msg.on{animation:none;opacity:1}}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  function color(w) { var h = 0; for (var i = 0; i < w.length; i++) h = (h * 31 + w.charCodeAt(i)) >>> 0; return h % TINT.length; }
  // 0 = ちり（まだ出ていない）、1 = 小さな星、2 = 明るい星、3 = 一等星（3回続けて正解＝覚えた）、4 = うんち（eiken-pre1-garden.js と同じ決まり）
  function stage(r) { if (!r) return 0; if (r[5] === 1) return 4; if (!r[2]) return 0; if (r[5] === 2) return 0; if (r[0] >= 3 && r[1] === 0) return 3; return r[0] >= 2 ? 2 : 1; }
  function migrate(store) {
    if (!store || store.g3) return false;
    ["w", "wc"].forEach(function (k) { var m = store[k]; if (!m) return; Object.keys(m).forEach(function (w) { var r = m[w]; if (!r || !r[0]) return; if (r[0] >= 2 && r[1] === 0) r[0] = Math.max(r[0], 3); else r[0] = Math.min(r[0] + 1, 9); }); });
    store.g3 = 1; return true;
  }
  var NAME = [["ちり", "Dust"], ["小さな星", "Small star"], ["明るい星", "Bright star"], ["一等星", "First-magnitude star"], ["うんち彗星", "Poop comet"]];
  var GROW = [["ちりにもどった", "Back to dust"], ["小さな星が光った", "A small star lit up"], ["明るい星になった", "It became a bright star"], ["一等星になった！", "A first-magnitude star!"]];
  function icon(w, s, extra) { return '<i class="g g' + s + (s === 3 ? " c" + color(w) : "") + (extra ? " " + extra : "") + '" aria-hidden="true"></i>'; }
  function rnd(i) { return (((i * 2654435761) >>> 0) % 1000) / 1000; }
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // ---------- 完成した夜空のマス目に、星座の線を引く ----------
  function cstSvg(sid) {
    var x = sid * 7919 + 13, pts = [], used = {}, i, k;
    for (i = 0; i < 7; i++) { do { x = (x * 1103515245 + 12345) >>> 0; k = x % 20; } while (used[k]); used[k] = 1; pts.push(k); }
    pts.sort(function (a, b) { return (a % 5) - (b % 5) || a - b; });
    var xy = function (k) { return [3 + 5 + 11 * (k % 5), 3 + 5 + 11 * Math.floor(k / 5)]; };
    var d = pts.map(function (k, j) { var q = xy(k); return (j ? "L" : "M") + q[0] + " " + q[1]; }).join(""), b = xy(pts[2]), c = xy(pts[5]);
    return '<svg class="cst" viewBox="0 0 60 49" preserveAspectRatio="xMidYMin meet" aria-hidden="true"><path d="' + d + "M" + b[0] + " " + b[1] + "L" + c[0] + " " + c[1] + '"/></svg>';
  }
  function lines() {
    [].forEach.call(document.querySelectorAll(".set.done .plot"), function (p) {
      if (p.querySelector(".cst")) return;
      var sid = +(p.parentNode.getAttribute("data-set") || 0);
      p.insertAdjacentHTML("beforeend", cstSvg(sid));
    });
  }
  var lq = false;
  function linesLater() { if (lq) return; lq = true; (window.requestAnimationFrame || setTimeout)(function () { lq = false; lines(); }); }
  function startObs() { lines(); if (window.MutationObserver) new MutationObserver(function (ms) { for (var i = 0; i < ms.length; i++) { var t = ms[i].target; if (!(t.classList && (t.classList.contains("plot") || t.classList.contains("stk")))) { linesLater(); return; } } }).observe(document.body, { childList: true, subtree: true }); }
  if (document.body) startObs(); else document.addEventListener("DOMContentLoaded", startObs);

  // ---------- ホームの「単語の夜空」 ----------
  var live = null;   // いま動いている夜空（ホームを描きなおしたら前のものは止める）
  function hexA(h, a) { h = h.replace("#", ""); return "rgba(" + parseInt(h.slice(0, 2), 16) + "," + parseInt(h.slice(2, 4), 16) + "," + parseInt(h.slice(4, 6), 16) + "," + a + ")"; }
  function sprite(col, px) {   // 光のにじみつきの星の絵（先に1回だけ作る）
    var c = document.createElement("canvas"); c.width = c.height = px; var x = c.getContext("2d"), r = px / 2, g = x.createRadialGradient(r, r, 0, r, r, r);
    g.addColorStop(0, hexA(col, 1)); g.addColorStop(.18, hexA(col, .55)); g.addColorStop(.45, hexA(col, .12)); g.addColorStop(1, hexA(col, 0));
    x.fillStyle = g; x.fillRect(0, 0, px, px); x.fillStyle = "#fff"; x.beginPath(); x.arc(r, r, px * .05, 0, 7); x.fill(); return c;
  }
  // app：ゲームの画面、list：[{w, set}…]、stageOf(e)、key：記録の名前（"w" / "wc"）、gradeKey：級の保存キー、T(ja, en)
  function home(app, list, stageOf, key, gradeKey, T) {
    if (live) { live.stop(); live = null; }
    var anchor = app.querySelector(".gnote") || app.querySelector(".lvs"); if (!anchor) return;
    var n = list.length, stages = list.map(stageOf), m = stages.filter(function (s) { return s === 3; }).length;
    var box = document.createElement("div"); box.className = "skyc";
    box.innerHTML = '<canvas aria-hidden="true"></canvas><span class="cap">' + T("一等星", "Stars") + "<b>" + m + "</b>/ " + n + '</span><div class="msg"></div>';
    box.setAttribute("role", "img"); box.setAttribute("aria-label", T("単語の夜空。一等星 " + m + " / " + n, "Word sky: " + m + " / " + n + " stars"));
    if (anchor.classList.contains("gnote")) anchor.parentNode.insertBefore(box, anchor.nextSibling); else anchor.parentNode.insertBefore(box, anchor);
    var cv = box.querySelector("canvas"), cap = box.querySelector(".cap b"), msg = box.querySelector(".msg");
    var W = cv.clientWidth || 340, H = cv.clientHeight || 230, dpr = Math.min(2, window.devicePixelRatio || 1), c = cv.getContext("2d"), i;
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); c.scale(dpr, dpr);
    // 前に見たときの記録（新しく一等星になった星・できた星座だけ動かす）
    var SK = "eiken-sky-" + gradeKey, seen = null, all = {};
    try { all = JSON.parse(localStorage.getItem(SK) || "{}") || {}; } catch (e) { all = {}; }
    seen = all[key] || null;
    all[key] = stages.join(""); try { localStorage.setItem(SK, JSON.stringify(all)); } catch (e) {}
    // 夜空のまとまり（20語）の位置：少しずらした格子
    var setList = [], setIdx = {};
    list.forEach(function (e) { if (setIdx[e.set] === undefined) { setIdx[e.set] = setList.length; setList.push(e.set); } });
    var ns = setList.length, cols = Math.max(4, Math.round(Math.sqrt(ns * W / H))), rows = Math.ceil(ns / cols), cw = W / cols, ch = (H - 26) / rows;
    // 格子のどこに置くかはばらばらにする（覚えた夜空が空じゅうに散らばるように）
    var cells = []; for (i = 0; i < cols * rows; i++) cells.push(i);
    cells.sort(function (a, b) { return rnd(a * 97 + 5) - rnd(b * 97 + 5); });
    var cen = setList.map(function (s, k) { var q = cells[k], cx = q % cols, cy = Math.floor(q / cols); return [cw * (cx + .5) + (rnd(k * 3 + 1) - .5) * cw * .8, 6 + ch * (cy + .5) + (rnd(k * 5 + 2) - .5) * ch * .8, rnd(k * 7 + 4) * 3.14]; });
    var rad = Math.min(cw, ch) * .62;
    cen.forEach(function (q) { q[0] = Math.max(rad * .7, Math.min(W - rad * .7, q[0])); q[1] = Math.max(rad * .6, Math.min(H - 22 - rad * .5, q[1])); });   // はしで切れないように
    var stars = [], bySet = {};
    list.forEach(function (e, j) {
      var k = setIdx[e.set], cc = cen[k], a = rnd(j * 7 + 3) * 6.283, d = Math.sqrt(rnd(j * 11 + 5)) * rad, ex = Math.cos(a) * d, ey = Math.sin(a) * d * .55;
      var p = { x: cc[0] + ex * Math.cos(cc[2]) - ey * Math.sin(cc[2]), y: cc[1] + ex * Math.sin(cc[2]) + ey * Math.cos(cc[2]), s: stages[j], t: TINT[color(e.w)], ph: rnd(j * 23) * 6.28, sp: 1 + rnd(j * 29) * 2.2, j: j, born: -1, big: rnd(j * 31) < .22 };
      (bySet[k] = bySet[k] || []).push(p); stars.push(p);
    });
    var prog = m / n;
    // 動かない部分：空・天の川・遠くの星（1回だけ描く）
    var bg = document.createElement("canvas"); bg.width = cv.width; bg.height = cv.height; var b = bg.getContext("2d"); b.scale(dpr, dpr);
    var g = b.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#0b1230"); g.addColorStop(1, "#03050d"); b.fillStyle = g; b.fillRect(0, 0, W, H);
    for (i = 0; i < 520; i++) { var ba = rnd(i * 19 + 1); b.globalAlpha = .08 + ba * .32; b.fillStyle = ba > .93 ? "#fff0c2" : "#dfe6ff"; b.fillRect(rnd(i * 13 + 9) * W, rnd(i * 17 + 4) * H, ba > .9 ? 1.1 : .7, ba > .9 ? 1.1 : .7); }
    b.globalAlpha = 1;
    // 天の川：覚えるほど明るく、ちりの数も増える
    var band = document.createElement("canvas"); band.width = cv.width; band.height = cv.height; var bd = band.getContext("2d"); bd.scale(dpr, dpr);
    bd.save(); bd.translate(W / 2, H / 2); bd.rotate(-.42);
    var bgr = bd.createLinearGradient(0, -90, 0, 90); bgr.addColorStop(0, "rgba(150,170,255,0)"); bgr.addColorStop(.38, "rgba(150,170,255,.10)"); bgr.addColorStop(.5, "rgba(205,215,255,.30)"); bgr.addColorStop(.62, "rgba(150,170,255,.10)"); bgr.addColorStop(1, "rgba(150,170,255,0)");
    bd.fillStyle = bgr; bd.fillRect(-W, -90, W * 2, 180);
    var dark = bd.createLinearGradient(0, -20, 0, 20); dark.addColorStop(0, "rgba(3,5,13,0)"); dark.addColorStop(.5, "rgba(3,5,13,.35)"); dark.addColorStop(1, "rgba(3,5,13,0)");
    bd.fillStyle = dark; bd.fillRect(-W, -16 + 8, W * 2, 26);   // 暗い筋（本物の天の川みたいに）
    var nd = 300 + Math.round(prog * 1600);
    for (i = 0; i < nd; i++) { var u = rnd(i * 37 + 11) * 2 - 1, v = (rnd(i * 41 + 3) + rnd(i * 43 + 7) + rnd(i * 47 + 5) - 1.5) * 52; bd.globalAlpha = .15 + rnd(i * 53) * .5; bd.fillStyle = rnd(i * 59) > .85 ? "#fff0c2" : "#e4ebff"; bd.fillRect(u * W, v, .8, .8); }
    bd.restore();
    var bandA = .25 + .75 * Math.min(1, prog * 2.2);
    // 星の絵
    var SPR = {}; function spr(col) { return SPR[col] || (SPR[col] = sprite(col, 48)); }
    // 動かない星（ちり・小さな星・うすい光）と、またたく星（一等星・明るい星の一部）に分ける
    var still = document.createElement("canvas"); still.width = cv.width; still.height = cv.height;
    function drawStill() {
      var x = still.getContext("2d"); x.setTransform(dpr, 0, 0, dpr, 0, 0); x.clearRect(0, 0, W, H);
      stars.forEach(function (p) {
        if (p.born >= 0 && p.s === 3) return;
        if (p.s === 0 || p.s === 4) { x.globalAlpha = p.s === 4 ? .5 : .22; x.fillStyle = p.s === 4 ? "#b07a45" : "#7d8bb4"; x.fillRect(p.x, p.y, .8, .8); return; }
        if (p.s === 1) { x.globalAlpha = .75; x.fillStyle = "#cdd8ff"; x.beginPath(); x.arc(p.x, p.y, .7, 0, 7); x.fill(); return; }
        var R = p.s === 3 ? 5 : 3.2; x.globalAlpha = p.s === 3 ? .45 : .4; x.drawImage(spr(p.s === 3 ? p.t : "#e8eeff"), p.x - R, p.y - R, R * 2, R * 2);
      });
      x.globalAlpha = 1;
    }
    // 星座（完成した夜空）
    var done = {}, cons = [];
    Object.keys(bySet).forEach(function (k) { if (bySet[k].every(function (p) { return p.s === 3; })) done[k] = 1; });
    function cpts(k) { var L = bySet[k].slice(0, 8), cx = 0, cy = 0; L.forEach(function (p) { cx += p.x; cy += p.y; }); cx /= L.length; cy /= L.length; return L.sort(function (a, b) { return Math.atan2(a.y - cy, a.x - cx) - Math.atan2(b.y - cy, b.x - cx); }).slice(0, 6); }
    // 前に見たときから変わったところ（新しい一等星・新しい星座）
    var born = [], fresh = [];
    if (seen && seen.length === n && !reduce) {
      stars.forEach(function (p) { if (p.s === 3 && seen.charAt(p.j) !== "3") born.push(p); });
      Object.keys(done).forEach(function (k) { if (bySet[k].some(function (p) { return seen.charAt(p.j) !== "3"; })) fresh.push(k); });
    }
    Object.keys(done).forEach(function (k) { if (fresh.indexOf(k) < 0) cons.push({ k: k, t0: -99 }); });
    var t0 = performance.now() / 1000, shoots = [], nextShoot = 1.5, run = true, vis = true, last = 0, raf = 0;
    if (born.length) {
      born = born.slice(-40); var m0 = m - born.length; cap.textContent = m0;
      born.forEach(function (p, k) { p.born = .5 + k * Math.min(.18, 2.4 / born.length); });
      drawStill();
      fresh.forEach(function (k, q) { var lastB = 0; bySet[k].forEach(function (p) { if (p.born > lastB) lastB = p.born; }); cons.push({ k: k, t0: lastB + .5 + q * .4, isNew: 1 }); });
    } else fresh.forEach(function (k, q) { cons.push({ k: k, t0: .6 + q * .4, isNew: 1 }); });
    drawStill();
    // またたかせる星（一等星と明るい星の一部。多いときは数をしぼる。生まれたての星は必ず入れる）
    var tw = stars.filter(function (p) { return p.s === 3 || (p.s === 2 && p.big); });
    if (tw.length > 260) { var stp = Math.ceil(tw.length / 260); tw = tw.filter(function (p, k) { return p.born >= 0 || k % stp === 0; }); }
    var bumped = 0, msgShown = false;
    function frame(now) {
      raf = 0; if (!run) return;
      if (!box.isConnected) { stop(); return; }
      raf = requestAnimationFrame(frame);
      if (!vis || document.hidden) return;
      if (now - last < 31) return;   // 1秒30コマ
      last = now;
      var t = now / 1000 - t0, k2;
      c.globalCompositeOperation = "source-over"; c.globalAlpha = 1;
      c.drawImage(bg, 0, 0, W, H);
      c.globalAlpha = bandA * (.85 + .15 * Math.sin(t * .5)); c.drawImage(band, 0, 0, W, H);
      c.globalAlpha = 1; c.drawImage(still, 0, 0, W, H);
      // 星座の線（できたばかりのものは少しずつ伸びて、光の輪が広がる）
      cons.forEach(function (o) {
        var L = cpts(o.k), k = Math.max(0, Math.min(1, (t - o.t0) / 1.3)); if (t < o.t0) return;
        var seg = [], tot = 0, j; for (j = 1; j < L.length; j++) { var dd = Math.hypot(L[j].x - L[j - 1].x, L[j].y - L[j - 1].y); seg.push(dd); tot += dd; }
        var left = tot * k;
        c.save(); c.strokeStyle = "#dce6ff"; c.globalAlpha = (k < 1 ? .95 : .42 + .14 * Math.sin(t * 1.3 + +o.k)); c.lineWidth = k < 1 ? 1.2 : .7; c.shadowColor = "#8fb4ff"; c.shadowBlur = k < 1 ? 10 : 4;
        c.beginPath(); c.moveTo(L[0].x, L[0].y);
        for (j = 1; j < L.length && left > 0; j++) { var f = Math.min(1, left / seg[j - 1]); c.lineTo(L[j - 1].x + (L[j].x - L[j - 1].x) * f, L[j - 1].y + (L[j].y - L[j - 1].y) * f); left -= seg[j - 1]; }
        c.stroke(); c.restore();
        var fl = t - o.t0 - 1.3;
        if (o.isNew && fl > 0 && fl < 1.4) {
          var cx = 0, cy = 0; L.forEach(function (p) { cx += p.x; cy += p.y; }); cx /= L.length; cy /= L.length;
          c.globalAlpha = 1 - fl / 1.4; c.strokeStyle = "#cfe0ff"; c.lineWidth = 2; c.beginPath(); c.arc(cx, cy, 8 + fl * 70, 0, 7); c.stroke();
          c.lineWidth = 1; c.beginPath(); c.arc(cx, cy, 4 + fl * 38, 0, 7); c.stroke(); c.globalAlpha = 1;
          if (!msgShown) { msgShown = true; msg.textContent = T("星座 完成", "Constellation!"); msg.classList.add("on"); shoots.push({ t0: t, x: W * .92, y: 8, a: .5, big: 1 }); flashTile(o.k); }
        }
      });
      // またたく星（光が足される描き方で、重なるほど明るく）
      c.globalCompositeOperation = "lighter";
      tw.forEach(function (p) {
        if (p.born >= 0 && t < p.born) return;
        var s = .5 + .5 * Math.sin(t * p.sp + p.ph), pop = p.born >= 0 ? Math.max(0, 1 - (t - p.born) / .8) : 0;
        if (p.born >= 0 && !p.cnt) { p.cnt = 1; bumped++; cap.textContent = m - born.length + bumped; cap.classList.remove("bump"); void cap.offsetWidth; cap.classList.add("bump"); }
        var R = p.s === 3 ? 5.5 + 2 * s + pop * 16 : 3 + s;
        c.globalAlpha = p.s === 3 ? .3 + .45 * s + pop * .4 : .15 + .25 * s;
        c.drawImage(spr(p.s === 3 ? p.t : "#e8eeff"), p.x - R, p.y - R, R * 2, R * 2);
        if (p.s === 3 && (p.big || pop > 0)) {
          var Ls = 3.5 + 4.5 * s + pop * 18; c.globalAlpha = .35 + .45 * s; c.strokeStyle = p.t; c.lineWidth = .6;
          c.beginPath(); c.moveTo(p.x - Ls, p.y); c.lineTo(p.x + Ls, p.y); c.moveTo(p.x, p.y - Ls); c.lineTo(p.x, p.y + Ls); c.stroke();
          if (pop > 0) { var Lz = Ls * .45; c.globalAlpha = pop; c.beginPath(); c.moveTo(p.x - Lz, p.y - Lz); c.lineTo(p.x + Lz, p.y + Lz); c.moveTo(p.x + Lz, p.y - Lz); c.lineTo(p.x - Lz, p.y + Lz); c.stroke(); }
        }
      });
      // 流れ星（ときどき）
      if (t > nextShoot) { k2 = Math.floor(t * 7); shoots.push({ t0: t, x: W * (.35 + rnd(k2) * .65), y: H * rnd(k2 + 3) * .45, a: .35 + rnd(k2 + 5) * .35 }); nextShoot = t + 2.6 + rnd(k2 + 9) * 3.2; }
      shoots = shoots.filter(function (s) {
        var dur = s.big ? 1.3 : .9, k = (t - s.t0) / dur; if (k > 1) return false;
        var len = s.big ? 120 : 70, dist = s.big ? 320 : 170, hx = s.x - Math.cos(s.a) * k * dist, hy = s.y + Math.sin(s.a) * k * dist;
        var gg = c.createLinearGradient(hx, hy, hx + Math.cos(s.a) * len, hy - Math.sin(s.a) * len);
        gg.addColorStop(0, "rgba(255,255,255," + (1 - k) + ")"); gg.addColorStop(.3, "rgba(200,220,255," + (.5 * (1 - k)) + ")"); gg.addColorStop(1, "rgba(200,220,255,0)");
        c.globalAlpha = 1; c.strokeStyle = gg; c.lineWidth = s.big ? 2 : 1.3; c.beginPath(); c.moveTo(hx, hy); c.lineTo(hx + Math.cos(s.a) * len, hy - Math.sin(s.a) * len); c.stroke();
        c.globalAlpha = 1 - k; c.drawImage(spr("#ffffff"), hx - 4, hy - 4, 8, 8);
        return true;
      });
      c.globalCompositeOperation = "source-over"; c.globalAlpha = 1;
      // 生まれたての一等星がぜんぶ出そろったら、動かない絵に入れなおす
      if (born.length && t > born[born.length - 1].born + 1) { born.forEach(function (p) { p.born = -1; }); born = []; drawStill(); }
    }
    function flashTile(k) {
      var sid = setList[k], el = app.querySelector('.set[data-set="' + sid + '"]'); if (!el) return;
      el.classList.remove("skflash"); void el.offsetWidth; el.classList.add("skflash");
      var cs = el.querySelector(".cst"); if (cs) { cs.classList.remove("draw"); void cs.getBoundingClientRect(); cs.classList.add("draw"); }
    }
    function stop() { run = false; if (raf) cancelAnimationFrame(raf); raf = 0; if (io) io.disconnect(); }
    var io = window.IntersectionObserver ? new IntersectionObserver(function (es) { vis = es[0].isIntersecting; }) : null; if (io) io.observe(box);
    if (reduce) { c.drawImage(bg, 0, 0, W, H); c.globalAlpha = bandA; c.drawImage(band, 0, 0, W, H); c.globalAlpha = 1; c.drawImage(still, 0, 0, W, H); cons.forEach(function (o) { var L = cpts(o.k); c.strokeStyle = "rgba(220,230,255,.5)"; c.lineWidth = .7; c.beginPath(); L.forEach(function (p, j) { j ? c.lineTo(p.x, p.y) : c.moveTo(p.x, p.y); }); c.stroke(); }); return; }
    raf = requestAnimationFrame(frame);
    live = { stop: stop };
  }

  // ---------- 答えのカード：明るい星・一等星になった瞬間 ----------
  function fx(ans, s1, s0, w) {
    if (!ans || reduce || !(s1 > s0) || s1 < 2 || s1 === 4) return;
    var col = TINT[color(w)], gr = ans.querySelector(".grow"); if (!gr) return;
    ans.style.setProperty("--sc", s1 === 3 ? col : "#cfe0ff");
    var nb = s1 === 3 ? 14 : 7, h = "";
    for (var i = 0; i < nb; i++) { var a = i / nb * 6.283 + .2, r = s1 === 3 ? 44 : 26; h += '<b style="--x:' + (Math.cos(a) * r).toFixed(1) + "px;--y:" + (Math.sin(a) * r * .8).toFixed(1) + 'px"></b>'; }
    gr.insertAdjacentHTML("beforeend", '<span class="bst" aria-hidden="true">' + h + "</span>");
    if (s1 === 3) { gr.classList.add("top"); ans.insertAdjacentHTML("afterbegin", '<div class="skyfx" aria-hidden="true"><i class="sh"></i><i class="sh s2"></i></div>'); }
    // カードがひっくり返って見えてから始める
    var flip = ans.closest ? ans.closest(".flip") : null, tries = 0;
    (function wait() {
      if (!ans.isConnected) return;
      if ((!flip || flip.classList.contains("flipped")) || tries++ > 60) { setTimeout(function () { gr.classList.add("go"); var f = ans.querySelector(".skyfx"); if (f) f.classList.add("go"); }, flip ? 520 : 0); return; }
      setTimeout(wait, 50);
    })();
  }

  window.EikenGarden = {
    migrate: migrate, pooUrl: "data:image/svg+xml," + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">' + POO + "</svg>"),
    stage: stage, icon: icon, color: color, name: function (s, en) { return NAME[s][en ? 1 : 0]; }, PETAL: PETAL,
    grow: function (s, en) { return GROW[s][en ? 1 : 0]; },
    back: function (s, en) { return s === 0 ? GROW[0][en ? 1 : 0] : (en ? "Back to a " + NAME[s][1].toLowerCase() : NAME[s][0] + "にもどった"); },
    home: home, fx: fx
  };
})();
