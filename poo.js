// =============================================
//  サイト全体の「うんちまみれ」（かくし要素。サイトにも更新内容にも説明は書かない）
//  英単語ゲームで4問続けてまちがえると、この端末の記録（localStorage）に印がつき、
//  どのページを開いても画面がうんちまみれになる。花畑を1つ完成させると印が消えて元にもどる。
//  ・印をつける／消すのは英単語ゲーム（english/eiken-pre1-quiz.html）。読みこむのは gate.js。
//  ・うんちの層は pointer-events:none なので、下のボタンやリンクはそのまま押せる。
//  ・時間制限（7・8・9・10分のどれか、due の L）：印がついてからその時間内に花畑を1つ完成させないと、その級の花畑がまるごとうんちになる（全滅）。
//    のこり時間は physics-hp-poo-due（{t: はじまった時刻, k: 級の記録の名前, m: 問題の形}）から出し、画面の上に小さく出す。
//    全滅させるのは英単語ゲームの側（pooDoomCheck）。ここは時計を出すだけ。
//    のこり1分で画面のふちが赤く脈打ち、のこり10秒は大きな数字でカウントダウンする。
// =============================================
(function () {
  if (window.PooCurse) return;
  var KEY = "physics-hp-poo", ID = "poo-curse", DUE = "physics-hp-poo-due", LIMIT = 420000, TID = ID + "-timer", MID = ID + "-mission", AID = ID + "-alarm", CID = ID + "-count";
  var SVG = "data:image/svg+xml," + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">' +
    '<path d="M4.2 17.4c-1.6 0-2.2-1.9-.8-2.7-.9-1.5.4-3 1.9-2.6-.3-1.6 1.1-2.6 2.5-2.2.1-1.3 1.2-2.3 2.6-2.8.6-.2.7.6.4 1-.4.5-.2 1 .4 1.1 1.6.2 2.6 1.3 2.5 2.6 1.5-.2 2.6 1 2.2 2.4 1.4.6 1.2 3.2-.9 3.2z" fill="#8a5a2b"/>' +
    '<path d="M5 14.6q5 1.3 10 0M5.8 12.2q4.2 1 8.4 0" stroke="#6b4220" stroke-width=".7" fill="none" stroke-linecap="round"/>' +
    '<circle cx="7.9" cy="14.9" r="1.05" fill="#fff"/><circle cx="12.1" cy="14.9" r="1.05" fill="#fff"/><circle cx="8.1" cy="15.05" r=".55" fill="#2a1a0c"/><circle cx="12.3" cy="15.05" r=".55" fill="#2a1a0c"/>' +
    '<path d="M9.1 16.4q.9.7 1.8 0" stroke="#2a1a0c" stroke-width=".6" fill="none" stroke-linecap="round"/><ellipse cx="7.6" cy="11.3" rx="1" ry=".45" fill="#b07a45" opacity=".8"/></svg>');
  // 水の波がしら（よこ向き・たて向き）と、うずのすじ
  var CREST = "data:image/svg+xml," + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 50 90" preserveAspectRatio="none"><path d="M0 0H18C44 6 52 30 30 45C52 60 44 84 18 90H0Z" fill="#bfe6ff" fill-opacity=".9"/><path d="M0 4H14C34 10 38 30 22 45C38 60 34 80 14 86H0Z" fill="#fff" fill-opacity=".95"/><circle cx="36" cy="22" r="4" fill="#fff"/><circle cx="40" cy="66" r="3" fill="#fff"/></svg>');
  var CRESTB = "data:image/svg+xml," + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 90 50" preserveAspectRatio="none"><path d="M0 0V18C6 44 30 52 45 30C60 52 84 44 90 18V0Z" fill="#bfe6ff" fill-opacity=".9"/><path d="M4 0V14C10 34 30 38 45 22C60 38 80 34 86 14V0Z" fill="#fff" fill-opacity=".95"/><circle cx="22" cy="36" r="4" fill="#fff"/><circle cx="66" cy="40" r="3" fill="#fff"/></svg>');
  var SPIRAL = (function () {
    var g = "", n = 7, a, k, t, r, th, d;
    for (a = 0; a < n; a++) {
      d = "";
      for (k = 0; k <= 40; k++) { t = k / 40; r = 5 + 95 * t; th = a * 2 * Math.PI / n - t * 2.6 * Math.PI; d += (k ? "L" : "M") + (r * Math.cos(th)).toFixed(1) + " " + (r * Math.sin(th)).toFixed(1); }
      g += '<path d="' + d + '" stroke-width="' + (3 + a % 3) + '"/>';
    }
    return "data:image/svg+xml," + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-100 -100 200 200"><g fill="none" stroke="#fff" stroke-linecap="round" stroke-opacity=".55">' + g + "</g></svg>");
  })();
  var CSS =
    "#" + ID + "{position:fixed;inset:0;z-index:2147483000;pointer-events:none;overflow:hidden;contain:strict;box-shadow:inset 0 0 70px rgba(122,82,34,.42),inset 0 -40px 60px rgba(122,82,34,.3)}" +
    "#" + ID + " *{pointer-events:none}" +
    "#" + ID + " i{position:absolute;display:block;background:url(\"" + SVG + "\") center/contain no-repeat;font-style:normal}" +
    "#" + ID + " .f{top:-70px;opacity:.92}" +
    "#" + ID + " .f b{position:absolute;inset:0;background:inherit}" +
    "#" + ID + " .p{bottom:-6px;transform-origin:50% 100%}" +
    "#" + ID + " .t{top:-8px;transform:rotate(180deg)}" +
    "#" + ID + " .l{left:-8px;transform:rotate(90deg)}" +
    "#" + ID + " .r{right:-8px;transform:rotate(-90deg)}" +
    "#" + ID + " .s{opacity:.5}" +
    "#" + ID + " .s u{position:absolute;left:50%;top:-6px;text-decoration:none;font:700 13px/1 sans-serif;color:#7a5222;opacity:0}" +
    "#" + ID + " .s u:nth-child(2){left:22%}#" + ID + " .s u:nth-child(3){left:76%}" +
    "#" + ID + " .roll{bottom:26px;left:-90px;width:64px;height:64px}" +
    "#" + ID + ".out{transition:opacity .9s ease,transform .9s ease;opacity:0;transform:translateY(-6%)}" +
    "@media (prefers-reduced-motion:no-preference){" +
      "#" + ID + " .f{animation:pcfall linear infinite}" +
      "#" + ID + " .f b{animation:pcspin 2.4s ease-in-out infinite alternate}" +
      "#" + ID + " .p{animation:pcsquish 1.5s ease-in-out infinite}" +
      "#" + ID + " .t{animation:pcdangle 2.2s ease-in-out infinite}" +
      "#" + ID + " .l{animation:pcpeekl 2.6s ease-in-out infinite}" +
      "#" + ID + " .r{animation:pcpeekr 2.6s ease-in-out infinite}" +
      "#" + ID + " .s{animation:pcpulse 3.2s ease-in-out infinite}" +
      "#" + ID + " .s u{animation:pcstink 2.4s ease-out infinite}" +
      "#" + ID + " .s u:nth-child(2){animation-delay:.8s}#" + ID + " .s u:nth-child(3){animation-delay:1.6s}" +
      "#" + ID + " .roll{animation:pcroll 13s linear infinite}" +
      "#" + ID + ".in .p,#" + ID + ".in .t,#" + ID + ".in .l,#" + ID + ".in .r,#" + ID + ".in .s{animation-name:pcpop;animation-duration:.6s;animation-iteration-count:1;animation-timing-function:cubic-bezier(.3,1.7,.5,1);animation-fill-mode:both}" +
    "}" +
    "@keyframes pcfall{from{transform:translate3d(0,0,0)}to{transform:translate3d(var(--dx,0),calc(100vh + 140px),0)}}" +
    "@keyframes pcspin{from{transform:rotate(-22deg) scale(.96)}to{transform:rotate(22deg) scale(1.06)}}" +
    "@keyframes pcsquish{0%,100%{transform:scale(1,1)}40%{transform:scale(1.1,.86)}70%{transform:scale(.94,1.1) translateY(-5px)}}" +
    "@keyframes pcdangle{0%,100%{transform:rotate(180deg) translateY(0)}50%{transform:rotate(180deg) translateY(-9px) scale(1.05,.95)}}" +
    "@keyframes pcpeekl{0%,100%{transform:rotate(90deg) translateY(0)}50%{transform:rotate(90deg) translateY(-10px)}}" +
    "@keyframes pcpeekr{0%,100%{transform:rotate(-90deg) translateY(0)}50%{transform:rotate(-90deg) translateY(-10px)}}" +
    "@keyframes pcpulse{0%,100%{transform:scale(1) rotate(-6deg)}50%{transform:scale(1.14) rotate(7deg)}}" +
    "@keyframes pcstink{0%{opacity:0;transform:translateY(0) scaleY(.6)}25%{opacity:.75}100%{opacity:0;transform:translateY(-26px) scaleY(1.2)}}" +
    "@keyframes pcroll{0%{transform:translateX(0) rotate(0)}45%,100%{transform:translateX(calc(100vw + 180px)) rotate(1080deg)}}" +
    "@keyframes pcpop{from{opacity:0;scale:.2}to{scale:1}}" +
    "#" + ID + " .d{top:-110px;animation:pcdump cubic-bezier(.5,0,.9,.6) both}" +
    "@keyframes pcdump{from{transform:translate3d(0,0,0) rotate(0)}to{transform:translate3d(var(--dx,0),calc(100vh + 220px),0) rotate(var(--rt,90deg))}}" +
    "#" + ID + "-msg{position:fixed;inset:0;z-index:2147483001;display:flex;align-items:center;justify-content:center;padding:24px;background:radial-gradient(ellipse at center,rgba(20,4,4,.9),rgba(0,0,0,.97));opacity:0;transition:opacity .35s ease}" +
    "#" + ID + "-msg.on{opacity:1}" +
    "#" + ID + "-msg p{margin:0;max-width:16em;text-align:center;font:900 clamp(1.5rem,7.4vw,3rem)/1.6 'Hiragino Mincho ProN','Yu Mincho','Noto Serif JP',serif;letter-spacing:.08em;color:#fff3e6;text-shadow:0 0 18px rgba(255,60,30,.85),0 0 46px rgba(255,40,20,.6);opacity:0;transform:scale(1.25);transition:opacity .5s ease .25s,transform 1.6s cubic-bezier(.2,.8,.2,1) .25s}" +
    "#" + ID + "-msg.on p{opacity:1;transform:scale(1)}" +
    "#" + ID + "-msg.shake p{animation:pcshake .5s linear 2}" +
    // 7分タイマー：大きめ・おどろおどろしい（黒っぽい血の色、赤く光る明朝の数字、下から血がしたたる、ときどきチラつく）
    "#" + TID + "{position:fixed;top:8px;left:50%;transform:translateX(-50%);z-index:2147483000;pointer-events:none;display:flex;align-items:center;gap:8px;padding:6px 16px 7px 10px;border-radius:12px;background:radial-gradient(ellipse at 50% 0%,#5e0b0b,#1c0303 72%);border:2px solid #7a0e0e;color:#ff4636;font:900 30px/1 'Hiragino Mincho ProN','Yu Mincho','Noto Serif JP',Georgia,serif;font-variant-numeric:tabular-nums;letter-spacing:.05em;text-shadow:0 0 6px #ff2a1a,0 0 18px rgba(255,30,10,.85);box-shadow:0 0 0 1px #000,0 5px 20px rgba(110,0,0,.8),0 0 34px rgba(200,0,0,.5),inset 0 0 16px rgba(0,0,0,.85)}" +
    "#" + TID + " i{display:block;width:30px;height:30px;background:url(\"" + SVG + "\") center/contain no-repeat;filter:drop-shadow(0 0 5px rgba(255,40,20,.95)) saturate(.7) brightness(.85)}" +
    "#" + TID + " em{font-style:normal;font-size:13px;line-height:1.15;letter-spacing:.14em;color:#ecc8b4;text-shadow:0 0 6px rgba(255,40,20,.95);text-align:center;white-space:nowrap}" +
    "#" + TID + " b{display:block;min-width:2.6em;text-align:center}" +
    "#" + TID + "::before,#" + TID + "::after{content:'';position:absolute;top:calc(100% - 1px);width:7px;height:4px;background:linear-gradient(#7a0e0e,#b3140f);border-radius:0 0 5px 5px}" +
    "#" + TID + "::before{left:20%}#" + TID + "::after{left:71%;width:5px}" +
    "#" + TID + ".hot{background:radial-gradient(ellipse at 50% 0%,#b10f0f,#3a0303 75%);border-color:#ff2a1a;color:#fff1ea;text-shadow:0 0 8px #ff2a1a,0 0 24px #ff1a0a,0 0 44px rgba(255,20,0,.8);box-shadow:0 0 0 1px #000,0 6px 26px rgba(160,0,0,.9),0 0 60px rgba(255,0,0,.65),inset 0 0 14px rgba(0,0,0,.7)}" +
    "@media (prefers-reduced-motion:no-preference){#" + TID + " b{animation:pcflick 4.3s linear infinite}#" + TID + "::before{animation:pcdrip 3.4s ease-in infinite}#" + TID + "::after{animation:pcdrip 4.6s ease-in 1.7s infinite}}" +
    "@keyframes pcflick{0%,90%,100%{opacity:1}91%{opacity:.3}92%{opacity:1}95%{opacity:.55}96%{opacity:1}}" +
    "@keyframes pcdrip{0%{height:3px;translate:0 0;opacity:1}68%{height:15px;translate:0 0;opacity:1}100%{height:12px;translate:0 26px;opacity:0}}" +
    // 時計はずっとバクバク脈打つ。のこりが少ないほど大きく速く（--a ふくらむ大きさ、--d 1回の長さ。clock() が決める）
    "@media (prefers-reduced-motion:no-preference){#" + TID + "{transform-origin:50% 50%;animation:pctick var(--d,1.4s) ease-in-out infinite}}" +
    // 時計の下のミッション（張り紙ふう）
    "#" + MID + "{position:fixed;top:62px;left:0;right:0;margin:0 auto;width:max-content;transform:rotate(-2deg);z-index:2147483000;pointer-events:none;max-width:92vw;box-sizing:border-box;padding:7px 18px;background:#f3e3c3;border:2px solid #6b3b17;border-radius:3px;color:#a3110b;font:900 clamp(12px,3.9vw,16px)/1.3 'Hiragino Mincho ProN','Yu Mincho','Noto Serif JP',serif;letter-spacing:.03em;text-align:center;box-shadow:0 4px 0 #6b3b17,0 8px 18px rgba(0,0,0,.35)}" +
    "#" + AID + "{position:fixed;inset:0;z-index:2147482999;pointer-events:none;box-shadow:inset 0 0 90px 12px rgba(229,72,77,.62);opacity:.6}" +
    "#" + CID + "{position:fixed;inset:0;z-index:2147483000;pointer-events:none;display:flex;align-items:center;justify-content:center;font:900 min(64vw,54vh)/1 Inter,system-ui,sans-serif;color:rgba(214,36,36,.36);-webkit-text-stroke:2px rgba(255,255,255,.4)}" +
    "#" + CID + " b{display:block}" +
    "@media (prefers-reduced-motion:no-preference){#" + AID + "{animation:pcalarm 1s ease-in-out infinite}#" + AID + ".fast{animation-duration:.5s}#" + CID + " b{animation:pccount .95s cubic-bezier(.2,.9,.3,1) both}}" +
    "@keyframes pcalarm{0%,100%{opacity:.12}50%{opacity:1}}" +
    "@keyframes pccount{0%{transform:scale(1.9);opacity:0}16%{opacity:1}100%{transform:scale(.8);opacity:.3}}" +
    "@keyframes pctick{0%,50%,100%{scale:1}10%{scale:calc(1 + var(--a,.06))}22%{scale:1}34%{scale:calc(1 + var(--a,.06) * .6)}}" +
    // 間に合ったとき：きれいな水でうんちを流す（flush）
    "#" + ID + " .fw{position:absolute;pointer-events:none;z-index:0}" +
    "#" + ID + " i{z-index:1}" +
    "#" + ID + " .fw-a{top:-5vh;bottom:-5vh;left:0;width:150vw;transform:translateX(-155vw);background:linear-gradient(90deg,rgba(150,215,255,0) 0%,rgba(140,210,255,.45) 14%,rgba(90,185,250,.62) 60%,rgba(120,205,255,.8) 88%,rgba(190,235,255,.9) 96.6%,rgba(190,235,255,0) 96.7%);animation:fwa 2.5s linear forwards}" +
    "#" + ID + " .fw-a::after{content:'';position:absolute;top:0;bottom:0;right:0;width:5%;min-width:46px;background:url(\"" + CREST + "\") 0 0/100% 90px repeat-y;animation:fwcrest .5s linear infinite}" +
    "@keyframes fwa{to{transform:translateX(105vw)}}" +
    "@keyframes fwcrest{to{background-position:0 90px}}" +
    "#" + ID + " .fw-b{left:-5vw;right:-5vw;top:0;height:140vh;transform:translateY(-145vh);background:linear-gradient(180deg,rgba(150,215,255,0) 0%,rgba(140,210,255,.45) 14%,rgba(90,185,250,.62) 60%,rgba(120,205,255,.8) 88%,rgba(190,235,255,.9) 96.6%,rgba(190,235,255,0) 96.7%);animation:fwb 2.1s linear forwards}" +
    "#" + ID + " .fw-b::before{content:'';position:absolute;inset:0 0 4% 0;background:repeating-linear-gradient(90deg,rgba(255,255,255,0) 0 22px,rgba(255,255,255,.22) 22px 25px,rgba(255,255,255,0) 25px 61px);-webkit-mask:linear-gradient(transparent,#000 40%);mask:linear-gradient(transparent,#000 40%)}" +
    "#" + ID + " .fw-b::after{content:'';position:absolute;left:0;right:0;bottom:0;height:3.5%;min-height:40px;background:url(\"" + CRESTB + "\") 0 0/90px 100% repeat-x;animation:fwcrestb .5s linear infinite}" +
    "@keyframes fwb{to{transform:translateY(105vh)}}" +
    "@keyframes fwcrestb{to{background-position:90px 0}}" +
    "#" + ID + " .fw-c{left:50%;top:50%;width:170vmax;height:170vmax;margin:-85vmax 0 0 -85vmax;border-radius:50%;background:radial-gradient(circle,rgba(20,90,190,.9) 0,rgba(50,150,240,.75) 7%,rgba(110,195,255,.6) 28%,rgba(160,220,255,.5) 50%,rgba(160,220,255,0) 71%);transform:scale(0);animation:fwcin .7s cubic-bezier(.3,.8,.4,1) forwards,fwcout .8s cubic-bezier(.6,0,.9,.4) 2.3s forwards}" +
    "#" + ID + " .fw-c::before{content:'';position:absolute;inset:0;background:url(\"" + SPIRAL + "\") center/contain no-repeat;animation:fwspin 1.1s linear infinite}" +
    "@keyframes fwcin{to{transform:scale(1)}}" +
    "@keyframes fwcout{from{transform:scale(1)}to{transform:scale(0)}}" +
    "@keyframes fwspin{to{transform:rotate(360deg)}}" +
    "#" + ID + " .fwbub{position:absolute;border-radius:50%;border:2px solid rgba(255,255,255,.85);background:rgba(255,255,255,.15);animation:fwbub 1.1s ease-out forwards}" +
    "@keyframes fwbub{0%{opacity:0;transform:scale(.3)}20%{opacity:1}100%{opacity:0;transform:translate(var(--bx),var(--by)) scale(1)}}" +
    "#" + ID + " .fwshine{position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,rgba(255,255,255,.85),rgba(220,245,255,.35) 45%,rgba(255,255,255,0) 75%);opacity:0;animation:fwshine 1.1s ease-out forwards}" +
    "@keyframes fwshine{0%{opacity:0}25%{opacity:1}100%{opacity:0}}" +
    "#" + ID + " .fwstar{position:absolute;width:28px;height:28px;margin:-14px 0 0 -14px;background:#fff;clip-path:polygon(50% 0,61% 39%,100% 50%,61% 61%,50% 100%,39% 61%,0 50%,39% 39%);filter:drop-shadow(0 0 6px #9fe1ff);opacity:0;animation:fwstar 1s ease-out forwards}" +
    "@keyframes fwstar{0%{opacity:0;transform:scale(.2) rotate(0)}30%{opacity:1;transform:scale(1.2) rotate(40deg)}100%{opacity:0;transform:scale(.6) rotate(90deg)}}" +
    "@keyframes pcshake{0%,100%{translate:0 0}20%{translate:-5px 3px}40%{translate:5px -3px}60%{translate:-4px -2px}80%{translate:4px 2px}}";

  // うんち刑（physics-hp-poo-z、gate.js）の人はずっとうんちまみれ。花畑を完成させても流れない
  function jail() { try { return !!localStorage.getItem(KEY + "-z"); } catch (e) { return false; } }
  function has() { if (jail()) return true; try { return !!localStorage.getItem(KEY); } catch (e) { return false; } }
  function rnd(a, b) { return a + Math.random() * (b - a); }
  function el(cls, w, css) { var i = document.createElement("i"); i.className = cls; i.style.cssText = "width:" + w + "px;height:" + w + "px;" + css; return i; }

  function css() { if (!document.getElementById(ID + "-css")) { var st = document.createElement("style"); st.id = ID + "-css"; st.textContent = CSS; (document.head || document.documentElement).appendChild(st); } }
  function build(burst) {
    if (document.getElementById(ID)) return;
    css();
    var W = window.innerWidth || 400, H = window.innerHeight || 700, small = W < 700;
    var box = document.createElement("div"); box.id = ID; box.className = "in"; box.setAttribute("aria-hidden", "true");
    var i, n, w, x;
    // 下に積もる（2段）
    for (x = -10; x < W; x += w * 0.62) { w = rnd(34, 58); box.appendChild(el("p", w, "left:" + x + "px;animation-delay:" + rnd(-1.5, 0).toFixed(2) + "s")); }
    for (x = -24; x < W; x += w * 0.8) { w = rnd(26, 40); box.appendChild(el("p", w, "left:" + x + "px;bottom:" + rnd(14, 26).toFixed(0) + "px;opacity:.9;animation-delay:" + rnd(-1.5, 0).toFixed(2) + "s")); }
    // 上からぶら下がる・左右からのぞく
    for (x = rnd(0, 30); x < W; x += rnd(46, 90)) { w = rnd(26, 42); box.appendChild(el("t", w, "left:" + x + "px;animation-delay:" + rnd(-2.2, 0).toFixed(2) + "s")); }
    for (x = rnd(40, 90); x < H - 80; x += rnd(70, 130)) {
      w = rnd(28, 44); box.appendChild(el("l", w, "top:" + x + "px;animation-delay:" + rnd(-2.6, 0).toFixed(2) + "s"));
      w = rnd(28, 44); box.appendChild(el("r", w, "top:" + (x + rnd(-30, 30)) + "px;animation-delay:" + rnd(-2.6, 0).toFixed(2) + "s"));
    }
    // 画面にくっついている（うすく。におい線つき）
    n = small ? 9 : 16;
    for (i = 0; i < n; i++) {
      w = rnd(38, 74);
      var s = el("s", w, "left:" + rnd(2, 88).toFixed(1) + "%;top:" + rnd(6, 80).toFixed(1) + "%;animation-delay:" + rnd(-3, 0).toFixed(2) + "s");
      s.innerHTML = "<u>〰</u><u>〰</u><u>〰</u>"; box.appendChild(s);
    }
    // 降りつづける
    n = small ? 30 : 54;
    for (i = 0; i < n; i++) {
      w = rnd(20, 50); var d = rnd(4.5, 10.5);
      var f = el("f", w, "left:" + rnd(-4, 98).toFixed(1) + "%;--dx:" + rnd(-60, 60).toFixed(0) + "px;animation-duration:" + d.toFixed(2) + "s;animation-delay:-" + rnd(0, d).toFixed(2) + "s");
      f.innerHTML = "<b></b>"; f.style.background = "none"; f.firstChild.style.background = "url(\"" + SVG + "\") center/contain no-repeat";
      box.appendChild(f);
    }
    box.appendChild(el("roll", 64, ""));   // ときどき大きいのが転がっていく
    if (burst && !(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches)) {   // どばばばばー：はじめに大量にまとめて降ってくる
      n = small ? 110 : 190;
      var dump = [];
      for (i = 0; i < n; i++) {
        w = rnd(30, 92);
        var dd = el("d", w, "left:" + rnd(-8, 98).toFixed(1) + "%;--dx:" + rnd(-90, 90).toFixed(0) + "px;--rt:" + rnd(-260, 260).toFixed(0) + "deg;animation-duration:" + rnd(0.7, 1.5).toFixed(2) + "s;animation-delay:" + (Math.pow(Math.random(), 1.6) * 2.4).toFixed(2) + "s");
        box.appendChild(dd); dump.push(dd);
      }
      setTimeout(function () { dump.forEach(function (x) { if (x.parentNode) x.parentNode.removeChild(x); }); }, 4300);
    }
    document.documentElement.appendChild(box);
    setTimeout(function () { box.classList.remove("in"); }, 900);
  }
  function remove() {
    var box = document.getElementById(ID); if (!box) return;
    box.classList.add("out");
    setTimeout(function () { if (box.parentNode) box.parentNode.removeChild(box); }, 1000);
  }
  // 3問連続でまちがえたとき：まず一言 → 2つ目のセリフ（約2秒）を出してから、うんちが一気に降ってくる。cb はうんちが降りはじめるときに呼ぶ（効果音用）
  function strike(cb) {
    css();
    var old = document.getElementById(ID); if (old) old.parentNode.removeChild(old);
    var en = false; try { en = localStorage.getItem("physics-hp-lang") === "en"; } catch (e) {}
    var m = document.createElement("div"); m.id = ID + "-msg"; m.setAttribute("role", "alert");
    m.innerHTML = "<p>" + (en ? "None who defile this beautiful site<br>shall be forgiven." : "美しきこのサイトを<br>汚す者は<br>何人たりとも許さない") + "</p>";
    document.documentElement.appendChild(m);
    void m.offsetWidth; m.classList.add("on");
    setTimeout(function () { m.classList.add("shake"); }, 1900);
    // 2つ目のセリフ（一言のあと）
    setTimeout(function () {
      m.classList.remove("shake", "on");
      setTimeout(function () {
        m.firstChild.innerHTML = en ? "By order,<br>you shall be eliminated!" : "命に従い、<br>お前を排除する！";
        void m.offsetWidth; m.classList.add("on");
        setTimeout(function () { m.classList.add("shake"); }, 900);
      }, 380);
    }, 2900);
    setTimeout(function () {
      build(true); clock(); if (typeof cb === "function") { try { cb(); } catch (e) {} }
      m.classList.remove("on");
      setTimeout(function () { if (m.parentNode) m.parentNode.removeChild(m); }, 450);
    }, 5000);
  }
  function fx(id, on) {   // 演出用の層を出す・消す
    var e = document.getElementById(id);
    if (on && !e) { e = document.createElement("div"); e.id = id; e.setAttribute("aria-hidden", "true"); document.documentElement.appendChild(e); }
    if (!on && e) { e.parentNode.removeChild(e); e = null; }
    return e;
  }
  // 全滅の瞬間：うんちが一気に降ってくる
  function dump() { var old = document.getElementById(ID); if (old) old.parentNode.removeChild(old); build(true); }
  // 間に合ったとき：画面いっぱいのきれいな水で、うんちを流す。本番は "c" うず（光さんが選んだもの）。"a" 横から大波 / "b" 上から滝 はサンプルで見せた候補
  var flushing = false;
  function flush(kind) {
    var box = document.getElementById(ID);
    clock();
    if (jail()) { build(); return; }
    if (!box || flushing) return;
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) { remove(); return; }
    flushing = true; kind = kind || "a";
    var W = window.innerWidth || 400, H = window.innerHeight || 700, kids = [].slice.call(box.children), info = [];
    kids.forEach(function (e) {   // まず今の位置と形を読む（動きを止める前に）
      var r = e.getBoundingClientRect(), cs = getComputedStyle(e);
      info.push({ e: e, x: r.left + r.width / 2, y: r.top + r.height / 2, tf: cs.transform === "none" ? "" : cs.transform, op: cs.opacity });
    });
    box.classList.remove("in", "out");
    box.style.transition = "box-shadow .8s ease"; box.style.boxShadow = "none";
    info.forEach(function (o) { o.e.style.animation = "none"; o.e.style.transform = o.tf; o.e.style.opacity = o.op; });
    var w = document.createElement("div"); w.className = "fw fw-" + kind; box.insertBefore(w, box.firstChild);
    void box.offsetWidth;
    info.forEach(function (o) {
      var e = o.e, dl, du, to;
      if (kind === "a") {        // 左から大波：波の先が来たところから右へ流れていく
        var sp = 2.6 * W / 2.5;    // 波の速さ（px/秒）
        dl = Math.max(0, (o.x + 0.05 * W) / sp); du = (W - o.x + 160) / sp * 0.8 + 0.15;
        to = "translate(" + (W - o.x + 160) + "px," + rnd(-70, 50).toFixed(0) + "px) rotate(" + rnd(300, 800).toFixed(0) + "deg) ";
      } else if (kind === "b") { // 上から滝：上のものから順に下へ
        var sv = 2.5 * H / 2.1;
        dl = Math.max(0, (o.y + 0.05 * H) / sv); du = (H - o.y + 160) / sv * 0.75 + 0.12;
        to = "translate(" + rnd(-50, 50).toFixed(0) + "px," + (H - o.y + 160) + "px) rotate(" + rnd(-500, 500).toFixed(0) + "deg) ";
      } else {                   // うず：まわりながら、まんなかへ吸いこまれて消える
        if (e.animate) {
          var cx = W / 2, cy = H / 2, r0 = Math.hypot(o.x - cx, o.y - cy), th0 = Math.atan2(o.y - cy, o.x - cx), turns = rnd(1.2, 1.8), kf = [], q;
          for (q = 0; q <= 12; q++) {
            var u = q / 12, rr = r0 * Math.pow(1 - u, 1.3), tt = th0 + u * turns * 2 * Math.PI;
            kf.push({ transform: "translate(" + (cx + rr * Math.cos(tt) - o.x).toFixed(1) + "px," + (cy + rr * Math.sin(tt) - o.y).toFixed(1) + "px) rotate(" + (u * 900).toFixed(0) + "deg) scale(" + (1 - 0.95 * u * u).toFixed(3) + ") " + o.tf, opacity: u > 0.85 ? 0 : 1 });
          }
          e.animate(kf, { duration: rnd(1300, 1800), delay: rnd(300, 800), easing: "cubic-bezier(.4,0,.9,.7)", fill: "forwards" });
          return;
        }
        dl = rnd(0.35, 1.0); du = rnd(0.8, 1.15);
        to = "translate(" + (W / 2 - o.x).toFixed(0) + "px," + (H / 2 - o.y).toFixed(0) + "px) rotate(" + (rnd(2, 3) * 360).toFixed(0) + "deg) scale(.05) ";
      }
      e.style.transition = "transform " + du.toFixed(2) + "s cubic-bezier(.45,0,.75,.55) " + dl.toFixed(2) + "s,opacity .35s ease " + (dl + du * 0.75).toFixed(2) + "s";
      e.style.transform = to + o.tf; e.style.opacity = "0";
    });
    // あわ
    for (var i = 0; i < 26; i++) {
      var bsz = rnd(8, 26), b = document.createElement("u"), t0 = kind === "c" ? rnd(0.3, 1.8) : rnd(0.1, 1.6);
      b.className = "fwbub";
      var bx = kind === "a" ? (t0 / 2.5) * W * 1.2 : rnd(0, W), by = kind === "b" ? (t0 / 2.1) * H * 1.2 : rnd(0, H);
      b.style.cssText = "left:" + bx.toFixed(0) + "px;top:" + by.toFixed(0) + "px;width:" + bsz + "px;height:" + bsz + "px;--bx:" + rnd(-20, 40).toFixed(0) + "px;--by:" + rnd(-60, -20).toFixed(0) + "px;animation-delay:" + t0.toFixed(2) + "s;opacity:0";
      box.appendChild(b);
    }
    // 最後にピカーン
    var end = kind === "c" ? 2900 : kind === "b" ? 2100 : 2500;
    setTimeout(function () {
      var sh = document.createElement("div"); sh.className = "fwshine"; box.appendChild(sh);
      for (var j = 0; j < 9; j++) { var st = document.createElement("u"); st.className = "fwstar"; st.style.cssText = "left:" + rnd(10, 90).toFixed(0) + "%;top:" + rnd(12, 82).toFixed(0) + "%;animation-delay:" + rnd(0, 0.5).toFixed(2) + "s"; box.appendChild(st); }
    }, end);
    setTimeout(function () { if (box.parentNode) box.parentNode.removeChild(box); flushing = false; }, end + 1500);
  }
  // 7分タイマー（小さな時計）。印と physics-hp-poo-due の両方があるあいだだけ出す
  var tick = null;
  function due() { try { var d = JSON.parse(localStorage.getItem(DUE) || "null"); return d && d.t ? d : null; } catch (e) { return null; } }
  function clock() {
    var d = has() && due(), t = document.getElementById(TID);
    var m = document.getElementById(MID);
    if (!d) { if (t) t.parentNode.removeChild(t); if (m) m.parentNode.removeChild(m); fx(AID, false); fx(CID, false); if (tick) { clearInterval(tick); tick = null; } return; }
    css();
    if (!t) { t = document.createElement("div"); t.id = TID; t.setAttribute("aria-hidden", "true"); var en = false; try { en = localStorage.getItem("physics-hp-lang") === "en"; } catch (e) {} t.innerHTML = "<i></i><em>" + (d.k === "eiken-p2-v1" ? (en ? "COOP<br>WIPEOUT IN" : "小屋<br>全滅まで") : d.k === "eiken-2-v1" ? (en ? "FOREST<br>WIPEOUT IN" : "森<br>全滅まで") : (d.k === "eiken-1-v1" || d.k === "eiken-yshk-v1") ? (en ? "NIGHT SKY<br>WIPEOUT IN" : "夜空<br>全滅まで") : en ? "GARDEN<br>WIPEOUT IN" : "花畑<br>全滅まで") + "</em><b></b>"; document.documentElement.appendChild(t); }
    if (!m) {   // ミッション：その級の花畑（森・夜空）を1つ完成させてうんちを流せ
      m = document.createElement("div"); m.id = MID; m.setAttribute("aria-hidden", "true"); var en2 = false; try { en2 = localStorage.getItem("physics-hp-lang") === "en"; } catch (e) {}
      var u = d.k === "eiken-p2-v1" ? ["にわとり小屋", "chicken coop"] : d.k === "eiken-2-v1" ? ["森", "forest"] : (d.k === "eiken-1-v1" || d.k === "eiken-yshk-v1") ? ["夜空", "night sky"] : ["花畑", "garden"];
      m.textContent = en2 ? "Complete one " + u[1] + " and flush the poop!" : u[0] + "を1つ完成させて、うんちを流せ！"; document.documentElement.appendChild(m);
    }
    var left = Math.max(0, Math.ceil((d.t + (d.L > 0 ? d.L : LIMIT) - Date.now()) / 1000)), tx = Math.floor(left / 60) + ":" + ("0" + left % 60).slice(-2);
    if (t.lastChild.textContent !== tx) t.lastChild.textContent = tx;
    var hot = left <= 60 ? "hot" : ""; if (t.className !== hot) t.className = hot;
    var k = 1 - Math.min(1, left / ((d.L > 0 ? d.L : LIMIT) / 1000)), bd = (1.4 - 1.05 * k).toFixed(2) + "s", ba = (0.06 + 0.5 * Math.pow(k, 1.6)).toFixed(2);   // のこり0に近いほど大きく速く
    if (t.style.getPropertyValue("--d") !== bd) t.style.setProperty("--d", bd);
    if (t.style.getPropertyValue("--a") !== ba) t.style.setProperty("--a", ba);
    var a = fx(AID, left <= 60 && left > 0); if (a) { var ac = left <= 10 ? "fast" : ""; if (a.className !== ac) a.className = ac; }   // のこり1分：画面のふちが赤く脈打つ
    var c = fx(CID, left <= 10 && left > 0); if (c && c.getAttribute("data-n") !== String(left)) { c.setAttribute("data-n", left); c.innerHTML = "<b>" + left + "</b>"; }   // のこり10秒：大きな数字
    if (!tick) tick = setInterval(clock, 250);
  }
  var timer;
  function sync() { if (has()) build(); else if (!flushing) remove(); clock(); }
  window.PooCurse = { sync: sync, strike: strike, dump: dump, flush: flush };
  window.addEventListener("storage", function (ev) { if (ev.key === DUE) clock(); if (ev.key === KEY + "-z") sync(); });
  window.addEventListener("resize", function () {   // 画面の大きさが変わったら作りなおす
    clearTimeout(timer); timer = setTimeout(function () { var box = document.getElementById(ID); if (box && has()) { box.parentNode.removeChild(box); build(); } }, 400);
  });
  if (window.__pooStrike) { var cb0 = window.__pooStrike; window.__pooStrike = null; strike(cb0); } else sync();
})();
