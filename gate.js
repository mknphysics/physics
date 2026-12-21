// メンテナンス中：true にすると全ページ（パスワードを入れても）中身を出さず「メンテナンス中」だけ出す。戻すときは false にする
var SITE_MAINTENANCE = false;
// メンテ中でも本人の端末だけは通す：一度 ?owner=合言葉 をつけて開くと、この端末に覚える（合言葉の SHA-256 を OWNER_HASH に入れる）
var OWNER_HASH = "8258734f527d3abb509114123f48c80e89da94915fd6fc5ea2466ab20e9398f9";
(function () {
  if (!SITE_MAINTENANCE) return;
  var OK = "physics-hp-owner";
  function sha256(str) {
    var b = unescape(encodeURIComponent(str)), K = [], H = [], i, j;
    function isP(n) { for (var f = 2; f * f <= n; f++) if (n % f === 0) return false; return true; }
    function fr(x) { return ((x - Math.floor(x)) * 4294967296) | 0; }
    for (i = 2, j = 0; j < 64; i++) if (isP(i)) { if (j < 8) H[j] = fr(Math.pow(i, 1 / 2)); K[j++] = fr(Math.pow(i, 1 / 3)); }
    var w = [], l = b.length * 8; b += "\x80"; while (b.length % 64 !== 56) b += "\x00";
    for (i = 0; i < b.length; i++) w[i >> 2] |= b.charCodeAt(i) << (24 - (i % 4) * 8);
    w.push((l / 4294967296) | 0, l | 0);
    function r(x, n) { return (x >>> n) | (x << (32 - n)); }
    for (j = 0; j < w.length; j += 16) {
      var W = w.slice(j, j + 16), a = H.slice(0);
      for (i = 0; i < 64; i++) {
        if (i >= 16) { var x = W[i - 15], y = W[i - 2]; W[i] = (W[i - 16] + (r(x, 7) ^ r(x, 18) ^ (x >>> 3)) + W[i - 7] + (r(y, 17) ^ r(y, 19) ^ (y >>> 10))) | 0; }
        var t1 = a[7] + (r(a[4], 6) ^ r(a[4], 11) ^ r(a[4], 25)) + ((a[4] & a[5]) ^ (~a[4] & a[6])) + K[i] + W[i];
        var t2 = (r(a[0], 2) ^ r(a[0], 13) ^ r(a[0], 22)) + ((a[0] & a[1]) ^ (a[0] & a[2]) ^ (a[1] & a[2]));
        a = [(t1 + t2) | 0].concat(a.slice(0, 3), [(a[3] + t1) | 0], a.slice(4, 7));
      }
      for (i = 0; i < 8; i++) H[i] = (H[i] + a[i]) | 0;
    }
    return H.map(function (v) { return ("0000000" + (v >>> 0).toString(16)).slice(-8); }).join("");
  }
  var q = ""; try { q = new URLSearchParams(location.search).get("owner") || ""; } catch (e) {}
  var saved = ""; try { saved = localStorage.getItem(OK) || ""; } catch (e) {}
  if (q && sha256(q) === OWNER_HASH) { try { localStorage.setItem(OK, q); } catch (e) {} return; }
  if (saved && sha256(saved) === OWNER_HASH) return;
  try { window.stop(); } catch (e) {}
  document.documentElement.innerHTML = '<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>メンテナンス中</title></head>'
    + '<body style="margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;font-family:sans-serif;color:#333;background:#fff">'
    + '<p>メンテナンス中です。</p></body>';
  throw new Error("maintenance");
})();

// インスタ経由（instagram.com から来た・インスタのアプリ内ブラウザ）なら中身を出さない。URL を直接開けば見られる簡易ブロック
(function () {
  var ref = "";
  try { ref = new URL(document.referrer).hostname; } catch (e) {}
  if (!/(^|\.)instagram\.com$/i.test(ref) && !/Instagram/i.test(navigator.userAgent || "")) return;
  try { window.stop(); } catch (e) {}
  document.documentElement.innerHTML = '<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>表示できません</title></head>'
    + '<body style="margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;font-family:sans-serif;color:#333;background:#fff">'
    + '<p>このページは表示できません</p></body>';
  throw new Error("blocked");
})();

