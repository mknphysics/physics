// 自分のレベル（全級まとめて1つ）：各級ゲームの正解数（記録の cnt）から経験値を出す
//   1問正解の経験値は級ごとにちがう（XP）。次のレベルまでに必要な経験値は「今のレベル × STEP」で、上がるほど多くなる
//   ゲームのホームに小さく出し、正解でレベルが上がったら「レベルアップ！」を出す
(function () {
  var XP = { "eiken-p2-v1": 2, "eiken-2-v1": 3, "eiken-pre1-v1": 7, "eiken-1-v1": 20, "eiken-yshk-v1": 1 };
  var STEP = 10;   // Lv.1→2 は 10、Lv.2→3 は 20 …（今のレベル × 10）
  function total() {
    var sum = 0;
    Object.keys(XP).forEach(function (k) {
      var s = null; try { s = JSON.parse(localStorage.getItem(k) || "null"); } catch (e) {}
      var c = (s && s.cnt) || {};
      Object.keys(c).forEach(function (w) { sum += (c[w][0] || 0) * XP[k]; });
      sum -= Math.max(0, +(s && s.noxp) || 0) * XP[k];   // 裏ルール：経験値ゼロで正解した数（どっきりOFF・制限時間なし）
      sum += Math.max(0, +(s && s.bonus) || 0);   // コンボボーナス（記録の bonus）
    });
    return Math.floor(sum);
  }
  // 級ごとの [経験値, 正解数]：ランキングの送信記録に「何級をプレイしたか」を残す（2026-12-17）
  var GKEY = { "eiken-p2-v1": "p2", "eiken-2-v1": "g2", "eiken-pre1-v1": "pre1", "eiken-1-v1": "g1", "eiken-yshk-v1": "yshk" };
  function grades() {
    var out = {};
    Object.keys(XP).forEach(function (k) {
      var s = null; try { s = JSON.parse(localStorage.getItem(k) || "null"); } catch (e) {}
      var c = (s && s.cnt) || {}, n = 0, m = 0, ty = typingN()[k] || 0;
      Object.keys(c).forEach(function (w) { n += c[w][0] || 0; m += c[w][1] || 0; });
      var x = n * XP[k] - Math.max(0, +(s && s.noxp) || 0) * XP[k] + Math.max(0, +(s && s.bonus) || 0);
      if (n || ty) out[GKEY[k]] = [Math.max(0, Math.floor(x)), n, m, ty];   // [経験値, 正解数, まちがい, タイピングで入った数]
    });
    return JSON.stringify(out);
  }
  // チート判定用（2026-12-17）：ランキングの送信記録にだけ使う。画面には出さない
  //   ・タイピング・せまる単語で経験値が入った数（級ごと）
  //   ・4択で問題が出てから答えるまでの秒数 [回数, 合計, 二乗の合計]（練習以外。60秒をこえたら放置とみて数えない）
  var TKEY = "eiken-typing-n", AKEY = "eiken-ans-time", shownAt = 0;
  function typingN() { try { return JSON.parse(localStorage.getItem(TKEY) || "null") || {}; } catch (e) { return {}; } }
  function qShown() { shownAt = Date.now(); }
  function noteAnswer() {
    var t = shownAt ? (Date.now() - shownAt) / 1000 : 0; shownAt = 0;
    if (!(t > 0 && t <= 60)) return;
    try { var a = JSON.parse(localStorage.getItem(AKEY) || "null") || [0, 0, 0]; localStorage.setItem(AKEY, JSON.stringify([a[0] + 1, +(a[1] + t).toFixed(2), +(a[2] + t * t).toFixed(2)])); } catch (e) {}
  }
  function ansTime() { try { return localStorage.getItem(AKEY) || ""; } catch (e) { return ""; } }
  // コンボボーナス：続けて正解している数で、1問の経験値が少しずつ増える（光さんの指定。数字は画面に出さない）
  //   準1級が基準。ほかの級は増える分（倍率−1）に係数をかける：準2級×0.3・2級×0.5・1級×1.3・YSHK×0.65
  //   例）1000コンボ：準2 1.45倍・2級 1.75倍・準1 2.5倍・1級 2.95倍・YSHK 1.975倍
  var COMBO_AT = [5, 10, 30, 50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 2000, 3000, 5000, 7000, 10000];
  var COMBO_DEF = [1.01, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2, 2.15, 2.3, 2.5, 3, 3.5, 4, 4.5, 5];   // 準1級
  var COMBO = {
    "eiken-p2-v1": [1.003, 1.03, 1.06, 1.09, 1.12, 1.15, 1.18, 1.21, 1.24, 1.27, 1.3, 1.345, 1.39, 1.45, 1.6, 1.75, 1.9, 2.05, 2.2],   // ×0.3
    "eiken-2-v1": [1.005, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3, 1.35, 1.4, 1.45, 1.5, 1.575, 1.65, 1.75, 2, 2.25, 2.5, 2.75, 3],   // ×0.5
    "eiken-1-v1": [1.013, 1.13, 1.26, 1.39, 1.52, 1.65, 1.78, 1.91, 2.04, 2.17, 2.3, 2.495, 2.69, 2.95, 3.6, 4.25, 4.9, 5.55, 6.2],   // ×1.3
    "eiken-yshk-v1": [1.0065, 1.065, 1.13, 1.195, 1.26, 1.325, 1.39, 1.455, 1.52, 1.585, 1.65, 1.7475, 1.845, 1.975, 2.3, 2.625, 2.95, 3.275, 3.6]   // ×0.65
  };
  // キツい設定ほど経験値アップ（2026-12-16 光さんの指定。数字は画面に出さない）：どっきりの確率 × 意味を選ぶ問題の制限時間。コンボ倍率ともかけ算
  var ALTP_MUL = { 10: 1, 20: 1.05, 30: 1.1, 40: 1.15, 50: 1.2, 60: 1.25, 70: 1.3, 80: 1.35, 90: 1.4, 100: 1.5 };
  var LIM_MUL = { 20: 1, 15: 1.1, 10: 1.25 };
  function optMul(o) { if (!o) return 1; return (ALTP_MUL[+o.altp || 20] || 1) * (LIM_MUL[+o.lim] || 1); }
  // ボーナスタイム（2026-12-16 本人の指定）：1日2回・各30分、毎日ランダム（8:00〜20:00 に収まる・日本時間）。全員同じ時間
  //   時刻は Google のサーバー時刻（gate.js の SiteTime）。日付から決めるので、だれが見ても同じ。その間は経験値2倍（ほかの倍率とかけ算）
  var BONUS_MIN = 30, BONUS_MUL = 2;
  function jstNow() { return window.SiteTime ? SiteTime.jst() : new Date(Date.now() + 9 * 3600000); }
  function bonusSlots(d) {
    var key = d.getUTCFullYear() * 10000 + (d.getUTCMonth() + 1) * 100 + d.getUTCDate(), h = Math.imul(key, 2654435761) >>> 0;
    function rnd() { h ^= h << 13; h >>>= 0; h ^= h >>> 17; h ^= h << 5; h >>>= 0; return h / 4294967296; }
    for (var i = 0; i < 8; i++) rnd();
    var lo = 8 * 60, hi = 20 * 60 - BONUS_MIN, a, b;   // 開始は 8:00〜19:30（分）＝20時までに終わる
    do { a = lo + Math.floor(rnd() * (hi - lo + 1)); b = lo + Math.floor(rnd() * (hi - lo + 1)); } while (Math.abs(a - b) < 90);
    return [Math.min(a, b), Math.max(a, b)];
  }
  // いまボーナス中なら残り分数（1〜30）、ちがえば 0
  function bonusLeft() {
    var d = jstNow(), m = d.getUTCHours() * 60 + d.getUTCMinutes() + d.getUTCSeconds() / 60, s = bonusSlots(d);
    for (var i = 0; i < s.length; i++) if (m >= s[i] && m < s[i] + BONUS_MIN) return Math.ceil(s[i] + BONUS_MIN - m);
    return 0;
  }
  function bonusMul() { return bonusLeft() ? BONUS_MUL : 1; }
  function comboExtra(key, combo, o) {
    var x = XP[key] || 3, m = COMBO[key] || COMBO_DEF, r = 1;
    COMBO_AT.forEach(function (n, i) { if (combo >= n) r = m[i]; });
    return x * (r * optMul(o) * bonusMul() - 1);   // 基本の分（cnt × XP）はもう入っているので、ふえた分だけ bonus に足す
  }
  // 最高コンボ（全級まとめて・これまででいちばん長いコンボ）：ランキングの「最高コンボ」に出す（2026-12-16）
  //   経験値が入る正解のときだけ数える（練習・裏ルールの経験値ゼロのときは数えない）。はじめては各級の今のコンボから
  var BKEY = "eiken-best-combo";
  function bestCombo() {
    var b = 0; try { b = +localStorage.getItem(BKEY) || 0; } catch (e) {}
    if (!b) { Object.keys(XP).forEach(function (k) { var s = null; try { s = JSON.parse(localStorage.getItem(k) || "null"); } catch (e) {} b = Math.max(b, +(s && s.combo) || 0); }); if (b) try { localStorage.setItem(BKEY, String(b)); } catch (e) {} }
    return Math.floor(b);
  }
  function noteCombo(n) { n = Math.floor(+n || 0); if (n > bestCombo()) try { localStorage.setItem(BKEY, String(n)); } catch (e) {} }
  // レベル L になるまでの合計 = STEP × (1 + 2 + … + (L-1))
  function info() {
    var x = total(), L = 1;
    while (x >= STEP * L * (L + 1) / 2) L++;
    var base = STEP * L * (L - 1) / 2, need = STEP * L;
    return { lv: L, xp: x, cur: x - base, need: need };
  }
  var css = false;
  function addCss() {
    if (css) return; css = true;
    var st = document.createElement("style");
    st.textContent = ".mylv{display:flex;align-items:center;gap:8px;margin:2px 0 10px;font-size:.78rem;color:var(--sub);font-family:\"Noto Sans JP\",sans-serif}" +
      ".mylv b{font-size:.95rem;color:var(--text);white-space:nowrap}.mylv .lvbar{flex:1;max-width:180px;height:6px;border-radius:3px;background:var(--line);overflow:hidden}" +
      ".mylv .lvbar i{display:block;height:100%;background:linear-gradient(90deg,var(--accent),var(--accent2))}.mylv small{white-space:nowrap}.rklink{margin-left:auto;white-space:nowrap;color:var(--accent);text-decoration:none;font-weight:800;font-size:.82rem;padding:5px 14px;border:2px solid var(--accent);border-radius:999px;background:var(--surface,#fff);box-shadow:0 2px 8px rgba(79,124,255,.18)}.rklink:hover{background:var(--accent);color:#fff}" +
      ".mylv .myic,.icopt .myic{width:30px;height:30px;border-radius:50%;object-fit:cover;flex:none;background:var(--line);border:2px solid var(--surface);box-shadow:0 0 0 1px var(--line)}" +
      ".icopt{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.icopt .myic{width:40px;height:40px}.icopt label,.icopt button{font:inherit;font-size:.8rem;padding:4px 10px;border-radius:999px;border:1px solid var(--line);background:var(--surface);color:var(--text);cursor:pointer}" +
      ".iccrop{position:fixed;inset:0;z-index:9998;background:rgba(0,0,0,.6);display:flex;align-items:center;justify-content:center;font-family:\"Noto Sans JP\",sans-serif}" +
      ".icbox{background:var(--surface,#fff);color:var(--text,#111);border-radius:18px;padding:16px;width:280px;text-align:center}.icbox p{margin:0 0 10px;font-size:.85rem}" +
      ".icv{position:relative;width:240px;height:240px;margin:0 auto;overflow:hidden;border-radius:12px;background:#222;touch-action:none;cursor:grab}" +
      ".icv img{position:absolute;left:0;top:0;transform-origin:0 0;max-width:none;user-select:none;-webkit-user-drag:none;pointer-events:none}" +
      ".icv i{position:absolute;inset:0;border-radius:50%;box-shadow:0 0 0 400px rgba(0,0,0,.5);border:2px solid #fff;pointer-events:none}" +
      ".icbox input{width:100%;margin:12px 0 6px}.icbtn{display:flex;gap:8px;justify-content:center}.icbtn button{font:inherit;font-size:.9rem;padding:7px 18px;border-radius:999px;border:1px solid var(--line,#ddd);background:var(--surface,#fff);color:var(--text,#111);cursor:pointer}" +
      ".icbtn .ok{background:var(--accent,#4f7cff);border-color:var(--accent,#4f7cff);color:#fff}" +
      ".nmbox{width:300px}.nmbox .nmt{font-weight:800;font-size:1.05rem;margin:0 0 10px}.nmbox b.nmt{margin:0}.nmbox input{width:100%;font:inherit;font-size:1rem;padding:8px 12px;border-radius:10px;border:2px solid var(--line,#ddd);background:var(--bg,#fff);color:var(--text,#111);margin-bottom:8px}" +
      ".nmbox .nmn{font-size:.72rem;color:var(--sub,#666);text-align:left;margin:0 0 12px}" +
      ".mylvup{position:fixed;left:50%;top:18%;transform:translate(-50%,0) scale(.6);opacity:0;z-index:9999;padding:12px 22px;border-radius:16px;font:800 1.15rem \"Noto Sans JP\",sans-serif;color:#fff;background:linear-gradient(135deg,var(--accent,#4f7cff),var(--accent2,#9b5cff));box-shadow:0 8px 30px rgba(0,0,0,.3);pointer-events:none;transition:transform .35s cubic-bezier(.2,1.6,.4,1),opacity .35s;white-space:nowrap}" +
      ".mylvup.on{opacity:1;transform:translate(-50%,0) scale(1)}" +
      ".mylvup{display:flex;flex-direction:column;align-items:center;gap:4px;padding:14px 26px 12px}.mylvup img{width:92px;height:103px;animation:lvhop .6s ease-in-out infinite alternate}" +
      "@font-face{font-family:XferTeX;src:url(https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/fonts/KaTeX_Main-Regular.woff2) format('woff2');font-display:swap}" +
      ".icbox .xcode{font:400 2.5rem/1.15 XferTeX,'Latin Modern Roman','CMU Serif','Times New Roman',Times,serif;letter-spacing:.06em;margin:4px 0 12px;color:var(--text,#111);font-variant-numeric:lining-nums}" +
      "@keyframes lvhop{from{transform:translateY(2px) rotate(-4deg)}to{transform:translateY(-6px) rotate(4deg)}}";
    document.head.appendChild(st);
  }
  function html(T, key) {
    addCss(); TT = T; sync(); setTimeout(lockName, 0); setTimeout(askName, 0);
    var i = info(), p = Math.floor(100 * i.cur / i.need);
    return '<div class="mylv">' + icImg() + '<b>Lv.' + i.lv + '</b><span class="lvbar"><i style="width:' + p + '%"></i></span><a class="rklink" href="eiken-ranking.html">' + "🏆 " + T("ランキング", "Ranking") + " →</a></div>";
  }
  // 自分のアイコン：設定から画像を選ぶと、丸く切って小さくしてこの端末に保存（IKEY）。未設定はフクロウ
  var IKEY = "eiken-my-icon", DEF = "sfx/owl.svg";
  function icon() { try { return localStorage.getItem(IKEY) || ""; } catch (e) { return ""; } }
  function icImg() { return '<img class="myic" src="' + (icon() || DEF) + '" alt="" style="' + (icon() ? "" : "object-fit:contain;padding:3px") + '">'; }
  function refresh() { [].forEach.call(document.querySelectorAll(".myic"), function (im) { var v = icon(); im.src = v || DEF; im.style.objectFit = v ? "" : "contain"; im.style.padding = v ? "" : "3px"; }); var d = document.getElementById("myicon-del"); if (d) d.hidden = !icon(); sync(); }
  var TT = function (a) { return a; };
  function iconOpt(T) {
    addCss(); TT = T;
    return '<div class="opt"><span>' + T("アイコン", "Icon") + '</span><span class="icopt">' + icImg() + '<label>' + T("画像を選ぶ", "Choose image") + '<input id="myicon" type="file" accept="image/*" hidden></label><button type="button" id="myicon-del"' + (icon() ? "" : " hidden") + ">" + T("もとにもどす", "Reset") + "</button></span></div>" + wordOpt(T);
  }
  // ひとこと（2026-12-12）：設定のアイコンの下。ランキングで名前を押すと見られる。30文字まで・端末ごと（全級共通）
  //   変えたときだけ送る（WDIRTY）。サーバーの値を正にするので、管理ページで消したら本人が書きなおすまで空のまま
  var WKEY = "eiken-my-word", WDIRTY = "eiken-word-dirty", WMAX = 30;
  function myWord() { try { return localStorage.getItem(WKEY) || ""; } catch (e) { return ""; } }
  function wordOpt(T) {
    var v = myWord().replace(/[&<>"']/g, function (c) { return "&#" + c.charCodeAt(0) + ";"; });
    return '<div class="opt"><span>' + T("ひとこと", "Message") + '</span><input id="myword" class="nmin" type="text" maxlength="' + WMAX + '" autocomplete="off" value="' + v + '" placeholder="' + T("30文字まで", "Up to 30 characters") + '" aria-label="' + T("ひとこと", "Message") + '"></div>' +
      '<p class="note" style="margin:-4px 0 8px;font-size:.72rem">' + T("ランキングで名前を押すと見られます。他者を不快にする内容や過度な下ネタはNGです。", "Shown when someone taps your name in the ranking. Nothing offensive or crude, please.") + "</p>";
  }
  document.addEventListener("change", function (ev) {
    if (!ev.target || ev.target.id !== "myword") return;
    var v = ev.target.value.replace(/\s+/g, " ").trim().slice(0, WMAX); ev.target.value = v;
    try { localStorage.setItem(WKEY, v); localStorage.setItem(WDIRTY, "1"); } catch (e) {}
    sync();
  });
  // ランキング：名前（ゲームの設定の「名前」）を入れた人だけ、レベル・アイコン・名前を光さんの Apps Script（スプレッドシート）に送る
  //   送り先は config.js の questionUrl（質問箱・日記と同じ Apps Script。_action=rankSet）。一覧は eiken-ranking.html（?rank=1）
  var RID = "eiken-rank-id", NAME = "eiken-battle-name", RNAME = "eiken-rank-name";
  // 名前は一度ランキングにのったら変えられない（光さんの希望）。設定の名前の欄（対戦と共通）もそこで固定する
  // 名前の作り直し：NAME_EPOCH を1つ上げると、全員の端末の名前（設定・対戦）と端末IDが消え、次に開いたとき名前の入力からやり直しになる
  //   （レベル・経験値・ゲームの記録・アイコンはそのまま）。2026-12-05 に1回目（光さんの希望で全員クリア）
  var NAME_EPOCH = "2";
  try {
    if (localStorage.getItem("eiken-name-epoch") !== NAME_EPOCH) {
      ["eiken-rank-name", "eiken-battle-name", "eiken-rank-id", "eiken-rank-sent", "eiken-rank-chk"].forEach(function (k) { localStorage.removeItem(k); });
      localStorage.setItem("eiken-name-epoch", NAME_EPOCH);
    }
  } catch (e) {}
  function lockedName() { try { return localStorage.getItem(RNAME) || ""; } catch (e) { return ""; } }
  function lockName() {
    var v = lockedName(), el = document.getElementById("myname"); if (!v) return;
    try { if (localStorage.getItem(NAME) !== v) localStorage.setItem(NAME, v); } catch (e) {}
    if (el) { el.value = v; el.readOnly = true; el.style.opacity = ".7"; el.title = TT("名前は変えられません", "Your name can't be changed"); }
  }
  function rankUrl() { return (typeof CONFIG !== "undefined" && String(CONFIG.questionUrl || "").trim()) || ""; }
  function myId() { var v = ""; try { v = localStorage.getItem(RID) || ""; if (!/^[a-z0-9]{10,16}$/.test(v)) { v = Math.random().toString(36).slice(2, 12) + Math.random().toString(36).slice(2, 6); localStorage.setItem(RID, v); } } catch (e) {} return v; }
  function myName() { try { return String(localStorage.getItem(NAME) || "").replace(/\s+/g, " ").trim().slice(0, 10); } catch (e) { return ""; } }
  function small(cb) {
    var v = icon(); if (!v) return cb("");
    var im = new Image();
    im.onload = function () { var c = document.createElement("canvas"); c.width = c.height = 64; c.getContext("2d").drawImage(im, 0, 0, 64, 64); cb(c.toDataURL("image/jpeg", 0.8)); };
    im.onerror = function () { cb(""); }; im.src = v;
  }
  var syncT = 0;
  function sync() {
    clearTimeout(syncT);
    syncT = setTimeout(function () {
      var id = myId(), n = lockedName() || myName(); if (!id || !n) return;
      small(function (ic) {
        var dirty = false; try { dirty = localStorage.getItem(WDIRTY) === "1"; } catch (e) {}   // 送るときは下でもう一度読む
        var i = info(), cb = bestCombo(), same = JSON.stringify([n, i.xp, ic, cb]);
        var key = "eiken-rank-sent", sent = "";
        try { sent = localStorage.getItem(key); } catch (e) {}
        // 前と同じなら送らない。ただし5分に1回は送って、管理ページで変えた名前を受けとる（設定・対戦の名前もそれに変わる）
        var chk = 0; try { chk = +localStorage.getItem("eiken-rank-chk") || 0; } catch (e) {}
        var xo = false; try { xo = Date.now() - (+localStorage.getItem(XOUT) || 0) < 900000; } catch (e) {}   // コードを出した端末は毎回たしかめる（引き継ぎずみか）
        if (!xo && !dirty && sent !== null && same === sent && Date.now() - chk < 300000) { if (!lockedName()) { try { localStorage.setItem(RNAME, n); } catch (e) {} lockName(); } return; }
        try { localStorage.setItem("eiken-rank-chk", String(Date.now())); } catch (e) {}
        var url = rankUrl(); if (!url) return;
        var body = { _action: "rankSet", id: id, n: n, lv: String(i.lv), xp: String(i.xp), ic: ic, cb: String(cb), g: grades(), a: ansTime() }, wSent = myWord();
        try { dirty = localStorage.getItem(WDIRTY) === "1"; } catch (e) {}
        if (dirty) body.w = wSent;
        if (window.pooCurse && window.pooCurse.jailed && window.pooCurse.jailed()) body.z = "1";   // うんち刑の端末（IDを作り直しても刑のまま）
        fetch(url, { method: "POST", body: new URLSearchParams(body) })
          .then(function (r) { return r.json(); }).then(function (d) { if (d && d.error === "moved") return xDone(); if (d && d.ok && window.pooCurse && window.pooCurse.jail && (d.z === 1 || (d.z === 0 && body.z))) window.pooCurse.jail(d.z === 1); if (d && d.ok) { try {
            // ひとこと：送ったものが保存されたら印を消す。サーバーの値に合わせる（送信中に書きかえた分は次に送る）
            if (dirty && myWord() === wSent && typeof d.w === "string") { localStorage.removeItem(WDIRTY); if (d.w !== wSent) { localStorage.setItem(WKEY, d.w); var we = document.getElementById("myword"); if (we && document.activeElement !== we) we.value = d.w; } }
          } catch (e) {} try { localStorage.setItem(key, same); var nm = typeof d.name === "string" && d.name ? d.name : n; if (lockedName() !== nm) { localStorage.setItem(RNAME, nm); localStorage.setItem(key, JSON.stringify([nm, i.xp, ic, cb])); } } catch (e) {} lockName(); } }).catch(function () {});   // 保存できたときだけ「送った」にする
      });
    }, 1500);
  }
  document.addEventListener("change", function (ev) { if (ev.target && ev.target.id === "myname") setTimeout(sync, 100); });
  // はじめてゲームを開いた人：まず名前を入れてもらう（入れるまで閉じない）。決めたら変えられないので確認する
  function askName() {
    if (lockedName() || document.querySelector(".nmask")) return;
    var bg = document.createElement("div"); bg.className = "iccrop nmask";
    function first(v) {
      bg.innerHTML = '<div class="icbox nmbox"><p class="nmt">' + TT("まず名前を入力してね", "First, enter your name") + '</p>' +
        '<p class="nmn">' + TT("本名でもニックネームでもいいですが、他者の名前を使ったり、他者を不快にする名前だけはやめてください。過度な下ネタもNGです。名前を変更する場合は管理者に聞いてください。", "Your real name or a nickname is fine, but please don't use someone else's name or names that make others uncomfortable. No crude jokes, either. To change your name, ask the admin.") + "</p>" +
        '<input class="nmin2" type="text" maxlength="10" autocomplete="off" value="' + String(v || "").replace(/[&<>"']/g, function (c) { return "&#" + c.charCodeAt(0) + ";"; }) + '" aria-label="' + TT("名前", "Name") + '">' +
        '<div class="icbtn"><button type="button" data-a="go" class="ok">' + TT("決定", "OK") + "</button></div></div>";
      var inp = bg.querySelector("input"); setTimeout(function () { try { inp.focus(); } catch (e) {} }, 50);
      inp.addEventListener("keydown", function (e) { if (e.key === "Enter") go(); });
      bg.querySelector("[data-a=go]").onclick = go;
      function go() {
        var n = inp.value.replace(/\s+/g, " ").trim().slice(0, 10);
        if (!n) { inp.style.borderColor = "#e5484d"; inp.focus(); return; }
        confirmIt(n);
      }
    }
    // 確認は2回：①「名前は〇〇でよいですか？」→ ②「一度つけると変更できません。よろしいですか？」（いいえで入力にもどる）
    function ask(html, yes, n) {
      bg.innerHTML = '<div class="icbox nmbox">' + html + '<div class="icbtn"><button type="button" data-a="no">' + TT("いいえ", "No") + '</button><button type="button" data-a="yes" class="ok">' + TT("はい", "Yes") + "</button></div></div>";
      bg.querySelector("[data-a=no]").onclick = function () { first(n); };
      bg.querySelector("[data-a=yes]").onclick = yes;
    }
    function confirmIt(n) {
      var e = n.replace(/[&<>"']/g, function (c) { return "&#" + c.charCodeAt(0) + ";"; });
      ask("<p>" + TT('名前は<b class="nmt">「' + e + '」</b>でよいですか？', 'Is <b class="nmt">"' + e + '"</b> your name?') + "</p>", function () {
        ask("<p>" + TT("一度つけると変更できません。よろしいですか？", "Once set, your name can't be changed. Are you sure?") + "</p>", function () {
          try { localStorage.setItem(NAME, n); localStorage.setItem(RNAME, n); localStorage.removeItem("eiken-rank-sent"); } catch (er) {}
          bg.parentNode.removeChild(bg); lockName(); sync();
        }, n);
      }, n);
    }
    first(myName());
    document.body.appendChild(bg);
  }
  // 写す範囲をえらぶ画面：ドラッグで動かす・ピンチ／ホイール／スライダーで拡大縮小。決定で丸の中を 128px にして保存
  function crop(im, url) {
    var V = 240, w = im.width, h = im.height, min = V / Math.min(w, h), max = min * 6, s = min, ox = (V - w * s) / 2, oy = (V - h * s) / 2;
    var bg = document.createElement("div"); bg.className = "iccrop";
    bg.innerHTML = '<div class="icbox"><p>' + TT("動かす・拡大して、丸に写す範囲をえらぶ", "Drag and zoom to fit the circle") + '</p><div class="icv"><img alt=""><i></i></div><input type="range" min="0" max="1000" value="0" aria-label="' + TT("拡大", "Zoom") + '"><div class="icbtn"><button type="button" data-a="no">' + TT("キャンセル", "Cancel") + '</button><button type="button" data-a="ok" class="ok">' + TT("決定", "OK") + "</button></div></div>";
    document.body.appendChild(bg);
    var v = bg.querySelector(".icv"), pic = v.querySelector("img"), rg = bg.querySelector("input");
    pic.src = url;
    function clamp() { ox = Math.min(0, Math.max(V - w * s, ox)); oy = Math.min(0, Math.max(V - h * s, oy)); }
    function draw() { clamp(); pic.style.transform = "translate(" + ox + "px," + oy + "px) scale(" + s + ")"; rg.value = Math.round(1000 * Math.log(s / min) / Math.log(max / min)); }
    function zoom(s2, cx, cy) { s2 = Math.min(max, Math.max(min, s2)); ox = cx - (cx - ox) * s2 / s; oy = cy - (cy - oy) * s2 / s; s = s2; draw(); }
    function vp(e) { var r = v.getBoundingClientRect(), k = V / r.width; return [(e.clientX - r.left) * k, (e.clientY - r.top) * k]; }
    var pts = {}, last = null;
    function state() { var a = Object.keys(pts).map(function (k) { return pts[k]; }); if (!a.length) return null; if (a.length === 1) return { x: a[0][0], y: a[0][1], d: 0 }; return { x: (a[0][0] + a[1][0]) / 2, y: (a[0][1] + a[1][1]) / 2, d: Math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1]) }; }
    v.addEventListener("pointerdown", function (e) { v.setPointerCapture(e.pointerId); pts[e.pointerId] = vp(e); last = state(); e.preventDefault(); });
    v.addEventListener("pointermove", function (e) {
      if (!pts[e.pointerId]) return; pts[e.pointerId] = vp(e); var c = state();
      if (last && c) { if (c.d && last.d) zoom(s * c.d / last.d, c.x, c.y); ox += c.x - last.x; oy += c.y - last.y; draw(); }
      last = c;
    });
    function lift(e) { delete pts[e.pointerId]; last = state(); }
    v.addEventListener("pointerup", lift); v.addEventListener("pointercancel", lift);
    v.addEventListener("wheel", function (e) { e.preventDefault(); var p = vp(e); zoom(s * Math.exp(-e.deltaY / 400), p[0], p[1]); }, { passive: false });
    rg.addEventListener("input", function () { zoom(min * Math.pow(max / min, rg.value / 1000), V / 2, V / 2); });
    bg.addEventListener("click", function (e) {
      var a = e.target && e.target.getAttribute && e.target.getAttribute("data-a"); if (!a) return;
      if (a === "ok") {
        var N = 128, c = document.createElement("canvas"); c.width = c.height = N;
        var x = c.getContext("2d"); x.fillStyle = "#fff"; x.fillRect(0, 0, N, N);
        x.drawImage(im, -ox / s, -oy / s, V / s, V / s, 0, 0, N, N);
        try { localStorage.setItem(IKEY, c.toDataURL("image/jpeg", 0.85)); } catch (er) {}
        refresh();
      }
      URL.revokeObjectURL(url); bg.parentNode.removeChild(bg);
    });
    draw();
  }
  document.addEventListener("change", function (ev) {
    var f = ev.target && ev.target.id === "myicon" && ev.target.files && ev.target.files[0]; if (!f) return;
    var url = URL.createObjectURL(f), im = new Image();
    im.onload = function () { crop(im, url); };
    im.onerror = function () { URL.revokeObjectURL(url); };
    im.src = url; ev.target.value = "";
  });
  document.addEventListener("click", function (ev) { if (ev.target && ev.target.id === "myicon-del") { try { localStorage.removeItem(IKEY); } catch (e) {} refresh(); } });
  window.addEventListener("storage", function (ev) { if (ev.key === IKEY) refresh(); });
  function up(lv, T) {
    addCss();
    var d = document.createElement("div"); d.className = "mylvup"; d.innerHTML = '<img src="sfx/owl-laugh.svg" alt="">' + '<span>' + T("レベルアップ！ Lv.", "Level up! Lv.") + lv + "</span>";
    document.body.appendChild(d);
    requestAnimationFrame(function () { requestAnimationFrame(function () { d.classList.add("on"); }); });
    setTimeout(function () { d.classList.remove("on"); }, 2400);
    setTimeout(function () { if (d.parentNode) d.parentNode.removeChild(d); }, 2900);
  }
  // タイピングバトルの正解：4択の1.1倍の経験値を、その級の記録の bonus に足す（光さん 2026-12-06。数字は画面に出さない）
  function addTyping(key) {
    if (!XP[key]) return;
    try { var st = JSON.parse(localStorage.getItem(key) || "null") || { w: {}, opt: {} }; if (!st.opt) st.opt = {}; if (!st.w) st.w = {}; st.bonus = (+st.bonus || 0) + XP[key] * 1.1 * bonusMul(); localStorage.setItem(key, JSON.stringify(st)); var tn = typingN(); tn[key] = (tn[key] || 0) + 1; localStorage.setItem(TKEY, JSON.stringify(tn)); } catch (e) {}
    sync();
  }
  // 引き継ぎ（2026-12-16）：ホーム画面に追加したアプリと Safari などは記録の置き場所が別。
  //   「コードを出す」→ この端末の記録を Apps Script に10分だけ置いて8桁のコード → うつしたい方で「コードを入れる」
  //   うつす：eiken- で始まる記録（レベル・○×・名前・アイコン・設定など全部）＋スペルバトル・共テの設定など
  //   うつさない：送信の印（次にもう一度送るため）・対戦の端末ID
  var XBAD = "xfer-bad", XOUT = "xfer-out";
  // 引き継ぎずみ：コードが使われたあと、元の端末はランキングに送ると "moved" が返る → この端末の記録を消して知らせる
  //   コードを出しただけ（まだ使われていない）のときは消さない
  function xDone() {
    if (document.querySelector(".xferdone")) return;
    xKeys().concat(Object.keys(XSKIP), [XOUT]).forEach(function (k) { try { localStorage.removeItem(k); } catch (e) {} });
    var m = document.querySelector(".nmask"); if (m) m.parentNode.removeChild(m);
    var bg = xBox('<p class="nmt">' + TT("引き継ぎ済み", "Transferred") + "</p><p>" + TT("記録は移行先に引き継がれたため、この端末の記録を削除しました。", "Your progress moved to the other side, so it was cleared here.") + '</p><div class="icbtn"><button type="button" data-x="reload" class="ok">OK</button></div>');
    bg.classList.add("xferdone");
  }
  var XPRE = ["eiken-", "spell-battle", "kyotest-", "physics-hp-poo"], XSKIP = { "eiken-rank-chk": 1, "eiken-rank-sent": 1, "eiken-battle-id": 1 };
  function xKeys() { var a = []; try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (!XSKIP[k] && XPRE.some(function (p) { return k.indexOf(p) === 0; })) a.push(k); } } catch (e) {} return a; }
  function moveOpt(T) {
    addCss(); TT = T;
    return '<div class="opt"><span>' + T("引き継ぎ", "Transfer") + '</span><span class="icopt"><button type="button" id="xfer-out">' + T("コードを出す", "Get code") + '</button><button type="button" id="xfer-in">' + T("コードを入れる", "Enter code") + "</button></span></div>" +
      '<p class="note" style="margin:-4px 0 8px;font-size:.72rem">' + T("ホーム画面のアプリとSafariなど、別の場所に記録を移行できます。", "Move all your progress to another app or browser.") + "</p>";
  }
  function xBox(html) {
    var bg = document.querySelector(".xferbg"); if (!bg) { bg = document.createElement("div"); bg.className = "iccrop xferbg"; document.body.appendChild(bg); }
    bg.innerHTML = '<div class="icbox nmbox">' + html + "</div>"; return bg;
  }
  function xClose() { var bg = document.querySelector(".xferbg"); if (bg) bg.parentNode.removeChild(bg); }
  function xPost(body) { return fetch(rankUrl(), { method: "POST", body: new URLSearchParams(body) }).then(function (r) { return r.json(); }); }
  function xMsg(t) { xBox("<p>" + t + '</p><div class="icbtn"><button type="button" data-x="close">' + TT("閉じる", "Close") + "</button></div>"); }
  function xOut() {
    if (!rankUrl()) return;
    var d = {}; xKeys().forEach(function (k) { d[k] = localStorage.getItem(k); });
    xBox("<p>" + TT("コードを発行しています…", "Making a code…") + "</p>");
    xPost({ _action: "xferPut", data: JSON.stringify(d) }).then(function (r) {
      if (!r || !r.ok) throw 0;
      var c = String(r.code);
      try { localStorage.setItem(XOUT, String(Date.now())); } catch (e) {}
      xBox('<p class="nmt">' + TT("引き継ぎコード", "Transfer code") + '</p><p class="xcode">' + c.slice(0, 4) + " " + c.slice(4) + "</p>" +
        '<p class="nmn">' + TT("10分以内に、移行先の「コードを入れる」で入力してください。1回のみ有効です。第三者には教えないでください。", "Enter this code on the other device within 10 minutes. Valid once. Do not share it.") + "</p>" +
        '<div class="icbtn"><button type="button" data-x="close" class="ok">OK</button></div>');
    }).catch(function () { xMsg(TT("通信に失敗しました。もう一度お試しください。", "Something went wrong. Please try again.")); });
  }
  function xIn() {
    if (!rankUrl()) return;
    var bg = xBox('<p class="nmt">' + TT("引き継ぎコードを入力", "Enter transfer code") + '</p><input class="nmin2 xin" type="text" inputmode="numeric" maxlength="9" autocomplete="off" placeholder="12345678" aria-label="' + TT("引き継ぎコード", "Transfer code") + '">' +
      '<p class="nmn">' + TT("この端末の現在の記録は上書きされます。", "Progress on this device will be replaced.") + "</p>" +
      '<div class="icbtn"><button type="button" data-x="close">' + TT("キャンセル", "Cancel") + '</button><button type="button" data-x="go" class="ok">' + TT("移行する", "Transfer") + "</button></div>");
    var inp = bg.querySelector("input"); setTimeout(function () { try { inp.focus(); } catch (e) {} }, 50);
    inp.addEventListener("keydown", function (e) { if (e.key === "Enter") xGo(); });
  }
  function xGo() {
    var inp = document.querySelector(".xin"); if (!inp) return;
    var c = inp.value.replace(/\D/g, "");
    if (c.length !== 8) { inp.style.borderColor = "#e5484d"; inp.focus(); return; }
    var bad = []; try { bad = JSON.parse(localStorage.getItem(XBAD) || "[]").filter(function (t) { return Date.now() - t < 60000; }); } catch (e) {}
    if (bad.length >= 5) { xMsg(TT("しばらく待ってからお試しください。", "Please wait a bit and try again.")); return; }   // この端末でのまちがいは1分に5回まで
    xBox("<p>" + TT("移行しています…", "Transferring…") + "</p>");
    xPost({ _action: "xferGet", code: c }).then(function (r) {
      if (r && r.error === "code") try { bad.push(Date.now()); localStorage.setItem(XBAD, JSON.stringify(bad)); } catch (e) {}
      if (!r || !r.ok) { xMsg(r && r.error === "busy" ? TT("しばらく待ってからお試しください。", "Please wait a bit and try again.") : TT("コードが正しくないか、有効期限（10分）が切れています。", "Wrong or expired code (10 minutes).")); return; }
      var d = JSON.parse(r.data);
      xKeys().concat(Object.keys(XSKIP)).forEach(function (k) { try { localStorage.removeItem(k); } catch (e) {} });
      Object.keys(d).forEach(function (k) { if (typeof d[k] === "string" && XPRE.some(function (p) { return k.indexOf(p) === 0; })) try { localStorage.setItem(k, d[k]); } catch (e) {} });
      if (r.rid) try { localStorage.setItem(RID, r.rid); } catch (e) {}   // ランキングは同じ人のまま、端末IDだけ新しくなる（古い端末からは送れなくなる）
      xBox("<p>" + TT("移行しました。", "Done!") + "</p>");
      setTimeout(function () { location.reload(); }, 900);
    }).catch(function () { xMsg(TT("通信に失敗しました。もう一度お試しください。", "Something went wrong. Please try again.")); });
  }
  document.addEventListener("click", function (ev) {
    var t = ev.target; if (!t || !t.getAttribute) return;
    if (t.id === "xfer-out") xOut(); else if (t.id === "xfer-in") xIn();
    var x = t.getAttribute("data-x"); if (x === "close") xClose(); else if (x === "go") xGo(); else if (x === "reload") location.reload();
  });
  window.EikenLevel = { moveOpt: moveOpt, comboExtra: comboExtra, info: info, html: html, up: up, iconOpt: iconOpt, addTyping: addTyping, noteCombo: noteCombo, qShown: qShown, noteAnswer: noteAnswer, bestCombo: bestCombo, bonusLeft: bonusLeft, bonusSlots: bonusSlots, jstNow: jstNow, level: function () { return info().lv; } };
})();
