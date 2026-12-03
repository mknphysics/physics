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

// ---------- Level 完成のキラキラを「花」に（準1級だけ。1級の夜空・2級の森にはない） ----------
//  ・ホームの完成した Level と、結果画面の「Level N Complete!!」：✦ のかわりに桜の花がきらめき、花びらが舞う
//  ・Level 完成の演出（levelUp）：金の星のかわりに、桜の花・花びら・光のつぶがぱっと広がって、ひらひら舞い落ちる
(function () {
  "use strict";
  function svg(body, vb) { return 'url("data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="' + (vb || "-10 -10 20 20") + '">' + body + "</svg>") + '")'; }
  // 桜の花びら1枚（先が少し切れこんだ形）。中心が (0,0)、上向き
  var PET = "M0 0C-3.4-1.8-4.6-6.2-1.6-8.9L0-7.6L1.6-8.9C4.6-6.2 3.4-1.8 0 0Z";
  function blossom(c1, c2) {
    var g = '<defs><radialGradient id="p" cx="0" cy="0" r="9" gradientUnits="userSpaceOnUse"><stop offset=".15" stop-color="#fff"/><stop offset=".55" stop-color="' + c1 + '"/><stop offset="1" stop-color="' + c2 + '"/></radialGradient></defs>', p = "";
    for (var i = 0; i < 5; i++) p += '<path d="' + PET + '" fill="url(#p)" transform="rotate(' + i * 72 + ')"/>';
    var dots = "";
    for (i = 0; i < 5; i++) { var a = (i * 72 + 36 - 90) * Math.PI / 180; dots += '<circle cx="' + (2.6 * Math.cos(a)).toFixed(2) + '" cy="' + (2.6 * Math.sin(a)).toFixed(2) + '" r=".7" fill="#ffc93c"/>'; }
    return g + p + '<circle r="1.5" fill="#ffe27a"/>' + dots;
  }
  var B1 = svg(blossom("#ffc6dc", "#ff7fae")), B2 = svg(blossom("#ffe0ec", "#ff9cc2")), B3 = svg(blossom("#ffd9e6", "#f0609a"));
  var PETAL1 = svg('<path d="' + PET + '" fill="#ffb3cf" transform="translate(0 4.5)"/>');
  var GLINT = svg('<path d="M0-9Q.7-.7 9 0Q.7 .7 0 9Q-.7 .7-9 0Q-.7-.7 0-9Z" fill="#fff"/><circle r="1.6" fill="#fff"/>');
  var css =
    ".lv.lvdone,.cmp.lvl{border-color:#f29ac0;box-shadow:0 0 0 1px #f29ac0,0 0 16px rgba(255,140,190,.45);background:linear-gradient(135deg,#fff0f6,var(--surface) 45%,#fff3d6)}" +
    "@media (prefers-color-scheme:dark){.lv.lvdone,.cmp.lvl{background:linear-gradient(135deg,#3d1a2b,var(--surface) 50%,#3a2a0c)}}" +
    ".lv.lvdone .lvn em,.cmp.lvl b{background:linear-gradient(100deg,#ff5f9e,#ffb3cf 35%,#ffd24a 60%,#ff7fae);-webkit-background-clip:text;background-clip:text;color:transparent}" +
    ".lv.lvdone .twk,.cmp.lvl .twk{color:transparent;text-shadow:none;width:1.9em;height:1.9em;background:" + B1 + " no-repeat center/contain;filter:drop-shadow(0 0 3px rgba(255,150,200,.9))}" +
    ".lv.lvdone .twk.s2,.cmp.lvl .twk.s2{background-image:" + B2 + "}.lv.lvdone .twk.s4,.cmp.lvl .twk.s4{background-image:" + B3 + "}" +
    ".lv.lvdone .twk::after,.cmp.lvl .twk::after{content:'';position:absolute;right:-45%;top:-45%;width:80%;height:80%;background:" + GLINT + " no-repeat center/contain;opacity:0}" +
    ".lv.lvdone .lvh::before,.lv.lvdone .lvh::after,.cmp.lvl::before,.cmp.lvl::after{content:'';position:absolute;top:-14px;width:11px;height:11px;background:" + PETAL1 + " no-repeat center/contain;pointer-events:none;opacity:0}" +
    ".lv.lvdone .lvh::before,.cmp.lvl::before{left:22%}.lv.lvdone .lvh::after,.cmp.lvl::after{left:68%;width:9px;height:9px}" +
    ".cmp.lvl{overflow:hidden}" +
    "@media (prefers-reduced-motion:no-preference){" +
    ".lv.lvdone{animation:fl-glow 2.8s ease-in-out infinite}" +
    ".lv.lvdone .twk,.cmp.lvl .twk{animation:fl-twk 2.6s ease-in-out infinite}" +
    ".lv.lvdone .twk::after,.cmp.lvl .twk::after{animation:fl-glint 2.6s ease-in-out infinite;animation-delay:inherit}" +
    ".lv.lvdone .lvh::before,.cmp.lvl::before{animation:fl-fall 4.2s linear infinite}" +
    ".lv.lvdone .lvh::after,.cmp.lvl::after{animation:fl-fall2 5.4s linear 1.6s infinite}}" +
    "@keyframes fl-glow{0%,100%{box-shadow:0 0 0 1px #f29ac0,0 0 10px rgba(255,140,190,.35)}50%{box-shadow:0 0 0 1px #ff8fbf,0 0 24px rgba(255,150,200,.75),0 0 40px rgba(255,215,120,.25)}}" +
    "@keyframes fl-twk{0%,100%{transform:scale(.62) rotate(-20deg);opacity:.6}45%{transform:scale(1.08) rotate(25deg);opacity:1}60%{transform:scale(1) rotate(32deg);opacity:1}}" +
    "@keyframes fl-glint{0%,35%,70%,100%{opacity:0;transform:scale(.2) rotate(0)}50%{opacity:1;transform:scale(1) rotate(45deg)}}" +
    "@keyframes fl-fall{0%{transform:translate(0,0) rotate(0);opacity:0}10%{opacity:.95}50%{transform:translate(-14px,40px) rotate(160deg) scaleX(.5)}90%{opacity:.9}100%{transform:translate(8px,84px) rotate(330deg);opacity:0}}" +
    "@keyframes fl-fall2{0%{transform:translate(0,0) rotate(20deg);opacity:0}12%{opacity:.85}50%{transform:translate(12px,42px) rotate(-140deg) scaleX(.45)}88%{opacity:.8}100%{transform:translate(-10px,86px) rotate(-300deg);opacity:0}}" +
    ".lvup .bg{background:radial-gradient(circle at 50% 45%,rgba(255,190,220,.62),rgba(255,130,180,.22) 40%,rgba(30,12,30,.35) 75%)}" +
    ".lvup .ring{border-color:#ffc6dc;box-shadow:0 0 30px #ff9cc2,inset 0 0 20px #ffb3cf}.lvup .ring.r2{border-color:#fff0b3;box-shadow:0 0 30px #ffe27a}" +
    ".lvup .box{border-color:#ffb3cf;box-shadow:0 0 0 6px rgba(255,170,205,.28),0 0 44px rgba(255,140,190,.75),0 18px 40px rgba(0,0,0,.35)}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  // ---- Level 完成の演出（levelUp が使う）。絵は一度だけ小さな canvas にかいておき、それを回したり縮めたりしてかく ----
  var SPR = null;
  function sprites() {
    if (SPR) return SPR;
    SPR = { b: [], p: [], g: null };
    function mk(sz, fn) { var c = document.createElement("canvas"); c.width = c.height = sz; var x = c.getContext("2d"); x.translate(sz / 2, sz / 2); fn(x, sz / 2); return c; }
    function petal(x, r, c1, c2) {
      var g = x.createRadialGradient(0, 0, 0, 0, 0, r); g.addColorStop(0.12, "#ffffff"); g.addColorStop(0.55, c1); g.addColorStop(1, c2);
      x.fillStyle = g; x.beginPath(); x.moveTo(0, 0);
      x.bezierCurveTo(-r * 0.38, -r * 0.2, -r * 0.52, -r * 0.69, -r * 0.18, -r * 0.99); x.lineTo(0, -r * 0.84); x.lineTo(r * 0.18, -r * 0.99);
      x.bezierCurveTo(r * 0.52, -r * 0.69, r * 0.38, -r * 0.2, 0, 0); x.fill();
    }
    [["#ffc6dc", "#ff7fae"], ["#ffe0ec", "#ff9cc2"], ["#ffd9e6", "#f0609a"], ["#fff1f6", "#ffb3cf"], ["#fff4cf", "#ffc93c"]].forEach(function (c) {
      SPR.b.push(mk(64, function (x, R) {
        var r = R * 0.95;
        for (var i = 0; i < 5; i++) { x.save(); x.rotate(i * Math.PI * 2 / 5); petal(x, r, c[0], c[1]); x.restore(); }
        x.fillStyle = "#ffe27a"; x.beginPath(); x.arc(0, 0, r * 0.16, 0, 7); x.fill();
        x.fillStyle = "#ffbf1f"; for (i = 0; i < 5; i++) { var a = (i + 0.5) * Math.PI * 2 / 5 - Math.PI / 2; x.beginPath(); x.arc(Math.cos(a) * r * 0.29, Math.sin(a) * r * 0.29, r * 0.07, 0, 7); x.fill(); }
      }));
      SPR.p.push(mk(48, function (x, R) { x.translate(0, R * 0.48); petal(x, R * 0.95, c[0], c[1]); }));
    });
    SPR.g = mk(48, function (x, R) {
      var g = x.createRadialGradient(0, 0, 0, 0, 0, R); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(0.25, "rgba(255,240,250,.7)"); g.addColorStop(1, "rgba(255,200,230,0)");
      x.fillStyle = g; x.beginPath(); x.arc(0, 0, R, 0, 7); x.fill();
      x.fillStyle = "#fff"; x.beginPath(); x.moveTo(0, -R); x.quadraticCurveTo(R * 0.08, -R * 0.08, R, 0); x.quadraticCurveTo(R * 0.08, R * 0.08, 0, R); x.quadraticCurveTo(-R * 0.08, R * 0.08, -R, 0); x.quadraticCurveTo(-R * 0.08, -R * 0.08, 0, -R); x.fill();
    });
    return SPR;
  }
  function pick(a) { return a[Math.floor(Math.random() * a.length)]; }
  function make(kind, x, y, vx, vy, r) {
    return { k: kind, x: x, y: y, vx: vx, vy: vy, r: r, life: 1, dec: kind === 2 ? 0.016 + Math.random() * 0.012 : 0.0055 + Math.random() * 0.004,
      rot: Math.random() * 6.3, vr: (Math.random() - 0.5) * (kind === 1 ? 0.16 : 0.07), ph: Math.random() * 6.3, vp: 0.05 + Math.random() * 0.06,
      im: kind === 2 ? 0 : Math.floor(Math.random() * 5) };
  }
  window.EikenLevelFx = {
    own: true,
    // ぱっと広がる：花・花びら・光のつぶ
    burst: function (x, y, n, v0, sz) {
      sprites(); var out = [];
      for (var i = 0; i < n; i++) {
        var a = (i / n) * Math.PI * 2 + Math.random() * 0.2, v = v0 * (0.45 + Math.random() * 0.7), u = Math.random();
        var kind = u < 0.5 ? 0 : u < 0.78 ? 1 : 2;
        out.push(make(kind, x, y, Math.cos(a) * v, Math.sin(a) * v, sz * (kind === 0 ? 1.5 : kind === 1 ? 1.05 : 1.1) * (0.7 + Math.random() * 0.6)));
      }
      return out;
    },
    // 上から花びらがひらひら降る（はじめの3秒）
    rain: function (W, H, age, dt) {
      var out = [];
      if (age < 3200 && Math.random() < 0.9 * dt) out.push(make(Math.random() < 0.75 ? 1 : 0, Math.random() * W, -20, (Math.random() - 0.5) * 0.6, 0.8 + Math.random() * 0.9, 5 + Math.random() * 5));
      return out;
    },
    step: function (p, dt) {
      var drag = Math.pow(p.k === 2 ? 0.94 : 0.955, dt);
      p.vx *= drag; p.vy = p.vy * drag + (p.k === 2 ? 0.012 : 0.03) * dt;
      if (p.vy > 2.2) p.vy = 2.2;   // 花びらはゆっくり落ちる
      p.ph += p.vp * dt; p.x += p.vx * dt + Math.sin(p.ph) * 0.6 * dt; p.y += p.vy * dt; p.rot += p.vr * dt; p.life -= p.dec * dt;
    },
    draw: function (ctx, p) {
      var S = sprites(), a = Math.max(0, Math.min(1, p.life * 1.6)), im, s;
      ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.rot);
      if (p.k === 2) {
        ctx.globalCompositeOperation = "lighter"; ctx.globalAlpha = a * (0.55 + 0.45 * Math.sin(p.ph * 3)); im = S.g; s = p.r * 2.2;
      } else {
        ctx.globalAlpha = a; im = p.k === 0 ? S.b[p.im] : S.p[p.im]; s = p.r * 2;
        ctx.scale(1, p.k === 1 ? 0.35 + 0.65 * Math.abs(Math.cos(p.ph)) : 0.8 + 0.2 * Math.abs(Math.cos(p.ph * 0.7)));   // ひらひら裏返る
      }
      ctx.drawImage(im, -s / 2, -s / 2, s, s);
      ctx.restore();
    }
  };
})();