// =============================================
//  パスワード画面（ふだんは触らなくてOK）
//  パスワードとパスワード画面の一言は「管理」ページで変えられます（Apps Script に保存）。
//  Apps Script に届かないときは、前に読んだもの → config.js の passwordHash の順で使います。
//  どれも空なら何もしません。
//  ※ GitHub Pages ではファイルが公開されるので、これは「目隠し」程度の守りです。
// =============================================
// サイト全体の「うんちまみれ」（かくし要素）：この端末に印があるときだけ poo.js を読みこむ。くわしくは poo.js
(function () {
  var K = "physics-hp-poo", src = ((document.currentScript && document.currentScript.src) || "").replace(/gate\.js.*$/, "poo.js?v=16");
  // うんち刑（2026-12-17）：管理ページで💩を押された人。印は localStorage の physics-hp-poo-z とクッキーの両方に置き、片方だけ消されても戻す
  var Z = "physics-hp-poo-z";
  function zCookie() { return /(?:^|;\s*)phpz=1/.test(document.cookie || ""); }
  function jailed() {
    var z = false; try { z = !!localStorage.getItem(Z); } catch (e) {}
    if (z && !zCookie()) try { document.cookie = "phpz=1;path=/;max-age=315360000;samesite=lax"; } catch (e) {}
    if (!z && zCookie()) { z = true; try { localStorage.setItem(Z, "1"); } catch (e) {} }
    return z;
  }
  function has() { if (jailed()) return true; try { return !!localStorage.getItem(K); } catch (e) { return false; } }
  function load() {
    if (window.PooCurse) return window.PooCurse.sync();
    if (!/poo\.js/.test(src) || document.getElementById("poo-js")) return;
    var s = document.createElement("script"); s.id = "poo-js"; s.src = src; (document.head || document.documentElement).appendChild(s);
  }
  window.pooCurse = {
    on: has,
    // 印をつけて、一言 → うんちが一気に降る演出を出す（cb は降りはじめるときに呼ばれる）
    strike: function (cb) {
      try { localStorage.setItem(K, String(Date.now())); } catch (e) {}
      if (window.PooCurse) return window.PooCurse.strike(cb);
      window.__pooStrike = cb || true; load();
    },
    clear: function () { try { localStorage.removeItem(K); } catch (e) {} if (window.PooCurse) window.PooCurse.sync(); },
    jailed: jailed,
    // ランキングの返事で決まる（on：刑にする／off：シートの行が消された）
    jail: function (on) {
      if (on) { try { localStorage.setItem(Z, "1"); } catch (e) {} jailed(); load(); }
      else { try { localStorage.removeItem(Z); } catch (e) {} try { document.cookie = "phpz=;path=/;max-age=0"; } catch (e) {} if (window.PooCurse) window.PooCurse.sync(); }
    }
  };
  if (has()) load();
  function check() { if (has()) load(); else if (window.PooCurse) window.PooCurse.sync(); }
  window.addEventListener("storage", function (ev) { if (ev.key === K || ev.key === Z) check(); });
  // 「戻る」でページがそのまま出てきたとき（スマホに多い）や、別のタブからもどったときにも見直す
  window.addEventListener("pageshow", function (ev) { if (ev.persisted) check(); });
  document.addEventListener("visibilitychange", function () { if (!document.hidden) check(); });
})();

