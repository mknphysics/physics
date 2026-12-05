// =====================================================================
//  英検 単語ゲームの「対戦」（準1級・1級・2級で共通のファイル）
//  ・6桁のコードで部屋に入り、同じ問題（意味を選ぶ4択）を全員同時に解く。正解と速さで点が入る
//  ・つなぎ方：無料の公開 MQTT 中継サーバー（登録・設定なし）を通して、全員がやりとりする
//    部屋をつくった人（ホスト）の端末が進行役。ほかの人の答えはホストに届き、ホストが部屋のようすを全員に配る
//    中継サーバーは2つ（BROKERS）に同時につなぎ、どちらか片方が通れば遊べる（同じ知らせが2回届いたら1回だけ使う）
//    ライブラリ：lib/mqtt.min.js（MQTT.js 5.17.0、MIT ライセンス。lib/mqtt-LICENSE.txt）
//  ・やりとりする中身は「名前・答え・点」だけ。公開の中継なので、名前はあだ名でよい
//  ・ランダム対戦：級ごとの待合室（q/<級>）で待っている人どうしを2人ずつ組ませる。組んだ2人のうち ID の小さい方が部屋をつくり、
//    コードを相手に送る。2人そろったら自動でスタート。待合室の人数と、対戦画面を開いている人の数（hall）も出す
//  ・対戦の結果は花畑の記録には入らない
//  ・ゲーム本体（eiken-*-quiz.html）とは window.EikenGame でつながる
// =====================================================================
(function () {
"use strict";
var TOP = "mknphysics/eiken-vs/v1/", LIB = "lib/mqtt.min.js?v=5.17.0";
var BROKERS = ["wss://broker.emqx.io:8084/mqtt", "wss://broker.hivemq.com:8884/mqtt"];
var GRADES = {
  "eiken-pre1-v1": { ja: "英検準1級", en: "Eiken Grade Pre-1", page: "eiken-pre1-quiz.html" },
  "eiken-1-v1": { ja: "英検1級", en: "Eiken Grade 1", page: "eiken-1-quiz.html" },
  "eiken-2-v1": { ja: "英検2級", en: "Eiken Grade 2", page: "eiken-2-quiz.html" },
  "eiken-p2-v1": { ja: "英検準2級", en: "Eiken Grade Pre-2", page: "eiken-p2-quiz.html" },
  "eiken-yshk-v1": { ja: "Grade YSHK", en: "Grade YSHK", page: "eiken-yshk-quiz.html" }
};
var COUNT = 3000;      // スタートから1問目までのカウントダウン（ミリ秒）
var REV = 10000;       // 答え・解説・順位を見せる時間（ミリ秒）。ホストは「次へ」で先に進められる
var MAXP = 20;         // 1部屋の人数（光さん：とりあえず20人まで）
var NAME_KEY = "eiken-battle-name", ID_KEY = "eiken-battle-id";

var G = null, T, esc, app;
var on = false, view = "entry", err = "", errHtml = "", lastKey = "", lastPh = "", tickT = 0, bound = false, preCode = "";
var bus = null, role = null, room = null, code = "", waitT = 0;
var seen = {}, offAt = {}, joinSeq = 0, pushT = 0, dq = [], full = false;                                                   // ホストだけが使う
var hostId = "", off = 0, rtts = [], lastPong = 0, lastPing = 0, pend = {}, pendAt = {}, lostNow = false, gone = 0, helloAt = 0, helloN = 0;   // ホスト以外が使う
var fx = {}, fxS = -1;   // 効果音などを1回だけにする印（1ゲームごとに消す）
// ランダム対戦・人数表示（H＝対戦画面を開いているあいだずっとつないでおくロビーのつながり）
var H = null, here = {}, hereAt = 0, qw = {}, qs = null, qBan = {}, qSince = 0, rndOn = false, rndPeer = "", rndGo = 0, libCbs = null;
var myId = "", myName = "";

function ls(k) { try { return localStorage.getItem(k) || ""; } catch (e) { return ""; } }
function rid() { var s = ""; while (s.length < 10) s += Math.random().toString(36).slice(2); return s.slice(0, 10); }
function cleanName(s) { s = String(s == null ? "" : s).replace(/\s+/g, " ").trim(); return Array.from ? Array.from(s).slice(0, 10).join("") : s.slice(0, 10); }
function now() { return Date.now() + off; }
function keys(o) { return Object.keys(o || {}); }
function base() { return TOP + code + "/"; }   // 部屋ごとの話題（topic）：m＝部屋の印、h＝ホストあて、a＝全員あて、d/ID＝その人あて
function cleanId(s) { return String(s || "").replace(/[^a-z0-9]/gi, "").slice(0, 24); }
var NG = function () { return T("つながりませんでした", "Could not connect"); };

// ---------- 中継サーバーとのつながり ----------
// 2つの中継サーバーに同時につなぐ。送るときは両方へ、受けとったものは送り主＋番号で1回だけ使う
function Bus(will, onMsg) {
  var b = { cs: [], subs: {}, tag: rid().slice(0, 5), seq: 0, got: {}, gotQ: [], dead: false, onConnect: null };
  (window.EIKEN_BATTLE_MQTT || BROKERS).forEach(function (u) {   // EIKEN_BATTLE_MQTT は手元で試すとき用
    var c;
    try { c = window.mqtt.connect(u, { clientId: "mknp-" + rid(), keepalive: 20, reconnectPeriod: 2000, connectTimeout: 8000, clean: true, resubscribe: false, will: will || undefined }); } catch (e) { return; }
    c.on("connect", function () {
      if (b.dead) return;
      if (!b.upAt) b.upAt = Date.now();
      var t = keys(b.subs); if (t.length) c.subscribe(t, { qos: 1 });
      if (b.onConnect) b.onConnect();
    });
    c.on("message", function (topic, buf, pkt) {
      if (b.dead) return;
      var s = buf ? buf.toString() : "", m = null;
      if (s) { try { m = JSON.parse(s); } catch (e) { return; } if (!m || typeof m !== "object") return; }
      if (m && m.u) { var k = m.f + ":" + m.u; if (b.got[k]) return; b.got[k] = 1; b.gotQ.push(k); if (b.gotQ.length > 4000) delete b.got[b.gotQ.shift()]; }
      onMsg(topic.slice(topic.lastIndexOf(code + "/") + code.length + 1), m, pkt && pkt.retain, topic);
    });
    c.on("error", function () {});
    b.cs.push(c);
  });
  b.sub = function (t) { b.subs[t] = 1; b.cs.forEach(function (c) { if (c.connected) c.subscribe(t, { qos: 1 }); }); };
  // live＝いまつながっている中継だけに送る（ping など、おくれて届いても意味のないもの）
  b.pub = function (t, m, o) {
    o = o || {};
    var s = typeof m === "string" ? m : JSON.stringify(Object.assign({ f: myId, u: b.tag + (++b.seq) }, m));
    b.cs.forEach(function (c) { if (!o.live || c.connected) { try { c.publish(t, s, { qos: o.qos == null ? 1 : o.qos, retain: !!o.retain }); } catch (e) {} } });
  };
  b.up = function () { return b.cs.some(function (c) { return c.connected; }); };
  b.end = function () { b.dead = true; b.cs.forEach(function (c) { try { c.end(false); } catch (e) {} setTimeout(function () { try { c.end(true); } catch (e) {} }, 3000); }); };
  return b;
}

function bind() {
  G = window.EikenGame; if (!G) return false;
  T = G.T; esc = G.esc; app = G.app;
  if (bound) return true;
  bound = true; setInterval(homeTick, 1000);
  try { myId = sessionStorage.getItem(ID_KEY) || ""; } catch (e) {}
  if (!myId) { myId = rid(); try { sessionStorage.setItem(ID_KEY, myId); } catch (e) {} }
  myName = cleanName(ls(NAME_KEY));
  css();
  app.addEventListener("click", onClick);
  app.addEventListener("change", function (ev) { if (on && ev.target.id === "eblv" && role === "host" && room) { room.cfg.lv = +ev.target.value; push(); }
    if (on && ev.target.id === "ebalt" && role === "host" && room) { room.cfg.alt = +ev.target.value; push(); } });
  app.addEventListener("input", function (ev) { if (on && ev.target.id === "ebcode") ev.target.value = ev.target.value.replace(/[０-９]/g, function (d) { return String.fromCharCode(d.charCodeAt(0) - 65248); }).replace(/\D/g, "").slice(0, 6); });
  app.addEventListener("keydown", function (ev) {
    if (!on || ev.key !== "Enter") return;
    if (ev.target.id === "ebcode") { ev.preventDefault(); join(); }
  });
  document.addEventListener("keydown", function (ev) {
    if (!on || view !== "room" || !room || ev.metaKey || ev.ctrlKey || ev.altKey) return;
    if (/^[1-4]$/.test(ev.key)) pick(+ev.key - 1);
  });
  window.addEventListener("pagehide", function () { if (on) { qStop(true); netOff(); } hallOff(); });
  return true;
}

// ---------- 開く・閉じる ----------
function open(c) {
  if (!bind()) return;
  on = true; view = "entry"; err = ""; errHtml = ""; lastKey = ""; preCode = c || "";
  myName = cleanName(ls(NAME_KEY));   // 設定で名前が変わっているかもしれない
  if (G.catOnly) G.catOnly("kitten");   // 対戦でまちがえたときの猫ミームは子猫だけ（光さん 2026-12-03）
  clearInterval(tickT); tickT = setInterval(tick, 100);
  hereAt = 0; if (H) H.hi = 0;   // 開いたらすぐ「いるよ」を出す
  paint();
  loadLib(hallOn, true);
}
function close() {
  qStop(true); rndOn = false; netOff(); if (H) H.pub(hallT(), { t: "o" }, { qos: 0, live: true }); on = false;   // ロビーのつながりは残す（ホームの「対戦」ボタンに待っている人数を出すため） clearInterval(tickT); if (G.dkBgmStop) G.dkBgmStop(); if (G.stopCat) G.stopCat(); if (G.catOnly) G.catOnly(null);
  [].forEach.call(document.querySelectorAll(".petals"), function (c) { c.parentNode.removeChild(c); });
  try { if (/^#room=/.test(location.hash)) history.replaceState(null, "", location.pathname + location.search); } catch (e) {}
  G.stopVoice(); G.home();
}
function boot() {
  var m = /^#room=(\d{6})$/.exec(location.hash || ""); if (m) return open(m[1]);
  // ホーム：ランダム対戦で待っている人数を「対戦」ボタンに出す（聞くだけで、自分は数に入らない）
  if (bind()) loadLib(hallOn, true);
}
function homeTick() {
  var el = document.getElementById("ebhw"); if (!el) return;
  var n = !on && hallUp() ? waitN() : 0, s = n ? T("（" + n + "人が待っています）", "(" + n + " waiting)") : "";
  if (el.textContent !== s) el.textContent = s;
}
function fail(msg, html) {
  if (rndPeer) { qBan[rndPeer] = Date.now() + 8000; rndPeer = ""; }
  if (rndOn && on && !(room && room.st !== "lobby")) return qStart();   // ランダム対戦で、始まる前につながらなかった → 待合室にもどる
  rndOn = false; netOff(); view = "entry"; err = msg || ""; errHtml = html || ""; lastKey = ""; paint();
}
// 終わったあとにホストが抜けた：結果の画面はそのまま残す（それより前なら、部屋が閉じたと出す）
function hostLeft() {
  if (!room || phase().k !== "end") return fail(room && room.rnd ? T("相手がぬけました", "Your opponent left") : T("部屋が閉じられました", "The room was closed"));
  var r = room, f = fx, fs = fxS; rndPeer = ""; netOff();
  room = r; room.st = "end"; role = "gone"; fx = f; fxS = fs; view = "room"; paint();
}

// つながりを切る（ホストなら部屋が閉じる）
function netOff() {
  var b = bus;
  clearTimeout(waitT); clearTimeout(pushT); pushT = 0;
  if (b) {
    if (role === "host") { b.pub(base() + "a", { t: "bye" }); b.pub(base() + "m", "", { retain: true }); }   // 部屋の印を消す
    else if (hostId) b.pub(base() + "h", { t: "bye" });
    b.end();
  }
  bus = null; role = null; room = null; seen = {}; offAt = {}; hostId = ""; pend = {}; pendAt = {}; off = 0; rtts = []; lostNow = false; gone = 0; helloN = 0; fx = {}; fxS = -1;
}
function loadLib(cb, quiet) {
  if (window.mqtt) return cb();
  if (libCbs) return libCbs.push([cb, quiet]);
  libCbs = [[cb, quiet]];
  var s = document.createElement("script"); s.src = LIB;
  function done() { var l = libCbs; libCbs = null; l.forEach(function (x) { if (window.mqtt) x[0](); else if (!x[1] && on) { rndOn = false; qs = null; fail(NG()); } }); }
  s.onload = done; s.onerror = done;
  document.head.appendChild(s);
}
// ランキングにのった名前は変えられない（eiken-level.js の eiken-rank-name）。対戦の名前もそれに固定
function rankName() { try { return localStorage.getItem("eiken-rank-name") || ""; } catch (e) { return ""; } }
function readName() {
  var el = document.getElementById("ebname"), v = cleanName(el ? el.value : myName);
  if (!v) { if (el) { el.classList.remove("bad"); void el.offsetWidth; el.classList.add("bad"); el.focus(); } return false; }
  myName = v; try { localStorage.setItem(NAME_KEY, v); } catch (e) {}
  return true;
}
function waiting() { view = "wait"; err = ""; errHtml = ""; paint(); }

// ---------- ホスト（部屋をつくった人） ----------
function create() {
  if (!readName()) return;
  waiting();
  loadLib(function () { if (on && view === "wait") hostCreate(0); });
}
// コードを決めて、その部屋の印（m）がもう出ていないかを1.5秒見てから部屋をひらく。
// ホストの端末が急に切れたときは、中継サーバーが印を消す（will）
function hostCreate(k) {
  code = String(100000 + Math.floor(Math.random() * 900000));
  var b = bus = Bus({ topic: base() + "m", payload: "", qos: 1, retain: true }, function (t, m) { if (bus === b) hostMsg(t, m); });
  b.sub(base() + "m"); b.sub(base() + "h");
  b.onConnect = function () {
    if (bus !== b) return;
    if (role === "host") return pubMeta();   // つなぎ直したら、部屋の印を出し直す
    if (!b.chk) b.chk = setTimeout(function () {
      if (bus !== b) return;
      if (b.taken && k < 6) { bus = null; b.end(); return hostCreate(k + 1); }   // そのコードは使用中 → 別のコードで
      clearTimeout(waitT);
      role = "host"; joinSeq = 0; seen = {}; offAt = {};
      room = { g: G.key, code: code, host: myId, v: 0, st: "lobby", cfg: { n: 10, lim: 10, lv: -1, sd: 0, alt: 0, fa: 0 }, q: [], s: 0, adv: {}, nx: {}, p: {}, a: {} };
      room.p[myId] = { n: myName, on: true, j: 0 };
      pubMeta();
      if (qs && qs.me === 1) room.rnd = 1;   // ランダム対戦：相手が入るまで待合室の画面のまま（コードは qTick で相手に送る）
      else view = "room";
      paint();
    }, 1500);
  };
  clearTimeout(waitT); waitT = setTimeout(function () { if (bus === b && !role) fail(NG()); }, 15000);
}
function pubMeta() { if (bus && room) bus.pub(base() + "m", { host: myId, g: room.g, t: Date.now() }, { retain: true }); }
function toGuest(id, m, o) { if (bus) bus.pub(base() + "d/" + id, m, o); }
function hostMsg(t, m) {
  if (!m) return;
  if (t === "m") { if (!role && m.host && m.host !== myId && Date.now() - (+m.t || 0) < 8 * 3600000) bus.taken = true; return; }
  if (t !== "h" || !room) return;
  var id = cleanId(m.f), known, x;
  if (!id || id === myId) return;
  known = room.p[id];
  if (m.t === "hello") {
    if (m.g !== room.g) return toGuest(id, { t: "no", why: "grade", g: room.g });
    if (!known && keys(room.p).length >= MAXP) return toGuest(id, { t: "no", why: "full" });
    if (!known && room.st === "play" && phase().k !== "end") return toGuest(id, { t: "no", why: "play" });
    if (!known && room.rnd && id !== rndPeer) return toGuest(id, { t: "no", why: "full" });   // ランダム対戦の部屋は組んだ相手だけ
    seen[id] = Date.now(); delete offAt[id];
    room.p[id] = { n: cleanName(m.n) || "?", on: true, j: known ? known.j : ++joinSeq };
    if (m.pend && typeof m.pend === "object") keys(m.pend).forEach(function (i) { x = m.pend[i]; if (x && x.length) hostAnswer(id, +i, x[0], x[1], true); });
    return push(true);
  }
  if (!known) { if (m.t === "ping") toGuest(id, { t: "who" }, { qos: 0, live: true }); return; }   // 消えた人からの ping → もう一度あいさつしてもらう
  seen[id] = Date.now();
  if (m.t === "ping") { toGuest(id, { t: "pong", t0: m.t0, th: Date.now(), v: room.v }, { qos: 0, live: true }); if (!known.on) { known.on = true; delete offAt[id]; push(); } }
  else if (m.t === "ans") hostAnswer(id, +m.i, m.c, m.ms);
  else if (m.t === "sync") toGuest(id, { t: "st", room: room });
  else if (m.t === "bye") { if (room.st === "play") setOff(id); else delete room.p[id]; checkAdv(); push(); }
}
function setOff(id) { if (room && room.p[id] && room.p[id].on) { room.p[id].on = false; offAt[id] = Date.now(); checkAdv(); } }
// 答えを受けとる（ホスト自身の答えもここを通る）。点＝正解で 500 ＋ 速さで最大 500
function hostAnswer(id, i, c, ms, quiet) {
  var ph = phase();
  if (!room || room.st !== "play" || (ph.k !== "q" && ph.k !== "rev") || ph.i !== i || !room.p[id]) return;
  if (ph.k === "rev" && Date.now() > ph.qend + 2000) return;   // 答えが出たあとに届いた分は受けつけない（通信のおくれ 2 秒までは待つ）
  var a = room.a[id] || (room.a[id] = {}); if (a[i]) return;
  c = c | 0; if (c < 0 || c > 3) return;
  var lim = room.cfg.lim * 1000, q = room.q[i];
  ms = Math.max(0, Math.min(lim, +ms || 0));
  if (room.cfg.fa && room.adv[i] != null && keys(room.a).some(function (k) { return room.a[k][i] && room.a[k][i][1] < ms; })) return;   // 早押し：締め切ったあとは、締め切った人より先に押していた答え（通信でおくれて届いたもの）だけ受けつける
  a[i] = [c, Math.round(ms), q.c[c] === q.w ? 500 + Math.round(500 * (1 - ms / lim)) : 0];
  dq.push(["a", id, i, a[i]]);
  checkAdv();
  if (!quiet) pushD();
}
// いる人が全員答えたら（早押し＝cfg.fa なら、だれか1人が答えたら）、時間を待たずに答えを出す
function checkAdv() {
  if (!room || room.st !== "play") return;
  var ph = phase(); if (ph.k !== "q" || room.adv[ph.i] != null) return;
  var ids = keys(room.p).filter(function (id) { return room.p[id].on; });
  if (ids.length && ids[room.cfg.fa ? "some" : "every"](function (id) { return room.a[id] && room.a[id][ph.i]; })) { room.adv[ph.i] = Date.now(); dq.push(["adv", ph.i, room.adv[ph.i]]); }
}
// 部屋のようすを全員に配る（短い間に何回も変わったら、まとめて1回）
// push＝部屋のようすをまるごと（人の出入り・設定・スタートなど）。pushD＝変わったところだけ（答え・全員が答えた・次へ）。
// 人数が多くても通信が少なくなるように、対戦中はほとんど pushD だけ。受けとる側は番号（v）が飛んだら、まるごともらい直す
function push(soon) { full = true; sched(soon); }
function pushD(soon) { sched(soon); }
function sched(soon) {
  if (role !== "host" || !room) return;
  paint();
  if (pushT && !soon) return;
  clearTimeout(pushT);
  pushT = setTimeout(function () {
    pushT = 0; if (role !== "host" || !room || !bus) return;
    if (full) { room.v++; bus.pub(base() + "a", { t: "st", room: room }); }
    else if (dq.length) { room.v++; bus.pub(base() + "a", { t: "d", v: room.v, o: dq }); }
    full = false; dq = [];
  }, soon ? 0 : 80);
}
function hostStart() {
  if (role !== "host" || !room || room.st === "play" || online() < 2) return;
  var list = room.cfg.lv < 0 ? G.entries : G.lvList(room.cfg.lv);
  if (!list.length) list = G.entries;
  // どっきり問題（cfg.alt＝出る割合 %、0 ならなし）：2番目・3番目によく使う意味で出す（mi＝意味の番号。部屋の全員で同じ）
  room.q = G.shuffle(list).slice(0, room.cfg.n).map(function (e) {
    var n = Math.min(e.means.length, 3), mi = room.cfg.alt && n > 1 && Math.random() < room.cfg.alt / 100 ? 1 + Math.floor(Math.random() * (n - 1)) : 0;
    return { w: e.w, c: G.choicesFor(e).map(function (x) { return x.w; }), mi: mi };
  });
  room.a = {}; room.adv = {}; room.nx = {}; room.s = Date.now(); room.st = "play";
  push(true);
}
function hostNext() {
  if (role !== "host" || !room || room.st !== "play") return;
  var ph = phase(); if (ph.k !== "rev" || room.nx[ph.i] != null) return;
  room.nx[ph.i] = Date.now(); dq.push(["nx", ph.i, room.nx[ph.i]]); pushD(true);
}
function hostAgain() {
  if (role !== "host" || !room) return;
  keys(room.p).forEach(function (id) { if (!room.p[id].on) delete room.p[id]; });
  room.st = "lobby"; room.q = []; room.a = {}; room.adv = {}; room.nx = {}; room.s = 0;
  push(true);
}
function hostTick() {
  var t = Date.now(), ch = false;
  keys(room.p).forEach(function (id) {
    if (id === myId) return;
    var p = room.p[id];
    if (p.on && t - (seen[id] || 0) > 10000) { setOff(id); ch = true; }
    else if (!p.on && room.st !== "play" && t - (offAt[id] || 0) > 20000) { delete room.p[id]; delete offAt[id]; ch = true; }
  });
  if (room.st === "play" && phase().k === "end") { room.st = "end"; ch = true; }
  if (ch) push();
  if (room.rnd && room.st === "lobby" && !qs && view === "room") {   // ランダム対戦：2人そろったら自動でスタート。相手がいなくなったら待合室へ
    if (online() >= 2) { if (!rndGo) rndGo = t; else if (t - rndGo > 1000) { rndGo = 0; hostStart(); } }
    else { rndGo = 0; if (!room.p[rndPeer]) fail(""); }
  }
}

// ---------- ホスト以外（コードで入った人） ----------
function join() {
  var el = document.getElementById("ebcode"), v = el ? el.value : "";
  if (!readName()) return;
  if (!/^\d{6}$/.test(v)) { if (el) { el.classList.remove("bad"); void el.offsetWidth; el.classList.add("bad"); el.focus(); } return; }
  code = v; preCode = v;
  waiting();
  loadLib(function () { if (on && view === "wait") guestJoin(); });
}
// 部屋の印（m）を受けとったらホストにあいさつ（hello）し、部屋のようす（st）が届いたら入れた
function guestJoin() {
  var b = bus = Bus(null, function (t, m) { if (bus === b) guestMsg(t, m); });
  b.sub(base() + "m"); b.sub(base() + "a"); b.sub(base() + "d/" + myId);
  b.onConnect = function () {
    if (bus !== b) return;
    if (!b.find) b.find = setTimeout(function () { if (bus === b && !hostId) fail(T("その部屋は見つかりません", "Room not found")); }, 5000);
    else if (hostId) hello();   // つなぎ直したら、もう一度あいさつ
  };
  clearTimeout(waitT); waitT = setTimeout(function () { if (bus === b && !role) fail(NG()); }, 25000);
}
function hello() { helloAt = Date.now(); if (bus) bus.pub(base() + "h", { t: "hello", n: myName, g: G.key, pend: pend }); }
function ping() { lastPing = Date.now(); if (bus) bus.pub(base() + "h", { t: "ping", t0: lastPing }, { qos: 0, live: true }); }
function guestMsg(t, m) {
  if (t === "m") {   // 部屋の印
    if (!m) { if (role) gone = gone || Date.now(); return; }   // 消えた：ホストが切れたかもしれない（しばらく様子を見る）
    if (m.g && m.g !== G.key) return wrongGrade(m.g);
    if (!hostId && m.host) { hostId = cleanId(m.host); helloN = 0; hello(); }
    else if (hostId && m.host !== hostId) return hostLeft();
    gone = 0; return;
  }
  if (!m || !hostId || cleanId(m.f) !== hostId) return;   // ホスト以外から届いたものは使わない
  if (m.t === "st" && m.room) {
    if (m.room.g !== G.key) return wrongGrade(m.room.g);
    if (room && m.room.v < room.v) return;   // 古いもの
    clearTimeout(waitT);
    if (!role) { lastPong = Date.now(); rtts = []; }
    role = "guest"; room = m.room; view = "room"; gone = 0;
    var a = room.a[myId] || {}; keys(pend).forEach(function (i) { if (a[i]) delete pend[i]; });
    paint();
  } else if (m.t === "d" && room && role) {   // 変わったところだけ
    if (m.v <= room.v) return;
    if (m.v !== room.v + 1) { bus.pub(base() + "h", { t: "sync" }); return; }   // とちゅうを取りのがした
    (m.o || []).forEach(function (op) {
      if (op[0] === "a") { (room.a[op[1]] = room.a[op[1]] || {})[op[2]] = op[3]; if (op[1] === myId) delete pend[op[2]]; }
      else if (op[0] === "adv") (room.adv = room.adv || {})[op[1]] = op[2];
      else if (op[0] === "nx") (room.nx = room.nx || {})[op[1]] = op[2];
    });
    room.v = m.v; paint();
  } else if (m.t === "no" && m.why === "grade") wrongGrade(m.g);
  else if (m.t === "no") fail(m.why === "full" ? T("この部屋は満員です", "This room is full") : T("対戦中です。終わってから入ってください", "A game is in progress. Join after it ends"));
  else if (m.t === "pong") {
    var t1 = Date.now(), rtt = t1 - m.t0; lastPong = t1; gone = 0;
    rtts.push([rtt, m.th - (m.t0 + rtt / 2)]); if (rtts.length > 8) rtts.shift();
    off = rtts.slice().sort(function (x, y) { return x[0] - y[0]; })[0][1];   // いちばん速く返ってきた回の時計のずれを使う
    if (room && m.v > room.v) bus.pub(base() + "h", { t: "sync" });   // 部屋のようすを取りのがしていたら、もらい直す
  } else if (m.t === "who") hello();
  else if (m.t === "bye") hostLeft();
}
function wrongGrade(g) {   // ちがう級の部屋：その級のページへのボタンを出す
  var gr = GRADES[g], c0 = code;
  fail(gr ? T("この部屋は" + gr.ja + "です", "This room is for " + gr.en) : T("その部屋は見つかりません", "Room not found"),
    gr ? '<a class="btn" href="' + gr.page + "#room=" + c0 + '">' + T(gr.ja + "のページで入る", "Join on the " + gr.en + " page") + " →</a>" : "");
}
function guestTick() {
  var t = Date.now();
  if (!hostId) return;
  if (!role) {   // あいさつの返事を待っている
    if (t - helloAt > 4000) { if (++helloN > 4) return fail(NG()); hello(); }
    return;
  }
  if (t - lastPing > (rtts.length < 4 ? 600 : 2500)) ping();
  lostNow = t - lastPong > 6000;
  if (gone && t - gone > 6000 && t - lastPong > 6000) return hostLeft();
  if (t - lastPong > 40000) return phase().k === "end" ? hostLeft() : fail(T("接続が切れました", "Connection lost"));
  // 送った答えがホストに届いていないようなら、もう一度送る
  var ph = phase();
  if ((ph.k === "q" || ph.k === "rev") && pend[ph.i] && !(room.a[myId] && room.a[myId][ph.i]) && t - (pendAt[ph.i] || 0) > 1500) sendAns(ph.i);
}
function sendAns(i) { var x = pend[i]; pendAt[i] = Date.now(); if (bus) bus.pub(base() + "h", { t: "ans", i: i, c: x[0], ms: x[1] }); }

// ---------- ロビー：対戦画面を開いている人の数（hall）と、ランダム対戦の待合室（q/<級>） ----------
// hall：10秒ごとに「いるよ」（p）を出し、25秒以内に聞こえた人を数える。新しく来た人（hi）には、みんながすぐ返す
// 待合室：待っている人は2秒ごとに「待ってるよ」（w）。ID のいちばん小さい人が2番目の人に「組もう」（pair）→「いいよ」（ok）
//   → 小さい方が部屋をつくってコード（inv）を送る → 相手が部屋に入ったら2人とも待合室を出る（x）。うまくいかなければ待合室にもどる
function hallT() { return TOP + "hall"; }
function qT() { return TOP + "q/" + G.key; }
function hallOn() {
  if (H) return;
  var b = H = Bus({ topic: qT(), payload: JSON.stringify({ t: "x", f: myId, q: 1 }), qos: 0, retain: false }, function (t, m, r, tp) { if (H === b) hallMsg(tp, m); });
  b.sub(hallT()); b.sub(qT());
  b.onConnect = function () { if (H === b) { hereAt = 0; b.hi = 0; if (qs) qs.ann = 0; } };
}
function hallOff() { if (H) { H.pub(hallT(), { t: "o" }, { qos: 0, live: true }); H.end(); } H = null; here = {}; qw = {}; }
function hpub(m, live) { if (H) H.pub(m.t === "p" || m.t === "o" ? hallT() : qT(), m, live ? { qos: 0, live: true } : null); }
function hallUp() { return H && H.up() && Date.now() - (H.upAt || 0) > 1500; }
function hereN() { var t = Date.now(); return 1 + keys(here).filter(function (id) { return t - here[id] < 25000; }).length; }
function waitN() { var t = Date.now(); return (qs && !qs.with ? 1 : 0) + keys(qw).filter(function (id) { return t - qw[id] < 5000; }).length; }
function hallMsg(tp, m) {
  if (!m) return;
  var id = cleanId(m.f), t = Date.now(); if (!id || id === myId) return;
  if (tp === hallT()) {
    if (m.t === "p") { here[id] = t; if (m.hi && on) setTimeout(function () { if (on) hpub({ t: "p" }, true); }, Math.random() * 1500); }
    else if (m.t === "o") delete here[id];
    return;
  }
  if (tp !== qT()) return;
  if (m.t === "w") { qw[id] = t; return; }
  if (m.t === "x") { delete qw[id]; if (qs && qs.with === id && m.q) qDrop(); return; }
  if (!qs || m.to !== myId) return;
  if (m.t === "pair") {
    // 組もうと言われた：まだだれとも組んでいなければ OK（おたがいに同時に言ったときは、ID の小さい方が部屋をつくる）
    if (!qs.with || (qs.with === id && (qs.me === 2 || (id < myId && !qs.ok)))) {
      if (qs.with !== id || qs.me !== 2) { qs.with = id; qs.me = 2; qs.at = t; qs.ok = 0; hpub({ t: "x" }); paint(); }
      hpub({ t: "ok", to: id });
    } else if (qs.with !== id) hpub({ t: "no", to: id });
  } else if (m.t === "ok" && qs.with === id && qs.me === 1 && !qs.ok) { qs.ok = 1; qs.at = t; rndPeer = id; hostCreate(0); }
  else if (m.t === "no" && qs.with === id && qs.me === 1) qDrop();
  else if (m.t === "inv" && qs.with === id && qs.me === 2 && !bus && /^\d{6}$/.test(m.code || "")) {
    code = preCode = m.code; rndPeer = id; qStop(); waiting(); guestJoin();
  }
}
function qStart() {
  netOff();
  qs = { with: "", me: 0, ok: 0, at: Date.now(), since: Date.now(), ann: 0, inv: 0 };
  rndOn = true; view = "find"; err = ""; errHtml = ""; lastKey = ""; paint();
  loadLib(hallOn);
}
function qStop(quit) { if (qs && H) hpub(quit ? { t: "x", q: 1 } : { t: "x" }); qs = null; }
function qQuit() { qStop(true); rndOn = false; rndPeer = ""; netOff(); view = "entry"; err = ""; errHtml = ""; lastKey = ""; paint(); }
function qDrop() {   // 組めなかった：その相手は少しのあいだ選ばない
  if (!qs) return;
  if (qs.with) { qBan[qs.with] = Date.now() + 8000; hpub({ t: "x", q: 1 }); }
  rndPeer = ""; netOff();
  qs.with = ""; qs.me = 0; qs.ok = 0; qs.inv = 0; qs.ann = 0; qs.at = Date.now();
  view = "find"; lastKey = ""; paint();
}
function qDone() { qStop(); view = "room"; lastKey = ""; paint(); }   // 相手が部屋に入った
function hallTick(t) {
  if (!H || !H.up()) return;
  if (t - hereAt > 10000) { hereAt = t; hpub(H.hi ? { t: "p" } : { t: "p", hi: 1 }, true); H.hi = 1; }
  if (!qs) return;
  if (!qs.with) {
    if (t - qs.ann > 2000) { qs.ann = t; hpub({ t: "w" }, true); }
    if (!hallUp() || t - qs.since < 1500) return;
    var c = keys(qw).filter(function (id) { return t - qw[id] < 5000 && !(qBan[id] > t); }).concat(myId).sort();
    if (c.length > 1 && c[0] === myId) { qs.with = c[1]; qs.me = 1; qs.at = t; qs.ok = 0; hpub({ t: "pair", to: c[1] }); paint(); }
    return;
  }
  if (qs.me === 1 && !qs.ok) { if (t - qs.at > 4000) qDrop(); return; }   // 返事がない
  if (qs.me === 1) {
    if (role === "host" && room) {
      if (room.p[qs.with] && room.p[qs.with].on) return qDone();
      if (t - qs.inv > 2000) { qs.inv = t; hpub({ t: "inv", to: qs.with, code: code }); }
    }
    if (t - qs.at > 20000) qDrop();
    return;
  }
  if (t - qs.at > 15000) qDrop();   // 組んだのに部屋のコードが来ない
}

// ---------- 進み方（全員が同じ時計で同じ画面になる） ----------
// room.s（スタートした時刻）と room.adv（全員が答えた時刻）だけから、いま何問目のどの場面かが決まる
function phase() {
  if (!room) return { k: "none" };
  if (room.st === "lobby") return { k: "lobby" };
  if (room.st === "end") return { k: "end" };
  var t = now(), st = room.s + COUNT, n = room.q.length, lim = room.cfg.lim * 1000, i, end, a;
  if (t < st) return { k: "count", left: st - t };
  for (i = 0; i < n; i++) {
    end = st + lim; a = room.adv ? room.adv[i] : null;
    if (a != null && a < end) end = Math.max(a, st);
    if (t < end) return { k: "q", i: i, st: st, end: end };
    var re = end + REV, nx = room.nx ? room.nx[i] : null;   // nx＝ホストが「次へ」を押した時刻
    if (nx != null && nx < re) re = Math.max(nx, end);
    if (t < re) return { k: "rev", i: i, st: st, qend: end, end: re };
    st = re;
  }
  return { k: "end" };
}
function online() { return keys(room.p).filter(function (id) { return room.p[id].on; }).length; }
function myAns(i) { var a = room.a && room.a[myId]; return (a && a[i]) || pend[i] || null; }
function myRec(i) { return room.cfg.fa ? (room.a[myId] || {})[i] || null : myAns(i); }   // 早押しの答え合わせでは、ホストが受けつけた答えだけ
function pick(c) {
  if (!room) return;
  var ph = phase(); if (ph.k !== "q" || myAns(ph.i)) return;
  var ms = Math.max(0, now() - ph.st);
  if (G.sfxTap) G.sfxTap();   // ぷにっ
  if (role === "host") hostAnswer(myId, ph.i, c, ms);
  else { pend[ph.i] = [c, Math.round(ms)]; sendAns(ph.i); paint(); }
}
// 順位：点の多い順（同じ点なら入った順）。upto 問目までの合計と、その問題で入った点
// 「まちがえたら0点」（cfg.sd）が ON なら、upto 問目までに1回でもまちがえた・時間切れの人は 0 点（out）
function ranks(upto) {
  var last = Math.min(upto, room.q.length - 1);
  var rows = keys(room.p).map(function (id) {
    var a = (room.a && room.a[id]) || {}, sum = 0, ok = 0, i, out = false;
    for (i in a) if (+i <= upto) { sum += a[i][2]; if (a[i][2]) ok++; }
    if (room.cfg.sd) for (i = 0; i <= last; i++) if (a[i] ? !a[i][2] : !room.cfg.fa) { out = true; break; }   // 早押しでは、答えなかった（先をこされた）だけでは 0 点にしない
    if (out) sum = 0;
    return { id: id, n: room.p[id].n, on: room.p[id].on, j: room.p[id].j, sum: sum, ok: ok, out: out, gain: a[upto] && !out ? a[upto][2] : 0, did: !!a[upto] };
  }).sort(function (x, y) { return y.sum - x.sum || x.j - y.j; });
  rows.forEach(function (r, k) { r.rank = k && rows[k - 1].sum === r.sum ? rows[k - 1].rank : k + 1; });
  return rows;
}

// ---------- 画面 ----------
function lab(w, q) { var e = G.byWord[w]; if (!e) return w; var s = G.label(e, q && q.mi && w === q.w ? q.mi : 0); return window.kanaStrip ? window.kanaStrip(s, e.w) : s; }   // 選択肢では英単語のカタカナ読みをけずる
function bar(mid) { return '<div class="qbar"><button type="button" class="quit" data-eb="exit" aria-label="' + T("やめる", "Quit") + '">✕</button>' + (mid || '<b class="eb-ttl">' + T("対戦", "Battle") + '</b><span class="eb-here" id="ebhere" hidden></span>') + "</div>"; }
function seg(name, cur, items) {
  return '<div class="seg">' + items.map(function (it) { return '<button type="button" data-ebcfg="' + name + '" data-val="' + it[0] + '" aria-pressed="' + (cur === it[0]) + '">' + it[1] + "</button>"; }).join("") + "</div>";
}
function cfgText() {
  var c = room.cfg;
  return (c.lv < 0 ? T("ぜんぶの単語", "All words") : G.lvName(c.lv)) + " ・ " + c.n + T("問", " questions") + " ・ " + c.lim + T("秒", "s") + (c.sd ? " ・ " + T("まちがえたら0点", "One miss = 0") : "") + (c.fa ? " ・ " + T("早押し", "First answer wins") : "") + (c.alt ? " ・ " + T("どっきり問題 " + c.alt + "%", "Surprise questions " + c.alt + "%") : "");
}
function entryHtml() {
  return bar() + '<div class="card eb-entry">' +
    '<label class="eb-f"><span>' + T("名前", "Name") + '</span><input id="ebname" type="text" maxlength="10" autocomplete="off" value="' + esc(rankName() || myName) + '"' + (rankName() ? ' readonly style="opacity:.7"' : "") + "></label>" +
    '<button type="button" class="btn primary" data-eb="create">' + T("部屋をつくる", "Create a room") + "</button>" +
    '<button type="button" class="btn" data-eb="rnd">' + T("ランダム対戦", "Random match") + ' <small id="ebqw"></small></button>' +
    '<div class="eb-or"><span>' + T("または", "or") + "</span></div>" +
    '<div class="eb-join"><input id="ebcode" type="text" inputmode="numeric" pattern="[0-9]*" maxlength="6" autocomplete="off" placeholder="000000" aria-label="' + T("6桁のコード", "6-digit code") + '" value="' + esc(preCode) + '">' +
      '<button type="button" class="btn" data-eb="join">' + T("入る", "Join") + "</button></div>" +
    '<div class="eb-err" role="alert">' + (err ? "<p>" + esc(err) + "</p>" : "") + errHtml + "</div></div>";
}
function findHtml() {
  return bar() + '<div class="card eb-wait"><i class="eb-spin" aria-hidden="true"></i><p>' + (qs && qs.with ? T("相手が見つかりました", "Opponent found") : T("相手をさがしています", "Looking for an opponent")) + "</p>" +
    '<p class="eb-qn" id="ebqn"></p><p class="eb-qs en" id="ebqs"></p>' +
    (Date.now() - qSince > 20000 ? '<button type="button" class="btn" data-eb="solo">' + T("ひとりで遊ぶ", "Play alone") + "</button>" : "") + "</div>";
}
function waitHtml() { return bar() + '<div class="card eb-wait"><i class="eb-spin" aria-hidden="true"></i><p>' + T("つないでいます", "Connecting") + "</p></div>"; }
function psHtml(i, q) {   // 参加している人。i があれば、その問題に答えた人に ✓（問題中で13人以上なら「答えた人数」だけ）
  var ids = keys(room.p);
  if (q && ids.length > 12) {
    var n = ids.filter(function (id) { return (room.a[id] && room.a[id][i]) || (id === myId && pend[i]); }).length;
    return '<li class="eb-cnt">' + T("答えた ", "Answered ") + '<b class="en">' + n + " / " + ids.length + "</b></li>";
  }
  return keys(room.p).sort(function (x, y) { return room.p[x].j - room.p[y].j; }).map(function (id) {
    var p = room.p[id], did = i != null && ((room.a[id] && room.a[id][i]) || (id === myId && pend[i]));
    return '<li class="' + (id === myId ? "me" : "") + (p.on ? "" : " off") + (did ? " did" : "") + '">' + (id === room.host ? '<i aria-label="' + T("ホスト", "Host") + '">★</i>' : "") + "<span>" + esc(p.n) + "</span>" + (did ? "<b>✓</b>" : "") + "</li>";
  }).join("");
}
function lobbyHtml() {
  var c = room.cfg, n = keys(room.p).length, lvN = G.lvCount(), i, opts = '<option value="-1"' + (c.lv < 0 ? " selected" : "") + ">" + T("ぜんぶの単語", "All words") + "</option>";
  for (i = 0; i < lvN; i++) opts += '<option value="' + i + '"' + (c.lv === i ? " selected" : "") + ">" + esc(G.lvName(i)) + "</option>";
  if (room.rnd) return bar() + '<div class="card eb-wait"><ul class="eb-ps">' + psHtml() + "</ul></div>";   // ランダム対戦：そろったらすぐ始まる
  return bar() + '<div class="card eb-lobby">' +
    '<div class="eb-code"><small>' + T("部屋のコード", "Room code") + '</small><b class="en">' + esc(room.code) + "</b></div>" +
    '<ul class="eb-ps">' + psHtml() + "</ul>" +
    (role === "host"
      ? '<div class="opts eb-opts"><div class="opt"><span>' + T("範囲", "Words") + '</span><select id="eblv">' + opts + "</select></div>" +
        '<div class="opt"><span>' + T("問題数", "Questions") + "</span>" + seg("n", c.n, [[5, "5"], [10, "10"], [20, "20"]]) + "</div>" +
        '<div class="opt"><span>' + T("1問の時間", "Time per question") + "</span>" + seg("lim", c.lim, [[5, T("5秒", "5s")], [10, T("10秒", "10s")], [15, T("15秒", "15s")]]) + "</div>" +
        '<div class="opt"><span>' + T("1回でもまちがえたら0点", "One miss and your score is 0") + "</span>" + seg("sd", c.sd ? 1 : 0, [[1, "ON"], [0, "OFF"]]) + "</div>" +
        '<div class="opt"><span>' + T("早押し（だれか1人が答えたら締め切り）", "First answer closes the question") + "</span>" + seg("fa", c.fa ? 1 : 0, [[1, "ON"], [0, "OFF"]]) + "</div>" +
        '<div class="opt"><span>' + T("どっきり問題（2・3番目の意味）", "Surprise questions (2nd/3rd meaning)") + '</span><select id="ebalt">' +
          [0, 20, 30, 40, 50, 60, 70].map(function (v) { return '<option value="' + v + '"' + ((c.alt || 0) === v ? " selected" : "") + ">" + (v ? v + "%" : T("なし", "None")) + "</option>"; }).join("") + "</select></div></div>" +
        '<button type="button" class="btn primary eb-start" data-eb="start"' + (online() < 2 ? " disabled" : "") + ">" + T("スタート", "Start") + (online() < 2 ? " <small>" + T("（2人から）", "(2 or more players)") + "</small>" : "") + "</button>"
      : '<p class="eb-cfg">' + esc(cfgText()) + '</p><p class="note eb-w">' + T("スタートを待っています", "Waiting for the host to start") + "</p>") +
    "</div>";
}
function topBar(i, upto) {
  var n = room.q.length, me = ranks(upto).filter(function (r) { return r.id === myId; })[0];
  return bar('<div class="prog"><i style="width:' + (100 * i / n) + '%"></i></div><span class="qnum">' + (i + 1) + " / " + n + '</span><b class="eb-sc en">' + (me ? me.sum : 0) + "</b>");
}
function wordHtml(q, live) {
  var e = G.byWord[q.w];
  return '<div class="word' + (q.mi && live ? " dk" : "") + '">' + (q.mi ? '<div class="dkb"><b>!?</b>' + T("どっきり問題", "Surprise!") + "</div>" : "") + '<div class="w en" lang="en">' + esc(q.w) + '</div><div class="meta">' + (e ? '<span class="pos">' + G.posText(e) + "</span>" : "") + "</div></div>";
}
function qHtml(ph) {
  var q = room.q[ph.i], mine = myAns(ph.i), lim = room.cfg.lim, el = Math.max(0, (now() - ph.st) / 1000);
  return topBar(ph.i, ph.i - 1) + wordHtml(q, true) +
    '<p class="ask' + (q.mi ? " dk" : "") + '">' + (q.mi ? T("いつもとちがう意味で出ているよ。正しいものはどれ？", "A less common meaning this time. Which is correct?") : T("意味として正しいものはどれ？", "Which is the correct meaning?")) + "</p>" +
    '<div class="dkt' + (q.mi ? "" : " nm") + '" id="ebt" role="timer"><div class="bar"><i style="animation-duration:' + lim + "s;animation-delay:-" + el.toFixed(2) + 's"></i></div><b id="ebts"></b></div>' +
    '<div class="choices">' + q.c.map(function (w, k) {
      return '<button type="button" class="choice' + (mine ? (mine[0] === k ? " pick" : " dim") : "") + '" data-ebc="' + k + '"' + (mine ? " disabled" : "") + '><span class="k">' + (k + 1) + "</span>" + esc(lab(w, q)) + "</button>";
    }).join("") + "</div>" +
    '<ul class="eb-ps sm" id="ebps">' + psHtml(ph.i, true) + "</ul>";
}
function rankHtml(rows, fin) {
  if (!fin && rows.length > 8) {   // 人数が多いときは、上位5人と自分だけ
    rows = rows.filter(function (r, x) { return x < 5 || r.id === myId; });
    rows.forEach(function (r, x) { if (x === 5) r.gap = 1; });
  }
  return '<ol class="eb-rank' + (fin ? " eb-fin" : "") + '">' + rows.map(function (r) {
    return (r.gap ? '<li class="eb-gap" aria-hidden="true">⋮</li>' : "") + '<li class="' + (r.id === myId ? "me" : "") + (r.on ? "" : " off") + (r.out ? " out" : "") + (fin && r.rank <= 3 && !r.out ? " pod r" + r.rank : "") + '"><i class="en">' + r.rank + "</i><span>" + esc(r.n) + "</span>" +
      (r.out ? '<small class="eb-out en">OUT</small>' : fin ? "<small>" + r.ok + " / " + room.q.length + "</small>" : r.gain ? '<small class="up en">+' + r.gain + "</small>" : "") + '<b class="en">' + r.sum + "</b></li>";
  }).join("") + "</ol>";
}
function revHtml(ph) {
  var q = room.q[ph.i], mine = myRec(ph.i), ans = q.c.indexOf(q.w), rows = ranks(ph.i), cnt = [0, 0, 0, 0];
  keys(room.a).forEach(function (id) { var x = room.a[id][ph.i]; if (x && room.p[id]) cnt[x[0]]++; });
  var ok = mine && mine[0] === ans, gain = ok ? (mine[2] != null ? mine[2] : 500 + Math.round(500 * (1 - mine[1] / (room.cfg.lim * 1000)))) : 0;
  var me = rows.filter(function (r) { return r.id === myId; })[0], out = me && me.out;
  return topBar(ph.i, ph.i) + wordHtml(q) +
    '<p class="eb-res ' + (ok ? "ok" : "ng") + '">' + (ok ? "○" + (out ? "" : " <b class=\"en\">+" + gain + "</b>") : (mine ? "×" : room.cfg.fa && ph.qend < ph.st + room.cfg.lim * 1000 ? T("先をこされた", "Too slow") : T("時間切れ", "Time's up")) + (out ? ' <b class="en">0</b>' + T("点", "") : "")) + "</p>" +
    '<div class="choices">' + q.c.map(function (w, k) {
      return '<button type="button" class="choice' + (k === ans ? " ok" : mine && mine[0] === k ? " ng" : " dim") + '" disabled><span class="k">' + (k + 1) + "</span>" + esc(lab(w, q)) + (cnt[k] ? '<em class="eb-n en" aria-label="' + T(cnt[k] + "人", cnt[k] + " picked") + '">' + cnt[k] + "</em>" : "") + "</button>";
    }).join("") + "</div>" +
    (role === "host" ? '<button type="button" class="btn eb-nx" data-eb="nx">' + T("次へ", "Next") + " →</button>" : "") +
    kaiHtml(q) + rankHtml(rows);
}
// 答え合わせのときの、単語の簡単な解説（意味と例文）
function kaiHtml(q) {
  var e = G.byWord[q.w]; if (!e) return "";
  return '<div class="eb-kai"><ol>' + e.means.map(function (m, k) { return "<li" + (q.mi && k === q.mi ? ' class="used"' : "") + ">" + esc(m) + "</li>"; }).join("") + "</ol>" +
    (e.ex ? '<p class="en" lang="en">' + esc(e.ex).replace(/\*([^*]+)\*/, "<b>$1</b>") + "</p><p>" + esc(e.ja) + "</p>" : "") + "</div>";
}
function ord(n) { return n + (n % 10 === 1 && n % 100 !== 11 ? "st" : n % 10 === 2 && n % 100 !== 12 ? "nd" : n % 10 === 3 && n % 100 !== 13 ? "rd" : "th"); }
function endHtml() {
  var n = room.q.length, rows = ranks(n), me = rows.filter(function (r) { return r.id === myId; })[0], a = (room.a && room.a[myId]) || {};
  return bar() + '<div class="card result eb-end' + (me && me.rank === 1 && me.sum > 0 ? " perfect" : "") + '">' +
    (me ? '<div class="big">' + T(me.rank + "<small>位 / " + rows.length + "人</small>", ord(me.rank) + "<small> of " + rows.length + "</small>") + "</div>" : "") +
    rankHtml(rows, true) +
    '<div class="go">' + (room.rnd ? '<button type="button" class="btn primary" data-eb="rnd">' + T("もう一度さがす", "Find another") + "</button>"
      : role === "host" ? '<button type="button" class="btn primary" data-eb="again">' + T("もう1回", "Play again") + "</button>" : "") +
      '<button type="button" class="btn" data-eb="exit">' + T("ホームにもどる", "Back to home") + "</button></div>" +
    '<ul class="rlist">' + room.q.map(function (q, i) {
      var x = a[i], ok = x && q.c[x[0]] === q.w;
      return '<li><span class="mk ' + (ok ? "o" : "x") + '">' + (ok ? "○" : "×") + '</span><b lang="en">' + esc(q.w) + "</b><span>" + esc(lab(q.w, q)) + "</span></li>";
    }).join("") + "</ul></div>";
}
function paint() {
  if (!on) return;
  var ph = view === "room" && room ? phase() : { k: view }, key, lang = T("j", "e");
  if (room && fxS !== room.s) { fx = {}; fxS = room.s; if (role !== "host") { pend = {}; pendAt = {}; } }
  if (ph.k === "lobby") key = "lobby" + JSON.stringify([room.p, room.cfg, role]);
  else if (ph.k === "count") key = "count";
  else if (ph.k === "q") key = "q" + ph.i;
  else if (ph.k === "rev") key = "rev" + ph.i + JSON.stringify(keys(room.a).map(function (id) { return [id, room.a[id][ph.i]]; })) + JSON.stringify(room.p);
  else if (ph.k === "end") key = "end" + JSON.stringify([room.p, role]);
  else if (ph.k === "find") key = "find" + (qs && qs.with ? 1 : 0) + (Date.now() - qSince > 20000 ? 1 : 0);
  else key = ph.k + "|" + err + errHtml;
  key += lang;
  if (key !== lastKey || !document.getElementById("eb")) {
    var pid = ph.k + (ph.i == null ? "" : ph.i), top = pid !== lastPh, cat = top ? null : app.querySelector(".word .catclip");   // 同じ場面の書きかえでは、出ている猫ミームを残す
    lastKey = key; lastPh = pid;
    app.innerHTML = '<div id="eb" class="eb">' +
      (ph.k === "lobby" ? lobbyHtml() : ph.k === "count" ? bar() + '<div class="eb-count en" id="ebcount"></div>' : ph.k === "q" ? qHtml(ph) : ph.k === "rev" ? revHtml(ph) : ph.k === "end" ? endHtml() : ph.k === "wait" ? waitHtml() : ph.k === "find" ? findHtml() : entryHtml()) +
      '<div class="eb-net" id="ebnet" role="status" hidden>' + T("つなぎ直しています", "Reconnecting") + "</div></div>";
    if (cat) { var wb = app.querySelector(".word"); if (wb) wb.appendChild(cat); }
    if (top) window.scrollTo(0, 0);
    if (ph.k === "entry" && top && !("ontouchstart" in window)) { var f = document.getElementById(myName ? "ebcode" : "ebname"); if (f) f.focus(); }
    effects(ph);
  }
  // 細かいところだけ書きかえる（カウントダウン・残り時間・答えた人の印）
  var el;
  if (ph.k === "count" && (el = document.getElementById("ebcount"))) { var c = String(Math.max(1, Math.ceil(ph.left / 1000))); if (el.textContent !== c) { el.textContent = c; el.classList.remove("pop"); void el.offsetWidth; el.classList.add("pop"); } }
  if (ph.k === "q") {
    var left = Math.max(0, Math.ceil((ph.end - now()) / 1000)), mine = myAns(ph.i);
    if ((el = document.getElementById("ebts"))) el.textContent = left + T("秒", "s");
    if ((el = document.getElementById("ebt"))) el.classList.toggle("low", left <= 3);
    if ((el = document.getElementById("ebps"))) { var h = psHtml(ph.i, true); if (el.__h !== h) { el.__h = h; el.innerHTML = h; } }
    if (mine) [].forEach.call(app.querySelectorAll(".choice"), function (b, k) { if (!b.disabled) { b.disabled = true; b.classList.add(mine[0] === k ? "pick" : "dim"); } });
  }
  if ((el = document.getElementById("ebnet"))) el.hidden = !(role === "guest" && lostNow);
  // 人数（接続中・待合室）
  var up = hallUp();
  if ((el = document.getElementById("ebhere"))) { var hs = up ? T("接続中 ", "Online ") + hereN() + T("人", "") : ""; if (el.textContent !== hs) { el.textContent = hs; el.hidden = !hs; } }
  if ((el = document.getElementById("ebqw"))) { var wn = up ? waitN() : 0, ws = wn ? T("（" + wn + "人が待っています）", "(" + wn + " waiting)") : ""; if (el.textContent !== ws) el.textContent = ws; }
  if (ph.k === "find") {
    if ((el = document.getElementById("ebqn"))) { var qn = up && qs && !qs.with ? T("いま " + waitN() + "人が待っています", waitN() + " waiting now") : ""; if (el.textContent !== qn) el.textContent = qn; }
    if ((el = document.getElementById("ebqs"))) { var sec = Math.floor((Date.now() - qSince) / 1000), ss = Math.floor(sec / 60) + ":" + ("0" + sec % 60).slice(-2); if (el.textContent !== ss) el.textContent = ss; }
  }
}
function effects(ph) {
  var o = G.opt();
  if (ph.k === "q" && !fx["q" + ph.i]) { fx["q" + ph.i] = 1; if (room.q[ph.i].mi && G.dokkiri) G.dokkiri(); }   // どっきり問題の演出（ゲームと同じもの）
  if (ph.k !== "q" && G.dkBgmStop) G.dkBgmStop();
  if (ph.k !== "rev" && G.stopCat) G.stopCat();
  if (ph.k === "rev" && !fx["r" + ph.i]) {
    fx["r" + ph.i] = 1;
    var q = room.q[ph.i], mine = myRec(ph.i), ok = mine && q.c[mine[0]] === q.w, e = G.byWord[q.w];
    var clip = false;
    if (ok) { if (o.sfx) G.sfxOk(); }
    else if (mine || !room.cfg.fa) clip = G.miss ? G.miss() : (o.sfx && G.sfxNg(), false);   // まちがい・時間切れ：ゲームと同じ猫ミーム（先をこされただけのときは出さない）
    if (o.auto && e) { G.say(e, "w", false, 500); if (clip && o.sfx && G.catQuiet) G.catQuiet(500, 1500); }
  }
  if (ph.k === "end" && !fx.end) {
    fx.end = 1;
    var me = ranks(room.q.length).filter(function (r) { return r.id === myId; })[0];
    if (me && me.rank === 1 && me.sum > 0) G.celebrate(true);
  }
  if (ph.k === "lobby" || ph.k === "entry" || ph.k === "find") { [].forEach.call(document.querySelectorAll(".petals"), function (c) { c.parentNode.removeChild(c); }); }
}
function tick() {
  if (!on) return;
  if (room && role === "host") hostTick(); else if (bus && role !== "host") guestTick();
  if (on) hallTick(Date.now());
  paint();
}
function onClick(ev) {
  if (!on) return;
  var t = ev.target.closest ? ev.target.closest("button,a") : null; if (!t) return;
  var a = t.dataset.eb;
  if (t.dataset.ebc != null) return pick(+t.dataset.ebc);
  if (t.dataset.ebcfg && role === "host" && room && room.st !== "play") { room.cfg[t.dataset.ebcfg] = +t.dataset.val; return push(); }
  if (a === "create") return create();
  if (a === "rnd") { if (!readName()) return; qSince = Date.now(); return qStart(); }
  if (a === "solo") { close(); return G.solo && G.solo(); }
  if (a === "join") return join();
  if (a === "start") return hostStart();
  if (a === "again") return hostAgain();
  if (a === "nx") return hostNext();
  if (a === "exit") {
    if (view === "find" || (view === "wait" && rndOn)) return qQuit();
    if (view === "wait") return fail("");
    if (role === "host" && room && keys(room.p).length > 1 && phase().k !== "end") return G.ask(T("部屋を閉じますか？", "Close the room?"), [T("ほかの人の対戦も終わります。", "The game ends for everyone.")], T("閉じる", "Close"), close);
    return close();
  }
}

function css() {
  var s = document.createElement("style");
  s.textContent =
    ".eb-ttl{font-size:1.05rem;font-weight:900}" +
    ".eb-entry{display:grid;gap:14px;max-width:440px;margin:8px auto 0}" +
    ".eb-f{display:grid;gap:4px;font-size:.82rem;font-weight:700;color:var(--sub)}" +
    ".eb input,.eb select{font:inherit;color:var(--text);background:var(--bg);border:1.5px solid var(--line);border-radius:12px;padding:10px 14px;min-height:52px;width:100%;min-width:0}" +
    ".eb input:focus,.eb select:focus{outline:none;border-color:var(--accent)}" +
    ".eb input.bad{border-color:var(--ng);animation:shake .35s}" +
    ".eb select{width:auto;min-height:42px;padding:6px 12px;font-size:.9rem;font-weight:700;max-width:60%}" +
    ".eb-or{display:flex;align-items:center;gap:10px;color:var(--sub);font-size:.78rem}.eb-or:before,.eb-or:after{content:\"\";flex:1;height:1px;background:var(--line)}" +
    ".eb-join{display:grid;grid-template-columns:1fr auto;gap:10px}" +
    "#ebcode{font-family:Inter,sans-serif;font-weight:800;font-size:1.4rem;letter-spacing:.22em;text-align:center;padding-left:calc(14px + .22em)}" +
    "#ebcode::placeholder{color:var(--line)}" +
    ".eb-err{display:grid;gap:10px}.eb-err:empty{display:none}.eb-err p{margin:0;color:var(--ng);font-weight:700;font-size:.9rem;text-align:center}" +
    ".eb-wait{text-align:center;padding:40px 18px;color:var(--sub);max-width:440px;margin:8px auto 0}.eb-wait p{margin:14px 0 0;font-size:.9rem}" +
    ".eb-spin{display:inline-block;width:34px;height:34px;border-radius:50%;border:4px solid var(--line);border-top-color:var(--accent);animation:ebspin .8s linear infinite}" +
    "@keyframes ebspin{to{transform:rotate(360deg)}}" +
    ".eb-lobby{display:grid;gap:16px;max-width:520px;margin:8px auto 0}" +
    ".eb-code{text-align:center}.eb-code small{display:block;color:var(--sub);font-size:.78rem;font-weight:700}" +
    ".eb-code b{display:block;font-weight:800;font-size:clamp(2.4rem,12vw,3.8rem);line-height:1.1;letter-spacing:.1em;padding-left:.1em;background:linear-gradient(135deg,var(--accent),var(--accent2));-webkit-background-clip:text;background-clip:text;color:transparent;font-variant-numeric:tabular-nums}" +
    ".eb-ps{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px;justify-content:center}" +
    ".eb-ps li{display:inline-flex;align-items:center;gap:5px;border:1.5px solid var(--line);background:var(--surface);border-radius:999px;padding:5px 14px;font-weight:700;font-size:.92rem;max-width:100%}" +
    ".eb-ps li span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}" +
    ".eb-ps li.me{border-color:var(--accent);color:var(--accent)}.eb-ps li.off{opacity:.4}.eb-ps li i{font-style:normal;color:#f5b800;font-size:.8rem}" +
    ".eb-ps li b{color:var(--ok);font-size:.82rem}.eb-ps li.did{border-color:var(--ok);background:var(--ok-bg)}" +
    ".eb-ps.sm{margin-top:18px;gap:6px}.eb-ps.sm li{font-size:.78rem;padding:3px 10px}" +
    ".eb-opts{border-top:1px solid var(--line);padding-top:14px}" +
    ".eb-start{width:100%}" +
    ".eb-cfg{margin:0;text-align:center;font-weight:700;font-size:.92rem}.eb-w{text-align:center;margin:0}" +
    ".eb-count{text-align:center;font-weight:800;font-size:clamp(6rem,36vw,11rem);line-height:1;padding:12vh 0;background:linear-gradient(135deg,var(--accent),var(--accent2));-webkit-background-clip:text;background-clip:text;color:transparent}" +
    ".eb-count.pop{animation:ebpop .9s ease-out both}@keyframes ebpop{0%{transform:scale(1.6);opacity:0}25%{transform:scale(1);opacity:1}100%{transform:scale(.9);opacity:.5}}" +
    ".eb-sc{font-weight:800;font-size:.95rem;color:var(--accent);font-variant-numeric:tabular-nums;min-width:2.6em;text-align:right}" +
    ".eb .choice.pick{border-color:var(--accent);background:color-mix(in srgb,var(--accent) 12%,var(--surface))}.eb .choice.pick .k{background:var(--accent);border-color:var(--accent);color:#fff}" +
    ".eb .choice{padding-right:44px}.eb-n{position:absolute;right:12px;top:50%;transform:translateY(-50%);min-width:24px;height:24px;border-radius:999px;background:var(--text);color:var(--surface);font-style:normal;font-size:.76rem;font-weight:800;display:grid;place-items:center;padding:0 7px}" +
    ".eb-ps li.eb-cnt{border-color:transparent;background:transparent;color:var(--sub);font-weight:700}.eb-ps li.eb-cnt b{color:var(--text);margin-left:4px}" +
    ".eb-rank li.eb-gap{display:block;border:0;background:none;padding:0;text-align:center;color:var(--sub);line-height:1}" +
    ".eb-kai li.used{color:#ff3b5c}" +
    ".eb-nx{width:100%;margin-top:12px;min-height:46px}" +
    ".eb-kai{margin-top:14px;background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:12px 16px;text-align:left}" +
    ".eb-kai ol{margin:0;padding-left:1.4em;font-weight:700;font-size:.92rem;line-height:1.6}" +
    ".eb-kai p{margin:8px 0 0;font-size:.86rem;color:var(--sub);line-height:1.6}.eb-kai p.en{color:var(--text);font-size:.95rem;font-weight:500}.eb-kai p b{color:var(--accent)}" +
    ".eb-rank li.out span{text-decoration:line-through;opacity:.6}.eb-rank small.eb-out{color:var(--ng);font-weight:900;letter-spacing:.06em}" +
    ".eb-res{text-align:center;margin:-2px 0 12px;font-weight:900;font-size:1.05rem;min-height:1.7em}.eb-res.ok{color:var(--ok)}.eb-res.ng{color:var(--ng)}" +
    ".eb-rank{list-style:none;margin:18px 0 0;padding:0;display:grid;gap:6px;text-align:left}" +
    ".eb-rank li{display:grid;grid-template-columns:26px minmax(0,1fr) auto auto;gap:10px;align-items:center;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:8px 14px;font-size:.92rem;font-weight:700}" +
    ".eb-rank li>i{font-style:normal;font-weight:800;color:var(--sub);text-align:center}.eb-rank li span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}" +
    ".eb-rank li b{font-weight:800;font-variant-numeric:tabular-nums;min-width:3.2em;text-align:right}.eb-rank small{color:var(--sub);font-weight:700;font-size:.78rem}.eb-rank small.up{color:var(--ok)}" +
    ".eb-rank li.me{border-color:var(--accent);background:color-mix(in srgb,var(--accent) 8%,var(--surface))}.eb-rank li.off{opacity:.45}" +
    ".eb-rank li.pod>i{width:26px;height:26px;border-radius:50%;display:grid;place-items:center;color:#fff;font-size:.82rem}" +
    ".eb-rank li.r1>i{background:#f5b800}.eb-rank li.r2>i{background:#9aa5bf}.eb-rank li.r3>i{background:#c98a4b}" +
    ".eb-end .go{margin-top:18px}.eb-end .rlist{text-align:left}.eb-end .rlist li{grid-template-columns:18px minmax(0,auto) 1fr}" +
    ".eb-here{margin-left:auto;font-size:.76rem;font-weight:700;color:var(--sub);white-space:nowrap}.eb-here:before{content:\"\";display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--ok);margin-right:6px;vertical-align:1px}" +
    ".eb-qn{font-weight:700;color:var(--text)}.eb-qn:empty,.eb-qs:empty{display:none}.eb-wait p.eb-qs{margin-top:6px;font-variant-numeric:tabular-nums}.eb-wait .btn{margin-top:18px}.eb-wait .eb-ps{margin-top:4px}" +
    ".eb-net{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);z-index:50;background:var(--text);color:var(--surface);border-radius:999px;padding:8px 18px;font-size:.84rem;font-weight:700;box-shadow:0 8px 24px rgba(0,0,0,.25)}" +
    "@media (prefers-reduced-motion:reduce){.eb-count.pop,.eb input.bad{animation:none}}";
  document.head.appendChild(s);
}

window.EikenBattle = {
  open: open, boot: boot,
  active: function () { return on; },
  render: function () { lastKey = ""; paint(); }
};
})();
