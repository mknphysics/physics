// =============================================
//  英語のページ（english/）の「アプリ化」と「生徒ごとのログイン」
//  ・アプリ化：sw.js（オフライン用の保存）と manifest.webmanifest（ホーム画面のアイコン）を使う
//  ・ログイン：config.js の studentUrl（英検アプリ用の Apps Script の URL）が入っているときだけ動く。
//    英語のページは、サイトのパスワードの代わりに「生徒のID・パスワード」を聞く。
//    IDとパスワードの確認は Apps Script（先生のスプレッドシート）がする。名簿はサイトには置かない。
//    ※ GitHub Pages のファイルそのものは公開されているので、ファイルを直接ぬき出す人までは止められない（目隠し）。
//  どのページも <head> で config.js → student.js → gate.js の順に読む（gate.js より先に読むこと）
// =============================================
(function () {
  var me = (document.currentScript && document.currentScript.src) || "";
  var BASE = me.replace(/student\.js.*$/, "");               // …/english/
  var standalone = !!((window.matchMedia && matchMedia("(display-mode: standalone)").matches) || navigator.standalone === true);
  window.EIKEN_APP = { base: BASE, standalone: standalone };

  // ---------- アプリ化：オフライン用の保存 ----------
  if ("serviceWorker" in navigator && /^https:|^http:\/\/(localhost|127\.0\.0\.1)/.test(BASE)) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register(BASE + "sw.js", { scope: BASE }).catch(function () {});
    });
  }

  function get(k) { try { return localStorage.getItem(k) || ""; } catch (e) { return ""; } }
  function put(k, v) { try { if (v) localStorage.setItem(k, v); else localStorage.removeItem(k); } catch (e) {} }
  var lang = get("physics-hp-lang") === "en" ? "en" : "ja";
  function T(ja, en) { return lang === "en" ? en : ja; }

  // ---------- アプリで開いているとき：物理のHPへのリンクは英語のホームへ ----------
  if (standalone) {
    document.addEventListener("click", function (ev) {
      var a = ev.target && ev.target.closest && ev.target.closest("a[href]");
      if (!a || a.target === "_blank" || ev.defaultPrevented) return;
      var u = a.href || "";
      if (u.indexOf(location.origin) === 0 && u.indexOf(BASE) !== 0) { ev.preventDefault(); location.href = BASE; }
    }, true);
    var fix = function (a) {
      if (/物理のHP|Physics HP/.test(a.textContent)) a.textContent = /Physics HP/.test(a.textContent) ? "← Home" : "← ホーム";
    };
    document.addEventListener("DOMContentLoaded", function () {
      Array.prototype.forEach.call(document.querySelectorAll("a[href^='../']"), function (a) {
        fix(a);
        if (window.MutationObserver) new MutationObserver(function () { fix(a); }).observe(a, { childList: true, characterData: true, subtree: true });
      });
    });
  }

  // ---------- 生徒のログイン ----------
  var cfg = typeof CONFIG !== "undefined" ? CONFIG : {};
  var URL_ = String(cfg.studentUrl || "").trim();
  var listeners = [];
  window.Student = {
    enabled: !!URL_,
    info: function () { return sess(); },
    onChange: function (cb) { listeners.push(cb); },
    logout: logout,
  };
  if (!URL_) return;
  window.STUDENT_GATE = true; // gate.js はサイトのパスワードを聞かない

  var SK = "eiken-student", DK = "eiken-device", CK = "eiken-student-chk";
  var CHECK_EVERY = 10 * 60 * 1000;          // サーバーに「まだ使えるか」を聞く間かく（10分）
  var OFFLINE_DAYS = 30;                     // ずっとネットにつながないとき、この日数でログインしなおし

  function dev() {
    var d = get(DK);
    if (!/^[a-z0-9]{8,40}$/.test(d)) {
      d = (Math.random().toString(36).slice(2) + Math.random().toString(36).slice(2) + Date.now().toString(36)).slice(0, 24);
      put(DK, d);
    }
    return d;
  }
  function sess() { try { var s = JSON.parse(get(SK) || "null"); return s && s.id && s.token ? s : null; } catch (e) { return null; } }
  function save(s) { put(SK, s ? JSON.stringify(s) : ""); listeners.forEach(function (cb) { try { cb(s); } catch (e) {} }); }
  function post(body) {
    body.dev = dev();
    return fetch(URL_, { method: "POST", body: new URLSearchParams(body) }).then(function (r) { return r.json(); });
  }

  var MSG = {
    wrong: ["IDかパスワードがちがいます。", "Wrong ID or password."],
    stopped: ["このIDはいま使えません。先生に聞いてください。", "This ID is turned off. Ask your teacher."],
    devices: ["このIDで使える端末の数をこえています。先生に聞いてください。", "Too many devices for this ID. Ask your teacher."],
    wait: ["まちがいが多いので、10分たってからもう一度。", "Too many tries. Wait 10 minutes."],
    net: ["つながりませんでした。インターネットを確かめてください。", "Couldn't connect. Check your internet."],
    old: ["しばらく確かめていないので、もう一度ログインしてください。", "Please log in again."],
    out: ["ログアウトしました。", "Logged out."],
  };
  function msg(code) { var m = MSG[code]; return m ? T(m[0], m[1]) : code ? T("うまくいきませんでした。", "Something went wrong.") : ""; }

  // 見た目（サイトのパスワード画面と同じ色）
  var hide = document.createElement("style");
  hide.textContent =
    "html{visibility:hidden!important}#st-gate,#st-gate *{visibility:visible!important}" +
    "#st-gate{position:fixed;inset:0;z-index:2147483647;overflow:auto;display:flex;padding:16px;background:#0a0f1f;color:#e9edf7;" +
    "font-family:'Noto Sans JP','Hiragino Sans',Meiryo,sans-serif}" +
    "#st-gate form{width:min(360px,100%);margin:auto;background:#131a2e;border:1px solid #232c45;border-radius:18px;padding:26px;display:grid;gap:12px;box-shadow:0 30px 80px rgba(0,0,0,.5)}" +
    "#st-gate .st-top{display:flex;justify-content:space-between;align-items:center}" +
    "#st-gate img{width:52px;height:58px}" +
    "#st-gate h1{margin:0;font-size:1.2rem;color:#e9edf7}#st-gate p{margin:0;color:#9aa5bf;font-size:.88rem}" +
    "#st-gate input{font:inherit;font-size:1rem;color:#e9edf7;background:#0b1020;border:1px solid #232c45;border-radius:12px;padding:12px 14px;width:100%;box-sizing:border-box}" +
    "#st-gate input:focus{outline:2px solid #4f7cff;outline-offset:-1px}" +
    "#st-gate button{font:inherit;font-weight:700;border:0;border-radius:999px;padding:12px;cursor:pointer;color:#fff;background:linear-gradient(135deg,#4f7cff,#9b5cff)}" +
    "#st-gate button:disabled{opacity:.6}" +
    "#st-gate button.lang{font-size:.78rem;padding:5px 12px;background:transparent;border:1px solid #33405f;color:#e9edf7}" +
    "#st-gate .err{color:#ff8a9a;font-size:.85rem;min-height:1.2em}";

  var box = null, locked = false, why = "";
  function show() {
    if (box || !locked) return;
    box = document.createElement("div");
    box.id = "st-gate";
    box.innerHTML =
      '<form autocomplete="on"><div class="st-top"><img src="' + BASE + 'sfx/owl.svg" alt=""><button type="button" class="lang"></button></div>' +
      "<h1></h1><p></p>" +
      '<input name="username" autocomplete="username" autocapitalize="off" autocorrect="off" spellcheck="false" required>' +
      '<input name="password" type="password" autocomplete="current-password" required>' +
      '<div class="err" aria-live="polite"></div><button type="submit" class="go"></button></form>';
    document.body.appendChild(box);
    var form = box.querySelector("form"), ids = form.elements.username, pw = form.elements.password, err = box.querySelector(".err"), go = box.querySelector(".go");
    var last = sess() || {};
    if (last.id) ids.value = last.id;
    function paint() {
      box.querySelector("h1").textContent = T("英単語ゲーム", "English Word Game");
      box.querySelector("p").textContent = T("先生からもらったIDとパスワードを入れてください。", "Enter the ID and password from your teacher.");
      ids.placeholder = "ID"; pw.placeholder = T("パスワード", "Password");
      go.textContent = T("ログイン", "Log in");
      box.querySelector(".lang").textContent = lang === "en" ? "日本語" : "EN";
      err.textContent = msg(why);
    }
    paint();
    box.querySelector(".lang").addEventListener("click", function () {
      lang = lang === "en" ? "ja" : "en"; put("physics-hp-lang", lang); paint();
      if (typeof setLang === "function") try { setLang(lang); } catch (e) {}
    });
    (ids.value ? pw : ids).focus();
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      go.disabled = true; why = ""; err.textContent = "";
      post({ _action: "login", id: ids.value.trim(), pw: pw.value.trim() }).then(function (d) {
        go.disabled = false;
        if (d && d.ok) {
          put(CK, String(Date.now()));
          save({ id: d.id, name: d.name || "", token: d.token, ok: Date.now() });
          unlock();
        } else { why = (d && d.error) || "x"; err.textContent = msg(why); pw.select(); }
      }, function () { go.disabled = false; why = "net"; err.textContent = msg(why); });
    });
  }
  function lock(code) {
    why = code || "";
    if (locked) { if (box) box.querySelector(".err").textContent = msg(why); return; }
    locked = true;
    (document.head || document.documentElement).appendChild(hide);
    if (document.body) show(); else document.addEventListener("DOMContentLoaded", show);
  }
  function unlock() {
    locked = false;
    if (box) { box.remove(); box = null; }
    hide.remove();
  }

  // サーバーに「このIDはまだ使えるか」を聞く（10分に1回まで）。止められていたらログイン画面にもどす
  function check(force) {
    var s = sess();
    if (!s) return;
    if (!force && Date.now() - (+get(CK) || 0) < CHECK_EVERY) return;
    put(CK, String(Date.now()));
    post({ _action: "check", id: s.id, token: s.token }).then(function (d) {
      if (d && d.ok) {
        var cur = sess(); if (!cur || cur.id !== s.id) return;
        cur.ok = Date.now(); cur.name = d.name || ""; cur.token = d.token || cur.token; save(cur);
      } else if (d && /^(wrong|stopped|devices)$/.test(d.error)) {
        save(null); lock(d.error);
      }
    }, function () {});
  }

  function logout() {
    var s = sess();
    if (s) post({ _action: "logout", id: s.id, token: s.token }).catch(function () {});
    save(null); put(CK, "");
    lock("out");
  }

  var s0 = sess();
  if (!s0) lock();
  else if (Date.now() - (s0.ok || 0) > OFFLINE_DAYS * 864e5) { lock("old"); }
  else check(false);
  document.addEventListener("visibilitychange", function () { if (!document.hidden && sess()) check(false); });
  window.addEventListener("online", function () { if (sess()) check(false); });
})();