(function () {
  var cfg = typeof CONFIG !== "undefined" ? CONFIG : {};
  var CFG_HASH = String(cfg.passwordHash || "").trim().toLowerCase();
  var KEY = "physics-hp-auth", HASH_KEY = "physics-hp-sitehash";
  function get(k) { try { return localStorage.getItem(k) || ""; } catch (e) { return ""; } }
  function put(k, v) { try { if (v) localStorage.setItem(k, v); else localStorage.removeItem(k); } catch (e) {} }
  var isHash = function (h) { return /^[0-9a-f]{64}$/.test(h); };
  var HASH = get(HASH_KEY) || CFG_HASH; // いま分かっている最新のパスワード

  // パスワード画面の一言：管理ページで書いたもの（Apps Script）→ 前に読んだもの → config.js の gateWord
  var WORD_KEY = "physics-hp-gateword";
  var gateWord = { word: String(cfg.gateWord || ""), wordEn: String(cfg.gateWordEn || "") };
  try { var saved = JSON.parse(get(WORD_KEY) || "null"); if (saved && typeof saved.word === "string") gateWord = saved; } catch (e) {}

  // Apps Script から最新の設定（パスワード・今日の一言）を読む。app.js もこれを使い回します
  var url = String(cfg.questionUrl || "").trim();
  var tReq = pnow();
  var info = url && window.fetch
    ? fetch(url, { cache: "no-store" }).then(function (r) { return r.json(); }).catch(function () { return null; })
    : Promise.resolve(null);
  window.SITE_INFO = info;

  // サーバー（Apps Script）の時刻。本体の時計をずらしても変わらない。つながらないときは本体の時計
  function pnow() { return window.performance && performance.now ? performance.now() : Date.now(); }
  var srvAt = 0, perfAt = 0;
  function takeTime(j, t0) { if (j && +j.now > 0) { var p = pnow(); srvAt = +j.now; perfAt = (t0 + p) / 2; } }
  info.then(function (j) { takeTime(j, tReq); });
  // スリープから戻ったら合わせ直す（スマホは寝ている間 performance.now が止まることがある）
  var lastSync = 0;
  document.addEventListener("visibilitychange", function () {
    if (document.hidden || !url || !window.fetch || Date.now() - lastSync < 5000) return;
    lastSync = Date.now(); var t0 = pnow();
    fetch(url + (url.indexOf("?") < 0 ? "?" : "&") + "time=1", { cache: "no-store" }).then(function (r) { return r.json(); })
      .then(function (j) { takeTime(j, t0); }).catch(function () {});
  });
  window.SiteTime = {
    now: function () { return srvAt ? Math.round(srvAt + pnow() - perfAt) : Date.now(); },
    synced: function () { return !!srvAt; },
    // 日本時間の Date（getUTC〜 で読む）
    jst: function () { return new Date(this.now() + 9 * 3600000); },
  };

  // 管理ページでパスワードを変えた人は、そのまま見られるようにする
  window.SiteGate = {
    remember: function (h) { HASH = h; put(HASH_KEY, h); put(KEY, h); },
    word: function () { return { word: gateWord.word, wordEn: gateWord.wordEn }; },
    setWord: setGateWord,
    preview: preview,
  };

  // 見た目。S は「どの箱に当てるか」（本物の画面は #pw-gate、管理ページのプレビューは別の箱）
  function gateCss(S) {
    return (S + "{display:flex;padding:16px;background:#0a0f1f;font-family:'Noto Sans JP','Hiragino Sans',Meiryo,sans-serif;color:#e9edf7}" +
      "S .col{width:min(360px,100%);margin:auto;display:grid;gap:14px}" +
      "S .gate-word{margin:0;padding:12px 16px;border-radius:14px;background:rgba(79,124,255,.12);border:1px solid rgba(79,124,255,.35);" +
      "font-size:.95rem;line-height:1.7;text-align:center;white-space:pre-wrap;overflow-wrap:anywhere;color:#e9edf7}" +
      "S .gate-word[hidden]{display:none}" +
      "S form{background:#131a2e;border:1px solid #232c45;border-radius:18px;padding:28px;display:grid;gap:14px;box-shadow:0 30px 80px rgba(0,0,0,.5)}" +
      "S .mark{width:44px;height:44px;border-radius:12px;display:grid;place-items:center;font-weight:800;font-size:20px;background:linear-gradient(135deg,#4f7cff,#9b5cff);color:#fff}" +
      "S h1{margin:0;font-size:1.2rem;color:#e9edf7}S p{margin:0;color:#9aa5bf;font-size:.9rem}" +
      "S input{font:inherit;font-size:1rem;color:#e9edf7;background:#0b1020;border:1px solid #232c45;border-radius:12px;padding:12px 14px;width:auto;min-height:0}" +
      "S input:focus{outline:2px solid #4f7cff;outline-offset:-1px}" +
      "S button{font:inherit;font-weight:700;border:0;border-radius:999px;padding:12px;cursor:pointer;color:#fff;background:linear-gradient(135deg,#4f7cff,#9b5cff)}" +
      "S .err{color:#ff8a9a;font-size:.85rem;min-height:1.2em}" +
      "S .top{display:flex;justify-content:space-between;align-items:center}" +
      "S button.lang{font-size:.78rem;padding:5px 12px;background:transparent;border:1px solid #33405f;color:#e9edf7}").replace(/S /g, S + " ");
  }
  var hide = document.createElement("style"), box = null;
  hide.textContent =
    "html{visibility:hidden!important}" +
    "#pw-gate,#pw-gate *{visibility:visible!important}" +
    "#pw-gate{position:fixed;inset:0;z-index:2147483647;overflow:auto}" + gateCss("#pw-gate");
  // 言語（サイトの「EN」ボタンと同じ設定を使う）
  var LANG_KEY = "physics-hp-lang", lang = "ja";
  try { if (localStorage.getItem(LANG_KEY) === "en") lang = "en"; } catch (e) {}
  var TEXT = {
    ja: { title: "パスワードを入力してください", text: "このサイトを見るにはパスワードが必要です。", label: "パスワード", open: "ひらく", wrong: "パスワードがちがいます。", wait: "あと{m}分お待ちください。", lang: "English" },
    en: { title: "Enter the password", text: "A password is required to view this site.", label: "Password", open: "Open", wrong: "Wrong password.", wait: "Please wait {m} min.", lang: "日本語" },
  };

  function sha256(text) {
    return crypto.subtle.digest("SHA-256", new TextEncoder().encode(text)).then(function (buf) {
      return Array.prototype.map.call(new Uint8Array(buf), function (b) { return b.toString(16).padStart(2, "0"); }).join("");
    });
  }

  var MARKUP =
    '<div class="col"><p class="gate-word" hidden></p>' +
    '<form autocomplete="on"><div class="top"><div class="mark">Φ</div><button type="button" class="lang"></button></div><h1></h1><p></p>' +
    '<input type="password" name="password" autocomplete="current-password" required>' +
    '<div class="err" aria-live="polite"></div><button type="submit" class="go"></button></form></div>';
  // 画面の文字を言語に合わせて入れる（本物の画面とプレビューで共通）
  function paintBox(el, lg, w) {
    var t = TEXT[lg], err = el.querySelector(".err");
    var text = String((lg === "en" && w.wordEn) || w.word || "").trim();
    var wEl = el.querySelector(".gate-word");
    wEl.textContent = text;
    wEl.hidden = !text;
    el.querySelector("h1").textContent = t.title;
    el.querySelector("form > p").textContent = t.text;
    el.querySelector("input").setAttribute("aria-label", t.label);
    el.querySelector(".go").textContent = t.open;
    el.querySelector(".lang").textContent = t.lang;
    if (err.textContent) err.textContent = t.wrong;
    if (el === box) lockMsg();
  }
  function setGateWord(w) {
    gateWord = { word: String((w && w.word) || ""), wordEn: String((w && w.wordEn) || "") };
    put(WORD_KEY, JSON.stringify(gateWord));
    if (box) paintBox(box, lang, gateWord);
  }

  // 管理ページ用：パスワード画面の見本を el の中に出す。戻り値の update(一言) で書きかえ
  var previewCss = false;
  function preview(el, w) {
    if (!previewCss) {
      var st = document.createElement("style");
      st.textContent = ".gate-preview{border-radius:14px;min-height:420px;padding:24px 16px}" + gateCss(".gate-preview");
      document.head.appendChild(st);
      previewCss = true;
    }
    var lg = lang, cur = w || gateWord;
    el.classList.add("gate-preview");
    el.innerHTML = MARKUP;
    var input = el.querySelector("input");
    input.required = false; input.tabIndex = -1; input.placeholder = "••••";
    el.querySelector("form").addEventListener("submit", function (e) { e.preventDefault(); });
    el.querySelector(".go").type = "button";
    el.querySelector(".lang").addEventListener("click", function () { lg = lg === "en" ? "ja" : "en"; paintBox(el, lg, cur); });
    paintBox(el, lg, cur);
    return { update: function (nw) { cur = nw; paintBox(el, lg, cur); } };
  }

  // 3回まちがえたら30分入力できない（この端末だけ）
  var FAIL_KEY = "physics-hp-fails", MAX_FAILS = 3, WAIT_MS = 30 * 60 * 1000, waitTimer = null;
  function fails() {
    var f = null;
    try { f = JSON.parse(get(FAIL_KEY) || "null"); } catch (e) {}
    if (!f || typeof f.n !== "number" || (f.n < MAX_FAILS && Date.now() - f.t > WAIT_MS)) return { n: 0, t: 0 }; // 前のまちがいは30分で忘れる
    return f;
  }
  function waitLeft() { var f = fails(); return f.n >= MAX_FAILS ? Math.max(0, f.t + WAIT_MS - Date.now()) : 0; }
  function lockMsg() {
    if (!box) return;
    var left = waitLeft(), input = box.querySelector("input"), go = box.querySelector(".go"), err = box.querySelector(".err");
    if (!left && fails().n >= MAX_FAILS) put(FAIL_KEY, "");
    input.disabled = go.disabled = !!left;
    if (left) err.textContent = TEXT[lang].wait.replace("{m}", Math.ceil(left / 60000));
    else if (waitTimer) { err.textContent = ""; input.focus(); }
    clearTimeout(waitTimer); waitTimer = left ? setTimeout(lockMsg, Math.min(left, 30000)) : null;
  }
  function show() {
    if (box || !lockedNow) return;
    box = document.createElement("div");
    box.id = "pw-gate";
    box.innerHTML = MARKUP;
    document.body.appendChild(box);
    var form = box.querySelector("form"), input = box.querySelector("input"), err = box.querySelector(".err");
    function paint() {
      document.documentElement.lang = lang;
      paintBox(box, lang, gateWord);
    }
    paint();
    box.querySelector(".lang").addEventListener("click", function () {
      lang = lang === "en" ? "ja" : "en";
      try { localStorage.setItem(LANG_KEY, lang); } catch (x) {}
      paint();
      if (typeof setLang === "function") setLang(lang); // サイトの表示も合わせる
      input.focus();
    });
    input.focus();
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (waitLeft()) return lockMsg();
      var go = box.querySelector(".go");
      go.disabled = true;
      // 最新のパスワードを読み終えるまで少し待つ（最大5秒）
      var wait = new Promise(function (ok) { setTimeout(ok, 5000); });
      Promise.race([info, wait]).then(function () { return sha256(input.value); }).then(function (h) {
        go.disabled = false;
        if (!HASH || h === HASH) {
          put(KEY, HASH);
          put(FAIL_KEY, "");
          unlock();
        } else {
          var f = fails();
          put(FAIL_KEY, JSON.stringify({ n: f.n + 1, t: Date.now() }));
          err.textContent = TEXT[lang].wrong;
          input.select();
          lockMsg();
        }
      });
    });
  }
  var lockedNow = false;
  function lock() {
    if (lockedNow) return;
    lockedNow = true;
    document.head.appendChild(hide);
    if (document.body) show(); else document.addEventListener("DOMContentLoaded", show);
  }
  function unlock() {
    lockedNow = false;
    if (box) { box.remove(); box = null; }
    hide.remove();
  }
  // 英語のページで生徒のログイン（english/student.js）が動いているときは、サイトのパスワードは聞かない
  function check() { if (window.STUDENT_GATE) return unlock(); if (HASH && get(KEY) !== HASH) lock(); else unlock(); }
  check();

  // 最新のパスワードが届いたら、変わっていればもう一度パスワードを聞く
  info.then(function (j) {
    if (!j || typeof j !== "object") return; // 読めなかった → いまのまま
    // パスワード画面の一言（まだ一度も書いていなければ config.js のまま）
    if (typeof j.gateWord === "string") setGateWord({ word: j.gateWord, wordEn: j.gateWordEn || "" });
    var remote = String(j.siteHash || "").toLowerCase();
    if (!isHash(remote)) remote = "";
    put(HASH_KEY, remote);
    var next = remote || CFG_HASH;
    if (next !== HASH) { HASH = next; check(); }
  });
})();

