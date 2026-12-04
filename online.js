// いま見ている人数（サイト全体）
// 対戦と同じ公開 MQTT ブローカーを使う。名前などは送らず、ランダムな ID と時刻だけ。
// 開いている間：mknphysics/online/v1/<ID> に「いるよ」を残す（retain）。閉じたら遺言（will）で消える。
// 表示：id="online-now" の要素があるページだけ（トップの「最終更新」のとなり）。
(function () {
  if (!/\.github\.io$/.test(location.hostname) && !/online-test/.test(location.search)) return;
  var TOP = "mknphysics/online/v1/";
  var BROKERS = ["wss://broker.emqx.io:8084/mqtt", "wss://broker.hivemq.com:8884/mqtt"];
  var SRC = (document.currentScript && document.currentScript.src) || location.href;
  var LIB = new URL("english/lib/mqtt.min.js?v=5.17.0", SRC).href;
  var BEAT = 60000, STALE = 150000;
  var me = Math.random().toString(36).slice(2, 12);
  var seen = {}, clients = [], count = 1;
  seen[me] = Date.now();

  function text() {
    var en = document.documentElement.lang === "en";
    return en ? "● " + count + " viewing now" : "● いま" + count + "人が見ています";
  }
  function show() {
    var el = document.getElementById("online-now");
    if (!el) return;
    var t = text();
    if (el.textContent !== t) el.textContent = t;
    el.hidden = false;
  }
  function recount() {
    var now = Date.now(), n = 0;
    seen[me] = now;
    for (var k in seen) { if (now - seen[k] > STALE) delete seen[k]; else n++; }
    count = Math.max(1, n);
    window.ONLINE_NOW = count;
    show();
  }
  window.showOnlineNow = show;

  function publishAll(payload) {
    clients.forEach(function (c) { if (c.connected) { try { c.publish(TOP + me, payload, { qos: 0, retain: true }); } catch (e) {} } });
  }
  function beat() { publishAll(JSON.stringify({ t: Date.now() })); recount(); }

  function connect(url) {
    var c;
    try {
      c = window.mqtt.connect(url, {
        clientId: "mknp-on-" + me + "-" + clients.length, keepalive: 30, reconnectPeriod: 5000, connectTimeout: 8000, clean: true,
        will: { topic: TOP + me, payload: "", qos: 0, retain: true }
      });
    } catch (e) { return; }
    clients.push(c);
    c.on("connect", function () { c.subscribe(TOP + "+", { qos: 0 }); beat(); });
    c.on("message", function (topic, buf) {
      var id = topic.slice(TOP.length);
      if (!/^[a-z0-9]{4,16}$/.test(id) || id === me) return;
      var s = String(buf || ""), t = 0;
      if (s) { try { t = +JSON.parse(s).t || 0; } catch (e) { t = 0; } }
      var now = Date.now();
      if (!s) delete seen[id];
      else if (t && now - t < STALE && t - now < STALE) seen[id] = now;
      else if (t && now - t >= STALE) { try { c.publish(topic, "", { qos: 0, retain: true }); } catch (e) {} }   // 古い残りはそうじ
      recount();
    });
    c.on("error", function () {});
  }

  function start() {
    BROKERS.forEach(connect);
    setInterval(beat, BEAT);
    setInterval(recount, 15000);
    window.addEventListener("pagehide", function () { publishAll(""); });
  }

  function load() {
    if (window.mqtt) return start();
    var s = document.createElement("script");
    s.src = LIB; s.async = true; s.onload = function () { if (window.mqtt) start(); };
    document.head.appendChild(s);
  }
  function go() { setTimeout(load, 1200); }
  if (document.readyState === "complete") go(); else window.addEventListener("load", go);
  // 言語の切りかえ・画面の作り直しにもついていく
  new MutationObserver(function () { var el = document.getElementById("online-now"); if (el && el.textContent !== text()) show(); })
    .observe(document.documentElement, { attributes: true, attributeFilter: ["lang"], childList: true, subtree: true });
})();
