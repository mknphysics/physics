/* 英単語ゲーム（4択）：コンボの段（eiken-level.js の COMBO_AT と同じ数）に届いたときの演出。
   段が上がるほど派手になる。5・10 は小さく、1000 と 10000 は思いきり。倍率の数字は出さない（隠し）。
   紙吹雪は級のテーマ：準2級＝卵・ひよこ、2級＝フクロウの羽、準1級＝花びら、1級・YSHK＝星・流れ星。
   使い方：quiz の comboFx から EikenComboFx.fire(n, { tone: tone か null, ctx: audioCtx })。段でなければ false を返す。 */
(function () {
  var AT = [5, 10, 30, 50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 2000, 3000, 5000, 7000, 10000];
  var m = /eiken-(p2|2|pre1|1|yshk)-/.exec(location.pathname), G = m ? m[1] : "pre1";

  // 級ごとの紙吹雪（e：絵文字、s：CSSでえがく形）と光の色
  var TH = {
    p2:   { e: ["🥚", "🐣", "🐤", "🐥"], s: "egg", col: ["#fde68a", "#fcd34d", "#fff7d6", "#fdba74"], glow: "255,214,90" },
    "2":  { e: ["🪶"], s: "feather", col: ["#c7d2fe", "#93c5fd", "#e0e7ff", "#fde68a"], glow: "150,180,255" },
    pre1: { e: ["🌸", "🌷", "🌼"], s: "petal", col: ["#fbcfe8", "#f9a8d4", "#fda4af", "#fff1f2"], glow: "255,150,200" },
    "1":  { e: [], s: "star", col: ["#fff7c2", "#ffffff", "#bfdbfe", "#c4b5fd"], glow: "170,190,255" },
    yshk: { e: [], s: "star", col: ["#ffffff", "#fecaca", "#f87171", "#dc2626"], glow: "230,40,60" }
  }[G];
  var STAR_THEME = TH.s === "star";

  var css =
    ".cbz{position:fixed;inset:0;z-index:73;pointer-events:none;overflow:hidden;display:flex;align-items:center;justify-content:center}" +
    ".cbz .zfl{position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,rgba(var(--g),.55),rgba(var(--g),.18) 40%,transparent 72%);opacity:0;animation:zfl var(--T) ease-out forwards}" +
    ".cbz.t3 .zfl,.cbz.t4 .zfl{background:radial-gradient(circle at 50% 42%,rgba(255,255,255,.95),rgba(var(--g),.55) 30%,rgba(var(--g),.15) 60%,transparent 80%)}" +
    ".cbz .zry{position:absolute;left:50%;top:42%;width:170vmax;height:170vmax;margin:-85vmax 0 0 -85vmax;border-radius:50%;background:repeating-conic-gradient(rgba(255,255,255,.0) 0 7deg,rgba(255,240,180,.38) 9deg 12deg,rgba(255,255,255,0) 14deg 20deg);-webkit-mask-image:radial-gradient(circle,#000 8%,transparent 55%);mask-image:radial-gradient(circle,#000 8%,transparent 55%);opacity:0;animation:zry var(--T) ease-out forwards}" +
    ".cbz.t4 .zry{background:repeating-conic-gradient(rgba(255,80,80,.45) 0 6deg,rgba(255,200,60,.45) 6deg 12deg,rgba(80,220,140,.45) 12deg 18deg,rgba(60,180,255,.45) 18deg 24deg,rgba(170,90,255,.45) 24deg 30deg)}" +
    ".cbz .zrg{position:absolute;left:50%;top:42%;width:60px;height:60px;margin:-30px 0 0 -30px;border-radius:50%;border:4px solid rgba(var(--g),1);box-shadow:0 0 16px rgba(var(--g),1);opacity:0;animation:zrg 1s ease-out forwards;animation-delay:var(--w,0s)}" +
    ".cbz .ztx{position:absolute;left:0;right:0;top:42%;transform:translateY(-50%);text-align:center;font-family:Inter,'Noto Sans JP',sans-serif;font-weight:900;font-style:italic;line-height:1;white-space:nowrap}" +
    ".cbz .ztx span{display:inline-block;animation:ztx var(--T) cubic-bezier(.2,1.5,.4,1) forwards}" +
    ".cbz .ztx small{display:block;font-size:.4em;letter-spacing:.08em;margin-top:.12em}" +
    ".cbz.t0 .ztx{font-size:clamp(1.7rem,8vw,2.4rem);color:#f97316;text-shadow:0 2px 0 #fff,0 0 10px rgba(249,115,22,.6)}" +
    ".cbz.t1 .ztx{font-size:clamp(2.2rem,11vw,3.4rem)}" +
    ".cbz.t1 .ztx span{background:linear-gradient(90deg,#f59e0b,#ef4444,#a855f7,#3b82f6);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 2px 0 rgba(255,255,255,.9)) drop-shadow(0 0 8px rgba(239,68,68,.5))}" +
    ".cbz.t2 .ztx{font-size:clamp(2.8rem,14vw,5rem)}" +
    ".cbz.t2 .ztx span,.cbz.t4 .ztx span{background:linear-gradient(90deg,#ff4d4d,#ffb300,#ffe14d,#3ddc84,#38bdf8,#a855f7,#ff4d4d);background-size:200% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 6px rgba(255,210,60,.95)) drop-shadow(0 3px 0 rgba(0,0,0,.35));animation:ztx var(--T) cubic-bezier(.2,1.5,.4,1) forwards,zrain .9s linear infinite}" +
    ".cbz.t3 .ztx{font-size:clamp(3.4rem,18vw,6.6rem)}" +
    ".cbz.t3 .ztx span{background:linear-gradient(100deg,#8a5a00 0%,#ffd54a 22%,#fff8d0 32%,#ffc107 44%,#b77900 60%,#ffe680 78%,#8a5a00 100%);background-size:250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 10px rgba(255,200,40,1)) drop-shadow(0 4px 0 rgba(90,50,0,.5));animation:ztx var(--T) cubic-bezier(.2,1.5,.4,1) forwards,zrain 1.2s linear infinite}" +
    ".cbz.t4 .ztx{font-size:clamp(3.2rem,19vw,7.2rem)}" +
    ".cbz.t4 .ztx span{filter:drop-shadow(0 0 4px #fff) drop-shadow(0 0 14px rgba(255,120,220,1)) drop-shadow(0 4px 0 rgba(0,0,0,.4))}" +
    ".cbz i{position:absolute;left:var(--l);top:var(--t);font-style:normal;line-height:1;opacity:0;will-change:transform;animation:var(--an) var(--du) var(--ea,cubic-bezier(.15,.7,.3,1)) forwards;animation-delay:var(--w,0s)}" +
    ".cbz i.dot{width:7px;height:7px;margin:-3.5px 0 0 -3.5px;border-radius:50%;background:var(--c);box-shadow:0 0 7px var(--c)}" +
    ".cbz i.egg{width:12px;height:15px;margin:-7px 0 0 -6px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:radial-gradient(circle at 35% 30%,#fff,var(--c) 70%);box-shadow:0 1px 2px rgba(0,0,0,.15)}" +
    ".cbz i.feather{width:9px;height:24px;margin:-12px 0 0 -4px;border-radius:50% 50% 50% 50%/80% 80% 20% 20%;background:linear-gradient(90deg,var(--c) 0 46%,rgba(80,90,140,.6) 47% 53%,var(--c) 54%);opacity:.95}" +
    ".cbz i.petal{width:13px;height:11px;margin:-5px 0 0 -6px;border-radius:0 100% 0 100%;background:linear-gradient(135deg,#fff,var(--c) 60%)}" +
    ".cbz i.star{color:var(--c);font-size:var(--fs,16px);text-shadow:0 0 8px var(--c),0 0 2px #fff}" +
    ".cbz i.emo{font-size:var(--fs,22px)}" +
    ".cbz i.shoot{width:110px;height:3px;margin:-1.5px 0 0 0;border-radius:3px;background:linear-gradient(90deg,transparent,rgba(var(--g),.7) 60%,#fff);box-shadow:0 0 8px #fff;transform-origin:right center}" +
    "@keyframes zfl{0%{opacity:0}10%{opacity:1}100%{opacity:0}}" +
    "@keyframes zry{0%{opacity:0;transform:rotate(0) scale(.6)}15%{opacity:1}100%{opacity:0;transform:rotate(60deg) scale(1.1)}}" +
    "@keyframes zrg{0%{transform:scale(.2);opacity:1}100%{transform:scale(10);opacity:0}}" +
    "@keyframes ztx{0%{transform:scale(.2) rotate(-12deg);opacity:0}16%{transform:scale(1.15) rotate(3deg);opacity:1}28%{transform:scale(1) rotate(0)}82%{transform:scale(1.04);opacity:1}100%{transform:scale(1.25);opacity:0}}" +
    "@keyframes zrain{to{background-position:-200% 0}}" +
    "@keyframes zburst{0%{transform:translate(0,0) rotate(0) scale(1);opacity:1}100%{transform:translate(var(--x),var(--y)) rotate(var(--rt,360deg)) scale(.5);opacity:0}}" +
    "@keyframes zfall{0%{transform:translate(0,-6vh) rotate(0);opacity:0}8%{opacity:1}50%{transform:translate(var(--x),52vh) rotate(calc(var(--rt,360deg) * .5))}85%{opacity:1}100%{transform:translate(calc(var(--x) * -.4),112vh) rotate(var(--rt,360deg));opacity:0}}" +
    "@keyframes zshoot{0%{transform:translate(0,0) rotate(var(--ang));opacity:0}10%{opacity:1}100%{transform:translate(var(--x),var(--y)) rotate(var(--ang));opacity:0}}" +
    "@keyframes zshake{0%,100%{transform:translate(0,0)}15%{transform:translate(-6px,3px)}30%{transform:translate(5px,-4px)}45%{transform:translate(-4px,-2px)}60%{transform:translate(3px,4px)}80%{transform:translate(-2px,1px)}}" +
    "body.cbzshake{animation:zshake .45s ease-out}" +
    ".combo.c1000 .cbt{background:linear-gradient(100deg,#8a5a00 0%,#ffd54a 22%,#fff8d0 32%,#ffc107 44%,#b77900 60%,#ffe680 78%,#8a5a00 100%);background-size:250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 4px rgba(255,200,40,1)) drop-shadow(0 0 12px rgba(255,170,0,.7))}" +
    ".combo.c1000.lg{font-size:1.5rem}" +
    ".combo.c10000 .cbt{background:linear-gradient(90deg,#ff4d4d,#ffb300,#ffe14d,#3ddc84,#38bdf8,#a855f7,#ff4d4d);background-size:200% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 3px #fff) drop-shadow(0 0 10px rgba(255,120,220,1)) drop-shadow(0 0 18px rgba(120,200,255,.8));animation:combobeat var(--d,1.3s) ease-in-out infinite,cbrain .7s linear infinite}" +
    ".combo.c10000.lg{font-size:1.65rem}" +
    "@media (prefers-reduced-motion:reduce){.cbz i,.cbz .zry,.cbz .zrg{display:none}.cbz .ztx span{animation:zfl var(--T) ease-out forwards!important}body.cbzshake{animation:none}}";
  var sty = document.createElement("style"); sty.textContent = css; (document.head || document.documentElement).appendChild(sty);

  function R(a, b) { return a + Math.random() * (b - a); }
  function pick(a) { return a[Math.floor(Math.random() * a.length)]; }
  // 紙吹雪1つ。emoji を混ぜるかは級しだい
  function piece(cls, extra) {
    var col = pick(TH.col), h = "", c = cls;
    if (cls === "theme") {
      if (STAR_THEME) { c = "star"; h = Math.random() < 0.6 ? "✦" : "★"; extra += ";--fs:" + R(12, 24).toFixed(0) + "px"; }
      else if (TH.e.length && Math.random() < 0.45) { c = "emo"; h = pick(TH.e); extra += ";--fs:" + R(18, 28).toFixed(0) + "px"; }
      else c = TH.s;
    }
    return '<i class="' + c + '" style="--c:' + col + ";" + extra + '">' + h + "</i>";
  }

  // 段（0〜18）→ 見た目の強さ（t0〜t4）
  function tierOf(L) { return L <= 1 ? 0 : L <= 3 ? 1 : L <= 12 ? 2 : L <= 17 ? 3 : 4; }

  function fire(n, o) {
    var L = AT.indexOf(n); if (L < 0) return false;
    o = o || {};
    var t = tierOf(L), T = [1.0, 1.4, 1.9, 2.6, 3.3][t];
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var h = "";
    if (t >= 1) h += '<div class="zfl"></div>';
    if (t >= 3) h += '<div class="zry"></div>';
    var rings = [0, 1, 2, 3, 4][t];
    for (var r = 0; r < rings; r++) h += '<div class="zrg" style="--w:' + (r * 0.16).toFixed(2) + 's"></div>';
    if (!reduce) {
      // まん中から飛び散る
      var nb = [6, 14, 26, 40, 60][t], sp = [70, 130, 190, 240, 280][t];
      for (var k = 0; k < nb; k++) {
        var a = Math.PI * 2 * k / nb + R(0, 0.4), d = sp * R(0.55, 1.1);
        var ex = "--l:50%;--t:42%;--an:zburst;--du:" + R(0.8, 1.3).toFixed(2) + "s;--x:" + (Math.cos(a) * d).toFixed(0) + "px;--y:" + (Math.sin(a) * d).toFixed(0) + "px;--rt:" + R(-540, 540).toFixed(0) + "deg;--w:" + R(0, 0.12).toFixed(2) + "s";
        h += piece(t === 0 || k % 2 ? "dot" : "theme", ex);
      }
      // 上から降る（30コンボから。段が上がるほど多く・長く）
      var nf = t < 1 ? 0 : t === 1 ? 8 : t === 2 ? 18 + (L - 4) * 3 : t === 3 ? 50 + (L - 13) * 8 : 110;
      for (var f = 0; f < nf; f++) {
        var ex2 = "--l:" + R(-2, 100).toFixed(1) + "%;--t:0;--an:zfall;--ea:linear;--du:" + R(T * 0.65, T * 0.95).toFixed(2) + "s;--x:" + R(-40, 40).toFixed(0) + "px;--rt:" + R(-720, 720).toFixed(0) + "deg;--w:" + R(0, T * 0.3).toFixed(2) + "s";
        h += piece("theme", ex2);
      }
      // 星の級は流れ星（100コンボから）
      if (STAR_THEME && t >= 2) {
        var ns = t === 2 ? 3 : t === 3 ? 7 : 12;
        for (var s = 0; s < ns; s++) {
          var ang = R(18, 38), dist = R(500, 900), rad = ang * Math.PI / 180;
          h += '<i class="shoot" style="--l:' + R(-30, 70).toFixed(0) + "%;--t:" + R(-10, 40).toFixed(0) + "%;--an:zshoot;--ea:ease-in;--du:" + R(0.6, 1).toFixed(2) + "s;--ang:" + ang.toFixed(0) + "deg;--x:" + (Math.cos(rad) * dist).toFixed(0) + "px;--y:" + (Math.sin(rad) * dist).toFixed(0) + "px;--w:" + R(0, T * 0.6).toFixed(2) + 's"></i>';
        }
      }
    }
    h += '<div class="ztx"><span>' + n + "<small>COMBO!!</small></span></div>";
    var old = document.querySelector(".cbz"); if (old) old.remove();
    var old100 = document.querySelector(".cb100"); if (old100) old100.remove();
    var ov = document.createElement("div");
    ov.className = "cbz t" + t; ov.style.cssText = "--T:" + T + "s;--g:" + TH.glow;
    ov.innerHTML = h; document.body.appendChild(ov);
    setTimeout(function () { ov.remove(); }, T * 1000 + 600);
    if (t >= 3 && !reduce) { document.body.classList.remove("cbzshake"); void document.body.offsetWidth; document.body.classList.add("cbzshake"); setTimeout(function () { document.body.classList.remove("cbzshake"); }, 500); }
    if (o.tone && o.ctx) sound(t, o.tone, o.ctx());
    return true;
  }

  // 音：段が上がるほど音が多く・高く・長く
  function sound(t, tone, c) {
    if (!c) return;
    var t0 = c.currentTime + 0.02;
    if (t === 0) { [1046.5, 1568].forEach(function (f, k) { tone(f, t0 + 0.07 * k, 0.22, "triangle", 0.1); }); return; }
    if (t === 1) { [783.99, 1046.5, 1318.5, 1568].forEach(function (f, k) { tone(f, t0 + 0.06 * k, 0.28, "triangle", 0.11); }); tone(2093, t0 + 0.3, 0.6, "sine", 0.05); return; }
    if (t === 2) {
      [523.25, 659.25, 783.99, 1046.5, 1318.5, 1568, 2093].forEach(function (f, k) { tone(f, t0 + 0.06 * k, 0.35, "triangle", 0.12); });
      [1046.5, 1318.5, 1568, 2093].forEach(function (f) { tone(f, t0 + 0.45, 1.1, "sine", 0.06); });
      [2637, 3136, 3520, 4186].forEach(function (f, k) { tone(f, t0 + 0.55 + 0.09 * k, 0.25, "sine", 0.035); });
      return;
    }
    // 1000〜：ファンファーレ（ド・ド・ド・ドー → 和音）＋キラキラ
    var fan = [[523.25, 0, 0.12], [523.25, 0.14, 0.12], [523.25, 0.28, 0.12], [698.46, 0.42, 0.5], [783.99, 0.95, 0.14], [880, 1.1, 0.14], [1046.5, 1.25, 1.2]];
    fan.forEach(function (x) { tone(x[0], t0 + x[1], x[2] + 0.05, "square", 0.05); tone(x[0] * 2, t0 + x[1], x[2] + 0.05, "triangle", 0.07); });
    [523.25, 659.25, 783.99, 1046.5, 1318.5].forEach(function (f) { tone(f, t0 + 1.25, 1.6, "sine", 0.05); });
    var sp = t === 4 ? 16 : 8;
    for (var k = 0; k < sp; k++) tone([2093, 2637, 3136, 3520, 4186][k % 5], t0 + 1.3 + 0.08 * k, 0.25, "sine", 0.03);
    if (t === 4) [261.63, 392, 523.25].forEach(function (f) { tone(f, t0 + 1.25, 2, "triangle", 0.06); });
  }

  // コンボ数の文字の色（1000から金、10000から虹＋強い光）。quiz の comboCls に足す
  function cls(n) { return n >= 10000 ? " c1000 c10000" : n >= 1000 ? " c1000" : ""; }

  window.EikenComboFx = { fire: fire, cls: cls, AT: AT };
})();