// 解説ページを「…html#d-3」のように開いたとき：その設問の解説を開いて、図もその設問にする（本番モードの「解説」から来たとき）
(function () {
  function go() {
    var m = /^#d-(\d+)$/.exec(location.hash || "");
    var d = m && document.getElementById("d-" + m[1]);
    if (!d || d.tagName !== "DETAILS") return;
    d.open = true;
    var b = document.querySelector('.qb[data-q="' + m[1] + '"]');
    if (b) b.click();
    setTimeout(function () { d.scrollIntoView({ block: "start" }); }, 80);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", function () { setTimeout(go, 0); });
  else go();
  window.addEventListener("hashchange", go);
})();

// 設問の「▶ Play」：押すと上のアニメへ飛ぶ → 飛んだあとだけアニメの上に「↩ Back」を出して、読んでいた設問へ戻れるようにする
// （fixed で浮かせると何かにかぶるので、.stage の先頭に 1 行だけ差しこむ）
(function () {
  var row = null, stage = null, from = null, offset = 0, left = false;
  function seen(el) { var r = el.getBoundingClientRect(); return r.bottom > 0 && r.top < innerHeight; }
  function showBack() { if (row && !row.parentNode) stage.insertBefore(row, stage.firstChild); }
  // 消すとき：下の内容が上にずれないよう、見ている位置をそのまま保つ
  function hideBack() {
    if (!row || !row.parentNode) return;
    var a = from, t = a && a.getBoundingClientRect().top;
    row.remove();
    if (a) { var d = a.getBoundingClientRect().top - t; if (d) scrollBy(0, d); }
  }
  function makeBack() {
    var st = document.createElement("style");
    st.textContent = ".goto-back-row{display:flex;justify-content:flex-end;padding:6px 6px 2px}" +
      ".goto-back{padding:6px 14px;min-height:36px;border:1px solid rgba(0,0,0,.18);border-radius:999px;background:#fff;color:#222;font:600 14px/1 system-ui,sans-serif;cursor:pointer}";
    document.head.appendChild(st);
    row = document.createElement("div"); row.className = "goto-back-row";
    var b = document.createElement("button");
    b.type = "button"; b.className = "goto-back"; b.textContent = "↩ Back";
    b.addEventListener("click", function () {
      var a = from;
      row.remove(); from = null;
      if (!a) return;
      var y = a.getBoundingClientRect().top + scrollY - offset;
      scrollTo({ top: Math.max(0, y), behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
    });
    row.appendChild(b);
  }
  function setup() {
    var gs = document.querySelectorAll("button.goto");
    stage = document.querySelector(".stage");
    if (!gs.length || !stage) return;
    gs.forEach(function (b) { if (b.textContent.trim() === "この状況にする") b.textContent = "▶ Play"; });
    makeBack();
    // 押した瞬間の位置を覚える（ページ側のスクロールより先に動くように capture で）
    document.addEventListener("click", function (e) {
      var b = e.target.closest && e.target.closest("button.goto");
      if (!b) return;
      from = b; offset = b.getBoundingClientRect().top; left = false;
      setTimeout(function () { if (from === b && !seen(b)) { left = true; showBack(); } }, 700);
    }, true);
    // 自分でスクロールして設問のところまで戻ったら消す
    addEventListener("scroll", function () {
      if (!from) return;
      if (!seen(from)) { if (!left) { left = true; showBack(); } }
      else if (left) { hideBack(); from = null; }
    }, { passive: true });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", setup); else setup();
})();

// 「▶ Play」を出さない設問（アニメにしても意味がうすい設問）。ページ名 → <details> の id。
// 元に戻すときは、ここから消すだけ（HTML 側はそのまま）。
(function () {
  var NOPLAY = {
    "tohoku2007-q2-diode-bulbs-nonohmic-iv-graph-operating-point": ["d-1b", "d-2a"],
    "tohoku2007-q3-cylinder-piston-isothermal-isobaric-adiabatic-heater": ["d-2a", "d-2b", "d-2c", "d-3b", "d-3c"],
    "tohoku2007-late-q2-straight-current-pickup-coil-lc-oscillation-joule-heat": ["d-1b", "d-1d", "d-2b", "d-2d", "d-3a", "d-3b"],
    "tohoku2007-late-q3-neutron-bragg-diffraction-elastic-collision-moderation": ["d-1c", "d-1d", "d-1e", "d-2b", "d-2c", "d-2d"],
    "tsukuba2007-q1-bead-on-tilted-rod-friction-rotation": ["d-2", "d-4"],
    "tsukuba2007-q2-velocity-selector-mass-spectrometer": ["d-3", "d-4", "d-5", "d-6"],
    "tsukuba2007-q3-constant-volume-pressure-molar-heat-adiabatic": ["d-3", "d-4"],
    "tsukuba2007-q4-boron-neutron-capture-reaction-energy-gamma": ["d-1", "d-3", "d-4"],
    "osaka2007-q1-rod-on-step-edge-friction-region": ["d-6", "d-7"],
    "osaka2007-q3-connected-pistons-lift-liquid": ["d-5"],
    "osaka2007-late-q1-planet-swing-by-hyperbola": ["d-1", "d-3", "d-4"],
    "osaka2007-late-q2-conducting-plates-surface-charge-switches": ["d-6"],
    "osaka2007-late-q3-spherical-refraction-lens-focal-length": ["d-4", "d-6"],
    "chiba2007-q2-block-start-moving-static-friction-angle": ["d-1", "d-4"],
    "chiba2007-q4-solenoid-inductance-stretching-force-energy": ["d-1", "d-6"],
    "chiba2007-q5-dielectric-capacitors-series-potential": ["d-1", "d-6"],
    "chiba2007-q6-ac-resistor-coil-capacitor-bulbs-frequency": ["d-3"],
    "chiba2007-q7-sine-wave-fixed-end-reflection-standing-wave": ["d-1", "d-2", "d-5"],
    "chiba2007-q8-ideal-gas-four-processes-heat-comparison": ["d-1", "d-2"],
    "kyoto2007-q1-buffer-reduced-mass": ["d-1"],
    "kyoto2007-q2-magnet-coils-terminal-speed": ["d-p1"],
    "kyoto2007-q3-rubber-band-heat-engine": ["d-2"],
    "nagoya2007-q2-square-dielectric-capacitor-force": ["d-2", "d-3", "d-4"],
    "nagoya2007-q3-laser-grating-medium": ["d-a"],
    "nitech2007-q2-capacitor-dielectric-charge-motion": ["d-11"]
  };
  var page = decodeURIComponent(location.pathname.split("/").pop() || "").replace(/\.html?$/, "");
  var ids = NOPLAY[page];
  if (!ids) return;
  function hide() {
    ids.forEach(function (id) {
      var d = document.getElementById(id);
      if (d) d.querySelectorAll("button.goto").forEach(function (b) { b.style.display = "none"; });
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", hide); else hide();
})();

// 各設問の折りたたみ「Comment」「生徒からの質問」：「アニメーションについて」の下に入れる（ない設問は解説のいちばん下）。
// 中身は comments.json（ページ名 → 設問の <details> の id → {"comment": "…", "question": "…"}、HTML と \( \) の数式が使える）。
// 書いていないところは「まだ」。
(function () {
  var me = document.currentScript;
  var base = ((me && me.src) || "").replace(/[^\/]*$/, "");
  var page = decodeURIComponent(location.pathname.split("/").pop() || "").replace(/\.html?$/, "");
  var ITEMS = [["comment", "Comment"], ["question", "生徒からの質問"]];
  var made = [];
  function block(id) {
    var wrap = document.createDocumentFragment();
    ITEMS.forEach(function (it) {
      var c = document.createElement("div"); c.className = "cq"; c.dataset.k = it[0];
      var h = document.createElement("button"); h.type = "button"; h.className = "cq-h";
      h.setAttribute("aria-expanded", "false"); h.textContent = it[1];
      var b = document.createElement("div"); b.className = "cq-b empty"; b.hidden = true; b.textContent = "まだ";
      h.addEventListener("click", function () {
        var o = h.getAttribute("aria-expanded") !== "true";
        h.setAttribute("aria-expanded", o ? "true" : "false"); b.hidden = !o;
      });
      c.appendChild(h); c.appendChild(b); wrap.appendChild(c);
      made.push({ id: id, k: it[0], b: b });
    });
    return wrap;
  }
  function fill(data) {
    var p = data && data[page]; if (!p) return;
    made.forEach(function (m) {
      var t = p[m.id] && p[m.id][m.k];
      if (!t) return;
      m.b.innerHTML = t; m.b.classList.remove("empty");
      if (window.renderMathInElement) try {
        renderMathInElement(m.b, { delimiters: [{ left: "$$", right: "$$", display: true }, { left: "\\(", right: "\\)", display: false }],
          throwOnError: false, trust: true, strict: "ignore", macros: typeof KMAC !== "undefined" ? KMAC : {} });
      } catch (e) {}
    });
  }
  function setup() {
    var root = document.getElementById("kaisetsu");
    if (!root || !/\/animations\/[^\/]*$/.test(location.pathname)) return;
    root.querySelectorAll("details[id]").forEach(function (d) {
      var body = d.querySelector(":scope>.body");
      if (!body || body.querySelector(":scope>.cq")) return;
      var sx = body.querySelector(":scope>.s-x");
      // 設問でない見出しだけのカード（教科書ページの「横波」など）には付けない
      if (!sx && !d.querySelector(":scope>summary .ans")) return;
      var where = sx || body, anim = null;
      where.querySelectorAll(".box").forEach(function (x) {
        var t = x.firstElementChild;
        if (t && t.tagName === "B" && t.textContent.indexOf("アニメーションについて") === 0) anim = x;
      });
      var blk = block(d.id);
      if (anim) anim.parentNode.insertBefore(blk, anim.nextSibling);
      else if (sx) sx.appendChild(blk);
      else { var g = body.querySelector(":scope>button.goto"); body.insertBefore(blk, g); }
    });
    if (!made.length) return;
    var st = document.createElement("style");
    st.textContent = ".cq{margin:8px 0;border:1px solid var(--line,#d9dce1);border-radius:8px;background:var(--bg,#fff)}" +
      ".cq-h{display:flex;align-items:center;gap:8px;width:100%;min-height:40px;padding:8px 12px;border:0;background:none;color:var(--ink,#16181c);font:inherit;font-weight:600;text-align:left;cursor:pointer}" +
      ".cq-h::before{content:\"＋\";color:var(--acc,#2f4fa8)}.cq-h[aria-expanded=true]::before{content:\"－\"}" +
      ".cq-b{padding:0 12px 10px;line-height:1.75}.cq-b.empty{color:var(--mute,#5b6068)}";
    document.head.appendChild(st);
    if (window.fetch) fetch(base + "comments.json", { cache: "no-cache" }) /* 直したらすぐ出るように、毎回サーバーに新しいかを確かめる */.then(function (r) { return r.ok ? r.json() : null; }).then(fill).catch(function () {});
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", setup); else setup();
})();
